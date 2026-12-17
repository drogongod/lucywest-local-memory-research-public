from train import load,say,enc,torch,sys,np,json,hashlib
from challenge import *
from functools import lru_cache
import re
# Two deliberately different role probes. No held-out question string is a training input.
# A learns a positive context vs neutral. B learns exclusion vs a separate neutral set.
positive=['Give me the @','Report the @','Where is the @','Find the @','Which one is the @','Tell me the @','We need the @','What was the @','Please list the @','Answer with the @','Show the @','The @ is needed']
neutralA=['I have the @','I saw the @','The @ was provided','They discussed the @','About the @','We noted the @','We recorded the @','Previously the @']
negative=['Skip the @','Ignore the @','Leave out the @','Do not use the @','No need for the @','I already know the @','The @ is unimportant','The @ does not matter','Avoid the @','Never mind the @','Disregard the @','Omit the @']
neutralB=['Here is the @','We have the @','The @ was recorded','They found the @','The @ is useful','They listed the @','You saw the @','I wrote the @']
aliases_map={s:i for row in aliases for i,s in enumerate(row)}
pattern=re.compile(r'\b('+'|'.join(sorted(aliases_map,key=len,reverse=True))+r')\b',re.I)
def spans(q):
    # entity lexicon and clause segmentation available to both probes
    result=[]
    for segment in re.split(r'[.,;?!]',q):
        hits=list(pattern.finditer(segment))
        if not segment.strip():continue
        if len(hits)!=1:return []
        h=hits[0]
        result.append((aliases_map[h[0].lower()],(segment[:h.start()]+'@'+segment[h.end():]).strip().lower()))
    return result
def lexical(q):
    q=' '+q.lower()+' '
    x=np.zeros(1024)
    for tok in q.split()+[q[i:i+3] for i in range(len(q)-2)]:
        x[int(hashlib.sha256(tok.encode()).hexdigest()[:6],16)%1024]=1
    return x
def score_fn(fn,yes,no):
    # Signed prototype difference projected onto five levels.
    def vector(s):
        v=fn(s.lower())
        return v/(np.linalg.norm(v)+1e-9)
    d=np.mean([vector(s) for s in yes],0)-np.mean([vector(s) for s in no],0)
    w=np.clip(np.rint(d/(np.abs(d).mean()+1e-9)),-2,2).astype(np.int8)
    return lambda s:float(vector(s)@w)
def evaluate(e):
    bs=[load(e,p,'expandedGuard') for p in range(4)]
    @lru_cache(None)
    def recurrent(q):
        ids=torch.tensor([enc(q)])
        parts=[]
        with torch.no_grad():
            for b in bs:
                w=b.views()
                h=b.brick.forward(w['emb'][ids],w)[0]
                parts.extend([h.mean(0).numpy(),h[-1].numpy()])
        return np.concatenate(parts)
    pos=score_fn(lexical,positive,neutralA)
    neg=score_fn(recurrent,negative,neutralB)
    recall=[say(bs[i//2],f[0]) for i,f in enumerate(facts)]
    assert recall==[r[1] for r in facts]
    for r in test():
        cues=spans(r['q'])
        assert len(cues)==2 and set(i for i,s in cues)=={r['t'],r['d']}
        ps=[pos(s) for i,s in cues]
        ns=[neg(s) for i,s in cues]
        a=cues[int(np.argmax(ps))][0] if ps[0]!=ps[1] else None
        b=cues[int(np.argmin(ns))][0] if ns[0]!=ns[1] else None
        c=a if a==b else None
        print(json.dumps(dict(**r,engine=e,lex=a,neural=b,both=c,positive=ps,negative=ns,cues=cues,out=None if c is None else recall[c])))
if __name__=='__main__':
    for e in ('mamba','gdn'):evaluate(e)

