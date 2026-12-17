from train import load,say,facts,np,sys,json,path
from probe import features,classifier
from stimuli import tests,practice
import functools,hashlib
def retrain():
    w=np.zeros((5,2048),np.int8)
    for epoch in range(30):
        errors=0
        for i,f in enumerate(facts):
            for q in (f[0],*practice[i]):
                x=features(q)
                scores=w@x
                scores[i//2]-=4
                wrong=int(scores.argmax())
                if wrong!=i//2:
                    w[i//2]=np.clip(w[i//2]+x,-2,2)
                    w[wrong]=np.clip(w[wrong]-x,-2,2)
                    errors+=1
        if not errors:break
    return w
def route(w,q):
    s=w@features(q)
    return int(s.argmax()) if s.max()>0 else 4
def evaluate(e,stage):
    wf=classifier(set())
    wm=retrain()
    if stage=='first':
        np.savez(e+'router.npz',fixed=wf,mixed=wm)
    else:
        with np.load(e+'router.npz',allow_pickle=False) as z:
            assert np.array_equal(wf,z['fixed']) and np.array_equal(wm,z['mixed'])
            wf,wm=z['fixed'],z['mixed']
    cache={}
    for mode in ['initial','plain','plainGuard','mixed','mixedGuard']:
        bricks=[load(e,p,mode) for p in range(4)]
        digests=[hashlib.sha256(b''.join(np.asarray(v).tobytes() for v in b.export_state().values())).hexdigest() for b in bricks]
        def answer(p,q):
            if p==4:return None
            key=digests[p],q
            if key not in cache:cache[key]=say(bricks[p],q)
            return cache[key]
        for kind,qs in tests.items():
            for i,q in enumerate(qs):
                p=i//2
                orig=route(wf,q)
                idx=route(wm,q) if mode.startswith('mixed') else orig
                row=dict(engine=e,mode=mode,kind=kind,item=i,prompt=q,target=facts[i][1],owner=p,
                         picked=idx,original_route=orig,output=answer(idx,q),forced=answer(p,q),fixed=answer(orig,q))
                print(json.dumps(row),flush=True)
if __name__=='__main__':evaluate(*sys.argv[1:])
