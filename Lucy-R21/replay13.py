import sleep16 as s, bounded as b
import numpy as np,json
from pathlib import Path
for job in s.jobs:
 w,seed,e=job;name=s.stem(*job)
 d=s.read('original13.json')[w]
 groups=dict(d['test'],practice=list({r['q']:r for r in d['train'] if r['j']!=None}.values()))
 train=list(dict.fromkeys(r['q'] for r in d['train']))
 qs=list(dict.fromkeys(r['q'] for rows in groups.values() for r in rows))
 model=s.load(job);cache=b.features(model,train);X=np.stack(list(b.features(model,qs).values()))
 results={};fallback={}
 for cap in (24,48,96):
  b.CAP=cap
  ns,st,events,n=b.fit(d,cache,'seek',seed)
  pred=dict(zip(qs,b.predict(X,ns,st)))
  missing=[q for q,(x,k) in pred.items() if not k and q not in fallback]
  if missing:fallback.update(zip(missing,b.gen(model,missing)))
  by={k:[pred[r['q']][0] or fallback[r['q']] for r in rows] for k,rows in groups.items()}
  with np.load('locks/'+name+'-keep.npz',allow_pickle=False) as z:
   identical=bool(np.array_equal(z['nodes'],np.array([x[:3] for x in ns])) and np.array_equal(z['keys'],np.stack([x[3] for x in ns])))
  results[cap]=dict(total=len(ns),links=sum(int(x[1]>=0) for x in ns),updates=n,same_graph=identical,events=events,pred=by)
 assert not s.torch.cuda.is_initialized()
 Path('states/'+name+'.orig').open('x').write(json.dumps(results,default=lambda x:x.item()))
 print(name,[x['total'] for x in results.values()],results[48]['same_graph'],flush=True)


