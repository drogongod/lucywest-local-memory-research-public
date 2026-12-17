from pathlib import Path
import json,collections
read=lambda f:json.loads(Path(f).read_text())
P=read('protocol18.json')
for e in ['gdn','mamba']:
 data=[]
 for w,W in P['worlds'].items():
  for seed in [5,17,43]:
   file=f'pred/{w}-{seed}-128-{e}-'
   y=read(file+'train.json');assert y==read(file+'reload.json')
   lookup={(r['arm'],r['phase'],r['h']):r for r in y}
   for h,q in enumerate(W['rows']):
    a=q['a'];roles=[r for i,r in q['roles']];ids=[i for i,r in q['roles'] if r=='R']
    z=dict(q=q['q'],kind=q['kind'],roles=roles,w=w,seed=seed,gold=a,i=ids[0] if ids else None)
    for arm in ['lex','model']:
     for t in ['wake','sleep']:
      r=lookup[arm,t,h];z[arm+t]=r['answer']==a;z['raw'+t]=r['raw']==a
      z[arm+t+'route']=r['index']==z['i']
      z[arm+t+'roles']=r['guess']
      z[arm+t+'pick']=r['index']
    data.append(z)
 print(e)
 old=[x for x in data if x['kind']=='old'];A=[x for x in data if x['kind']!='old' and x['i']!=None];N=[x for x in data if x['i']==None]
 print(len(old),len(A),len(N))
 for k in ['rawwake','rawsleep','lexwake','lexsleep','modelwake','modelsleep']:
  print(k,*[sum(x[k] for x in group) for group in (old,A,N)],'lost/gained vs wake',[(sum(x[k.replace('sleep','wake')] and not x[k] for x in g),sum(not x[k.replace('sleep','wake')] and x[k] for x in g)) for g in [old,A,N]])
  if not k.startswith('raw'):
   c=collections.Counter((a,b) for x in A+N for a,b in zip(x['roles'],x[k+'roles']))
   print('routed',sum(x[k+'route'] for x in A),'RMX?',[[c[a,b] for b in 'RMX?'] for a in 'RMX'])
 for kind in dict.fromkeys(x['kind'] for x in data):
  g=[x for x in data if x['kind']==kind];print(kind,len(g),*[sum(x[k] for x in g) for k in ['modelwake','modelsleep','modelsleeproute','lexsleep']])
 print('paired both correct',sum(x['modelsleep'] and data[i+1]['modelsleep'] for i,x in enumerate(data) if x['kind'] in ['vsMention','vsExclude'] and i%144%15 in [6,8]))
 print('same route as lexical',sum(x['modelsleeppick']==x['lexsleeppick'] for x in A+N))
 Path(e+'-ledger.jsonl').write_text(''.join(json.dumps(x)+'\n' for x in data))
