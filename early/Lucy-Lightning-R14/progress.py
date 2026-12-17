from selective import *
import copy
def better(z,old,r,strict=True):
    a=r['a'];y=response(z);v=response(old)
    if prefix(y,a)<prefix(v,a) or sum(x==b for x,b in zip(y,a))<sum(x==b for x,b in zip(v,a)):return False
    if r['neg'] and y==r['neg'] and v!=y:return False
    diff=cost(old,r)-cost(z,r)
    return diff>1.e-5 if strict else diff>=-1.e-6
def score(g,L,roots_,trace,gain,n):
    order,b,_=path(g,L,roots_,trace,gain,'full',n)
    if not order:return [],b,None
    return order,b,(L[order]*b[:,None,None]).sum(0)
def fitlock(job):
    name=stem(*job);d=read('sealed.json')[job[0]]
    qs=list(dict.fromkeys(x['q'] for x in d['train']))
    c=features(load(job),qs);X=np.stack(list(c.values()))
    init='init/'+name+'-seek48.npz'
    nodes,_,_,_=unpack(init);root=roots(nodes);gates=dict(zip(qs,activation(X,nodes)))
    samples={q:seednoise(job,'blind'+q,len(nodes)) for q in qs}
    for mode in ['unlocked','current','keep']:
        nodes,st,t,a=unpack(init);L=np.stack(list(map(levels,st)));n=len(nodes)
        # Per-node credit. No loss history or gold answers at test time.
        history={};log=[]
        def query(q):return score(gates[q],L,root,t,a,samples[q])
        for i,r in enumerate(d['train']):
            q=r['q'];order,b,z=query(q)
            if not order:continue
            if mode=='keep' and q in history:assert better(z,history[q][0],r,False)
            history[q]=(z.copy(),r)
            row=dict(i=i,y=response(z),loss=cost(z,r),accepted=False,steps=0,trace=False)
            log.append(row)
            if response(z)==r['a']:row['reason']='correct';continue
            old=L[order].copy();tmp=[copy.deepcopy(st[j]) for j in order]
            grad0=grad(z,r)
            for count in range(1,13):
                for j,x,amp in zip(order,tmp,b):
                    x.step((grad0*amp).flatten().astype('f'));L[j]=levels(x)
                if not np.array_equal(old,L[order]):break
            row['steps']=count
            def ok():
                now=query(q)[2]
                if not better(now,z,r):return 'current'
                if mode=='keep':
                    for other,(last,rr) in history.items():
                        if q!=other and not better(query(other)[2],last,rr,False):return 'prior'
                return ''
            reason=ok() if mode!='unlocked' else ''
            if reason:
                L[order]=old;row['reason']=reason;continue
            for j,x in zip(order,tmp):st[j]=x
            row['accepted']=True
            # Keep only helpful paths. Allow the trace to change routing only after validation.
            prior=t.copy();before=query(q)[2]
            if mode!='unlocked':
                for j,amp,oldj in zip(order,b,old):
                    if better(z+amp*(L[j]-oldj),z,r):
                        t[j]=min(6,t[j]+1)
                if ok() or not better(query(q)[2],before,r,False):t[:]=prior
                row['trace']=bool(np.any(t!=prior))
            now=query(q)[2]
            row.update(after=response(now),newloss=cost(now,r),reason='commit')
            if mode!='unlocked':assert better(now,z,r)
            history[q]=(now.copy(),r)
            if mode=='keep':
                for other,(_,rr) in history.items():history[other]=(query(other)[2].copy(),rr)
        if mode=='keep':
            for q,(last,r) in history.items():assert better(query(q)[2],last,r,False)
        name2='locks/'+name+'-'+mode
        snapshot(name2+'.npz',nodes,st,t,a)
        save(name2+'.json',dict(log=log,end={q:response(query(q)[2]) for q in history}))
    return name
def replaylock(job):
    name=stem(*job);d=read('sealed.json')[job[0]];base=read('fallback/'+name+'.json')
    qs=list(dict.fromkeys(x['q'] for x in d['train']))
    m=load(job);tr=features(m,qs)
    sets=dict(**d['test'],practice=list({x['q']:x for x in d['train'] if x['j']!=None}.values()))
    te=features(m,list(base));c={**tr,**te};result={}
    for mode in ['unlocked','current','keep']:
        p='locks/'+name+'-'+mode
        nodes,st,t,a=unpack(p+'.npz');L=np.stack(list(map(levels,st)));root=roots(nodes)
        def predict_batch(feat):
            out={}
            for q,g in zip(feat,activation(np.stack(list(feat.values())),nodes)):
                _,_,z=score(g,L,root,t,a,seednoise(job,'blind'+q,len(nodes)))
                out[q]=response(z) if z is not None else (base[q] if q in base else single(m,q))
            return out
        y=predict_batch(tr)
        assert all(y[q]==v for q,v in read(p+'.json')['end'].items())
        y.update(predict_batch(te))
        result[mode]={k:[dict(y=y[x['q']]) for x in rows] for k,rows in sets.items()}
        assert all(y[x['q']]==base[x['q']] for x in sets['old'])
    save('locks/'+name+'-scores.json',result)
    return name
if __name__=='__main__':
    with ProcessPoolExecutor(7) as pool:
        for x in pool.map(replaylock if 'reload' in sys.argv else fitlock,jobs):print(x,flush=True)
