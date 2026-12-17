import numpy as np,torch,math
from torch.nn import functional as F
from mamba3_brick_lm import Mamba3QuinaryBrickLM as LM
from carry import Carry
class GCore:
    def forward(self,x,w):
        B,T,D=x.shape
        v=lambda name:F.linear(x,w[name])
        z=v('in_proj_z').reshape(B,T,D//16,16)
        beta=v('in_proj_b').sigmoid()
        g=(-w['A_log'].exp()*F.softplus(v('in_proj_a')+w['dt_bias'])).exp()
        m=v('in_proj_qkv')
        # Current point of the causal convolution receives local gradients.
        u=F.pad(m,(0,0,2,0)).unfold(1,3,1)
        u=torch.cat([u[...,:2].detach(),u[...,2:]],-1)
        q,k,val=F.silu((u*w['conv1d'][:,0,:]).sum(-1)).reshape(B,T,3,D//16,16).unbind(2)
        norm=lambda a:a*torch.rsqrt(a.square().sum(-1,keepdim=True)+1e-6)
        q,k=norm(q)/4,norm(k)
        def step(s,keys,values,gain,write):
            s=s*gain[...,None,None]
            d=(values-(s*keys[...,None]).sum(-2))*write[...,None]
            return s+keys[...,None]*d[...,None,:]
        s=x.new_zeros(B,D//16,16,16)
        prior=[s]
        with torch.no_grad():
            for i in range(T-1):
                s=step(s,k[:,i],val[:,i],g[:,i],beta[:,i])
                prior.append(s)
        state=step(torch.stack(prior,1),k,val,g,beta)
        h=(state*q[...,None]).sum(-2)
        h=h*torch.rsqrt(h.square().mean(-1,keepdim=True)+1e-6)*w['norm']*F.silu(z)
        return F.linear(h.reshape(B,T,D),w['out_proj'])

class GDN(LM):
    def __init__(self,seed,D=64):
        H=D//16
        power=-round(math.log2(D)/2)
        self.V,self.D,self.seed=256,D,seed
        self.brick=GCore()
        self.spec={'emb':((256,D),-2,None),'in_proj_qkv':((3*D,D),power,None),
            'in_proj_z':((D,D),power,None),'in_proj_b':((H,D),power,None),
            'in_proj_a':((H,D),power,None),'A_log':((H,),-1,0),'dt_bias':((H,),0,-2),
            'conv1d':((3*D,1,3),-1,None),'norm':((16,),-1,2),
            'out_proj':((D,D),power,None),'head':((256,D),power,None),'bias':((256,),-3,0)}
        rng=np.random.default_rng(seed)
        arrays=[rng.integers(-2,3,shape,dtype=np.int8).ravel() if fill is None else np.full(shape,fill,np.int8).ravel() for shape,_,fill in self.spec.values()]
        self.state=Carry(np.concatenate(arrays),32)
        self.codes=np.random.default_rng(532).choice(np.array([-1,1],np.int8),(256,D))
    def export_state(self):
        return dict(self.state.export(),version=np.array('gdn-local-v1'),dims=np.array([256,self.D,self.seed]))
    def load_state(self,state):
        if str(state['version'])!='gdn-local-v1':raise ValueError('wrong model')
        assert tuple(state['dims'][:2])==(256,self.D)
        self.state=Carry.restore(state,self.state.level.size)
        self.seed=int(state['dims'][2])

def model(engine):
    return GDN(5) if engine=='gdn' else LM(256,64,5)

