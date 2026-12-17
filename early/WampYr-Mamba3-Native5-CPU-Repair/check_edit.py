from bench import Guard,pairs
import numpy as np
c=Guard.read('results/guarded.npz')
assert sum(b.state.steps for b in c.bricks)==1800
assert all(c.correct(q) for q,a in pairs)
def snapshot():
    return {k:np.array(v).copy() for k,v in c.export_state().items() if k!='rejected'}
def unchanged(s):
    t=snapshot()
    assert s.keys()==t.keys() and all(np.array_equal(v,t[k]) for k,v in s.items())
s=snapshot()
q=pairs[0][0]
assert c.teach(q,' Oslo.',confirmed=None) is None
unchanged(s)
assert c.teach(q,' Oslo.',steps=1) is None
unchanged(s)
print('no confirmation and insufficient edit left learned state intact')
print('synthetic edit accepted',c.teach(q,' Oslo.') is not None)
print('edited',ascii(c.ask(q,6)),'other five retained',sum(c.ask(p,len(a))==a for p,a in pairs[1:]))
assert all(c.correct(p) for p,a in pairs)
print('in memory only')

