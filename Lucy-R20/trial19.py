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
 X=np.stack([feat[q] for q in seq]);out=[]
 for arm in ('model','lex'):
  if arm=='lex':X[:,len(V):]=0
  for mode in ('start','replay','scope','guard'):
   if mode=='guard':
    z=np.where(np.array([bool(re.search(r'\b(without|not|never|instead|spare|forget|leave|skip|private)\b',q)) for q in seq[760:]])[:,None],z,start)
   else:
    st=base(f'models/{name}-{arm}-sleep.npz')
    if mode!='start':
     path=f'states/{name}-{arm}-{mode}.npz'
     if sys.argv[1]=='train':
      A,Y=(X[:380],training) if mode=='replay' else (X[380:760],mixed)
      y=np.array([b for q,b in Y])
      for _ in range(48):
       b=A@st.level.reshape(-1,3)
       g=np.exp(b-b.max(1,keepdims=True));g/=g.sum(1,keepdims=True)
       g[np.arange(380),y]-=1
       st.step((A.T@g/380).astype('f').flatten())
      with open(path,'xb') as fp:np.savez_compressed(fp,**st.export())
     else:
      with np.load(path,allow_pickle=False) as d:st=Carry.restore(d,X.shape[1]*3)
     assert st.steps==128
    z=X[760:]@st.level.reshape(-1,3)
    if mode=='start':start=z.copy()
   off=0
   for h,(r,pr) in enumerate(zip(rows,probes)):
    guesses=['RMX'[x.argmax()] if x.max()>np.sort(x)[-2] else '?' for x in z[off:off+len(pr)]]
    off+=len(pr);ask=[i for (i,q),g in zip(pr,guesses) if g=='R']
    idx=ask[0] if len(ask)==1 else None
    t=r['target'];a=gen[idx] if idx!=None else ' NONE.'
    truth=D[w]['rows'][t]['a'] if t!=None else ' NONE.'
    if h<135:assert truth==world['rows'][h]['a']
    out.append([arm,mode,h,r['frame'],t,idx,a,truth,''.join(guesses),''.join({int(k):v for k,v in r['labels'].items()}[i] for i,q in pr)])
   assert off==len(z)
 assert not s.torch.cuda.is_initialized()
 p=Path('states/'+name+'.json')
 if sys.argv[1]=='train':
  with p.open('x') as fp:json.dump(out,fp)
 else:assert out==s.read(str(p))
 print(name,flush=True)
for job in s.jobs:emit19(job)

