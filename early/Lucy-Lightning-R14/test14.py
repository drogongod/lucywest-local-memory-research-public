from lightning import *
def check(job):
    name=stem(*job);d=read('sealed.json')[job[0]];fallback=read(f'fallback/{name}.json')
    sets=dict(**d['test'],practice=list({x['q']:x for x in d['train'] if x['j']!=None}.values()))
    qs=list(dict.fromkeys(x['q'] for rows in sets.values() for x in rows))
    m=load(job);X=np.stack(list(features(m,qs).values()))
    initial='init/'+name+'-seek48.npz'
    nodes,st,_,_=unpack(initial)
    root=roots(nodes);gates=dict(zip(qs,activation(X,nodes)))
    for q in qs:
        if q not in fallback and not gates[q].any():fallback[q]=single(m,q)
    out={}
    for arm in ['start',*ARMS,'erased','nogain']:
        base='full' if arm in ('erased','nogain') else arm
        p='runs/'+name+'-'+base
        ns,states,trace,gain=unpack(initial if arm=='start' else p+'.npz')
        assert all(f[:3]==k[:3] and np.array_equal(f[3],k[3]) for f,k in zip(nodes,ns))
        if arm!='start':
            logged=read(p+'.json')
            assert logged['trace']==trace.tolist() and logged['gain']==gain.tolist()
            assert sum(x.steps-y.steps for x,y in zip(states,st))==logged['updates']
        if arm=='erased':trace*=0
        if arm=='nogain':gain*=0
        L=np.stack(list(map(levels,states)));res={}
        for k,rows in sets.items():
            result=[]
            for i,r in enumerate(rows):
                q=r['q'];g=gates[q]
                if k=='old':assert not g.any()
                if arm=='start':
                    ys=[response(logits(g,states))] if g.any() else []
                    order=np.flatnonzero(g).tolist()
                else:
                    order,b,ys=path(g,L,root,trace,gain,base,seednoise(job,'blind'+q,len(ns)))
                y=ys[-1] if ys else fallback[q]
                result.append(dict(y=y,order=order,stabilized=stable(ys,r['a']) if arm!='start' and ys else None))
            res[k]=result
        assert [x['y'] for x in res['old']]==read('base/'+name+'.json')['selected']['out']
        out[arm]=res
    save('scores/'+name+'.json',out);return name
if __name__=='__main__':
    with ProcessPoolExecutor(7) as p:
        for x in p.map(check,jobs):print(x,flush=True)
