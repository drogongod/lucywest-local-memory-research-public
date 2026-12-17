from lesson import *
def summarize():
    print('# Round 12 reload ledger\n')
    print('Each engine covers nine starts. Old total includes newly recovered facts. Kept counts only answers correct at entry. Clean counts runs losing no old answers. Near, free and prior each have 81 trials. Swaps have 162 prompts and 81 reversal pairs. Practice has 243 prompts. Active counts nonzero training steps selected.\n')
    print('|Engine|Arm|Active|Old total|Kept|Lost|Recovered|Clean|Practice|Near|Free|Prior|Swap|Decoy|Pairs|')
    print('|---|'+'---|'*14)
    cases=[]
    for job in jobs:
        name=stem(*job)
        result=read('scores/'+name+'.json')
        d=read('lessons/%s-%s.json'%job[:2])
        for arm,r in result.items():
            sets=r['sets'];prior=set(result['base']['sets']['old']['hits']);old=set(sets['old']['hits'])
            hits=set(sets['swap']['hits'])
            vals=[int(r['step']>0),len(old),len(old&prior),len(prior-old),len(old-prior),int(prior<=old),*[len(sets[k]['hits']) for k in ('practice','near','free','prior','swap')],len(sets['swap']['decoys']),sum(i in hits and i+1 in hits for i in range(0,18,2))]
            cases.append((job,arm,r['step'],vals))
    for engine in ['mamba','gdn']:
        for arm in result:
            rows=[v for j,a,step,v in cases if j[2]==engine and a==arm]
            assert len(rows)==9
            print('|'+ '|'.join(map(str,[engine,arm,*np.sum(rows,axis=0)]))+'|')
    print()
    for w,s in pairs:
        d=read(f'lessons/{w}-{s}.json')
        print('*',w,s,'offset',d['k'],'teacher corrections',sum(x['corrected'] for x in d['audit']),'challenger correct',sum(x['second']==x['verified'] for x in d['audit']))
    print()
    for e in ['mamba','gdn']:
        logs=[read('results/'+stem(*j)+'.json') for j in jobs if j[2]==e]
        print('*',e,'positive hinges',sum(a['challenge']['active'] for a in logs),'of',9*144)
    print('\n## Per run\n')
    print('|Start|Arm|Step|Kept|Lost|Practice|Near|Free|Prior|Swap|Decoys|Pairs|')
    print('|---|'*12)
    for j,a,step,v in cases:
        print('|'+ '|'.join(map(str,[stem(*j),a,step,v[2],v[3],*v[6:]]))+'|')
if __name__=='__main__':summarize()
