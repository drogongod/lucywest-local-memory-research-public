from control import *
def datasets(job):
    d=read('protocol.json')[job[0]]
    return dict(**d['test'],practice=list({r['q']:r for r in d['train'] if r['j']!=None}.values()))
def evaluate(job):
    name=stem(*job);sets=datasets(job);res={}
    qs=[x['q'] for rows in sets.values() for x in rows]
    for arm in ['base',*arms]:
        m=load(job,None if arm=='base' else f'controls/{name}-{arm}.npz')
        out=gen(m,qs);i=0
        res[arm]={}
        for k,rows in sets.items():
            ys=out[i:i+len(rows)];i+=len(rows)
            res[arm][k]=ys
            # Double check each exact reversal and abstention hit.
            if k.startswith(('same','new','null')):
                for row,y in zip(rows,ys):
                    if row['a']==y:assert single(m,row['q'])==y
        if arm=='base':assert res[arm]['old']==read('base/'+name+'.json')['selected']['out']
    save('scores/'+name+'.json',res)
    return name
if __name__=='__main__':
    with ProcessPoolExecutor(8) as p:
        for x in p.map(evaluate,jobs):print(x,flush=True)
