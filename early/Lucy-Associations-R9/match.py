from questions import *
from collections import Counter
import math,re,numpy as np
from train import load,say,json,sys
from functools import lru_cache
Q=[[f[0],*forms[i]] for i,f in enumerate(facts)]
W=router(5)
B=Hybrid(build().back)
def legacy(q):
    ranks,_=B.query(words(q),'hybrid')
    v=np.zeros(5)
    for i,s in ranks.items():v[i//2]+=s
    return pick(W@features(q)+4*v)
def parts(q):
    s=' '+re.sub('[^a-z0-9]+',' ',q.lower()).strip()+' '
    return set('w:'+x for x in words(q))|set(s[i:i+3] for i in range(len(s)-2))
df=Counter(t for group in Q for t in set.union(*(parts(q) for q in group)))
def vec(q):
    v={t:(2 if t.startswith('w:') else 1)*math.log(9/(1+df[t])) for t in sorted(parts(q)) if df[t]}
    n=math.sqrt(sum(s*s for s in v.values())) or 1
    return {k:s/n for k,s in v.items()}
refs=[[vec(q) for q in group] for group in Q]
def match(q):
    x=vec(q)
    scores=[]
    for group in refs:
        sims=sorted((sum(s*y.get(k,0.) for k,s in x.items()) for y in group),reverse=True)
        scores.append(sum(sims[:3])/3)
    order=np.argsort(-np.array(scores))
    a,b=map(int,order[:2])
    return (a if scores[a]>=.20 and scores[a]-scores[b]>=.04 else None),a,round(scores[a],5),round(scores[a]-scores[b],5)
def focus(q):
    # Prefer a question over adjacent statements. No special-casing embedded distractors.
    return re.findall(r'[^.!?]*\?',q)[-1].strip() if '?' in q else q
def run(e):
    bs=[load(e,p,'expandedGuard') for p in range(4)]
    @lru_cache(None)
    def answer(i,q):return None if i is None or i==4 else say(bs[i],q)
    for j,i,kind,q,d in examples():
        old=legacy(q)
        a,top,score,gap=match(focus(q))
        row=dict(family=j,item=i,kind=kind,q=q,decoy=d,legacy=old,unfiltered=match(q)[0],selected=a,top=top,score=score,gap=gap,
            raw=answer(old,q),focused_route_raw=answer(a//2 if a!=None else None,q),
            cue=answer(a//2,Q[a][0]) if a!=None else None,target=facts[i][1] if i!=None else None)
        print(json.dumps(row),flush=True)
if __name__=='__main__':run(sys.argv[1])
