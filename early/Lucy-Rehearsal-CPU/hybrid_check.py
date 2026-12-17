import copy,json,sys
from guarded import Guard,mark
from train import facts,alts,enc,np
class Policy(Guard):
    def export_state(self):
        return dict(super().export_state(),tags=np.array(json.dumps(self.tags)))
    @classmethod
    def load_state(cls,s):
        b=super().load_state(s)
        b.tags=json.loads(str(s['tags']))
        return b
    def correct_key(self,q,a,confirmed):
        if not confirmed or self.tags.get(q)!=0:return 'blocked'
        t=copy.deepcopy(self)
        p=t.locate(q)
        t.records[q]=[p,*mark(a)]
        replay=[(q,a)]+[(x,v) for x,v,*_ in facts if x!=q and t.records[x][0]==p]
        for step in range(1,401):
            x,v=replay[(step-1)%len(replay)]
            t.bricks[p].learn_batch([enc(x+v)])
            if step%50==0 and all(t.correct(x) for x,v in replay) and all(t.correct(x) for x in t.records):
                self.__dict__.update(t.__dict__)
                return 'accepted '+str(step)
        return 'rollback'
if sys.argv[1]=='write':
    c=Guard.read('hybrid.npz')
    c.__class__=Policy
    c.tags={q:0 if i in (0,6) else 3 for i,(q,*_) in enumerate(facts)}
    for i in (0,6):
        print(i,c.correct_key(facts[i][0],alts[i],True),flush=True)
    c.write('hybrid_after.npz')
else:
    c=Policy.read('hybrid_after.npz')
for i in (1,2,7):
    state=c.export_state()
    assert c.correct_key(facts[i][0],alts[i],True)=='blocked'
    post=c.export_state()
    assert all(np.array_equal(v,post[k]) for k,v in state.items())
print(ascii([c.ask(q,6) for q,*_ in facts]))
assert all(c.correct(q) for q in c.records)

