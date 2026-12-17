from roles import *
for job in s.jobs:
 w,seed,e=job;tag=s.stem(*job)
 c=s.Context(job,False);c.fb={}
 p='runs/'+tag+'-sleep'
 rec=s.read(p+'.json');ss=s.restore(p)
 ix=[next(i for i,r in enumerate(c.rows) if r['q']==x['q']) for x in D[w]['rows'][:9]]
 gen=list(map(s.answer,c.run(rec['drops'],ss,ix)))
 assert gen==s.read('eval/'+tag+'.json')['post'][-9:]
 assert not s.torch.cuda.is_initialized()
 print(tag,sum(a==x['a'] for a,x in zip(gen,D[w]['rows'])),flush=True)

