"""Per-key policy at admission plus post-write regression checks on a private copy."""
import copy,sys,json,hashlib
from train import load,say,enc,save,facts,alts,np
from probe import classifier,features
def fingerprint(b):
    return hashlib.sha256(b''.join(np.asarray(a).tobytes() for a in b.export_state().values())).hexdigest()
def key(q):return hashlib.sha256(q.encode()).hexdigest()
def update(bricks,w,policy,q,a,replay,confirmed=True):
    if not confirmed or policy.get(key(q))!=0:return 'deny',0
    idx=int((w@features(q)).argmax())
    trial=copy.deepcopy(bricks[idx])
    targets=[(q,a)]+replay
    for step in range(1,401):
        x,y=targets[(step-1)%len(targets)]
        trial.learn_batch([enc(x+y)])
        if step%50==0 and all(say(trial,x)==y for x,y in targets):
            bricks[idx]=trial
            return 'commit',step
    return 'rollback',step
def run(e,mode):
    fn=e+'-keys.npz'
    if mode=='write':
        w=classifier(set())
        policy={key(x[0]):(3 if i%2 else 0) for i,x in enumerate(facts)}
        np.savez(fn,w=w,policy=json.dumps(policy))
    with np.load(fn,allow_pickle=False) as z:w=z['w']; policy=json.loads(str(z['policy']))
    b=[load(e,i,'initial' if mode=='write' else 'shared') for i in range(4)]
    for i in range(0,8,2):
        q=facts[i][0]
        locked,old=facts[i+1][:2]
        p=i//2
        assert all(int((w@features(x)).argmax())==p for x in (q,locked))
        original=load(e,p,'initial')
        if mode=='write':
            assert say(b[p],q)==facts[i][1] and say(b[p],locked)==old
            outcome,n=update(b,w,policy,q,alts[i],[(locked,old)])
            print(json.dumps(dict(engine=e,pair=p,result=outcome,steps=n)))
            save(b[p],e,p,'shared')
        before=fingerprint(b[p])
        denied,_=update(b,w,policy,locked,alts[i+1],[(q,alts[i])])
        assert denied=='deny' and before==fingerprint(b[p])
        print(json.dumps(dict(engine=e,pair=p,blocked=denied,new=say(b[p],q)==alts[i],
            protected=say(b[p],locked)==old,digits_changed=int(np.sum(original.Win!=b[p].Win)),
            digest=before,outputs=[[say(b[p],facts[j][k]) for j in (i,i+1)] for k in (0,2,3)])),flush=True)
for e in ('gdn','mamba'):run(e,sys.argv[1])

