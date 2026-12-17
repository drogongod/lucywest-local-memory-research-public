from side import *
def check(job):
    name,d,m,c,signals=start(job)
    y=signals(c);qs=list(c);X=matrices(c)
    log=read('side/'+name+'.json')['log']
    seq=[d['train'][e['i']] for e in log if e['commit']]
    assert len({r['q'] for r in seq})==len(seq)
    with np.load('side/'+name+'.npz',allow_pickle=False) as p:
        keys=unit(p['keys'].astype('f'));cuts=p['cuts']/100000
        archived=[Carry.restore({k:p[f'{i}_{k}'] for k in (*Carry.fields,'steps','divisor')},1536) for i in range(len(keys))]
    mask=np.einsum('ik,jk->ij',X,keys)>cuts
    assert np.array_equal(np.where(mask.T)[1],[qs.index(x['q']) for x in seq]) and mask.sum()==len(keys)
    scoped={};stats=np.zeros(9,dtype=int)
    def statehash(st):
        return hashlib.sha256(b''.join(v.tobytes() for v in st.export().values())).hexdigest()
    ids={r['q']:i for i,r in enumerate(seq)}
    for e in log:
        r=d['train'][e['i']];q=r['q']
        before={k:(u['credit'],statehash(u['state'])) for k,u in scoped.items()}
        st=scoped[q]['state'] if q in scoped else Carry(np.zeros(1536,'i1'),1)
        z=y[q]+levels(st);trial=copy.deepcopy(st)
        trial.step(grad(z,r).flatten().astype('f'));candidate=y[q]+levels(trial)
        assert better(candidate,z,r)==e['commit'] and response(z)==e['before']
        if e['commit']:
            assert statehash(archived[ids[q]])==statehash(trial)
            scoped[q]=dict(state=trial,credit=cost(z,r)-cost(candidate,r),answer=response(candidate),row=r)
        stats[0]+=1;stats[1]+=int(not e['commit'])
        for k,(credit,h) in before.items():
            if k==q:continue
            other=scoped[k];prev=other['row']
            assert h==statehash(other['state']) and credit==other['credit']
            active=np.flatnonzero(mask[qs.index(k)])
            assert len(active)==1 and int(active[0])==ids[k]
            ans=response(y[k]+levels(archived[int(active[0])]))
            assert ans==other['answer']
            stats[2]+=1;stats[3]+=int(ans==prev['a'])
            if {prev['i'],prev['j']}.isdisjoint({r['i'],r['j']}) and prev['i']!=None and r['i']!=None:
                stats[4]+=1;stats[5]+=int(ans==prev['a'])
                stats[6]+=int(ans==prev['a'] and not e['commit'])
                stats[7]+=int(ans==prev['a'] and e['commit'] and e['after']!=r['a'])
                stats[8]+=int(ans==prev['a'] and e['commit'])
    save('credit/'+name+'.json',dict(stats=stats.tolist(),credits=[dict(scope=k,credit=u['credit'],state=statehash(u['state']),out=u['answer']) for k,u in scoped.items()]))
    return stats
if __name__=='__main__':
    with ProcessPoolExecutor(7) as pool:tot=np.sum(list(pool.map(check,jobs)),axis=0)
    for k,n in zip(['Attempts','Rejected trials','Other scope comparisons','Earlier exact answers','Disjoint topic comparisons','Disjoint earlier exact','Disjoint earlier exact on rejection','Disjoint earlier exact on partial gain','Disjoint earlier exact on any gain'],tot):print(k,int(n))
    print('All earlier scope credit, state hashes and outputs unchanged.')

