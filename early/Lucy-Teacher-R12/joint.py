import json
from pathlib import Path
sealed=json.loads(Path('sealed.json').read_text())
for arm in ['teacher','challenge']:
    for e in ['mamba','gdn']:
        for k in ['near','free','prior']:
            keep=hit=0
            for p in sorted(Path('scores').glob('*-'+e+'.json')):
                r=json.loads(p.read_text());w=p.stem.split('-')[0]
                a=r[arm]['sets'];old=set(a['old']['hits'])&set(r['base']['sets']['old']['hits'])
                for i in a[k]['hits']:
                    hit+=1;keep+=i in old
                    if k=='free':print(arm,p.stem,sealed[w][k][i]['q'],a[k]['out'][i],'retained',i in old)
            print(arm,e,k,'exact',hit,'same original retained',keep)
