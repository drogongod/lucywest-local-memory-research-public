import re
import numpy as np,json,sys,collections
from pathlib import Path
import quinary_reptile_mind
import fly_clove_colony as f
with np.load('frozen/vectors.npz',allow_pickle=False) as v:bank=dict(zip(v['q'],v['v']))
f._embed_raw=lambda t:bank[t].copy()
f.log=lambda *a:None
read=lambda name:json.loads(Path(name).read_text())
D=read('frozen/design.json')
pred=[];routes=[]
for w,d in D.items():
 for b in ('bricks','quinary'):
  p='frozen/'+w+b
  rec=read(p+'.json')
  c=f.ColonyMemory(path=p+'alias.pkl')
  keys=np.stack([k['key'] for k in c.cloves])
  valid=[c.recall(q)[2]==i for i,q in enumerate(d['rehearsal'])]
  for i,x in enumerate(d['rows']):
   j0=rec['base'][i]['i'];j1=rec['alias'][i]['i']
   sim=keys@f.keyvec(f.embed_text(x['q'],f.INPUT_RMS))
   j=int(sim.argmax())
   a=rec['alias'][i];assert abs(a['best']-sim[j])<1e-6
   j2=j if a['reason'] in ('hit','verify') and valid[j] else None
   if j1!=None:assert j1==j
   def first(k):return j0 if j0!=None else k
   rr=dict(base=j0,rehearsal=first(j1),keycheck=first(j2))
   # exploratory agreement with a lexical cue from rehearsal; veto multiple cues
   matches=[k for k,q in enumerate(d['rehearsal']) if re.search(r'\b'+re.escape(q[len("What is the "):-1])+r'\b',x['q'],re.I)]
   rr['cross']=first(j2 if matches==[j2] else None)
   routes.append(dict(world=w,backend=b,question=x['q'],kind=x['kind'],target=x['i'],routes=rr,base_reason=rec['base'][i]['reason'],alias_reason=a['reason']))
   for e in ('gdn','mamba'):
    for seed in (5,17,43):
     name=f'{w}-{seed}-128-{e}.json'
     z=read('eval/'+name)
     assert z==read('check/'+name)
     def emit(t,k):return z[t][i if k==None else k]
     pre=emit('pre',j0)
     out=dict(rawpre=emit('pre',None),rawpost=emit('post',None),pre=pre,audit=emit('post',j0),rehearsal=emit('post',rr['rehearsal']),keycheck=emit('post',rr['keycheck']),cross=emit("post",rr["cross"]),alias_only_change=emit('pre',rr['rehearsal']))
     pred.append(dict(w=w,b=b,e=e,seed=seed,i=i,kind=x['kind'],a=x['a'],**out))
def dump(file,rows):
 with open(file,'x') as h:
  for x in rows:print(json.dumps(x),file=h)
dump(sys.argv[1]+'-outputs.jsonl',pred)
dump(sys.argv[1]+'-routes.jsonl',routes)
for b in ['bricks','quinary']:
 R=[r for r in routes if r['backend']==b and r['kind']!='old']
 print(b,'base',collections.Counter(r['base_reason'] for r in R),'alias',collections.Counter(r['alias_reason'] for r in R))
 for m in rr:
  hits=[r for r in R if r['routes'][m]!=None]
  print(m,'routed',len(hits),'right',sum(r['routes'][m]==r['target'] for r in hits),'null fired',sum(r['kind']=='null' for r in hits))
 for e in ['gdn','mamba']:
  print(e,'old near alias contrast null / lost old,new / gained new')
  for m in out:
   P=[r for r in pred if r['b']==b and r['e']==e]
   print(m,*[sum(r[m]==r['a'] for r in P if r['kind']==k) for k in ['old','near','alias','contrast','null']],'/',
    *[sum(r['pre']==r['a']!=r[m] for r in P if (r['kind']=='old')==flag) for flag in [True,False]],'/',sum(r['pre']!=r['a']==r[m] for r in P if r['kind']!='old'))
