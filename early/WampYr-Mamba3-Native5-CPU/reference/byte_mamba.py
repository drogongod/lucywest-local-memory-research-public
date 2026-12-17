"""CPU research prototype: byte LM with Mamba-3 SISO recurrent equations.

Independent implementation checked against Dao AI Lab/Goombalab's Apache-2.0
reference. No CUDA kernels, host queries, routing or conversation claims.
Five-level STE weights use float masters. Additive projections are inference-only;
state transitions, scales, nonlinearities and training still use multiplication.
"""
import math
import torch
from torch import nn
from torch.nn import functional as F


def quantize(w):
    scale = w.detach().abs().mean().clamp_min(1e-8)
    rounded = (w / scale).round().clamp(-2, 2) * scale
    return w + (rounded - w).detach()


def additive_linear(x, w):
    """No general weight*activation products; one floating scale remains.

    Deliberately simple correctness implementation, not an optimized ARM kernel.
    """
    scale = w.abs().mean().clamp_min(1e-8)
    levels = (w / scale).round().clamp(-2, 2).to(torch.int8)
    result = torch.zeros((*x.shape[:-1], w.shape[0]), dtype=x.dtype, device=x.device)
    for column in range(w.shape[1]):
        value = x[..., column:column+1]
        code = levels[:, column]
        twice = value + value
        result = result + torch.where(code == 1, value, 0)
        result = result - torch.where(code == -1, value, 0)
        result = result + torch.where(code == 2, twice, 0)
        result = result - torch.where(code == -2, twice, 0)
    return result * scale


def recurrent_step(q, k, v, adt, dt, trap, q_bias, k_bias, angles, skip, gate, state):
    """Shapes B,H,N for q/k, B,H,P for v, B,H for time constants."""
    angle_state, memory, previous_k, previous_v = state
    angle_state = torch.remainder(angle_state + angles.tanh()*math.pi*dt[..., None], 2*math.pi)
    def rotate(value):
        pairs = value.reshape(*value.shape[:-1], -1, 2)
        count = angle_state.shape[-1]
        cosine = F.pad(angle_state.cos(), (0, pairs.shape[-2]-count), value=1)
        sine = F.pad(angle_state.sin(), (0, pairs.shape[-2]-count), value=0)
        a, b = pairs.unbind(-1)
        return torch.stack((a*cosine-b*sine, a*sine+b*cosine), -1).flatten(-2)
    q = rotate(q + q_bias)
    k = rotate(k + k_bias)
    alpha = adt.exp()
    fraction = trap.sigmoid()
    beta = alpha*dt*(1-fraction)
    gamma = dt*fraction
    memory = (memory*alpha[..., None, None]
              + beta[..., None, None]*previous_v[..., :, None]*previous_k[..., None, :]
              + gamma[..., None, None]*v[..., :, None]*k[..., None, :])
    output = torch.einsum('bhpn,bhn->bhp', memory, q) + skip[None, :, None]*v
    output = output*F.silu(gate)
    return output, (angle_state, memory, k, v)


class ByteMamba(nn.Module):
    """One small brick, 256 byte values. Random initialization is not a trained AI."""
    def __init__(self, width=32, state_dim=16, head_dim=8):
        super().__init__()
        self.width = width
        self.inner = width*2
        self.head_dim = head_dim
        self.heads = self.inner//head_dim
        self.state_dim = state_dim
        self.angles = state_dim//4
        assert self.inner % head_dim == 0 and state_dim % 4 == 0
        self.embedding = nn.Parameter(torch.randn(256, width)*.1)
        self.input_weight = nn.Parameter(torch.randn(2*self.inner+2*state_dim+3*self.heads+self.angles, width)/math.sqrt(width))
        self.output_weight = nn.Parameter(torch.randn(width, self.inner)/math.sqrt(self.inner))
        self.byte_head = nn.Parameter(torch.randn(256, width)/math.sqrt(width))
        self.dt_bias = nn.Parameter(torch.full((self.heads,), -3.0))
        self.q_bias = nn.Parameter(torch.ones(self.heads, state_dim))
        self.k_bias = nn.Parameter(torch.ones(self.heads, state_dim))
        self.q_norm = nn.Parameter(torch.ones(state_dim))
        self.k_norm = nn.Parameter(torch.ones(state_dim))
        self.skip = nn.Parameter(torch.ones(self.heads))
        self.native_levels = False

    def initial_state(self, batch=1):
        options = dict(device=self.embedding.device, dtype=self.embedding.dtype)
        return (torch.zeros(batch,self.heads,self.angles,**options),
                torch.zeros(batch,self.heads,self.head_dim,self.state_dim,**options),
                torch.zeros(batch,self.heads,self.state_dim,**options),
                torch.zeros(batch,self.heads,self.head_dim,**options))

    def forward(self, ids, state=None, additive=False):
        if additive and torch.is_grad_enabled():
            raise ValueError('Additive path is inference-only')
        state = self.initial_state(ids.shape[0]) if state is None else state
        quant = (lambda value:value) if self.native_levels else quantize
        linear = additive_linear if additive else lambda x,w:F.linear(x,quant(w))
        qemb = quant(self.embedding)
        output = []
        for index in range(ids.shape[1]):
            embedding = F.embedding(ids[:,index],qemb)
            projected = linear(embedding,self.input_weight)
            z,x,k,q,dt,a,trap,angles = projected.split(
                [self.inner,self.inner,self.state_dim,self.state_dim,self.heads,self.heads,self.heads,self.angles],-1)
            def normalize(value, weight):
                return value*torch.rsqrt(value.square().mean(-1,keepdim=True)+1e-5)*quant(weight)
            q=normalize(q,self.q_norm)[:,None,:].expand(-1,self.heads,-1)
            k=normalize(k,self.k_norm)[:,None,:].expand(-1,self.heads,-1)
            dt=F.softplus(dt+quant(self.dt_bias))
            heavy=F.relu(a)+1/(1-a.clamp_max(0))
            adt=-heavy.clamp_min(1e-4)*dt
            y,state=recurrent_step(q,k,x.reshape(-1,self.heads,self.head_dim),adt,dt,trap,
                                   quant(self.q_bias),quant(self.k_bias),
                                   angles[:,None,:].expand(-1,self.heads,-1),quant(self.skip),
                                   z.reshape(-1,self.heads,self.head_dim),state)
            hidden=linear(y.flatten(1),self.output_weight)
            output.append(linear(hidden,self.byte_head))
        return torch.stack(output,1),state

    @staticmethod
    def detach_state(state):
        return tuple(value.detach() for value in state)
