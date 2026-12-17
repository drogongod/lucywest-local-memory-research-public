from lesson import *
def score(job):
    w,s,e=job
    name=stem(*job);r='results/'+name
    log=read(r+'.json');d=read(f'lessons/{w}-{s}.json')
    sets=dict(old=d['orig'],practice=d['ask']+d['swap'],**read('sealed.json')[w])
    qs=[x['q'] for rows in sets.values() for x in rows]
    assert len(set(qs))==len(qs)==81
    assert not {q.lower() for q in qs[:36]} & {q.lower() for q in qs[36:]}
    def evaluate(path,ref):
        m=load(job,path)
        vals=gen(m,qs)
        assert vals[:36]==ref['out']
        assert int(m.state.steps)==int(read('base/'+name+'.json')['selected']['step'])+ref['step']
        result={'step':ref['step'],'sets':{}}
        start=0
        for k,rows in sets.items():
            ys=vals[start:start+len(rows)];start+=len(rows)
            hits=[i for i,(x,y) in enumerate(zip(rows,ys)) if x['a']==y]
            decoys=[i for i,(x,y) in enumerate(zip(rows,ys)) if x['decoy']==y]
            result['sets'][k]=dict(hits=hits,decoys=decoys,out=ys)
            # Scalar replay of all old answers and every held-out success.
            if k!='practice':
                for i in range(len(rows)) if k=='old' else sorted({0,*hits}):
                    assert single(m,rows[i]['q'])==ys[i],(name,path,k,i)
        return result
    b=evaluate(None,log['base']);out={'base':b}
    assert b['sets']['prior']['out']==read('base/'+name+'.json')['questions']['out']
    for arm in ['teacher','challenge']:
        a=log[arm];step=a['guard']
        final=evaluate(r+'-'+arm+'.npz',a['history'][-1])
        out[arm]=final
        g=b if not step else final if step==360 else evaluate(r+'-'+arm+'-guard.npz',a['history'][step//90-1])
        assert set(b['sets']['old']['hits'])<=set(g['sets']['old']['hits'])
        out[arm+'_guard']=g
    save('scores/'+name+'.json',out)
    return name,'OK'
if __name__=='__main__':
    Path('scores').mkdir()
    with ProcessPoolExecutor(8) as pool:
        for result in pool.map(score,jobs):print(*result,flush=True)

