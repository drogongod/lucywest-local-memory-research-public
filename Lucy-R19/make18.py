import json,re,itertools
from pathlib import Path
read=lambda f:json.loads(Path(f).read_text())
D=read('frozen/design.json')
# R=request M=incidental mention X=explicit exclusion
wake={'R':['Please name the @','Give me the @','Tell us the @','Which @ was recorded','I need the @','What is the @','I am asking for the @','Show the @'],
'M':['We discussed the @','I noticed the @','They mentioned the @','The @ was discussed','The @ is on file','I saw the @','The @ came up','The @ appeared in a note'],
'X':['Do not give me the @','Skip the @','Leave the @ out','Exclude the @','Ignore the @','Never tell me the @','I do not need the @','The @ is not requested']}
sleep={'R':['Please give us the @','I want the @','Only report the @','Could you name the @','I am interested in the @','Tell me about the @','We require the @','I still want to know the @','The @ is what I want','I need to know the @','What was the @','We are looking for the @'],
'M':['The @ is in my notes','Someone mentioned the @','I have seen the @','We talked about the @ earlier','I remember the @','The @ is already known','The @ came up yesterday','The @ is background information','I read about the @','The @ appears in the report','We already know the @','My notes mention the @'],
'X':['I no longer want the @','The @ is out of scope','I am not asking for the @','Do not name the @','I have no need for the @','Please omit the @','The @ is irrelevant','Leave out the @','No information about the @','I am not interested in the @','Please do not report the @','The @ should be ignored']}
def curriculum(frames):
 rows=[]
 for r,forms in frames.items():
  for i,t in enumerate(forms):
   rows.append([t+'?',r])
   for k,r2 in enumerate('RMX'):
    if r==r2=='R':continue
    other=frames[r2][(i*3+k+1)%len(forms)].replace('@','#')
    a=('. ', '; ', ', ', ' and ')[i%4]
    rows.extend([[t+a+other+'.',r],[other+a+t+'.',r]])
 return rows
def make(w):
 d=D[w];names=[q[12:-1] for q in d['rehearsal']]
 values=[x['a'] for x in d['rows'][:9]]
 # Include the previously known R17 regression set separately.
 rows=[]
 def add(kind,q,roles):
  ids=[j for j,r in roles if r=='R'];assert len(ids)<=1
  rows.append(dict(kind=kind,q=q,roles=roles,a=values[ids[0]] if ids else ' NONE.'))
 for i,t in enumerate(names):
  j=(i+2)%9;k=(i+5)%9;u=names[j];v=names[k]
  add('request',f'Could you please tell us the {t}?',[(i,'R')])
  add('mention',f'The {t} came up during our conversation.',[(i,'M')])
  add('exclude',f'I am definitely not asking for the {t}.',[(i,'X')])
  add('novelR',f'Which entry corresponds to the {t}?',[(i,'R')])
  add('novelM',f'For context I recall the {t}.',[(i,'M')])
  add('novelX',f'Spare me any details on the {t}.',[(i,'X')])
  for a,b in [(i,j),(j,i)]:
   add('vsMention',f'We discussed the {names[b]} yesterday but now I need the {names[a]}.',[(b,'M'),(a,'R')])
   add('vsExclude',f'Please report the {names[a]}, not the {names[b]}.',[(a,'R'),(b,'X')])
  add('neither',f'I remember the {t}. Please leave the {u} out.',[(i,'M'),(j,'X')])
  add('three',f'Do not include the {t}; I remember the {u}; could you give me the {v}?',[(i,'X'),(j,'M'),(k,'R')])
  add('reverse',f'The {v} is what I need, although someone mentioned the {u}. Skip the {t} please.',[(k,'R'),(j,'M'),(i,'X')])
  add('scope',f'The {t} is already in my notes; I am asking only for the {u}.',[(i,'M'),(j,'R')])
  add('bare',f'Without the {u} what is the {t}?',[(j,'X'),(i,'R')])
 assert len(set(r['q'] for r in rows))==len(rows)
 history={r['q'].lower() for g in read('split.json')[w].values() for r in g}|{r['q'].lower() for r in d['rows']}|{q.lower() for q in read('frozen/foils.json')}
 assert all(r['q'].lower() not in history for r in rows)
 for r in d['rows'][:9]:add('old',r['q'],[(r['i'],'R')])
 return dict(names=names,rows=rows)
if __name__=='__main__':
 p=dict(wake=curriculum(wake),sleep=curriculum(sleep),worlds={w:make(w) for w in D})
 Path('protocol18.json').open('x').write(json.dumps(p,indent=1))
 print(len(p['wake']),len(p['sleep']),len(p['worlds']['farm']['rows']))
