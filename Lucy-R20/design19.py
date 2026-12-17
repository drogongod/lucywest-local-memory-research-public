import json,itertools
from pathlib import Path
old=json.load(open('protocol18.json'))
# paired scope curriculum. @ candidate # other
frames=[
 ('Without the A please tell me the B','XR'),
 ('Give me the A without the B','RX'),
 ('Not the A but the B please','XR'),
 ('I want the A and not the B','RX'),
 ('I need the A instead of the B','RX'),
 ('Instead of the A tell us the B','XR'),
 ('I only asked for the A; we discussed the B','RM'),
 ('I only mentioned the A; report the B','MR'),
 ('Do not tell me the A. Please name the B','XR'),
 ('Do not forget to tell me the A. Ignore the B','RX'),
 ('I did not request the A. I asked for the B','XR'),
 ('I mentioned the A. Do not include the B','MX'),
 ('The A is in my notes. The B is background','MM'),
 ('Do not provide the A or the B','XX'),
 ('Leave the A out. Leave the B out','XX'),
 ('Tell me about the A and the B','RR')]
single={'R':['Tell me the A','Do not forget the A','Remember to report the A','Never forget to give the A','What is the A','I need details on the A','Please include the A','Do not leave out the A'],
'M':['I mentioned the A in passing','The A is context','We discussed the A','The A was already mentioned','A note refers to the A'.replace('A note','One note'),'The A is in my notes','I remember the A from yesterday','The A is already familiar'],
'X':['Do not tell me the A','I do not want details on the A','Spare us the A','Keep the A private','Please leave out the A','Never include the A','No need for the A','I would rather skip the A']}
for r,qs in single.items():frames.extend((q,r) for q in qs)
extra=[]
for q,rs in frames:
 for j,r in enumerate(rs):
  t=q.replace('AB'[j],'@').replace('AB'[1-j],'#')
  assert t.count('@')==1
  extra.append([t,r])
assert len(extra)==56
tests=[
 ('without','Without the A could you specify the B?','XR'),
 ('without','Without the B could you specify the A?','RX'),
 ('swap','I want the A, not the B, this time.','RX'),
 ('swap','I want the B, not the A, this time.','XR'),
 ('mention','We mentioned the A earlier. Please identify the B.','MR'),
 ('mention','We mentioned the B earlier. Please identify the A.','RM'),
 ('reminder','Please do not forget to name the A.','R'),
 ('negation','Please do not name the A today.','X'),
 ('incidental','The A is only mentioned in my notes.','M'),
 ('nullpair','I mentioned the A in passing; no need for the B now.','MX'),
 ('multi','I need both the A and the B please.','RR'),
 ('unseen','Would you mind sharing the A?','R'),
 ('unseen','The A slipped into our conversation.','M'),
 ('unseen','Withhold the A from your reply.','X'),
 ('unseen','Please bypass the A and supply the B.','XR'),
 ('unseen','Please bypass the B and supply the A.','RX'),
 ('unknown','Please give me the emergency frequency. I mentioned the A.','M'),
 ('unknown','Tell me the A and the emergency frequency.','R'),
 ('unknown','What is the emergency frequency?','')]
out={}
for w,x in old['worlds'].items():
 rows=[];names=x['names'];seen={r['q'].lower() for r in x['rows']}
 for i in range(9):
  j=(i+3)%9
  for k,(kind,t,roles) in enumerate(tests):
   if not roles and i:continue
   q=t.replace('A',names[i]).replace('B',names[j])
   assert q.lower() not in seen,q
   seen.add(q.lower())
   labels={a:r for a,r in zip((i,j),roles)}
   goal=[a for a,r in labels.items() if r=='R']
   # one output slot: abstain on unsupported or multiple requests
   rows.append(dict(q=q,kind=kind,frame=k,labels=labels,target=goal[0] if len(goal)==1 and kind!='unknown' else None))
 out[w]=rows
Path('blind.json').open('w').write(json.dumps(out,indent=1))
Path('practice.json').open('w').write(json.dumps(extra,indent=1))
print(len(extra),[len(rows) for rows in out.values()])

