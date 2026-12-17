import glob,json
def read(p):return json.load(open(p))
F=read('breakfast.json')
for e in ('gdn','mamba'):
 files=sorted(glob.glob('states/*-'+e+'.gate'));assert len(files)==3
 print(e,[read(f)['gate'] for f in files])
 for dims in (4,16):
  for safe in (False,True):
   res=[]
   for f in files:
    meta=read(f[:-5]+'-dim'+str(dims)+str(safe)+'.json')
    res.append((len(meta['active']),meta['events'][-1].count('1'),sum(p=='1' and q=='0' for old,new in zip(meta['events'],meta['events'][1:]) for p,q in zip(old,new))))
   print(dims,safe,res)
 for phase in ['dev','fresh']:
  for m in ['start','guard','focus','words']:
   records=[]
   for f in files:
    d=read(f);hot=read(f[:-5]+'.usage')['hot']
    for j,(a,b) in enumerate(zip(d[phase+'start'],d[phase+m])):
     records.append((j%20 in hot,a==F[j%20][2],b==F[j%20][2],j//20))
   print(phase,m,[(sum(b for h,a,b,k in records if hot==h),sum(a and not b for h,a,b,k in records if hot==h),sum(b and not a for h,a,b,k in records if hot==h)) for hot in (True,False)], [sum(b for h,a,b,k in records if k==i) for i in range(1+max(r[3] for r in records))])

