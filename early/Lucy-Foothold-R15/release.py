import ctypes,os
if os.name=='nt':
    assert ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(),0x4000)
from side import *
def prepare(job):
    name=stem(*job);d=read('sealed.json')[job[0]]
    model=load(job)
    nodes,states,t,a=unpack('locks/'+name+'-keep.npz')
    L=np.stack(list(map(levels,states)));root=roots(nodes)
    with np.load('side/'+name+'.npz',allow_pickle=False) as p:
        keys=unit(p['keys'].astype('f'));cuts=p['cuts']/100000
        extra=np.stack([p[f'{i}_level'].reshape(6,256) for i in range(len(keys))]).astype('f')
    rows=list({x['q']:x for x in d['train']}.values())
    sets=d['test'];fallback=read('fallback/'+name+'.json')
    seen={x['q'] for x in rows}
    # Additional unfamiliar requests, labels preserved independently of routing.
    f=worlds[job[0]];u=topics[job[0]]
    fresh=[]
    for i in range(9):
        j=(i+3)%9
        for x,y in [(i,j),(j,i)]:
            for rev in range(2):
                q=[f'Specify the {u[x]}.',f'Forget about the {u[y]}.']
                fresh.append(dict(q=' '.join(q[::-1] if rev else q),a=f[x][1],i=x,j=y,neg=f[y][1]))
        fresh.append(dict(q=f'What was recorded for the {u[i]}?',a=f[i][1],i=i,j=None,neg=None))
    assert not {r['q'] for r in fresh}&(seen|set(fallback))
    sets['fresh']=fresh
    def build(qs):
        feat=features(model,qs)
        hit=np.einsum('ik,jk->ij',matrices(feat),keys)>cuts
        gates=activation(np.stack(list(feat.values())),nodes)
        return {q:(g,seednoise(job,'blind'+q,len(nodes)),np.flatnonzero(h)) for q,g,h in zip(qs,gates,hit)}
    feats=build([x['q'] for x in rows]);reg=list(feats)
    def addtests():
        feats.update(build(list(fallback)));feats.update(build([r['q'] for r in fresh]))
    def run(q,drop=None):
        g,n,hit=feats[q]
        if drop!=None:
            g=g.copy();g[drop]=0
        ids,b,z=score(g,L,root,t,a,n)
        if z is None:
            if q not in fallback:fallback[q]=single(model,q)
            return [],[],None,None,fallback[q],fallback[q]
        plus=z.copy()
        for h in hit:plus+=extra[h]
        return ids,b,z,plus,response(z),response(plus)
    return name,rows,sets,run,addtests,len(nodes)
def choose(job):
    name,rows,sets,run,_,n=prepare(job)
    orig=[run(x['q']) for x in rows]
    protected=[i for i,(x,y) in enumerate(zip(rows,orig)) if x['a']==y[5]]
    wins=[i for i in protected if orig[i][4]!=orig[i][5]]
    assert wins
    registered=read('side/'+name+'-scores.json')
    expect={r['q']:y['y'] for k,ls in sets.items() if k=='old' for r,y in zip(ls,registered[k])}
    expect.update({r['q']:y['y'] for r,y in zip([x for x in rows if x['j']!=None],registered['practice'])})
    assert all(x[5]==expect[r['q']] for r,x in zip(rows,orig) if r['q'] in expect)
    candidates=[]
    for j in range(n):
        involved=[i for i in wins if j in orig[i][0]]
        if not involved:continue
        before=[];lost=[];worse=[];unsafe=[];risk=[];changes=0
        for i,(x,o) in enumerate(zip(rows,orig)):
            if o[2] is None:continue
            y=run(x['q'],j)
            if o[4]==x['a'] and y[4]!=x['a']:before.append(i)
            if o[5]!=y[5]:changes+=1
            if o[5]==x['a'] and y[5]!=x['a']:lost.append(i)
            if y[3] is None or not better(y[3],o[3],x,False):worse.append(i)
            if y[3] is None or prefix(y[5],x['a'])<prefix(o[5],x['a']) or sum(z==v for z,v in zip(y[5],x['a']))<sum(z==v for z,v in zip(o[5],x['a'])) or (y[5]==x['neg'] and y[5]!=o[5]):unsafe.append(i)
            risk.append(float(cost(y[3],x)-cost(o[3],x)) if y[3] is not None else 1e5)
        strength=sum(float(o[1][o[0].index(j)]) for o in orig if j in o[0])
        candidates.append(dict(j=j,involved=involved,before=before,lost=lost,worse=worse,unsafe=unsafe,changes=changes,strength=strength,maxrisk=max(risk),sumrisk=sum(risk)))
    def pick(key):
        pool=[c for c in candidates if not c[key]]
        if not pool:return None
        return min(pool,key=lambda x:(x['maxrisk'],x['sumrisk'],x['strength']))['j']
    sel={k:pick(k) for k in ['lost','unsafe','worse']}
    sel['weak']=min(candidates,key=lambda x:x['strength'])['j']
    sel['random']=int(np.random.default_rng(job[1]).choice([x['j'] for x in candidates]))
    save('plans/'+name+'.json',dict(wins=wins,protected=protected,candidates=candidates,selected=sel))
    return name,sel
def test(job):
    name,rows,sets,run,addtests,n=prepare(job)
    p=read('plans/'+name+'.json');addtests()
    reference=read('side/'+name+'-scores.json')
    records={}
    for j in [None]+sorted({x['j'] for x in p['candidates']}):
        out={}
        for k,rs in dict(sets,training=rows).items():
            ys=[run(x['q'],j)[5] for x in rs]
            if j==None and k in reference:assert ys==[x['y'] for x in reference[k]]
            out[k]=ys
        records[str(j)]=out
    for c in p['candidates']:
        assert c['lost']==[i for i in p['protected'] if records[str(c['j'])]['training'][i]!=rows[i]['a']]
    save('tests/'+name+'.json',dict(rows=dict(sets,training=rows),results=records))
    return name
if __name__=='__main__':
    assert not torch.cuda.is_initialized() and torch.get_num_threads()==1
    for job in jobs:print((test if 'test' in sys.argv else choose)(job),flush=True)
