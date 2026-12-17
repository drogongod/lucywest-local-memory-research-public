import ctypes,os
if os.name=='nt':
    assert ctypes.windll.kernel32.SetPriorityClass(ctypes.c_void_p(-1),0x4000)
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
    return name,rows,sets,run,addtests,features(model,reg),feats,model

def challenge(job):
    name,rows,sets,run,addtests,c,feats,m=prepare(job)
    plan=read('plans/'+name+'.json')
    # First candidate by ID with one known exact dependency and no other observable string regression.
    target=next(x for x in plan['candidates'] if len(x['lost'])==1 and x['unsafe']==x['lost'])
    j=target['j'];idx=target['lost'][0];r=rows[idx];q=r['q']
    A=run(q)[3];B=run(q,j)[3]
    assert response(A)==r['a'] and response(B)!=r['a']
    X=matrices(c);sim=(X*X[idx]).sum(1)
    cut=int(np.ceil((np.delete(sim,idx).max()+.00001)*100000))
    assert np.flatnonzero(sim>cut/100000).tolist()==[idx]
    st=Carry(np.zeros(1536,'i1'),1)
    history=[];secure=False
    for k in range(1,13):
        cur=levels(st)
        st.step(((grad(A+cur,r)+grad(B+cur,r))*.5).flatten().astype('f'))
        a=A+levels(st);b=B+levels(st)
        secure=bool(better(a,A,r) and better(b,A,r,False) and response(a)==response(b)==r['a'])
        history.append([response(a),response(b),cost(a,r),cost(b,r)])
        if secure:break
    with open('reserve/'+name+'.npz','xb') as f:
        np.savez_compressed(f,key=digit(c[q]).flatten(),cut=cut,**st.export())
    save('reserve/'+name+'.json',dict(target=j,idx=idx,history=history,original=cost(A,r),secure=secure))
    return name,secure
def validate(job):
    name,rows,sets,run,addtests,c,feats,m=prepare(job)
    p=read('reserve/'+name+'.json');j=p['target'];idx=p['idx']
    with np.load('reserve/'+name+'.npz',allow_pickle=False) as f:
        st=Carry.restore(f,1536);key=unit(f['key'].astype('f'));cut=float(f['cut'])/100000
    inc=levels(st)
    def gate(X):return dict(zip(X,(matrices(X)*key).sum(1)>cut))
    act=gate(c)
    def evaluate(x):
        q=x['q'];a=run(q);b=run(q,j)
        def add(h):
            if act[q] and h[3] is not None:return response(h[3]+inc)
            return h[5]
        return [a[5],b[5],add(a),add(b)]
    known=[evaluate(x) for x in rows]
    assert [k for k,(a,b,_,_) in enumerate(known) if a==rows[k]['a'] and a!=b]==[idx]
    if p['secure']:
        assert all(a!=x['a'] or a==c1==d for x,(a,b,c1,d) in zip(rows,known))
        assert all(not act[x['q']] for i,x in enumerate(rows) if i!=idx)
    addtests()
    qs=list(dict.fromkeys(x['q'] for rs in sets.values() for x in rs))
    act.update(gate(features(m,qs)))
    out={k:[evaluate(x) for x in rs] for k,rs in sets.items()}
    for x in out['old']:assert len(set(x))==1
    save('reserve/'+name+'-check.json',dict(registered=known,test=out,active=sum(int(act[q]) for q in qs)))
    return name
if __name__=='__main__':
    for job in jobs:print((validate if 'test' in sys.argv else challenge)(job),flush=True)
