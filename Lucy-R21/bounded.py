from control import *
from test_controls import datasets
MODES=['fixed','random','seek']
CAP=24
def unit(x):return x/np.maximum(np.linalg.norm(x,axis=-1,keepdims=True),1e-8)
@torch.no_grad()
def features(m,qs):
    w=m.views();store={}
    for start in range(0,len(qs),12):
        batch=qs[start:start+12]
        n=max(len(q.encode()) for q in batch)
        x=torch.tensor([list(q.encode())+[0]*(n-len(q.encode())) for q in batch])
        h=m.brick.forward(w['emb'][x],w).numpy()
        for q,seq in zip(batch,h):
            seq=seq[:len(q.encode())]
            cut=q.encode().find(b'. ')
            a,b=(seq[:cut],seq[cut+2:]) if cut>0 else (seq,seq)
            def mean(v):return v.mean(0)
            u,v=mean(a),mean(b)
            # No topic lexicon. First/second clause and suffix representations.
            store[q]=unit(np.stack([mean(seq),u,v,u-v,mean(a[-6:]),mean(b[-6:]),seq[-1]]))
    return store
def digit(x):
    return np.clip(np.rint(x*12),-2,2).astype(np.int8)
def grad(logits,row):
    y=np.frombuffer(row['a'].encode(),dtype='u1')
    z=logits-logits.max(1,keepdims=True)
    g=np.exp(z);g/=g.sum(1,keepdims=True);g[np.arange(6),y]-=1
    if row['neg']:
        a,b=ord(row['a'][1]),ord(row['neg'][1])
        if logits[1,a]-logits[1,b]<1:g[1,b]+=1;g[1,a]-=1
    return g
def response(z):return bytes(z.argmax(1).astype('u1')).decode('latin1')
def activation(X,nodes):
    gate=np.zeros((len(X),len(nodes)),dtype=np.float32)
    for i,node in enumerate(nodes):
        v,p,t,key=node
        sim=(X[:,v,:]*unit(key.astype('f'))).sum(1)
        r=np.clip((sim-t/10000)/max(1-t/10000,1e-5),0,1)
        gate[:,i]=r if p<0 else r*(.75+.25*gate[:,p])
    return gate
def logits(g,states):
    if not len(states):return np.zeros((6,256),'f')
    weights=np.stack([s.level for s in states]).reshape(-1,6,256)
    return (weights*g[:,None,None]).sum(0)
def fit(data,cache,mode,s):
    rng=np.random.default_rng(s)
    rows=data['train'];uniq=list({x['q']:x for x in rows}.values())
    idx={x['q']:i for i,x in enumerate(uniq)}
    X=np.stack([cache[r['q']] for r in uniq])
    protected=np.array([r['i']!=None and r['j']==None for r in uniq])
    assert protected.sum()==9
    nodes=[];states=[];events=[];updates=0
    G=activation(X,nodes)
    prev={};past={};seen=set()
    for step,row in enumerate(rows,1):
        i=idx[row['q']]
        if protected[i]:
            assert not G[i].any()
            continue
        g=G[i];z=logits(g,states)
        err=grad(z,row)
        weak=not g.any() or response(z)!=row['a'] and (i in prev and np.linalg.norm(err)>=.95*prev[i])
        grow=(i not in seen) if mode=='fixed' else weak
        if grow and len(nodes)<CAP:
            # Prefer a parent with a strong input and compatible outgoing digits.
            if g.any():
                support=np.array([np.dot(st.level.astype('f'),-err.flatten()) for st in states])
                parent=int(np.argmax(g*(1+np.maximum(0,support))))
            else:parent=-1
            cand=[]
            others=[j for j in past if j!=i]
            agree=np.array([np.sum(err*past[j])/max(1e-7,np.linalg.norm(err)*np.linalg.norm(past[j])) for j in others])
            for v in range(X.shape[1]):
                key=digit(X[i,v])
                sim=(X[:,v,:]*unit(key.astype('f'))).sum(1)
                floor=max(0,int(np.ceil(sim[protected].max()*10000))+1)
                if sim[i]*10000<=floor+1:continue
                for frac in [0.,.55]:
                    t=int(floor+frac*(sim[i]*10000-floor))
                    node=(v,parent,t,key)
                    r=np.clip((sim-t/10000)/(1-t/10000),0,1)
                    if parent>=0:r*=.75+.25*G[:,parent]
                    score=float(r[i]+(r[others]@agree if others else 0))
                    cand.append((score,node))
            if cand:
                if mode=='seek':score,node=max(cand,key=lambda x:x[0])
                elif mode=='random':score,node=cand[rng.integers(len(cand))]
                else:
                    score,node=cand[0];node=(node[0],-1,node[2],node[3])
                nodes.append(node)
                states.append(Carry(np.zeros(6*256,'i1'),1))
                G=activation(X,nodes);g=G[i]
                assert not G[protected].any() and g[-1]>0
                events.append(dict(step=step,index=i,view=node[0],parent=node[1],threshold=node[2],score=score,options=len(cand),reason='scheduled' if mode=='fixed' else 'uncovered' if parent<0 else 'stalled'))
        for j in np.flatnonzero(g):
            states[j].step((err*g[j]).flatten().astype('f'));updates+=1
        seen.add(i);past[i]=err;prev[i]=float(np.linalg.norm(err))
    return nodes,states,events,updates
def predict(X,nodes,states):
    G=activation(X,nodes)
    return [(response(logits(g,states)) if g.any() else None,int((g>0).sum())) for g in G]
def trainfork(job):
    w,s,e=job;name=stem(*job)
    d=read('protocol.json')[w]
    qs=list(dict.fromkeys(x['q'] for x in d['train']))
    m=load(job)
    c=features(m,qs)
    for mode in MODES:
        nodes,states,events,n=fit(d,c,mode,s)
        payload={'nodes':np.array([node[:3] for node in nodes],dtype=np.int32),'keys':np.stack([node[3] for node in nodes])}
        for i,st in enumerate(states):payload.update({f'{i}_{k}':v for k,v in st.export().items()})
        path='forks/'+name+'-'+mode+str(CAP)
        with open(path+'.npz','xb') as f:np.savez_compressed(f,**payload)
        save(path+'.json',dict(events=events,updates=n,training=predict(np.stack(list(c.values())),nodes,states)))
    return name
def checkfork(job):
    w,s,e=job;name=stem(*job)
    sets=datasets(job)
    base=read('scores/'+name+'.json')['base']
    train=list(dict.fromkeys(x['q'] for x in read('protocol.json')[w]['train']))
    m=load(job);c=features(m,train)
    test=features(m,list(dict.fromkeys(x['q'] for rows in sets.values() for x in rows)))
    result={}
    for mode in MODES:
        path='forks/'+name+'-'+mode+str(CAP)
        record=read(path+'.json')
        with np.load(path+'.npz',allow_pickle=False) as p:
            nodes=[(*map(int,n),key) for n,key in zip(p['nodes'],p['keys'])]
            states=[Carry.restore({k:p[f'{i}_{k}'] for k in (*Carry.fields,'steps','divisor')},1536) for i in range(len(nodes))]
        assert [list(a) for a in predict(np.stack(list(c.values())),nodes,states)]==record['training']
        result[mode]={}
        for k,rows in sets.items():
            pred=predict(np.stack([test[x['q']] for x in rows]),nodes,states)
            result[mode][k]=dict(out=[a if a!=None else base[k][i] for i,(a,b) in enumerate(pred)],routes=[b for a,b in pred])
        assert result[mode]['old']['out']==base['old']
    save('scores/'+name+'-fork'+str(CAP)+'.json',result)
    return name
if __name__=='__main__':
    with ProcessPoolExecutor(6) as p:
        for a in p.map(checkfork if 'reload' in sys.argv else trainfork,jobs):print(a,flush=True)


