import json,collections,pathlib
P=pathlib.Path
def get(p):return json.loads(P(p).read_text())
data=get('split.json')
assert len(list(P('eval').glob('*.json')))==18
print('## Reload ledger\n\n|Engine|Policy|Tried|Released|Runs >=2 / 3|Known correct before / after|Dev lost|Blind correct before / after|Blind losses / gains across steps|Steps losing blind|Clean chains >=2|Historical losses / gains across steps|\n|---|---|---|---|---|---|---|---|---|---|---|---|')
details=[];errors=[];counts={};parts=[]
with open('verified-predictions.txt','x',encoding='utf8') as out:
 for engine in ['gdn','mamba']:
  for mode in ['direct','sleep']:
   t=collections.Counter();counts[engine,mode]=t
   for p in sorted(P('eval').glob('*'+engine+'.json')):
    d=get(p);tag=p.stem;world=tag.split('-')[0]
    rows=sum([data[world][k] for k in ['train','dev','blind','hist']],[])
    assert len(rows)==432
    def ok(a):return {i for i,x in enumerate(a) if x==rows[i]['a']}
    a=d['baseline'];steps=d[mode];b=steps[-1] if steps else a
    rec=get('runs/'+tag+'-'+mode+'.json');n=len(steps)
    assert len(rec['drops'])==n
    t.update(e['result'] for e in rec['events'])
    t.update(tried=len(rec['events']),two=int(n>=2),three=int(n==3))
    for key,ids in [('known',range(90)),('blind',range(144,252)),('orig',[i for i in range(90) if rows[i]['j']==None and rows[i]['i']!=None]),('pair',[i for i in range(144,252) if (i-144)%6<4]),('single',range(148,252,6)),('null',range(149,252,6)),('hist',range(252,432))]:
     t[key]+=len(ok(a).intersection(ids));t[key+'2']+=len(ok(b).intersection(ids))
    lost=added=hist=0
    for k,(x,y) in enumerate(zip([a]+steps,steps),1):
     l=ok(x)-ok(y);g=ok(y)-ok(x)
     assert not l.intersection(range(90))
     h=l.intersection(range(144,252));win=g.intersection(range(144,252))
     hist+=len(l.intersection(range(252,432)));lost+=len(h);added+=len(win)
     t.update(dev=len(l.intersection(range(90,144))),loss=len(h),gain=len(win),bad=int(bool(h)),hg=len(g.intersection(range(252,432))))
     for i in sorted(h):errors.append([tag,mode,k,i,rows[i]['q'],x[i],y[i]])
    t.update(hl=hist,clean=int(n>=2 and not lost))
    details.append([tag,mode,n,lost,added,hist])
    for i,r in enumerate(rows):print(json.dumps([tag,mode,i,r['q'],r['a'],a[i]]+[v[i] for v in steps]),file=out)
   def pair(k):return str(t[k])+'/'+str(t[k+'2'])
   print('',engine,mode,t['tried'],t['released'],str(t['two'])+'/'+str(t['three']),pair('known'),t['dev'],pair('blind'),str(t['loss'])+'/'+str(t['gain']),t['bad'],t['clean'],str(t['hl'])+'/'+str(t['hg']),'',sep='|')
   parts.append([engine,mode,pair('orig'),pair('pair'),pair('single'),pair('null'),pair('hist'),{k:t[k] for k in ['rollback','attachment rollback','changed dependency','ambiguous gate','no secure endpoint','no route'] if t[k]}])
print('\nPer nine runs, before / final. Originals /81, competing /648, single /162, neither /162, historical /1620. Then rejection counts.')
for x in parts:print('*',json.dumps(x))
print('\nBlind regressions per step (run, policy, step, row, prompt, truth, new output)')
for x in errors:print('*',json.dumps(x))
print('\n|Run|Policy|Releases|Blind lost|Blind gained|Historical lost|\n|---|---|---|---|---|---|')
for x in details:print('',*x,'',sep='|')
for arch in ['gdn','mamba']:
 c=collections.Counter()
 for p in sorted(P('eval').glob('*'+arch+'.json')):
  d=get(p);rows=data[p.stem.split('-')[0]]['blind']
  a,b=[get('runs/'+p.stem+'-'+m+'.json')['drops'] for m in ('direct','sleep')]
  for i,(x,y) in enumerate(zip(a,b)):
   if x!=y:break
   c['matched']+=1
   for m in ('direct','sleep'):
    prev=([d['baseline']]+d[m])[i]
    c[m+' losses']+=sum(prev[j]==r['a']!=d[m][i][j] for j,r in enumerate(rows,144))
 print('\nSame release sequence up to divergence',arch,dict(c))

