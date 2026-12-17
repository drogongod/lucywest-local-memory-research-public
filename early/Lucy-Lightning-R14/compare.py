from report import *
out=defaultdict(list);p=defaultdict(list);upd=0
for j in jobs:
    name=stem(*j);d=read('sealed.json')[j[0]]
    sets=dict(**d['test'],practice=[])
    for kind,res in read('follow/'+name+'-scores.json').items():
        v=measure(sets,dict(**res,practice=[]))
        out[kind].append(v[:1]+v[2:])
        if kind=='local_erased':continue
        for i,y,z,u,w in read('follow/'+name+'-'+kind+'.json'):
            a=d['train'][i]['a']
            p[kind].append([y==a,z==a,y==a and z!=a,y!=a and z==a,u,w])
print('## Follow-up, routing preference only\n')
tab('Arm|Old|Ask|Free|Swaps|Pairs A|Pairs B|Quartets|Decoys|Null|False null',[(k,*np.sum(v,axis=0)) for k,v in out.items()])
tab('Arm|Retries|Live|Erased|Rescued|Harmed|Prefix live sum|Prefix erased sum',[(k,len(v),*np.sum(v,axis=0)) for k,v in p.items()])
for k in ['global','off','local_erased']:
    diff=np.array(out['local'])-np.array(out[k])
    for l,x in [('singles',diff[:,3]),('pairs',diff[:,4]+diff[:,5])]:
        print('* local vs',k,l,'wins ties losses',sum(x>0),sum(x==0),sum(x<0))
