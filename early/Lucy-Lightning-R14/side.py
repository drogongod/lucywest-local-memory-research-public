from progress import *
def matrices(feat):
    return unit(np.stack([digit(x).flatten().astype('f') for x in feat.values()]))
def start(job):
    name=stem(*job);d=read('sealed.json')[job[0]]
    train=list(dict.fromkeys(x['q'] for x in d['train']))
    m=load(job);c=features(m,train)
    ns,st,t,a=unpack('locks/'+name+'-keep.npz')
    L=np.stack(list(map(levels,st)));root=roots(ns)
    def signals(feat):
        out={}
        for q,g in zip(feat,activation(np.stack(list(feat.values())),ns)):
            out[q]=score(g,L,root,t,a,seednoise(job,'blind'+q,len(ns)))[2]
        return out
    return name,d,m,c,signals
def fit_side(job):
    name,d,m,c,signals=start(job)
    base=signals(c);X=matrices(c)
    sim=np.einsum('ik,jk->ij',X,X)
    np.fill_diagonal(sim,-1)
    cuts=np.ceil((sim.max(1)+.00001)*100000).astype('i4')
    cases=read('locks/'+name+'-keep.json')['log']
    qs=list(c);states={};log=[]
    for event in cases:
        if event['reason']!='prior':continue
        r=d['train'][event['i']];q=r['q'];idx=qs.index(q)
        if cuts[idx]>=99999:continue
        st=states.get(idx,Carry(np.zeros(1536,'i1'),1))
        z=base[q]+levels(st)
        if response(z)==r['a']:continue
        temp=copy.deepcopy(st)
        temp.step(grad(z,r).flatten().astype('f'))
        new=base[q]+levels(temp)
        yes=better(new,z,r)
        if yes:states[idx]=temp
        log.append(dict(i=event['i'],commit=yes,before=response(z),after=response(new),old=cost(z,r),new=cost(new,r)))
    payload=dict(keys=np.stack([digit(c[qs[i]]).flatten() for i in states]),cuts=cuts[list(states)])
    for i,st in enumerate(states.values()):payload.update({f'{i}_{k}':v for k,v in st.export().items()})
    with open('side/'+name+'.npz','xb') as f:np.savez_compressed(f,**payload)
    save('side/'+name+'.json',dict(log=log,count=len(states)))
    return name
def replay_side(job):
    name,d,m,c,signals=start(job)
    fallback=read('fallback/'+name+'.json')
    y=read('locks/'+name+'-scores.json')['keep']
    with np.load('side/'+name+'.npz',allow_pickle=False) as p:
        keys=unit(p['keys'].astype('f'));cuts=p['cuts']/100000
        states=[Carry.restore({k:p[f'{i}_{k}'] for k in (*Carry.fields,'steps','divisor')},1536) for i in range(len(keys))]
    sets=dict(**d['test'],practice=list({x['q']:x for x in d['train'] if x['j']!=None}.values()))
    def resolve(feat):
        src=signals(feat);out={}
        for q,v in zip(feat,matrices(feat)):
            j=np.flatnonzero((keys*v).sum(1)>cuts)
            if q in c:assert len(j)<=1
            zz=src[q]
            if zz is not None:
                for k in j:zz=zz+levels(states[k])
                value=response(zz)
            else:value=fallback[q] if q in fallback else single(m,q)
            out[q]=dict(y=value,routes=int(len(j)))
        return out
    result=resolve(c);result.update(resolve(features(m,list(fallback))))
    out={k:[result[x['q']] for x in rows] for k,rows in sets.items()}
    for k in ['old','practice']:
        for x,u,v in zip(sets[k],out[k],y[k]):assert v['y']!=x['a'] or u['y']==x['a']
    save('side/'+name+'-scores.json',out);return name
if __name__=='__main__':
    with ProcessPoolExecutor(7) as pool:
        for x in pool.map(replay_side if 'reload' in sys.argv else fit_side,jobs):print(x,flush=True)
