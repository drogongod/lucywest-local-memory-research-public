from report import *
ds=[read('depth/'+stem(*j)+'.json') for j in jobs]
def latency(x):return x['steps'] if x['hit'] else 385
rows=[]
for mode in ds[0]['results']:
    rs=[d['results'][mode] for d in ds]
    for i in range(3):
        time=[latency(r['sequence'][i]) for r in rs]
        curves=[r['sequence'][i]['curve'] for r in rs]
        up=flat=down=0
        for c in curves:
            for a,b in zip(c,c[1:]):
                up+=int(b[1]>a[1]);flat+=int(b[1]==a[1]);down+=int(b[1]<a[1])
        old=sum(r['sequence'][i]['probe'][0]==d['prompts'][0]['a'] for r,d in zip(rs,ds))
        faster='-'
        if i and rs[0]['cold']:
            delta=np.array(time)-np.array([latency(r['cold'][i-1]) for r in rs])
            faster='/'.join(str(sum(x)) for x in (delta<0,delta==0,delta>0))
        rows.append([mode,'ABC'[i],sum(t<385 for t in time),np.median(time),max(time),sum(c[0][0]==c[-1][0] and c[-1][2]<c[0][2] for c in curves),up,flat,down,old,faster,sum(x[4] for c in curves for x in c)])
print('## Repeated attempts and spillover\n')
print('A initial request, B paraphrase, C reversed roles. Latency 385 means no exact match within 384 updates. Faster/equal/slower compares with training that request from the untouched start. Prefix movement counts the four content characters.\n')
tab('Variant|Task|Exact /18|Median|Max|Same output lower loss|Advance|Unchanged|Retreat|A correct|Faster/equal/slower|Transfers',rows)
for mode in ['existing-carry','existing-spill','blank-carry','blank-spill']:
    for i in range(3):
        cs=[d['results'][mode]['sequence'][i]['curve'] for d in ds]
        print('*',mode,'ABC'[i],'first hits after 100 updates',sum(100<len(c)-1<=384 and c[-1][0]==d['prompts'][i]['a'] for c,d in zip(cs,ds)),'unchanged wrong responses with reduced loss',sum(b[0]==a[0] and b[2]<a[2] for c in cs for a,b in zip(c,c[1:])))
for mode in ['existing-carry','blank-carry']:
    for j,d in zip(jobs,ds):
        c=d['results'][mode]['sequence'][0]['curve']
        if len(c)>4 and c[-1][0]==d['prompts'][0]['a']:
            print('*',stem(*j),mode,'prefix changes',[(i,x[1]) for i,x in enumerate(c) if not i or x[1]!=c[i-1][1]][:14]);break
