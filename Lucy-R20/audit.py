import json,collections,hashlib,csv
from pathlib import Path
for row in csv.DictReader(open('frozen/before.csv',encoding='utf-8-sig')):
 p=Path(row['Path'])
 assert hashlib.sha256(p.read_bytes()).hexdigest()==row['Hash'].lower()
D=json.load(open('frozen/design.json'))
out=[json.loads(s) for s in open('trial-outputs.jsonl')]
routes=[json.loads(s) for s in open('trial-routes.jsonl')]
assert len(out)==1944 and len(routes)==324
for b in ['bricks','quinary']:
 for m in ['base','rehearsal','keycheck','cross']:
  rr=[r for r in routes if r['backend']==b]
  hits=[r for r in rr if r['routes'][m]!=None]
  print(b,m,collections.Counter((r['kind'],r['target']==r['routes'][m]) for r in hits))
 for e in ['gdn','mamba']:
  rows=[x for x in out if x['e']==e and x['b']==b]
  assert len(rows)==486
  for x in rows:
   r=D[x['w']]['rows'][x['i']]
   assert x['a']==r['a']
  for m in ['audit','rehearsal','keycheck','cross']:
   correct=lambda x,t:x['a']==x[t]
   c=[x for x in rows if x['kind'] not in ('old','null')]
   changes=collections.Counter((correct(x,'pre'),correct(x,m)) for x in c)
   losses=sum(1 for x in rows if correct(x,'pre') and not correct(x,m))
   print(e,m,'answerable',sum(correct(x,m) for x in c),'lost',changes[True,False],'gained',changes[False,True],'total lost',losses)
   if m=='cross':print('losses',[(x['w'],x['seed'],x['i']) for x in rows if correct(x,'pre') and not correct(x,m)][:5])
print('verified')
