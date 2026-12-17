from roles import *
extra=[(isolate(q),'RMX'.index(r)) for q,r in s.read('practice.json')]
V=vocab+sorted({g for q,y in extra for g in grams(q)}-set(vocab))
mixed=[training[i] for i in np.linspace(0,379,212,dtype=int)]+extra*3
assert len(training)==len(mixed)==380
def base(path):
 with np.load(path,allow_pickle=False) as z:d=dict(z)
 n=len(vocab)*3
 for k in Carry.fields:
  a=d[k];d[k]=np.r_[a[:n],np.zeros(3*(len(V)-len(vocab)),dtype=a.dtype),a[n:]]
 return Carry.restore(d,3*(len(V)+256))
def emit19(job):
 w,seed,e=job;name=s.stem(*job);world=P['worlds'][w]
 gen=s.read('eval/'+name+'.json')['post'][-9:]
 rows=[]
 for r in world['rows'][:-9]:
  ids=[i for i,x in r['roles'] if x=='R']
  rows.append(dict(q=r['q'],labels=dict(r['roles']),kind='old',frame=-1,target=ids[0] if len(ids)==1 else None))
 rows+=s.read('blind.json')[w]
 probes=[list(fields(r['q'],world['names'])) for r in rows]
 for r,pr in zip(rows,probes):
  assert sorted(i for i,q in pr)==sorted(map(int,r['labels'])),r
 seq=[q for q,_ in training+mixed]+[q for pr in probes for i,q in pr]
 unique=list(dict.fromkeys(seq))
 core=s.features(s.load(job),unique)
 def vec(q):
  cues=set(grams(q));v=np.array([x in cues for x in V],'f')
  return np.r_[v,core[q][[0,-1]].flatten()*.18]
 feat={q:vec(q) for q in unique}

 parent=base(f'models/{name}-model-sleep.npz')
 with np.load(f'states/{name}-model-scope.npz',allow_pickle=False) as z:
  child=Carry.restore(z,len(parent.level))
 def role(st):
  Z=np.stack([feat[q] for q in unique])@st.level.reshape(-1,3)
  return {q:int(z.argmax()) if z.max()>np.sort(z)[-2] else -1 for q,z in zip(unique,Z)}
 a,b=role(parent),role(child)
 train=training+extra
 G={q:set(grams(q)) for q in unique}
 path='states/'+name+'.roles'
 if sys.argv[1]=='train':
  branches=[]
  for q,y in train:
   if a[q]==y or b[q]!=y:continue
   if any(y==r and t in G[q] for t,r in branches):continue
   for t in sorted(G[q],key=lambda x:(-sum(x in G[u] and a[u]!=r and b[u]==r for u,r in train),-len(x),x)):
    if not any(t in G[u] and a[u]==r and b[u]==y and y!=r for u,r in train):
     branches.append([t,y]);break
 else:branches=s.read(path)['branches']
 gated={q:b[q] if any(t in G[q] and b[q]==r for t,r in branches) else a[q] for q in unique}
 assert all(gated[q]==r for q,r in train if a[q]==r)
 out=dict(branches=branches,practice=[sum(v[q]==r for q,r in train) for v in (a,gated)],pred=[])
 for r,pr in zip(rows,probes):
  t=r['target'];truth=D[w]['rows'][t]['a'] if t!=None else ' NONE.'
  def predict(v):
   ask=[i for i,q in pr if v[q]==0]
   return gen[ask[0]] if len(ask)==1 else ' NONE.'
  out['pred'].append([r['frame'],t,truth,predict(a),predict(gated)])
 assert not s.torch.cuda.is_initialized()
 if sys.argv[1]=='train':s.save(path,out)
 else:assert s.read(path)==out
 print(name,flush=True)
for job in s.jobs:emit19(job)
