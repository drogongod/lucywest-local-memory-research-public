import glob,json
for e in ['gdn','mamba']:
 data=[json.load(open(p)) for p in glob.glob('states/*-'+e+'.roles')]
 assert len(data)==9
 print(e,'branches',sum(len(d['branches']) for d in data),'practice',[sum(d['practice'][i] for d in data) for i in (0,1)])
 for old in [True,False]:
  for request in [True,False]:
   r=[(x==y,z==y) for d in data for k,t,y,x,z in d['pred'] if (k<0)==old and (t!=None)==request]
   print(old,request,len(r),sum(a for a,b in r),sum(b for a,b in r),sum(a and not b for a,b in r),sum(not a and b for a,b in r))

