import sleep16 as s, re,sys,hashlib,json,numpy as np
from pathlib import Path
import quinary_reptile_mind,fly_clove_colony as f
from carry import Carry
P=s.read('protocol18.json')
with np.load('frozen/vectors.npz',allow_pickle=False) as v:bank=dict(zip(v['q'],v['v']))
f._embed_raw=lambda t:bank[t].copy()
f.log=lambda *a:None
D=s.read('frozen/design.json')
def isolate(q):
 a,b=q.lower().split('@')
 a=re.split(r'[#.,;?!]|\b(?:and|but|although)\b',a)[-1]
 b=re.split(r'[#.,;?!]|\b(?:and|but|although)\b',b)[0]
 return ' '.join((a+' @ '+b).split())
def grams(q):
 t=q.split();j=t.index('@')
 for k,words in enumerate((t[:j],t[j+1:])):
  for n in (1,2,3):
   for i in range(len(words)-n+1):
    yield str(k)+' '+' '.join(words[i:i+n])
def fields(q,names):
 pattern=r'\b(?:'+'|'.join(map(re.escape,names))+r')\b'
 hits=list(re.finditer(pattern,q.lower()))
 for h in hits:
  t=re.sub(pattern,'#',q.lower()[:h.start()])+'@'+re.sub(pattern,'#',q.lower()[h.end():])
  yield names.index(h.group()),isolate(t)
training=[(isolate(q),'RMX'.index(r)) for q,r in P['wake']+P['sleep']]
vocab=sorted(set(t for q,y in training for t in grams(q)))
def train(X,Y,n):
 state=Carry(np.zeros(X.shape[1]*3,'i1'),8)
 for label,stop,steps in [('wake',n,32),('sleep',len(Y),48)]:
  A=X[:stop];B=Y[:stop]
  for _ in range(steps):
   z=A@state.level.reshape(-1,3)
   g=np.exp(z-z.max(1,keepdims=True));g/=g.sum(1,keepdims=True)
   g[np.arange(stop),B]-=1
   state.step((A.T@g/stop).astype('f').flatten())
  yield label,state
def emit(job):
 w,seed,e=job;name=s.stem(*job);world=P['worlds'][w];rows=world['rows']
 raw=s.read('eval/'+name+'.json')
 colony=f.ColonyMemory('frozen/'+w+'bricksaudit.pkl')
 for i,r in enumerate(rows[-9:]):
  assert colony.recall(r['q'])[2]==i
 probes=[list(fields(r['q'],world['names'])) for r in rows[:-9]]
 assert all([i for i,q in pr]==[x[0] for x in r['roles']] for pr,r in zip(probes,rows))
 seq=[q for q,_ in training]+[q for pr in probes for i,q in pr]
 unique=list(dict.fromkeys(seq))
 core=s.features(s.load(job),unique)
 def vector(q):
  cues=set(grams(q))
  v=np.array([x in cues for x in vocab],'f')
  return np.r_[v,core[q][[0,-1]].flatten()*.18]
 feat={q:vector(q) for q in unique}
 X=np.stack([feat[q] for q in seq]);Y=np.array([y for q,y in training])
 out=[]
 for arm in ['model','lex']:
  A=X.copy()
  if arm=='lex':A[:,len(vocab):]=0
  def states():
   if sys.argv[1]=='train':
    for label,st in train(A,Y,len(P['wake'])):
     with open(f'models/{name}-{arm}-{label}.npz','xb') as fp:np.savez_compressed(fp,**st.export())
     yield label,st
   else:
    for label in ('wake','sleep'):
     with np.load(f'models/{name}-{arm}-{label}.npz',allow_pickle=False) as z:yield label,Carry.restore(z,A.shape[1]*3)
  for label,st in states():
   z=A[len(Y):]@st.level.reshape(-1,3);off=0
   for h,r in enumerate(rows):
    if r['kind']=='old':
     guess=['R'];idx=h-135
    else:
     pr=probes[h];b=z[off:off+len(pr)];off+=len(pr)
     guess=['RMX'[x.argmax()] if x.max()>np.sort(x)[-2] else '?' for x in b]
     asks=[j for (j,q),g in zip(pr,guess) if g=='R']
     idx=asks[0] if len(asks)==1 else None
    a=' NONE.' if idx==None else raw['post' if label=='sleep' else 'pre'][-9+idx]
    out.append(dict(arm=arm,phase=label,h=h,guess=guess,index=idx,answer=a,raw=raw['post' if label=='sleep' else 'pre'][h]))
   assert off==len(z)
 assert not s.torch.cuda.is_initialized()
 with Path('pred/'+name+'-'+sys.argv[1]+'.json').open('x') as fp:json.dump(out,fp)
 print(name,flush=True)
if __name__=='__main__':
 for job in s.jobs:emit(job)
