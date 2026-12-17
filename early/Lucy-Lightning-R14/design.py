from bounded import *
def design(w):
    t=topics[w];f=worlds[w]
    def row(q,i=None,j=None):return dict(q=q,i=i,j=j,a=f[i][1] if i!=None else NONE,neg=f[j][1] if j!=None else None)
    def pair(i,j,u,v,rev):
        parts=[u.format(t[i]),v.format(t[j])]
        return row(' '.join(parts[::-1] if rev else parts),i,j)
    old=[row(x[0],i) for i,x in enumerate(f)]
    train=[]
    for epoch in range(8):
        u,v=[('Give me the {}.','Ignore the {}.'),('Report the {}.','Skip the {}.')][epoch%2]
        for i in range(9):
            j=(i+1)%9
            train.extend([old[i],pair(i,j,u,v,epoch//2%2),pair(j,i,u,v,epoch//2%2)])
            if i%3==epoch%3:train.append(row(f'Ignore the {t[i]}. Skip the {t[j]}.'))
    test=dict(old=old,ask=[row(f'Can you specify the {x}?',i) for i,x in enumerate(t)],
        free=[row(x[3],i) for i,x in enumerate(f)],
        null=[row(f'Omit the {x}. Leave out the {t[(i+2)%9]}.') for i,x in enumerate(t)]+[row(f'I noted the {x}. I saw the {t[(i+1)%9]}.') for i,x in enumerate(t)])
    for mode,k in [('same',1),('new',2)]:
        for frame,(u,v) in enumerate([('Please provide the {}.','Omit the {}.'),('My question concerns the {}.','Leave out the {}.')]):
            test[mode+str(frame)]=[pair(a,b,u,v,rev) for i in range(9) for rev in (False,True) for a,b in [(i,(i+k)%9),((i+k)%9,i)]]
    seen={x['q'].lower() for x in train+read('protocol.json')[w]['train']}
    assert not seen.intersection(x['q'].lower() for k,rows in test.items() if k!='old' for x in rows)
    assert len(train)==240
    return dict(train=train,test=test)
def prep(job):
    tag=stem(*job);d=read('sealed.json')[job[0]]
    qs=list(dict.fromkeys(x['q'] for group in d['test'].values() for x in group))
    m=load(job);ys=gen(m,qs)
    assert ys[:9]==read('base/'+tag+'.json')['selected']['out']
    save(f'fallback/{tag}.json',dict(zip(qs,ys)))
    return tag
if __name__=='__main__':
    save('sealed.json',{w:design(w) for w in worlds})
    with ProcessPoolExecutor(6) as p:
        for x in p.map(prep,jobs):print(x,flush=True)
