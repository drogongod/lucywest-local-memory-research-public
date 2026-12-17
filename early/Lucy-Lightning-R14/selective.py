from lightning import *
def path(g,L,root,trace,gain,arm,noise):
    # Identical eligible nodes, random draws and total gate mass across arms.
    n=min(HOPS,int(np.count_nonzero(g)))
    if not n:return [],np.array([]),[]
    base=g.copy()
    hard=arm in ('full','clear','still')
    if arm in ('full','still'):base*=1+trace/12
    if arm in ('full','clear'):base*=np.exp(gain/10)
    order=[];mass=[];seen=set();z=np.zeros((6,256),'f')
    votes=np.zeros(len(g),'f')
    signatures=L[:,1:5].argmax(-1)
    for h in range(n):
        boost=np.ones_like(g)
        if h and arm not in ('top','noise'):
            # +/- votes on the four variable bytes, discount shared descent.
            last=order[-1];a=signatures[last]
            vote=np.clip((signatures==a).sum(1)-1,-2,2)
            if hard:
                if root[last] in seen:vote=vote*0
                seen.add(root[last])
            votes+=vote
            boost=np.exp(.20*np.clip(votes,-5,5))
            if arm!='vote':
                boost*=1+.40*(votes>=2)*(1 if not hard else (len(seen)>=2))
        potential=base*boost
        potential[order]=0
        if arm=='top':j=int(np.argmax(potential))
        else:
            # Gumbel-max samples proportional to potential squared.
            j=int(np.argmax(np.where(potential>0,2*np.log(np.maximum(potential,1e-30))+noise[h],-np.inf)))
        assert potential[j]>0
        order.append(j);mass.append(float(g[j]))
    weights=np.array(mass,'f')
    weights*=np.sort(g)[-n:].sum()/weights.sum()
    ys=[]
    for j,b in zip(order,weights):
        z+=b*L[j];ys.append(response(z))
    return order,weights,ys

def recall(X,bank,kind,n):
    if not bank or kind=='off':return np.zeros(n,'f'),np.zeros(n,'f')
    q=digit(X).flatten().astype('f')
    keys=np.stack([x[0] for x in bank]).astype('f')
    sim=(unit(keys)*unit(q)).sum(1)
    # Nearby signatures only. Store no prompt, label or answer.
    weights=np.clip((sim-.75)*4,0,1)**2 if kind=='local' else np.ones_like(sim)
    idx=np.argsort(-weights,kind='stable')[:6] if kind=='local' else np.arange(len(bank))
    c=np.stack([bank[i][1] for i in idx])
    score=(c*weights[idx,None,None]).sum(0)
    return np.clip(score[0],0,12),np.clip(score[1],-6,6)
def fit(job):
    name=stem(*job);d=read('sealed.json')[job[0]]
    qs=list(dict.fromkeys(x['q'] for x in d['train']))
    c=features(load(job),qs);X=np.stack(list(c.values()))
    init='init/'+name+'-seek48.npz'
    nodes,_,_,_=unpack(init);root=roots(nodes);gates=dict(zip(qs,activation(X,nodes)))
    noise=[seednoise(job,str(i),len(nodes)) for i in range(240)]
    for kind in ['off','global','local']:
        nodes,st,_,_=unpack(init);L=np.stack(list(map(levels,st)));n=len(nodes)
        bank=[];log=[];last={};steps=0
        for i,r in enumerate(d['train']):
            q=r['q'];g=gates[q]
            if not g.any():continue
            t,a=recall(c[q],bank,kind,n)
            order,b,ys=path(g,L,root,t,a,'full',noise[i])
            steps+=len(order)
            hit=ys[-1]==r['a']
            if last.get(q) and r['j']!=None:
                _,_,alt=path(g,L,root,t*0,a*0,'full',noise[i])
                log.append([i,ys[-1],alt[-1],prefix(ys[-1],r['a']),prefix(alt[-1],r['a'])])
            last[q]=not hit
            z=(L[order]*b[:,None,None]).sum(0)
            err=grad(z,r);before=cost(z,r);charge=np.zeros((2,n),'i1');prev=0
            for j,amp,y in zip(order,b,ys):
                st[j].step((err*amp).flatten().astype('f'))
                new=levels(st[j]);diff=before-cost(z+amp*(new-L[j]),r)
                charge[1,j]=2 if diff>1e-5 else -2 if diff< -1e-5 else 0
                p=prefix(y,r['a'])
                if not hit:charge[0,j]=1+int(p>prev)
                prev=p;L[j]=new
            bank.insert(0,(digit(c[q]).flatten(),charge))
        assert steps==read('runs/'+name+'-full.json')['updates']
        p='follow/'+name+'-'+kind
        snapshot(p+'.npz',nodes,st,t,a)
        np.savez_compressed(p+'-bank.npz',keys=np.stack([x[0] for x in bank]),charges=np.stack([x[1] for x in bank]))
        save(p+'.json',log)
    return name
def reload(job):
    name=stem(*job);sets=read('sealed.json')[job[0]]['test']
    base=read('fallback/'+name+'.json')
    qs=list(dict.fromkeys(x['q'] for rows in sets.values() for x in rows))
    c=features(load(job),qs);res={}
    for kind in ['off','global','local','local_erased']:
        p='follow/'+name+'-'+kind.split('_')[0]
        nodes,st,_,_=unpack(p+'.npz');root=roots(nodes);L=np.stack(list(map(levels,st)))
        with np.load(p+'-bank.npz',allow_pickle=False) as f:bank=list(zip(f['keys'],f['charges']))
        gates=dict(zip(qs,activation(np.stack(list(c.values())),nodes)))
        out={}
        for q in qs:
            g=gates[q];t,a=recall(c[q],bank,'off' if kind=='local_erased' else kind,len(nodes))
            order,b,ys=path(g,L,root,t,a,'full',seednoise(job,'blind'+q,len(nodes)))
            out[q]=ys[-1] if ys else base[q]
        res[kind]={k:[dict(y=out[x['q']]) for x in rows] for k,rows in sets.items()}
        assert all(out[x['q']]==base[x['q']] for x in sets['old'])
    save('follow/'+name+'-scores.json',res);return name
if __name__=='__main__':
    with ProcessPoolExecutor(7) as pool:
        for x in pool.map(reload if 'reload' in sys.argv else fit,jobs):print(x,flush=True)

