from matrix21 import *
# Exploratory policy after initial suite: limit overrides to single spans and require word boundaries.
def standalone(q,t):
 if re.search(r'[.;:!?,].+|\b(?:instead|rather|except|without|not|ignore|avoid|and|or|over|versus|but|skip|excluding)\b',q.lower()):return False
 w=tokens(q)
 for i in range(len(w)-len(t)+1):
  if w[i:i+len(t)]!=t:continue
  j=i+len(t)
  left=i==0 or w[i-1] in 'the a my your on about for of is was which under beside with regarding'.split()
  right=j==len(w) or w[j] in 'was is are for this today please now do does at on in from'.split()
  if left and right:return True
 return False
def challenge():
 out=[]
 for i,(a,b,z,c) in enumerate(s.read('breakfast.json')):
  d,e,_,_=s.read('breakfast.json')[(i+3)%20]
  out.extend([(records[i]['content'],kind,q) for kind,q in [
   ('direct',f'What is on record for {a} now?'),
   ('alias',f'Give me the value of {b} please.'),
   ('alias',f'I am checking the {b} entry.'),
   ('novel',f'Is there an answer for {c}?'),
   ('mixed',f'For {e} I know the answer already. What about {b}?'),
   ('mixed',f'Look past {e} to find {c}.'),
   ('mixed',f'My order mentions {b} alongside {d} and I need the former.'),
   ('mixed',f'Focus on {a} while setting aside the {e}.')]])
 assert len(set(q for _,_,q in out))==160
 assert not {q for _,_,q in out}&{q for r in records for q in r['events']+[q for _,q in r['test']]}
 return out
def run(job):
 path='states/'+s.stem(*job);probes=challenge()
 earlier=[(r['content'],k,q) for r in records for k,q in r['test']]
 base={r['content']:json.loads(r['content'])[0] for r in records}
 ref='English breakfast menu entry for food'
 raw=s.features(s.load(job),list(dict.fromkeys(list(base.values())+[ref]+[q for c,k,q in earlier+probes])))
 def vec(q):return s.unit(raw[q][0]-raw[ref][0])
 items,fetch,m=store(job,vec,path)
 common=set.intersection(*(set(tokens(q)) for q in base.values()))
 cues={c:set(tokens(q))-common for c,q in base.items()}
 X=np.stack([vec(base[c]) for c in items])
 def root(q):
  hits=[c for c in items if cues[c]&set(tokens(q))]
  return hits[0] if len(hits)==1 else items[int((X@vec(q)).argmax())]
 branch=s.read(path+'.branches')['audit']
 out={}
 for label,rows in [('earlier',earlier),('fresh',probes)]:
  initial=[root(q) for _,_,q in rows];answers={c:fetch(c) for c in items}
  for mode in ['guard','strict']:
   old=[answers[c] for c in initial];log=[old];paths=[]
   for event in branch:
    if event['accepted']:paths.append((event['content'],event['phrase']))
    def query(q,prior):
     w=tokens(q)
     hits={c for c,t in paths if any(w[i:i+len(t)]==t for i in range(len(w)-len(t)+1)) and (mode=='guard' or standalone(q,t))}
     if len(hits)!=1:return prior
     c=next(iter(hits))
     return prior if any(c!=j and cues[j]&set(w) for j in items) else c
    log.append([answers[query(q,j)] for (_,_,q),j in zip(rows,initial)])
   out[label+mode]=log
  if label=='earlier':
   first=s.read(path+'.out')
   assert out['earlierguard']==[first['initial']]+first['audit']
 assert not s.torch.cuda.is_initialized()
 if sys.argv[1]=='check':s.save(path+'.extra',out)
 else:assert out==s.read(path+'.extra')
 print(path,sys.argv[1],flush=True)
if __name__=='__main__':
 for job in s.jobs:
  if job[0]=='ship':run(job)

