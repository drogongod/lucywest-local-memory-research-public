from lightning import *
from collections import defaultdict
def tab(h,rs):
    print('|'+h+'|');print('|---'*(h.count('|')+1)+'|')
    for r in rs:print('|'+'|'.join(map(str,r))+'|')
    print()
def measure(sets,res):
    def hit(k):return [x['a']==y['y'] for x,y in zip(sets[k],res[k])]
    keys=['same0','same1','new0','new1']
    v=[sum(hit(k)) for k in ['old','practice','ask','free']]
    hs=np.array([hit(k) for k in keys]).reshape(4,9,2,2)
    pairs=hs.all(3);q=pairs.all(2)
    neg=sum(x['neg']==y['y'] for k in keys for x,y in zip(sets[k],res[k]))
    return v+[int(hs.sum()),int(pairs[:,:,0].sum()),int(pairs[:,:,1].sum()),int(q.sum()),neg,sum(hit('null')),sum(y['y']==NONE for k in keys for y in res[k])]
def summarize():
    total=defaultdict(list);logs=defaultdict(list);retry=[];cmp=defaultdict(list)
    for j in jobs:
        name=stem(*j);d=read('sealed.json')[j[0]]
        sets=dict(**d['test'],practice=list({x['q']:x for x in d['train'] if x['j']!=None}.values()))
        res=read('scores/'+name+'.json')
        for arm,rs in res.items():
            v=measure(sets,rs)
            total['both',arm].append(v);total[j[2],arm].append(v)
            if arm not in ARMS:continue
            a=read('runs/'+name+'-'+arm+'.json');seq=defaultdict(list)
            for t in a['rows']:
                x=d['train'][t['step']]
                if x['j']==None or t.get('empty'):continue
                seq[x['q']].append(t)
                if 'cold' in t:retry.append(t)
            both=[(x[0],x[1]) for x in seq.values() if len(x)==2]
            logs[arm].append([a['updates'],len(both),*[sum(int(x[i]['hit']) for x in both) for i in (0,1)],*[sum(x[i]['prefix'] for x in both) for i in (0,1)],*[sum(x[i]['hops'] for x in both) for i in (0,1)],sum(x['hit'] and y['hit'] for x,y in both),sum(x['hops']>y['hops'] and x['hit'] and y['hit'] for x,y in both),sum(x['hops']<y['hops'] and x['hit'] and y['hit'] for x,y in both)])
    print('## Fresh reload, exact six-byte responses\n')
    tab('Engine|Policy|Old|Practice|Ask|Free|Swaps|Pairs A|Pairs B|Quartets|Decoy|Null|False null',[(e,m,*np.sum(total[e,m],axis=0)) for e in ['both','mamba','gdn'] for m in res])
    print('## Same training question before its first and second update\n')
    tab('Arm|Node updates|Matched|Hits 1|Hits 2|Prefix letters 1|Prefix letters 2|Hop sum 1|Hop sum 2|Both correct|Shorter|Longer',[(m,*np.sum(a,axis=0)) for m,a in logs.items()])
    print('## Second encounter after failure, full versus zero trace at that encounter\n')
    print('Retries',len(retry),'hits with / without',sum(x['hit'] for x in retry),sum(x['coldhit'] for x in retry),'rescues',sum(x['hit'] and not x['coldhit'] for x in retry),'harms',sum(not x['hit'] and x['coldhit'] for x in retry),'changed answers',sum(x['out']!=x['cold'] for x in retry))
    for field in ['prefix','hops']:
        a=np.array([[x[field],x['cold'+field]] for x in retry])
        print(field,'means with and without',np.round(a.mean(0),4),'higher / lower',sum(a[:,0]>a[:,1]),sum(a[:,0]<a[:,1]))
    print('\n## Full wins / ties / losses across the 18 matched starts\n')
    for other in ['still','clear','erased','nogain','top','noise','vote','cross']:
        diff=np.array(total['both','full'])-np.array(total['both',other])
        print('* vs',other,*[k+' '+ '/'.join(map(str,[sum(delta>0),sum(delta==0),sum(delta<0)])) for k,delta in [('practice',diff[:,1]),('singles',diff[:,4]),('pairs',diff[:,5]+diff[:,6])]])
if __name__=='__main__':summarize()
