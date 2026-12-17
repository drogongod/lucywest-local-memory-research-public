import json
from pathlib import Path
def read(e):return [json.loads(s) for s in Path(e+'.jsonl').read_text(encoding='utf-8-sig').splitlines()]
for e in ['gdn','mamba']:
    rows=read(e)
    assert len(rows)==144
    for name,keys in [('original',['original']),('prior',['short','situation','relation']),('fresh',['fresh1','fresh2'])]:
        for m in ['scan','prune','intersect']:
            a=[r for r in rows if r['mode']==m and r['kind'] in keys]
            print(e,name,m,len(a),'route',sum(r['pick']==r['assigned'] for r in a),'answer',sum(r['answer']==r['expected'] for r in a),'scan/probes/nodes',*[sum(r[k] for r in a) for k in ('scanned','probes','nodes')])
    for x,y,z in zip(rows[::3],rows[1::3],rows[2::3]):
        assert all(x[k]==y[k] for k in ['query','hits','pick','answer'])
        if x['pick']!=z['pick']:print('change',x['query'],x['assigned'],x['pick'],z['pick'],ascii(x['answer']),ascii(z['answer']))

