from report import *
def compare():
    print('## Post hoc random control at the 48-path limit\n')
    print('A correct quartet requires both requested facts in both clause orders for the same pair. Exact responses only.\n')
    print('|Engine|Mode|Paths|Updates|Kept|Practice|Ask|Free|Singles|Pairs|Decoys|Null|False null|Quartets /162|')
    print('|---'*14+'|')
    out={}
    for e in ['mamba','gdn']:
        for mode in ['seek48','random48']:
            vals=[]
            for job in jobs:
                if job[2]!=e:continue
                name=stem(*job)
                p=read(f'forks/{name}-{mode}.json')
                arm='fork48' if mode=='seek48' else 'random48'
                result=read(f'scores/{name}-{arm}.json')[mode[:-2]]
                start=read('scores/'+name+'.json')['base']
                sets=datasets(job)
                assert result['old']['out']==start['old']
                hits={k:[x['a']==y for x,y in zip(rows,result[k]['out'])] for k,rows in sets.items()}
                keys=['sameA','sameB','newA','newB']
                singles=sum(sum(hits[k]) for k in keys)
                rev=sum(all(hits[k][i:i+2]) for i in range(0,18,2) for k in keys)
                q=sum(all(hits[k+'A'][i:i+2]+hits[k+'B'][i:i+2]) for i in range(0,18,2) for k in ['same','new'])
                dec=sum(x['neg']==y for k in keys for x,y in zip(sets[k],result[k]['out']))
                vals.append([len(p['events']),p['updates'],*[sum(hits[k]) for k in ['old','practice','ask','free']],singles,rev,dec,sum(hits['null']),sum(y==NONE for k in keys for y in result[k]['out']),q])
            out[e,mode]=np.array(vals)
            print('|'+ '|'.join(map(str,[e,mode,*np.sum(vals,axis=0)]))+'|')
    print()
    d=np.vstack([out[e,'seek48']-out[e,'random48'] for e in ['mamba','gdn']])
    for i,label in [(3,'practice'),(4,'ask'),(5,'free'),(6,'singles'),(7,'reversals')]:
        print('* Seek vs random wins / ties / losses on',label,*(int(sum(t)) for t in [d[:,i]>0,d[:,i]==0,d[:,i]<0]))
if __name__=='__main__':compare()
