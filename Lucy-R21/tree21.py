from lib20 import s,train,decode,Carry,np,sys,hashlib,json,Path
import re,collections,itertools
from difflib import SequenceMatcher
records=s.read('protocol21.json')
def sig(c):return hashlib.sha256(c.encode()).hexdigest()
def tokens(q):return re.findall('[a-z]+',q.lower())
class Matrix:
 def __init__(self,key=sig):
  self.key=key;self.slots={}
 def put(self,c):
  h=self.key(c);bucket=self.slots.setdefault(h,{})
  bucket[c]=bucket.get(c,0)+1
  return bucket[c]
def identity():
 a=[r['content'] for r in records]
 # Force both a shared bucket and a conflicting revision.
 b=json.dumps([json.loads(a[0])[0],'warm'],separators=(',',':'))
 for key in (sig,lambda c:'same'):
  m=Matrix(key);r=Matrix(key)
  for c in a+[b]:assert m.put(c)==1
  for c in reversed(a+[b]):r.put(c)
  assert r.slots==m.slots
  for c in a:assert m.put(c)==2
  assert m.slots[key(b)][b]==1 and sum(map(len,m.slots.values()))==21
identity()
def store(job,vec,path):
 m=Matrix()
 for r in records:m.put(r['content'])
 # geometric neighborhood from query features; deterministic hash tiebreak.
 items=[c for slot in m.slots.values() for c in slot]
 def key(c):
  x=vec(json.loads(c)[0]);return (tuple(x[:3]>0),sig(c),c)
 items=sorted(items,key=key)
 assert items==sorted(reversed(items),key=key)
 ids=[sig(c) for c in items]
 assert len(set(ids))==len(items) # abort downstream if a full digest actually collides
 q,y=zip(*(json.loads(c) for c in items))
 x=np.stack([vec(t) for t in q])
 xx=x.copy();xx[:,16:]=0;xx=s.unit(xx)
 yy=np.array([[ord(ch)-97 for ch in a] for a in y])
 if sys.argv[1]=='train':
  nodes=[];saved={};events=[]
  for i in range(len(items)):
   slot=key(items[i])[0]
   candidates=[k for k,n in enumerate(nodes) if n['slot']==list(map(int,slot))]
   parent=max(candidates,key=lambda k:float((x[nodes[k]['ids']]@x[i]).max()),default=-1)
   group=nodes[parent]['ids'] if parent>=0 else []
   reason='new' if parent<0 else 'full' if len(group)>=5 else 'extend'
   ix=group+[i] if reason=='extend' else [i]
   st=train(xx[ix],yy[ix])
   if not np.array_equal(decode(xx[ix],st),yy[ix]):
    assert reason=='extend'
    reason='conflict';ix=[i];st=train(xx[ix],yy[ix])
   assert np.array_equal(decode(xx[ix],st),yy[ix])
   prev=nodes[parent]['version'] if reason=='extend' else None
   node=dict(slot=list(map(int,slot)),parent=nodes[parent]['parent'] if prev!=None else parent,ids=ix,version=i)
   if prev!=None:nodes[parent]=node
   else:nodes.append(node)
   events.append(dict(reason=reason,prior=prev,node=node))
   saved.update({str(i)+'_'+k:v for k,v in st.export().items()})
  with open(path+'.npz','xb') as fp:np.savez_compressed(fp,**saved)
  s.save(path+'.tree',dict(ids=ids,nodes=nodes,events=events))
 state=s.read(path+'.tree');nodes=state['nodes'];assert state['ids']==ids
 heads={};edges=collections.defaultdict(list)
 with np.load(path+'.npz',allow_pickle=False) as z:
  for i,ev in enumerate(state['events']):
   st=Carry.restore({k:z[str(i)+'_'+k] for k in (*Carry.fields,'steps','divisor')},128*104)
   ix=ev['node']['ids'];assert np.array_equal(decode(xx[ix],st),yy[ix])
   heads[i]=st
 for j,n in enumerate(nodes):edges[(tuple(n['slot']),n['parent'])].append(j)
 def fetch(c,cut=-2):
  slot=tuple(map(int,key(c)[0]));todo=edges[slot,-1].copy()
  while todo:
   k=todo.pop()
   if k==cut:continue
   n=nodes[k]
   for j in n['ids']:
    if ids[j]==sig(c) and items[j]==c:
     a=decode(xx[[j]],heads[n['version']])[0]
     return ''.join(chr(97+v) for v in a)
   todo.extend(edges[slot,k])
  return None
 original=[fetch(c) for c in items];assert original==list(y)
 for k,n in enumerate(nodes):
  if n['parent']<0:continue
  assert all(fetch(items[i],k)==None for i in n['ids'])
  assert all(fetch(items[i],k)==y[i] for i in nodes[n['parent']]['ids'])
 return items,fetch,m
def run(job):
 name=s.stem(*job);path='states/'+name
 anchors=[json.loads(r['content'])[0] for r in records]
 ref='English breakfast menu entry for food'
 seq=anchors+[ref]+[q for r in records for q in r['events']]+[q for r in records for k,q in r['test']]
 raw=s.features(s.load(job),list(dict.fromkeys(seq)))
 cache={q:s.unit(raw[q][0]-raw[ref][0]) for q in seq}
 vec=cache.__getitem__
 items,fetch,m=store(job,vec,path)
 base={c:json.loads(c)[0] for c in items}
 allq=[(r['content'],k,q) for r in records for k,q in r['test']]
 order=[r['content'] for r in records]
 order=np.random.default_rng(job[1]).permutation(order).tolist()
 events={r['content']:r['events'] for r in records}
 # Canonical cues are inferred from content, with boilerplate shared by the matrix removed.
 common=set.intersection(*(set(tokens(q)) for q in base.values()))
 cues={c:set(tokens(q))-common for c,q in base.items()}
 X=np.stack([vec(base[c]) for c in items])
 def near(q):return items[int((X@vec(q)).argmax())]
 def root(q):
  hits=[c for c in items if cues[c]&set(tokens(q))]
  return hits[0] if len(hits)==1 else near(q)
 refs={q:root(q) for q in seq};words={q:tokens(q) for q in seq}
 def match(q,t):
  return any(words[q][i:i+len(t)]==t for i in range(len(words[q])-len(t)+1))
 def route(q,paths):
  votes={c for c,t in paths if match(q,t)}
  if len(votes)!=1:return refs[q]
  c=next(iter(votes))
  if any(c!=j and cues[j]&set(words[q]) for j in items):return refs[q]
  return c
 def outputs(fn):return [fetch(fn(q)) for c,k,q in allq]
 def overlap(q,samples):
  a=set(words[q]);return max(samples,key=lambda pair:len(a&set(words[pair[0]]))/len(a|set(words[pair[0]])))[1]
 rawpath=path+'.branches'
 if sys.argv[1]=='train':
  branches=[];protection=[(q,c) for c,q in base.items()];audit=[]
  for c in order:
   # Confirmed activity supplies the retrieved content, never a topic number.
   for q in events[c]:m.put(c);protection.append((q,c))
   assert m.slots[sig(c)][c]==5
   u,v=(words[events[c][k]] for k in [1,3])
   a,_,size=SequenceMatcher(None,u,v,autojunk=False).find_longest_match()
   t=u[a:a+size];proposed=branches+[(c,t)]
   before=[route(q,branches)==j for q,j in protection]
   after=[route(q,proposed)==j for q,j in protection]
   gain=sum(after)-sum(before);lost=sum(x and not y for x,y in zip(before,after))
   accepted=bool(t and gain>0 and not lost)
   if accepted:branches=proposed
   audit.append(dict(content=c,phrase=t,gain=gain,lost=lost,accepted=accepted))
  s.save(rawpath,dict(audit=audit,refresh=m.slots))
 saved=s.read(rawpath)
 assert all(saved['refresh'][sig(c)]=={c:5} for c in items)
 data={'initial':outputs(root),'waves':[],'audit':[]}
 samples=[(q,c) for c,q in base.items()];paths=[];guess=[];index=[];previous=data['initial']
 for j,a in enumerate(saved['audit']):
  c=a['content'];assert c==order[j]
  samples.extend((q,c) for q in events[c])
  if a['accepted']:
   paths.append((c,a['phrase']))
   guess.append((near(events[c][1]),a['phrase']))
  # The first path is decided by the content signature. New phrases point to that same address.
  now=outputs(lambda q:route(q,paths))
  data['audit'].append(now)
  if j%5==4:
   Z=np.stack([vec(q) for q,c in samples])
   data['waves'].append(dict(active=order[j-4:j+1],guard=now,guess=outputs(lambda q:route(q,guess)),
    loose=outputs(lambda q:samples[int((Z@vec(q)).argmax())][1]),words=outputs(lambda q:overlap(q,samples))))
  previous=now
 assert all(fetch(route(q,paths))==json.loads(c)[1] for c,q in base.items())
 assert not s.torch.cuda.is_initialized()
 if sys.argv[1]=='train':s.save(path+'.out',data)
 else:assert data==s.read(path+'.out')
 print(name,sys.argv[1],flush=True)
for job in s.jobs:
 if job[0]=='ship':run(job)

