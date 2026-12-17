import glob,json,os
def read(f):return json.load(open(f))
for suffix,data in [('orig','original13.json'),('cap','sealed.json')]:
 for e in ['gdn','mamba']:
  files=sorted(glob.glob('states/*-'+e+'.'+suffix));assert len(files)==9
  ds=read(data)
  for cap in ['24','48','96']:
   total=links=same=expanded=steps=0
   sums={}
   for f in files:
    z=read(f);v=z[cap];total+=v['total'];links+=v['links'];same+=v['same_graph'];expanded+=v['total']>48;steps+=v['updates']
    d=ds[os.path.basename(f).split('-')[0]]
    groups=dict(d['test'],practice=list({r['q']:r for r in d['train'] if r['j']!=None}.values()))
    for k,rows in groups.items():
     key=k if k in ('practice','old','null') else 'other'
     a=sums.setdefault(key,[0,0,0,0])
     for r,b,x in zip(rows,z['48']['pred'][k],v['pred'][k]):
      c=b==r['a'];n=x==r['a']
      a[0]+=n;a[1]+=1;a[2]+=c and not n;a[3]+=n and not c
   print(suffix,e,cap,total,links,same,expanded,steps,sums)
truth=[r[2] for r in read('breakfast.json')]
for e in ['gdn','mamba']:
 files=sorted(glob.glob('states/*-'+e+'.usage'));assert len(files)==3
 for m in ['20plain','6plain','5plain','20safe','5safe']:
  counts=[];lost=conflict=0
  for f in files:
   out=read(f)[m];counts.append((out['n'],sum(x==y for x,y in zip(out['answers'],truth))))
   meta=read(f[:-6]+'-'+m+'.json');events=meta['events']
   lost+=sum(p=='1' and q=='0' for old,new in zip(events,events[1:]) for p,q in zip(old,new))
   conflict+=sum(v['reason']=='conflict' for v in meta['versions'])
  print(e,m,counts,'loss events',lost,'conflicts',conflict)
 for m in read(files[0])['activity']:
  rows=[]
  for f in files:
   o=read(f);a=o['activity']
   for j,(x,y) in enumerate(zip(a[m]['answers'],a['base']['answers'])):
    rows.append((j%20 in o['hot'],j//40,x==truth[j%20],y==truth[j%20]))
  print(e,m,[(sum(c for h,k,c,p in rows if h==hot),sum(p and not c for h,k,c,p in rows if h==hot),sum(c and not p for h,k,c,p in rows if h==hot)) for hot in [True,False]], [sum(c for h,k,c,p in rows if k==i) for i in range(3)])

