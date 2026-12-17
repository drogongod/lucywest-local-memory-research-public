import ast,json,sys,time,itertools,traceback
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
def original(name,key):
    return next(ast.literal_eval(n.value) for n in ast.parse(Path('original',name+'.py').read_text(encoding='utf-8-sig')).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','')==key)
def rows(s):
    return [(p,' '+a+'.',n,q) for p,a,n,q in [x.split('|') for x in s.splitlines()]]
worlds=dict(ship=original('related','facts')+original('extend','extra')[:1],
stage=rows("""The theatre troupe is named|Echo|Our theatre troupe is named|What is the troupe called?
The director of Echo is|Zara|Echo is directed by|Who directs Echo?
Zara rehearses in|Oslo|Director Zara rehearses in|Where does Zara rehearse?
Echo stages a play about|snow|The troupe stages a play about|What is the play about?
The lead actor is|Hugo|The leading performer is|Who plays the lead?
Hugo wears a coat of|wool|The actor wears a coat of|What fabric is Hugo's coat?
The stage curtain is|pink|The theatre curtain is|What color is the curtain?
Echo opens the show at|noon|The troupe opens the show at|When is opening time?
Hugo hides behind a|tree|The actor hides behind a|What conceals Hugo?"""),
farm=rows("""The orchard bears the name|Vale|Our orchard bears the name|What is the orchard called?
The owner of Vale is|Kian|Vale belongs to|Who owns Vale?
Kian grows a crop of|pear|The owner grows a crop of|Which fruit does Kian grow?
The harvest begins in|June|Fruit picking begins in|When does harvesting begin?
Kian sells the fruit to|Tess|The grower sells the fruit to|Who buys the fruit?
Tess runs a shop in|Bath|The buyer runs a shop in|Where is the shop?
The shop sign is painted|gold|The store sign is painted|What color is the sign?
Tess packs each order in a|sack|The buyer packs each order in a|What holds an order?
The delivery van runs on|fuel|The orchard van runs on|What powers the delivery van?"""))
jobs=list(itertools.product(worlds,[5,17,43],[64,128],['mamba','gdn']))
def check(path,other):
    import numpy as np
    with np.load(path,allow_pickle=False) as a,np.load(other,allow_pickle=False) as b:
        assert set(a.files)==set(b.files)
        return [k for k in a.files if not np.array_equal(a[k],b[k])]
def trial(job):
    import numpy as np
    from factory import make
    name,seed,w,e=job
    tag=f'{name}-{seed}-{w}-{e}'
    stem=Path('results',tag)
    ck=stem.with_suffix('.npz')
    report=stem.with_suffix('.json')
    data=worlds[name]
    m=make(e,w,seed)
    itos=dict(enumerate(map(chr,range(256))))
    def probe(k,j=0):
        out=[m.generate(list(f[j].encode()),itos,n=6,temp=0) for f in data[:k]]
        return dict(step=int(m.state.steps),out=out,hits=sum(y==f[1] for y,f in zip(out,data)))
    if 'verify' in sys.argv:
        r=json.loads(report.read_text())
        with np.load(ck,allow_pickle=False) as a:m.load_state(a)
        assert probe(9)==r['selected'] and probe(9,2)==r['near'] and probe(9,3)==r['questions']
        return tag+' OK'
    assert not report.exists() and not ck.exists()
    start=time.perf_counter()
    def learn(i):
        q,a=data[i][:2]
        m.learn_batch([list((q+a).encode())])
    for k in range(1,9):
        for s in range(150):learn((k-1+s)%k)
    eight=[];nine=[]
    best=-1
    for stage in range(6):
        if stage:
            for i in range(160):learn(i%8)
        row=probe(8);eight.append(row)
        if row['hits']>best:
            best=row['hits'];state=m.export_state();base=row
    m.load_state(state)
    assert base==probe(8)
    best=-1
    for b in range(5):
        for i in range(90):learn((8+i)%9)
        row=probe(9);nine.append(row)
        if row['hits']>best:
            best=row['hits'];selected=row;state=m.export_state()
    np.savez_compressed(ck,**state)
    m=make(e,w,seed)
    with np.load(ck,allow_pickle=False) as a:m.load_state(a)
    assert selected==probe(9)
    r=dict(job=job,eight=eight,base=base,nine=nine,selected=selected,near=probe(9,2),questions=probe(9,3),weights=int(m.Win.size),size=ck.stat().st_size,seconds=time.perf_counter()-start)
    report.write_text(json.dumps(r,indent=2))
    return (tag,best,nine[-1]['hits'],round(r['seconds'],1))
if __name__=='__main__':
    assert all(len(v)==9 and all(len(f[1].encode())==6 for f in v) for v in worlds.values())
    print('original differing fields',check('original/results/verified9.npz','reference9.npz'),flush=True)
    if 'verify' not in sys.argv:Path('worlds.json').write_text(json.dumps(worlds,indent=2))
    with ProcessPoolExecutor(8) as pool:
        for x in pool.map(trial,jobs):print(x,flush=True)
    print('grid differing fields',check('results/ship-5-64-mamba.npz','reference9.npz'))
