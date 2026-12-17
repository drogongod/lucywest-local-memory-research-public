import sleep16 as s, numpy as np, json, sys, hashlib
from pathlib import Path
from carry import Carry
facts=s.read('breakfast.json')
forms=['English breakfast menu entry for {}','Which {} does the cafe serve?','Which {} does the cafe serve?','Breakfast choice for {}','This morning I want details on {}','Tell me about the {} option','For my order, how about {}?','Can you specify the {} today?','Which option is listed under {}?','I need details about {}.','At breakfast, what about {}?']
# 0 anchor; 1-4 activity; 5-10 held out. Form 2 uses alias, form 1 canonical.
Q=[[form.format(row[1 if k in (2,4,7,8) else 3 if k>=9 else 0]) for row in facts] for k,form in enumerate(forms)]
assert not set(sum(Q[:5],[]))&set(sum(Q[5:],[]))
Y=np.array([[ord(ch)-97 for ch in row[2]] for row in facts])
def decode(x,st):
 return (x@st.level.reshape(128,-1)).reshape(-1,4,26).argmax(2)
def train(x,y):
 st=Carry(np.zeros(128*104,'i1'),2)
 for step in range(24):
  z=(x@st.level.reshape(128,-1)).reshape(-1,26)
  if np.array_equal(z.argmax(1),y.flatten()):break
  g=np.exp(z-z.max(1,keepdims=True));g/=g.sum(1,keepdims=True)
  g[np.arange(len(g)),y.flatten()]-=1
  st.step((x.T@g.reshape(len(x),-1)/len(x)).astype('f').flatten())
 return st
def growth(x,cap,adaptive,path):
 # Immutable candidate snapshots. Only the current open brick may receive new content.
 nodes=[];versions=[];events=[];payload={}
 for i in range(20):
  reason='root' if not nodes else 'full' if len(nodes[-1][0])>=cap else 'extend'
  group=[] if reason!='extend' else nodes[-1][0]
  idx=group+[i];st=train(x[idx],Y[idx])
  if adaptive and group and not np.array_equal(decode(x[idx],st),Y[idx]):
   reason='conflict';idx=[i];st=train(x[idx],Y[idx])
  if reason=='extend':nodes.pop()
  nodes.append((idx,st,i))
  versions.append(dict(id=i,parent=-1 if len(nodes)==1 else nodes[-2][2],prior=group[-1] if reason=='extend' else -1,reason=reason,ids=idx))
  for k,v in st.export().items():payload[str(i)+'_'+k]=v
  ok=np.concatenate([(decode(x[ids],a)==Y[ids]).all(1) for ids,a,_ in nodes])
  events.append(''.join('1' if v else '0' for v in ok))
  if adaptive:assert ok.all()
 meta=dict(versions=versions,events=events,active=[n[2] for n in nodes])
 with open(path+'.npz','xb') as fp:np.savez_compressed(fp,**payload)
 s.save(path+'.json',meta)
 return nodes
def restore(x,path):
 m=s.read(path+'.json');active=[]
 with np.load(path+'.npz',allow_pickle=False) as z:
  for v,h in zip(m['versions'],m['events']):
   i=v['id'];st=Carry.restore({k:z[str(i)+'_'+k] for k in (*Carry.fields,'steps','divisor')},128*104)
   if v['prior']!=-1:assert active.pop()[2]==v['prior']
   assert v['parent']==(active[-1][2] if active else -1)
   active.append((v['ids'],st,i))
   assert sum([ids for ids,_,_ in active],[])==list(range(i+1))
   ok=np.concatenate([(decode(x[ids],a)==Y[ids]).all(1) for ids,a,_ in active])
   assert h==''.join('1' if v else '0' for v in ok)
 assert m['active']==[a[2] for a in active]
 return active
def run(job):
 w,seed,e=job;name=s.stem(*job);model=s.load(job)
 raw=s.features(model,list(dict.fromkeys(sum(Q,[])+['English breakfast menu entry for food'])))
 # fixed reference shared across arrivals
 ref=raw['English breakfast menu entry for food'][0]
 X=s.unit(np.stack([[raw[q][0]-ref for q in batch] for batch in Q]))
 x=X[0];out={}
 for cap,adaptive in [(20,False),(6,False),(5,False),(20,True),(5,True)]:
  mode=str(cap)+('safe' if adaptive else 'plain');p='states/'+name+'-'+mode
  nodes=growth(x,cap,adaptive,p) if sys.argv[1]=='train' else restore(x,p)
  pred=np.concatenate([decode(x[ids],a) for ids,a,_ in nodes])
  out[mode]=dict(n=len(nodes),answers=[''.join(chr(97+k) for k in row) for row in pred])
 # Activity adds separate paths to the safe 5-slot chain. No probe labels enter routing.
 hot=[(5*[5,17,43].index(seed)+j)%20 for j in range(5)]
 out['hot']=hot;out['activity']={}
 for mode in ('base','repeat','even','focus','lexfocus','lexbase'):
  extra={'base':[],'repeat':[(0,i) for i in hot]*4,'even':[(1+i%4,i) for i in range(20)],'focus':[(k,i) for k in range(1,5) for i in hot]}
  keys=[(0,i) for i in range(20)]+extra[mode.replace('lex','')]
  if mode.startswith('lex'):
   import re
   def grams(q):return set(re.findall('[a-z]+',q.lower()))
   def sim(q,t):
    a,b=grams(q),grams(t)
    return len(a&b)/len(a|b)
   scores=np.array([[sim(q,Q[k][i]) for k,i in keys] for q in sum(Q[5:],[])])
  else:scores=X[5:].reshape(-1,128)@np.stack([X[k,i] for k,i in keys]).T
  selected=[keys[j][1] for j in scores.argmax(1)]
  out['activity'][mode]=dict(keys=keys,selected=selected,answers=[out['5safe']['answers'][j] for j in selected])
 assert not s.torch.cuda.is_initialized()
 f='states/'+name+'.usage'
 if sys.argv[1]=='train':s.save(f,out)
 else:assert json.loads(json.dumps(out))==s.read(f)
 print(name,sys.argv[1],flush=True)
for job in s.jobs:
 if job[0]=='ship':run(job)

