from report import *
from collections import Counter
rows=[];merits=[];by=defaultdict(list);counts=Counter()
for j in jobs:
    name=stem(*j);d=read('sealed.json')[j[0]]
    sets=dict(**d['test'],practice=list({x['q']:x for x in d['train'] if x['j']!=None}.values()))
    rec=read('side/'+name+'.json');out=read('side/'+name+'-scores.json');prior=read('locks/'+name+'-scores.json')['keep']
    v=measure(sets,out);by[j[-1]].append(v);rows.append(v)
    tracks=defaultdict(list)
    for r in rec['log']:
        if not r['commit']:continue
        item=d['train'][r['i']];tracks[item['q']].append(r)
        counts['commits']+=1
        counts['hidden']+=int(r['before']==r['after'])
        counts['changed']+=int(r['before']!=r['after'])
    assert len(tracks)==rec['count']
    for q,rs in tracks.items():
        a=d['train'][rs[0]['i']]['a']
        assert rs[0]['old']>rs[-1]['new']
        assert all(r['new']<r['old'] for r in rs)
        counts['exact']+=int(rs[-1]['after']==a)
        counts['partial']+=int(rs[-1]['after']!=a)
        merits.append(dict(start=name,prompt=q,verified=a,updates=len(rs),before=rs[0]['before'],after=rs[-1]['after'],initial_loss=rs[0]['old'],final_loss=rs[-1]['new']))
    for k,ls in out.items():
        for rr,b,a in zip(sets[k],prior[k],ls):
            if k=='practice' or k=='old':continue
            counts['test_activations']+=int(a['routes']>0)
            counts['test_changed']+=int(a['y']!=b['y'])
            counts['test_gained']+=int(a['y']==rr['a']!=b['y'])
            counts['test_lost']+=int(b['y']==rr['a']!=a['y'])
print('## Separate paths for blocked corrections\n')
tab('Engine|Old|Practice|Ask|Free|Swaps|Pairs A|Pairs B|Quartets|Decoy|Null|False null',[(e,*np.sum(v,axis=0)) for e,v in [('both',rows),*by.items()]])
print('Paths',len(merits),dict(counts))
if 'export' in sys.argv:
    with open('merits.txt','x') as f:
        for x in merits:print(json.dumps(x),file=f)
