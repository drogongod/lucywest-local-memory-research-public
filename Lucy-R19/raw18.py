import sleep16 as s,sys
from pathlib import Path
import json
D=s.read('protocol18.json')['worlds']
read=s.read
def patched(p):
 d=read(p)
 if p=='split.json':
  for w in D:d[w]['blind']=D[w]['rows'][:-9]
 if p.startswith('fallback/'):return {}
 return d
s.read=patched
for job in s.jobs:
 w,seed,e=job
 tag=s.stem(*job)
 f=Path(sys.argv[1]+'/'+tag+'.json')
 if f.exists():continue
 c=s.Context(job,True)
 q={r['q']:i for i,r in enumerate(c.rows)}
 ids=[q[r['q']] for r in D[w]['rows']]
 assert all(c.rows[i]['a']==r['a'] for i,r in zip(ids,D[w]['rows']))
 p='runs/'+tag+'-sleep'
 rec=read(p+'.json');ss=s.restore(p)
 def run(k):
  pred=list(map(s.answer,c.run(rec['drops'][:k],ss[:k],list(range(144))+ids)))
  if k==0:assert pred[:144]==rec['initial']
  if k==len(ss):assert pred[:144]==rec['final']
  return pred[144:]
 out=dict(pre=run(0),post=run(len(ss)),n=len(ss))
 assert not s.torch.cuda.is_initialized()
 f.open('x').write(json.dumps(out))
 print(tag,len(ss),flush=True)
