from pathlib import Path
import re,json,numpy as np,collections,quinary_reptile_mind
import fly_clove_colony as f
f.log=lambda *a:None
bank={}
for fn in ['vectors','foil']:
 with np.load('frozen/'+fn+'.npz') as v:bank.update(dict(zip(v['q'],v['v'])))
f._embed_raw=lambda t:bank[t].copy()
D=json.load(open('frozen/design.json'));Q=json.load(open('frozen/foils.json'))
route=[json.loads(x) for x in open('trial-routes.jsonl')]
def matches(w,q):
 return [i for i,t in enumerate(D[w]['rehearsal']) if re.search(r'\b'+re.escape(t[12:-1])+r'\b',q,re.I)]
assert len('What is the ')==12
for b in ['bricks','quinary']:
 rows=[r for r in route if r['backend']==b and r['kind']!='old']
 def lex(r):
  x=matches(r['world'],r['question'])
  return x[0] if len(x)==1 else None
 print(b,'lex differs from cross',sum(lex(r)!=r['routes']['cross'] for r in rows))
 counts=collections.Counter()
 for k,w in enumerate(D):
  c=f.ColonyMemory(path='frozen/'+w+b+'alias.pkl')
  valid=[c.recall(t)[2]==i for i,t in enumerate(D[w]['rehearsal'])]
  for m,q in enumerate(Q[k*27:(k+1)*27]):
   i=m//3;typ=['ask','negated','unneeded'][m%3]
   l=matches(w,q);assert l==[i]
   key=f.keyvec(f.embed_text(q,f.INPUT_RMS))
   sims=np.array([key@x['key'] for x in c.cloves])
   j=int(sims.argmax())
   hit=j==i and valid[j] and sims[j]>=f.SIM_THRESHOLD and sims[j]-sorted(sims)[-2]>=f.MARGIN_THRESHOLD
   counts[typ]+=int(hit)
 print('foil crossing hits',counts)
for e in ['gdn','mamba']:
 rows=[r for r in map(json.loads,open('trial-outputs.jsonl')) if r['e']==e and r['b']=='bricks']
 C=collections.Counter()
 for r in rows:
  w=r['w'];q=D[w]['rows'][r['i']]['q']
  z=json.load(open('eval/'+w+'-'+str(r['seed'])+'-128-'+e+'.json'))
  hits=matches(w,q);p=r['pre']
  if r['kind']!='old' and len(hits)==1:
   i=hits[0];v=z['post'][i]
   if v==D[w]['rows'][i]['a']:p=v
  C[r['kind']]+=int(p==r['a'])
  C['lost']+=int(r['pre']==r['a']!=p)
  C['gain']+=int(r['pre']!=r['a']==p)
 print(e,'exploratory preserve baseline, only switch on known-good canonical',C)
