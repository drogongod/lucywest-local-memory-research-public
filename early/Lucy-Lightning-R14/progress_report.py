from report import *
from collections import Counter
ag=defaultdict(list);tot=defaultdict(Counter)
for job in jobs:
    tag=stem(*job);d=read('sealed.json')[job[0]]
    sets=dict(**d['test'],practice=list({x['q']:x for x in d['train'] if x['j']!=None}.values()))
    for mode,r in read('locks/'+tag+'-scores.json').items():
        v=measure(sets,r)
        for k in ['both',job[2]]:ag[k,mode].append(v)
        seen=set();final=set();hits=set()
        events=read('locks/'+tag+'-'+mode+'.json')
        for x in events['log']:
            row=d['train'][x['i']];q=row['q'];ans=row['a']
            if row['j']!=None:
                seen.add(q)
                if ans==x['y'] or ans==x.get('after'):hits.add(q)
                if events['end'][q]==ans:final.add(q)
            t=tot[mode];t[x['reason']]+=1;t['traces']+=int(x['trace']);t['attempts']+=x['steps']
            if x['accepted']:
                t['invisible']+=int(x['y']==x['after'] and x['loss']>x['newloss']+1e-5)
                t['hurt']+=int(x['newloss']>x['loss']+1e-5)
                t['advance']+=int(prefix(x['after'],ans)>prefix(x['y'],ans))
        t.update(dict(ever=len(hits),lost=len(hits-final),later=len(final-hits),seen=len(seen)))
print('## Keep the progress, exact reload results\n')
tab('Engine|Policy|Old|Practice|Ask|Free|Swaps|Pairs A|Pairs B|Quartets|Decoy|Null|False null',[(e,m,*np.sum(v,axis=0)) for (e,m),v in ag.items()])
for m,t in tot.items():print('*',m,dict(t))
for m in ['unlocked','current']:
    delta=np.array(ag['both','keep'])-np.array(ag['both',m])
    for i,l in [(1,'practice'),(4,'swaps')]:print('* keep vs',m,l,'wins ties losses',sum(delta[:,i]>0),sum(delta[:,i]==0),sum(delta[:,i]<0))
