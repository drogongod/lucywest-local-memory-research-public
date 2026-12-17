from challenge import *
import hashlib
from train import load,say
def read(name):
    with open(name+'.jsonl',encoding='utf-8-sig') as f:return [json.loads(x) for x in f]
tr=read('practice')
hold=read('sealed_test')
new=read('expanded-follow')
seen={r['q'].casefold() for r in hold+new}
assert len(tr)==96 and len(hold)==64
assert all(x['q'].casefold() not in seen for x in tr)
assert len(set(x['q'] for x in tr))==96
assert all(x['a']==facts[x['t']][1] and x['d']!=x['t'] and x['wrong']==facts[x['d']][1] for x in tr)
with open('lucy-practice-v1.jsonl','x') as f:
    for i,x in enumerate(tr):
        print(json.dumps(dict(id='expedition-r10-%03d'%i,split='train',source='fictional authored template, deterministic slot label',prompt=x['q'],completion=x['a'],requested=x['t'],distractor=x['d'],decoy_answer=x['wrong'],used_in_direct_trial=x['t']//2==x['d']//2)),file=f)
print('training',len(tr),'direct',sum(x['t']//2==x['d']//2 for x in tr),'exact overlap',0)
for e in ('gdn','mamba'):
    for phase in ['expandedGuard','contrast']:
        recovered=[]
        for p in range(4):
            b=load(e,p,phase)
            recovered.extend(say(b,facts[i][0]) for i in (2*p,2*p+1))
        print(e,phase,'reloaded',ascii(recovered),'correct',sum(x==r[1] for x,r in zip(recovered,facts)))
    a=[x for x in read('branches') if x['engine']==e]
    for field in ['lex','neural','both']:
        print(e,field,'within first 32',sum(x[field]==x['t'] for x in a[:32]))
    b=[r for r in read('raw') if r['engine']==e and r['mode']=='contrast']
    for i in range(4):
        print(e,'contrast pair',i,'switches',sum(x['out']==x['a'] and y['out']==y['a'] and x['pair']==i for x,y in zip(b[::2],b[1::2])))
    for step in [0,120,240]:
        trn=[x for x in read('train-'+e) if x['step']==step]
        print(e,step,'original,practice',sum(x['original'] for x in trn),sum(x['trained'] for x in trn))

