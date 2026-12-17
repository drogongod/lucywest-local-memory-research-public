from related import *
import numpy as np
import hashlib
items=facts+[('Oren stores the jade in a',' cave.','Oren keeps the jade in a','Where does Oren store the jade?'),('The cave is guarded by',' Luna.','The storage cave is guarded by','Who guards the cave?')]
def restore(path):
    b=LM(256,64,5)
    with np.load(path,allow_pickle=False) as f:b.load_state(f)
    return b
def digest(b):
    return hashlib.sha256(b''.join(np.asarray(v).tobytes() for v in b.export_state().values())).hexdigest()
def test(b,j=0):
    out=[say(b,x[j]) for x in items]
    return [i for i,y in enumerate(out) if y==items[i][1]],out
def screen(b):
    return [i for i,(q,a,*_) in enumerate(items) if np.array_equal(b.forward_logits(enc(q+a)[:-1])[-6:].argmax(-1),enc(a))]
def log(**x):print(json.dumps(x),flush=True)
def run(mode):
    initial=restore('verified9.npz')
    b=copy.deepcopy(initial)
    chosen=copy.deepcopy(initial)
    rng=np.random.default_rng(42)
    assert test(b)[0]==list(range(9))
    accepted=0
    for block in range(5):
        if mode=='rollback':b=copy.deepcopy(chosen)
        for cycle in range(10):
            order=[9]+list(range(9)) if mode=='fixed' or not block else rng.permutation(10).tolist()
            for i in order:
                q,a=items[i][:2]
                b.learn_batch([enc(q+a)])
            ids=screen(b)
            spent=block*100+cycle*10+10
            log(mode=mode,spent=spent,steps=b.state.steps,correct=ids)
            if len(ids)==10 and not accepted and len(test(b)[0])==10:
                accepted=spent
                chosen=copy.deepcopy(b)
        log(mode=mode,end=block,raw=test(b))
        if mode=='rollback':
            b=copy.deepcopy(chosen)
            assert digest(b)==digest(chosen)
    np.savez_compressed(mode+'.npz',**chosen.export_state())
    saved=restore(mode+'.npz')
    assert digest(saved)==digest(chosen)
    log(result=mode,accepted_at=accepted,identical_initial=digest(saved)==digest(initial),exact=test(saved),near=test(saved,2),questions=test(saved,3))
for mode in ('fixed','rollback'):run(mode)

