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

