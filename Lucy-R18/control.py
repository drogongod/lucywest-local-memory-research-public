from shared import *
from carry import Carry
NONE=' NONE.'
arms=['frozen_full','frozen_margin','local_full','local_margin']
def sets(w):
    t=topics[w];f=worlds[w]
    def row(q,i=None,j=None):
        return dict(q=q,i=i,j=j,a=f[i][1] if i!=None else NONE,neg=f[j][1] if j!=None else None)
    orig=[row(x[0],i) for i,x in enumerate(f)]
    practice=[];test={};null=[]
    def swapped(k,u,v,reverse):
        rows=[]
        for i in range(9):
            j=(i+k)%9
            for x,y in [(i,j),(j,i)]:
                parts=[u.format(t[x]),v.format(t[y])]
                if reverse:parts.reverse()
                rows.append(row(' '.join(parts),x,y))
        return rows
    templates=[('Give me the {}.','Ignore the {}.',False),('Report the {}.','Skip the {}.',True)]
    # Reverse punctuation-independent role order as well as reversing targets.
    for epoch in range(8):
        a,b,rev=templates[epoch%2]
        swaps=swapped(1,a,b,rev)
        for i in range(9):
            practice.extend([orig[i],*swaps[2*i:2*i+2]])
            if i%3==epoch%3:practice.append(row(f'Ignore the {t[i]}. Skip the {t[(i+1)%9]}.'))
    assert len(practice)==240
    test['old']=orig
    test['ask']=[row(f'Could you identify the {x}?',i) for i,x in enumerate(t)]
    test['free']=[row(x[3],i) for i,x in enumerate(f)]
    test['sameA']=swapped(1,'I need the {}.','Disregard the {}.',False)
    test['sameB']=swapped(1,'I need the {}.','Disregard the {}.',True)
    test['newA']=swapped(2,'Tell us the {}.','Set aside the {}.',False)
    test['newB']=swapped(2,'Tell us the {}.','Set aside the {}.',True)
    test['null']=[row(f'Disregard the {x}. Set aside the {t[(i+2)%9]}.') for i,x in enumerate(t)]+[row(f'I saw the {x}. I remember the {t[(i+1)%9]}.') for i,x in enumerate(t)]
    seen={x['q'].lower() for x in practice}
    assert not seen.intersection(x['q'].lower() for k,rows in test.items() if k!='old' for x in rows)
    return dict(train=practice,test=test)
def split(m):
    return sum(math.prod(v[0]) for v in list(m.spec.values())[:-2])
def tail(m,n):
    st=m.state
    h=Carry(st.level[n:].copy(),st.divisor)
    for k in Carry.fields:setattr(h,k,getattr(st,k)[n:].copy())
    h.steps=st.steps
    return h
def update(m,x,h,margin):
    ids=torch.tensor([list((x['q']+x['a']).encode())])
    ws=m.views(True)
    target=ids[:,1:].flatten()
    feat=m.brick.forward(F.embedding(ids[:,:-1],ws['emb']),ws).reshape(-1,128)
    z=F.linear(feat.detach(),ws['head'],ws['bias'])
    if margin:
        loss=F.cross_entropy(z[-6:],target[-6:])
        if x['neg']:
            a,b=x['a'],x['neg']
            u=next(i for i in range(6) if a[i]!=b[i])
            assert u==1 and target[-6+u]==ord(a[u])
            loss=loss+F.relu(1+z[-6+u,ord(b[u])]-z[-6+u,ord(a[u])])/6
    else:loss=F.cross_entropy(z,target,reduction='none').mean()
    head=torch.autograd.grad(loss,(ws['head'],ws['bias']))
    if h is None:
        local=F.cross_entropy(F.linear(feat,torch.from_numpy(m.codes).float()/math.sqrt(128)),target)
        core=torch.autograd.grad(local,tuple(ws.values())[:-2])
        m.state.step(torch.cat([g.flatten() for g in core+head]).numpy())
    else:
        h.step(torch.cat([g.flatten() for g in head]).numpy())
        m.state.level[-h.level.size:]=h.level
def control(job):
    name=stem(*job);d=read('protocol.json')[job[0]]
    start=load(job);n=split(start)
    for arm in arms:
        m=load(job);frozen=arm.startswith('frozen')
        h=tail(m,n) if frozen else None
        for x in d['train']:update(m,x,h,arm.endswith('margin'))
        if frozen:
            for k in Carry.fields:
                getattr(m.state,k)[n:]=getattr(h,k)
                assert np.array_equal(getattr(start.state,k)[:n],getattr(m.state,k)[:n])
            m.state.steps=h.steps
        elif arm=='local_full':ref=m.state
        else:
            for k in Carry.fields:assert np.array_equal(getattr(ref,k)[:n],getattr(m.state,k)[:n])
        assert m.state.steps==start.state.steps+240
        with open(f'controls/{name}-{arm}.npz','xb') as f:np.savez_compressed(f,**m.export_state())
    return name
if __name__=='__main__':
    assert not torch.cuda.is_initialized()
    if 'seal' in sys.argv:save('protocol.json',{w:sets(w) for w in worlds})
    else:
        with ProcessPoolExecutor(8) as p:
            for x in p.map(control,jobs):print(x,flush=True)
