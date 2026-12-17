import json,collections,hashlib
from pathlib import Path
def table(names,rows):
    print('|'+names+'|');print('|---'*(names.count('|')+1)+'|')
    for row in rows:print('|'+'|'.join(map(str,row))+'|')
    print()
def read(p):return json.loads(Path(p).read_text())
def pairs(x):
    return [sum(t) for t in zip(*x)]
def tally(rows,base,new,ks):
    orig=loss=gain=change=0
    for k in ks:
        for row,y,z in zip(rows[k],base[k],new[k],strict=True):
            a=row['a']
            orig+=a==y;loss+=a==y!=z;gain+=a==z!=y;change+=y!=z
    return [orig,loss,gain,change]
main=collections.defaultdict(list);extra=collections.defaultdict(list);csum=collections.defaultdict(list)
detail=[];safe=[];examples=[]
for path in sorted(Path('tests').glob('*.json')):
    tag=path.stem;e=tag.split('-')[-1]
    p=read('plans/'+tag+'.json')
    d=read(path);rs=d['results'];rows=d['rows'];base=rs['None']
    cs=p['candidates'];vs=[c for c in cs if c['before']]
    ks=[k for k in rows if k not in ('training','old','fresh')]
    for key in [e,'both']:
        csum[key].append([len(p['wins']),len(cs),len(vs),*[sum(not c[k] for c in cs) for k in ('lost','unsafe','worse')],sum(not c['lost'] for c in vs)])
    for c in cs:
        alt=rs[str(c['j'])]
        a=tally(rows,base,alt,ks);b=tally(rows,base,alt,['fresh'])
        safe.append([int(not c['lost']),int(not c['lost'] and not a[1] and not b[1]),int(bool(c['lost'])),int(bool(c['lost']) and not a[1] and not b[1])])
    for policy,j in p['selected'].items():
        alt=rs[str(j)];tr=tally(rows,base,alt,['training']);a=tally(rows,base,alt,ks);b=tally(rows,base,alt,['fresh'])
        assert not tally(rows,base,alt,['old'])[3]
        stats=[int(j!=None),int(tr[1]==0 and j!=None),tr[1],a[1],a[2],b[0],b[1],b[2],int(j!=None and not (a[1]+b[1]+tr[1])),int(j!=None and not (tr[3]+a[3]+b[3]))]
        for key in [e,'both']:main[key,policy].append(stats)
        if policy=='unsafe':
            detail.append([tag,j,tr[1],a[1],a[2],b[1],b[2]])
            for k in ['fresh']+ks:
                for row,y,z in zip(rows[k],base[k],alt[k]):
                    if y==row['a'] and y!=z:examples.append((tag,j,k,row['q'],y,z))
    if Path('reserve/'+tag+'-check.json').exists():
        r=read('reserve/'+tag+'.json');d2=read('reserve/'+tag+'-check.json')
        assert all(v[0]==base['training'][i] and v[1]==rs[str(r['target'])]['training'][i] for i,v in enumerate(d2['registered']))
        def arm(idx):return {k:[v[idx] for v in vs] for k,vs in d2['test'].items()}
        if r['secure']:
            s=[1,len(r['history']),int(d2['registered'][r['idx']][3]==rows['training'][r['idx']]['a'])]
            for k in [ks,['fresh']]:
                for baseline in [0,2]:
                    t=tally(rows,arm(baseline),arm(3),k)
                    s.extend([t[1],t[2]])
            s.append(int(not(s[3] or s[7])))
            for key in [e,'both']:extra[key].append(s)
assert len(detail)==18
print('## All candidate removals\n')
table('Engine|New exact|Active candidates|Essential before|Exact safe|Partial safe|Loss safe|Essential became exact safe',[(e,*pairs(v)) for e,v in csum.items()])
print('Pooled counts by candidate, no old losses / also no held losses / any registered loss / registered loss but no held losses',pairs(safe))
print('\n## Decisions made on registered cues only\n')
table('Engine|Policy|Released|No registered loss|Registered lost|R14 lost|R14 gained|Fresh baseline|Fresh lost|Fresh gained|No loss anywhere|Identical everywhere',[(e,k,*pairs(v)) for (e,k),v in main.items()])
print('## Targeted replacement, successful installations only\n')
table('Engine|Installed|Updates|Saved dependencies|R14 lost vs start|Gained|R14 lost vs secured|Gained|Fresh lost vs start|Gained|Fresh lost vs secured|Gained|No held loss vs start',[(e,*pairs(v)) for e,v in extra.items()])
table('Start|Partial pick|Registered lost|R14 lost|R14 gained|Fresh lost|Fresh gained',detail)
print('Selected regressions (escaped six bytes)')
for x in sorted(examples,key=lambda v:v[2]!='fresh')[:6]:print('*',json.dumps(x))
