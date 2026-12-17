import glob,json,collections
def load(p):return json.load(open(p))
records=load('protocol21.json')
test=[(r['content'],k,q,json.loads(r['content'])[1]) for r in records for k,q in r['test']]
for e in ('gdn','mamba'):
 paths=sorted(f[:-4] for f in glob.glob('states/*-'+e+'.out'));assert len(paths)==3
 nodes=collections.Counter();gates=0
 for p in paths:
  nodes.update(x['reason'] for x in load(p+'.tree')['events'])
  gates+=sum(a['accepted'] for a in load(p+'.branches')['audit'])
 print(e,nodes,'gates',gates)
 for mode in ['guard','loose','guess','words']:
  totals=collections.Counter();frames=collections.Counter()
  for p in paths:
   d=load(p+'.out');initial=d['initial'];old=initial
   for j,w in enumerate(d['waves']):
    for (c,k,q,y),b,a in zip(test,old,w[mode]):
     t='active' if c in w['active'] else 'neighbors'
     totals[t+'-lost']+=int(b==y and a!=y);totals[t+'-gained']+=int(a==y and b!=y)
     totals[t+'-protected']+=int(b==y)
    old=w[mode]
   for (c,k,q,y),b,a in zip(test,initial,old):
    totals['start']+=b==y;totals['end']+=a==y
    totals['lost']+=b==y and a!=y;totals['gained']+=b!=y and a==y
    frames[k+'-pre']+=b==y;frames[k+'-post']+=a==y
   if mode=='guard':
    prev=initial
    for entry,cur in zip(load(p+'.branches')['audit'],d['audit']):
     for (c,k,q,y),b,a in zip(test,prev,cur):
      if c!=entry['content']:
       totals['microHold']+=b==y;totals['microLoss']+=b==y and a!=y
       if b==y and a!=y:print('loss',p,k,q,b,a,entry['phrase'])
     prev=cur
  print(mode,dict(totals))
  if mode=='guard':print(frames)

