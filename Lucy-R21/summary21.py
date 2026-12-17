import json,glob
from collections import Counter
def read(p):return json.load(open(p))
R=read('protocol21.json')
for e in ('gdn','mamba'):
 files=glob.glob('states/*-'+e+'.extra');assert len(files)==3
 for label in ['earlier','fresh']:
  for mode in ['guard','strict']:
   totals=Counter()
   for f in files:
    data=read(f)[label+mode];branches=read(f[:-6]+'.branches')['audit']
    for i,r in enumerate(R):
     y=json.loads(r['content'])[1]
     for k in range(8):
      j=8*i+k;ok=[row[j]==y for row in data]
      totals['initial']+=ok[0];totals['end']+=ok[-1];totals['lost']+=ok[0] and not ok[-1];totals['gained']+=not ok[0] and ok[-1]
      totals['mixed']+=k>=4 and ok[-1];totals['alias']+=k in (1,2) and ok[-1]
      for h,ev in enumerate(branches):
       if r['content']!=ev['content'] and ev['accepted'] and ok[h]:
        totals['protected']+=1;totals['regress']+=not ok[h+1]
      for h in range(0,20,5):
       if r['content'] not in [ev['content'] for ev in branches[h:h+5]] and ok[h]:
        totals['wave']+=1;totals['waveLoss']+=not ok[h+5]
   print(e,label,mode,dict(totals))

