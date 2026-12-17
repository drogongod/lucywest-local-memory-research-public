import json,hashlib
from pathlib import Path
read=lambda f:json.loads(Path(f).read_text())
data=read('split.json');worlds=read('worlds.json')
aliases=dict(ship='vessel name|skipper|starting harbor|freight|consignee|isle|signal hue|docking time|stash location',stage='company name|production chief|practice city|drama theme|star performer|jacket material|drape shade|show start time|concealment spot',farm='grove name|proprietor|produce|picking month|purchaser|store city|placard shade|packing receptacle|truck power source')
from sleep16 import topics,NONE
manifest={}
for w,f in worlds.items():
 train=data[w]['train']
 rows=[dict(q=x[0],a=x[1],kind='old',i=i) for i,x in enumerate(f)]
 rehearsal=[f'What is the {t}?' for t in topics[w]]
 for i,t in enumerate(topics[w]):
  j=(i+4)%9;u=topics[w][j];a=aliases[w].split('|')[i]
  for k,q in [('near',f'Would you tell me the {t}?'),('alias',f'Can you identify the {a}?'),('contrast',f'I asked for the {t}, rather than the {u}. What is it?'),('contrast',f'The {u} can wait. How about the {t}?'),('null',f'Please omit both the {t} and the {u}.')]:
   rows.append(dict(q=q,a=NONE if k=='null' else f[i][1],kind=k,i=None if k=='null' else i))
 seen={x['q'].lower().strip() for g in data[w].values() for x in g}|set(q.lower() for q in rehearsal)
 assert all(x['q'].lower() not in seen for x in rows[9:])
 assert len({x['q'] for x in rows})==54
 manifest[w]=dict(rows=rows,rehearsal=rehearsal)
Path('frozen/design.json').open('x').write(json.dumps(manifest,indent=1))
print('frozen',NONE)

