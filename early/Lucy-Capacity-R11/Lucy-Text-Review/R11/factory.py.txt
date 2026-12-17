import torch,numpy as np,sys,os,ctypes as ct
from pathlib import Path
from carry import Carry
from cores import GDN,LM
torch.set_num_threads(1)
def make(engine,width,seed):
    return GDN(seed,width) if engine=='gdn' else LM(256,width,seed)
if Path('fast.dll').exists() and not os.getenv('PURE'):
    fn=ct.CDLL(str(Path('fast.dll').resolve())).update
    fn.argtypes=[ct.c_int,ct.c_int]+[ct.c_void_p]*9
    def fast(self,x):
        assert x.dtype==np.float32 and x.flags.c_contiguous and x.shape==self.level.shape
        assert np.max(np.abs(x))<=32768
        if fn(x.size,self.divisor*500,x.ctypes.data,*[getattr(self,k).ctypes.data for k in self.fields]):raise OverflowError
        self.steps+=1
    slow=Carry.step
    def verify():
        a=Carry(np.arange(2001,dtype=np.int64).__mod__(5).astype('i1')-2)
        import copy
        b=copy.deepcopy(a)
        rng=np.random.default_rng(5)
        for j in range(300):
            x=np.ldexp(rng.uniform(-1,1,2001),rng.integers(-149,16,2001,dtype=np.int32)).astype('f')
            slow(a,x);fast(b,x)
            assert all(np.array_equal(getattr(a,k),getattr(b,k)) for k in a.fields)
        print('carry parity passed')
    if __name__=='__main__':verify()
    Carry.step=fast
if __name__=='__main__':
    from qwen35_gdn_oracle import gdn_forward_numpy
    for d in [64,128]:
        torch.manual_seed(1)
        b=GDN(5,d)
        x=torch.randn(2,13,d,dtype=torch.float64,requires_grad=True)
        w={k:v.double() for k,v in b.views().items()}
        y=b.brick.forward(x,w)
        ref=gdn_forward_numpy(x.detach().numpy(),{k:v.numpy() for k,v in w.items()},dict(nk=d//16,nv=d//16,dk=16,dv=16,K=3,eps=1e-6))
        err=np.max(abs(y.detach().numpy()-ref))
        print('oracle max abs error',d,err)
        assert err<1e-12
        y[:,-1].sum().backward()
        assert x.grad[:,:-1].count_nonzero()==0 and x.grad[:,-1].count_nonzero()
        for e in ('gdn','mamba'):
            m=make(e,d,5)
            print(e,d,m.Win.size,sum(a.nbytes for a in m.state.export().values()))

