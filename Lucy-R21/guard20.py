from lib20 import *
import re
def tokens(q):return set(re.findall('[a-z]+',q.lower()))
new=[[fmt.format(f[k],facts[(i+7)%20][0]) for i,f in enumerate(facts)] for k,fmt in [
 (0,'Please check our order for {}.'),
 (1,'For tomorrow, is there an entry for {}?'),
 (3,'What was written on the menu next to {}?'),
 (1,'I mentioned {1}. My question is about {0}.'),
 (0,'Tell me about {0}, not {1}.')]]
assert not set(sum(new,[]))&set(sum(Q,[]))
def test(job):
 name=s.stem(*job);p='states/'+name
 qs=sum(Q,[])+sum(new,[])
 ref='English breakfast menu entry for food'
 raw=s.features(s.load(job),list(dict.fromkeys(qs+[ref])))
 def vec(q):return s.unit(raw[q][0]-raw[ref][0])
 x=np.stack([vec(q) for q in Q[0]])
 nodes=restore(x,p+'-5safe')
 # Only edges reachable from the root are permitted to return a state.
 meta=s.read(p+'-5safe.json')
 children={meta['versions'][v]['parent']:v for _,_,v in nodes}
 by={v:(ids,a) for ids,a,v in nodes}
 def answer(i,edges):
  v=-1
  while v in edges:
   v=edges[v];ids,a=by[v]
   if i in ids:return ''.join(chr(97+k) for k in decode(x[[i]],a)[0])
  return None
 actions=s.read(p+'.usage')
 for k in range(1,len(nodes)):
  edges=children.copy();del edges[nodes[k-1][2]]
  assert all(answer(i,edges)==(facts[i][2] if i<5*k else None) for i in range(20))
 assert [answer(i,children) for i in range(20)]==actions['5safe']['answers']
 hot=actions['hot']
 practice=[(Q[k][i],i) for k in range(1,5) for i in hot]
 protected=[(q,i) for i,q in enumerate(Q[0])]+practice
 owners={}
 for q,i in protected:
  for t in tokens(q):owners.setdefault(t,set()).add(i)
 def decide(q,branches):
  votes={next(iter(owners[t])) for t in tokens(q) if t in owners and len(owners[t])==1}
  if len(votes)==1 and next(iter(votes)) in branches:return next(iter(votes))
  return int((x@vec(q)).argmax())
 gate=[];log=[]
 for i in hot:
  before=[decide(q,gate)==j for q,j in protected]
  after=[decide(q,gate+[i])==j for q,j in protected]
  gain=sum(after)-sum(before);loss=sum(a and not b for a,b in zip(before,after))
  if gain>0 and loss==0:gate.append(i)
  log.append([i,gain,loss])
 out=dict(log=log,gate=gate,chain=children,owners={t:sorted(v) for t,v in owners.items()})
 for label,batches in [('dev',Q[5:]),('fresh',new)]:
  probes=sum(batches,[])
  def lex(q):
   a=tokens(q)
   return int(np.argmax([len(a&tokens(t))/len(a|tokens(t)) for t,j in protected]))
  for mode in ['start','guard','focus','words']:
   def route(q):
    if mode=='words':return protected[lex(q)][1]
    if mode=='focus':return protected[int(np.argmax([vec(t)@vec(q) for t,j in protected]))][1]
    return decide(q,gate if mode=='guard' else [])
   out[label+mode]=[answer(route(q),children) for q in probes]
 assert out['devstart']==actions['activity']['base']['answers']
 assert out['devfocus']==actions['activity']['focus']['answers']
 for dims in (4,16):
  narrow=x.copy();narrow[:,dims:]=0;narrow=s.unit(narrow)
  for safe in (False,True):
   tag=p+'-dim'+str(dims)+str(safe)
   if sys.argv[1]=='train':growth(narrow,20,safe,tag)
   restore(narrow,tag)
 assert not s.torch.cuda.is_initialized()
 if sys.argv[1]=='train':s.save(p+'.gate',out)
 else:assert json.loads(json.dumps(out))==s.read(p+'.gate')
 print(name,sys.argv[1],flush=True)
for job in s.jobs:
 if job[0]=='ship':test(job)

