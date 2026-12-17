from bounded import *
ARMS=['top','noise','vote','cross','clear','still','full']
HOPS=6
def unpack(path):
    with np.load(path,allow_pickle=False) as p:
        nodes=[(*map(int,n),key) for n,key in zip(p['nodes'],p['keys'])]
        states=[Carry.restore({k:p[f'{i}_{k}'] for k in (*Carry.fields,'steps','divisor')},1536) for i in range(len(nodes))]
        trace=p['trace'] if 'trace' in p else np.zeros(len(nodes),'i2')
        gain=p['gain'] if 'gain' in p else np.zeros(len(nodes),'i2')
    return nodes,states,trace,gain
def snapshot(path,nodes,states,trace,gain):
    payload=dict(nodes=np.array([node[:3] for node in nodes],dtype=np.int32),keys=np.stack([node[3] for node in nodes]),trace=trace,gain=gain)
    for i,st in enumerate(states):payload.update({f'{i}_{k}':v for k,v in st.export().items()})
    with open(path,'xb') as f:np.savez_compressed(f,**payload)
def roots(nodes):
    root=[]
    for i,(v,p,t,key) in enumerate(nodes):root.append(i if p<0 else root[p])
    return np.array(root)
def prefix(y,a):
    # exclude automatic leading space and period
    return next((k for k in range(4) if y[1+k]!=a[1+k]),4)
def cost(z,r):
    ids=np.frombuffer(r['a'].encode(),dtype='u1')
    val=(np.logaddexp.reduce(z,axis=1)-z[np.arange(6),ids]).sum()
    if r['neg']:val+=max(0,1+z[1,ord(r['neg'][1])]-z[1,ids[1]])
    return float(val)
def levels(st):return st.level.reshape(6,256).astype('f')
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
        order.append(j);mass.append(float(potential[j]))
    weights=np.array(mass,'f')
    weights*=np.sort(g)[-n:].sum()/weights.sum()
    ys=[]
    for j,b in zip(order,weights):
        z+=b*L[j];ys.append(response(z))
    return order,weights,ys
def seednoise(job,tag,n):
    raw=hashlib.sha256((stem(*job)+'|'+tag).encode()).digest()
    return np.random.default_rng(int.from_bytes(raw[:8],'little')).gumbel(size=(HOPS,n))
def stable(ys,a):
    return next((i+1 for i in range(len(ys)) if all(y==a for y in ys[i:])),HOPS+1)
def train(job):
    name=stem(*job);d=read('sealed.json')[job[0]]
    qs=list(dict.fromkeys(x['q'] for x in d['train']))
    c=features(load(job),qs);X=np.stack(list(c.values()))
    init='init/'+name+'-seek48.npz'
    nodes,_,_,_=unpack(init);root=roots(nodes);gates=dict(zip(qs,activation(X,nodes)))
    noise=[seednoise(job,str(i),len(nodes)) for i in range(240)]
    expected=None
    for arm in ARMS:
        nodes,states,trace,gain=unpack(init);L=np.stack(list(map(levels,states)))
        rows=[];nupdate=0;energy=0.;lastfail={}
        for step,r in enumerate(d['train']):
            q=r['q'];g=gates[q]
            if r['i']!=None and r['j']==None:
                assert not g.any();continue
            order,b,ys=path(g,L,root,trace,gain,arm,noise[step])
            if not order:
                rows.append(dict(step=step,empty=True));continue
            trial=dict(step=step,out=ys[-1],route=order,weights=b.tolist(),prefix=prefix(ys[-1],r['a']),hit=ys[-1]==r['a'],hops=stable(ys,r['a']))
            if arm=='full' and lastfail.get(q):
                _,_,alt=path(g,L,root,trace*0,gain,arm,noise[step])
                trial.update(cold=alt[-1],coldhit=alt[-1]==r['a'],coldprefix=prefix(alt[-1],r['a']),coldhops=stable(alt,r['a']))
            lastfail[q]=not trial['hit']
            z=(L[order]*b[:,None,None]).sum(0)
            err=grad(z,r);before=cost(z,r);change=[]
            if step%30==1:
                gain-=np.sign(gain).astype('i2')
                trace-=np.sign(trace).astype('i2')
            for j,amp in zip(order,b):
                states[j].step((err*amp).flatten().astype('f'))
                new=levels(states[j])
                diff=before-cost(z+amp*(new-L[j]),r)
                change.append(diff)
                # Performance feedback affects only later visits.
                gain[j]=np.clip(gain[j]+(1 if diff>1e-5 else -1 if diff< -1e-5 else 0),-12,12)
                L[j]=new
            if not trial['hit'] and arm in ('full','still'):
                # Even a failed path retains one unit. Prefix advances leave more.
                prev=0
                for j,y in zip(order,ys):
                    p=prefix(y,r['a'])
                    trace[j]=min(24,trace[j]+1+int(p>prev))
                    prev=p
            trial['changes']=change;rows.append(trial)
            nupdate+=len(order);energy+=float(b.sum())
        if expected is None:expected=nupdate,energy
        assert expected[0]==nupdate and abs(expected[1]-energy)<.002
        target=f'runs/{name}-{arm}'
        snapshot(target+'.npz',nodes,states,trace,gain)
        save(target+'.json',dict(rows=rows,updates=nupdate,energy=energy,trace=trace.tolist(),gain=gain.tolist(),roots=len(set(root))))
    return name,nupdate,round(energy,2)
if __name__=='__main__':
    assert not torch.cuda.is_initialized()
    with ProcessPoolExecutor(7) as p:
        for x in p.map(train,jobs):print(x,flush=True)
