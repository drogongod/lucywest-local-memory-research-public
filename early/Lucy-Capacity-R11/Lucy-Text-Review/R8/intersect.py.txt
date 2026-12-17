from branch import build,words,pick,features,router,reserved,tests,facts,np
from sensitivity import Index
from train import load,say
from pathlib import Path
import json,sys
from collections import defaultdict
fresh=[
['Can you supply the vessel name for my report?','Which captain leads this expedition?','What was the starting city for Mira?','What stone was loaded as cargo?','Who takes delivery of the shipment?','Where does the recipient reside?','What shade does the light signal show?','When will the vessel dock at its destination?'],
['What should I write on the side of the boat?','Who gives orders on board Iris?','Where did the captain begin her journey?','Which goods were packed aboard the ship?','Whose parcel contains the jade?','Where would a letter addressed to Oren go?','What color would I see looking toward the island at night?','When should the dockworkers expect the ship?']]
from curriculum import forms
assert len({q.lower() for g in fresh for q in g}-{q.lower() for g in list(tests.values())+list(reserved.values())+forms for q in g})==16
class Catalog:
    def __init__(self,back,width=12):
        self.index={}
        self.df=defaultdict(int)
        for i,cues in back.items():
            for c in set(cues):
                if c not in self.index:self.index[c]=Index(width)
                self.index[c].add(i)
                self.df[c]+=1
    def query(self,tokens,mode):
        cues=sorted(set(tokens)&self.index.keys(),key=lambda c:(self.df[c],c))
        scanned=probes=nodes=0
        def walk(node):
            nonlocal nodes
            nodes+=1
            if node.leaf:yield from node.routes
            else:
                for sub in node.routes.values():yield from walk(sub)
        def lookup(c,i):
            nonlocal probes,nodes
            probes+=1
            t=self.index[c]
            while not t.leaf:
                nodes+=1
                t=t.routes.get(t.digit(i))
                if t is None:return False
            nodes+=1
            return i in t.routes
        cand=defaultdict(list)
        if mode=='intersect':
            if cues:
                for i in walk(self.index[cues[0]]):
                    scanned+=1
                    if all(lookup(c,i) for c in cues[1:]):cand[i]=cues
        else:
            for j,c in enumerate(cues):
                # Remaining positive terms cannot qualify a previously unseen ID.
                if mode=='prune' and sum(1/self.df[z] for z in cues[j:]) < 1-1e-12:
                    for i in cand:
                        cand[i].extend(z for z in cues[j:] if lookup(z,i))
                    break
                for i in walk(self.index[c]):
                    scanned+=1
                    cand[i].append(c)
        ranked={}
        for i in sorted(cand):
            score=sum(1/self.df[c] for c in sorted(cand[i]))
            if score>=1 or (mode=='intersect' and len(cues)>=2):ranked[i]=score
        return ranked,dict(scanned=scanned,probes=probes,nodes=nodes,known=len(cues))
def evaluate(e):
    old={r['q']:r for r in map(json.loads,Path(e+'-branch.jsonl').read_text(encoding='utf-8-sig').splitlines())}
    b=build()
    cat=Catalog(b.back)
    w=router(5)
    bricks=[load(e,i,'expandedGuard') for i in range(4)]
    groups=dict(original=tests['original'],**reserved,fresh1=fresh[0],fresh2=fresh[1])
    for kind,qs in groups.items():
        for i,q in enumerate(qs):
            cache={}
            for mode in ['scan','prune','intersect']:
                scores,cost=cat.query(words(q),mode)
                votes=np.zeros(5)
                for k,v in scores.items():votes[k//2]+=v
                if mode!='intersect':np.testing.assert_allclose(votes,b.vote(q),rtol=0,atol=1e-12)
                j=pick(w@features(q)+4*votes)
                if j not in cache:cache[j]=None if j==4 else say(bricks[j],q)
                y=cache[j]
                if q in old and mode=='scan':assert (j,y)==(old[q]['picked'],old[q]['out'])
                print(json.dumps(dict(engine=e,kind=kind,mode=mode,query=q,item=i,assigned=i//2,pick=j,
                      answer=y,expected=facts[i][1],hits=list(scores),**cost)),flush=True)
if __name__=='__main__':evaluate(sys.argv[1])
