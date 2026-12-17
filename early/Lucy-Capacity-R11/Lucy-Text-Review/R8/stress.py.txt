from intersect import Catalog,build,words,reserved,fresh
import time,statistics,random,json
def bench(c,qs,label,rounds):
    modes=['scan','prune','intersect']
    timings={m:[] for m in modes}
    stats={m:dict(scanned=0,probes=0,nodes=0,correct=0,unique=0) for m in modes}
    for q,target in qs:
        results={}
        for m in modes:
            r,cost=c.query(q,m)
            results[m]=r
            for k in ['scanned','probes','nodes']:stats[m][k]+=cost[k]
            stats[m]['correct']+=int(target in r)
            stats[m]['unique']+=int(list(r)==[target])
        assert results['scan']==results['prune']
    for i in range(rounds):
        for m in modes[i%3:]+modes[:i%3]:
            start=time.perf_counter_ns()
            for q,_ in qs:c.query(q,m)
            timings[m].append((time.perf_counter_ns()-start)/1000/len(qs))
    for m in modes:print(json.dumps(dict(case=label,n=len(qs),mode=m,median_us=round(statistics.median(timings[m]),2),**stats[m])),flush=True)
rng=random.Random(42)
small=Catalog(build().back)
bench(small,[(words(q),i) for qs in [*reserved.values(),*fresh] for i,q in enumerate(qs)],'language',51)
for width in (4,12,24):
    n=4096
    c=Catalog({i:['common','row'+str(i//64),'column'+str(i%64),'id'+str(i)] for i in range(n)},width)
    ids=rng.sample(range(n),16)
    pairs=[['common','row'+str(i//64),'column'+str(i%64)] for i in ids]
    for name,qs in [('cross',pairs),('specific',[q+['id'+str(i)] for i,q in zip(ids,pairs)]),
                ('misleading',[q+['id'+str(i),'row'+str((i//64+1)%64)] for i,q in zip(ids,pairs)]),
                ('common',[['common']]*len(ids))]:
        bench(c,list(zip(qs,ids)),name+str(width),5)
for size in [7,63,500]:
    c=Catalog({i:rng.sample(range(64),rng.randint(1,12)) for i in range(size)})
    for _ in range(300):
        cues=rng.sample(range(70),rng.randint(0,14))
        assert c.query(cues,'scan')[0]==c.query(cues,'prune')[0]
print(json.dumps(dict(random_parity=900)))

