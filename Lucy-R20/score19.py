import json,glob
for e in ('gdn','mamba'):
 files=sorted(glob.glob('states/*-'+e+'.json'))
 assert len(files)==9
 for arm in ('model','lex'):
  for m in ('start','replay','scope','guard'):
   rows=[]
   for path in files:
    base={}
    for a,b,h,k,t,i,x,y,g,r in json.load(open(path)):
     if a!=arm:continue
     if b=='start':base[h]=x==y
     if b==m:rows.append((k,t!=None,x==y,base[h],i==t,g==r))
   def counts(old,ask):
    rr=[r for r in rows if (r[0]<0)==old and r[1]==ask]
    return '%d/%d -%d +%d'%(sum(r[2] for r in rr),len(rr),sum(r[3] and not r[2] for r in rr),sum(r[2] and not r[3] for r in rr))
   print(e,arm,m,*[counts(o,a) for o in (True,False) for a in (True,False)])
   new=[r for r in rows if r[0]>=0]
   print('pairs',sum(r[2] and new[j+1][2] for j,r in enumerate(new) if r[0] in [0,2,4,14]),'all roles',sum(r[5] for r in new),'routing',sum(r[4] for r in new if r[1]),'frames',*[sum(r[2] for r in new if r[0]==k) for k in range(19)])

