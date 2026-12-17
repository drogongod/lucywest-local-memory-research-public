from test_controls import *
def allscores(job):
    name=stem(*job);a=read(f'scores/{name}.json')
    for suffix in ['','1','48']:
        extra=read('scores/'+name+'-fork'+suffix+'.json')
        for mode,d in extra.items():
            a[mode+suffix]={k:r['out'] for k,r in d.items()}
    return a
def score(job):
    sets=datasets(job);pred=allscores(job)
    def hit(k,arm):
        return [i for i,x in enumerate(sets[k]) if x['a']==pred[arm][k][i]]
    old=set(hit('old','base'))
    for arm,d in pred.items():
        correct=set(hit('old',arm))
        kept=len(old&correct)
        reversal=decoys=singles=0;paircounts=[]
        for k in ['sameA','sameB','newA','newB']:
            idx=hit(k,arm)
            singles+=len(idx)
            pairs=sum(i in idx and i+1 in idx for i in range(0,18,2))
            reversal+=pairs;paircounts.append(pairs)
            decoys+=sum(y==x['neg'] for y,x in zip(d[k],sets[k]))
        yield arm,[kept,len(old-correct),len(correct-old),len(hit('practice',arm)),len(hit('ask',arm)),len(hit('free',arm)),singles,reversal,decoys,len(hit('null',arm)),sum(y==NONE for k in ['sameA','sameB','newA','newB'] for y in d[k]),*paircounts]
def report():
    ag={};table=[];nodes=[]
    for j in jobs:
        name=stem(*j)
        for arm,v in score(j):
            ag.setdefault((j[-1],arm),[]).append(v);table.append((name,arm,*v))
        for k in ['fixed1','fixed','random','seek','seek48']:
            rec=read('forks/'+name+'-'+k+'.json')
            events=rec['events'];depth=[]
            for x in events:depth.append(1 if x['parent']==-1 else depth[x['parent']]+1)
            suffix='48' if k=='seek48' else '1' if k=='fixed1' else ''
            d=read('scores/'+name+'-fork'+suffix+'.json')[k.rstrip('148')]
            routes=[b for key,x in d.items() if key.startswith(('same','new')) for b in x['routes']]
            nodes.append((name,k,len(events),sum(x['reason']=='stalled' for x in events),max(depth),rec['updates'],sum(x>0 for x in routes),sum(x>1 for x in routes),events[-1]['step']))
    print('## Exact reload results\n')
    print('Nine starts per engine. Kept and lost use the 73 previously correct Mamba statements or 77 GDN statements. Recovered means a previously failed statement now works. Practice /324, ask and free /81 each, swap singles /648, pairs /324, decoys /648, explicit abstention /162, false abstention /648. A and B are opposite clause orders, each /81 pairs.\n')
    def tab(header,rows):
        print('|'+header+'|');print('|---'*(1+header.count('|'))+'|')
        for r in rows:print('|'+'|'.join(map(str,r))+'|')
        print()
    h='|Arm|Kept|Lost|Recovered|Practice|Ask|Free|Singles|Pairs|Decoy|Null|False null|Same A|Same B|New A|New B'
    tab('Engine'+h,[(e,a,*np.sum(v,axis=0)) for (e,a),v in ag.items()])
    print('## Path statistics across both engines\n')
    tab('Mode|Paths|Stalls|Deepest|Node updates|Routed /1296|Multiple /1296|Median last growth step',[(m,sum(x[2] for x in g),sum(x[3] for x in g),max(x[4] for x in g),sum(x[5] for x in g),sum(x[6] for x in g),sum(x[7] for x in g),int(np.median([x[8] for x in g]))) for m in ['fixed1','fixed','random','seek','seek48'] for g in [[x for x in nodes if x[1]==m]]])
    print('## Paired wins, ties and losses of seek vs random across 18 starts\n')
    for idx,label in [(3,'practice'),(6,'singles'),(7,'reversals'),(9,'null')]:
        d=[x[idx]-y[idx] for e in ['mamba','gdn'] for x,y in zip(ag[e,'seek'],ag[e,'random'])]
        print('*',label,sum(x>0 for x in d),d.count(0),sum(x<0 for x in d))
    print('\n## Per start\n')
    tab('Run'+h,table)
    tab('Run|Mode|Paths|Stalls|Deepest|Updates|Routed|Multiple|Last growth step',nodes)
if __name__=='__main__':report()
