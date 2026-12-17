from trial import jobs,worlds,check
import json,statistics
from pathlib import Path
def load(job):
    tag='-'.join(map(str,job))
    r=json.loads(Path('results',tag+'.json').read_text())
    assert r['job']==list(job)
    for series,key in [('eight','base'),('nine','selected')]:
        assert r[key]==max(r[series],key=lambda a:a['hits'])
        assert [a['step'] for a in r[series]]==(list(range(1200,2001,160)) if series=='eight' else [r['base']['step']+90*i for i in range(1,6)])
    for row in r['eight']+r['nine']+[r['near'],r['questions']]:
        assert row['hits']==sum(y==f[1] for y,f in zip(row['out'],worlds[job[0]]))
    return r
rs={j:load(j) for j in jobs}
assert not check('results/ship-5-64-mamba.npz','reference9.npz') and not check('original/results/verified9.npz','reference9.npz')
print('# Round 11 CPU results')
print('Each row covers 3 worlds x 3 seeds. Scores count exact 6-byte answers. Near and question probes use the selected checkpoint.')
print()
print('|Engine|Width|8/8 runs|Selected /81|9/9 runs|Final /81|Final 9/9 runs|Near /81|Questions /81|')
print('|---|---|---|---|---|---|---|---|---|')
for e in ['mamba','gdn']:
    for w in [64,128]:
        group=[r for j,r in rs.items() if j[2:]==(w,e)]
        def s(k):return sum(r[k]['hits'] for r in group)
        print('',e,w,sum(r['base']['hits']==8 for r in group),s('selected'),sum(r['selected']['hits']==9 for r in group),sum(r['nine'][-1]['hits'] for r in group),sum(r['nine'][-1]['hits']==9 for r in group),s('near'),s('questions'),'',sep='|')
print()
for e in ['mamba','gdn']:
    for key in ['selected','final']:
        def score(j):
            r=rs[j]
            return (r['selected'] if key=='selected' else r['nine'][-1])['hits']
        diffs=[score((a,b,128,e))-score((a,b,64,e)) for a,b,w,m in jobs if w==64 and m==e]
        print('*',e,key,'width 128 vs 64 paired wins/ties/losses','/'.join(str(sum(f(d) for d in diffs)) for f in [lambda x:x>0,lambda x:x==0,lambda x:x<0]),'delta',sum(diffs),'/81')
print()
print('|World|Seed|Width|Engine|Base /8|Five probes /9|Peak step|Near|Q|')
print('|---|---|---|---|---|---|---|---|---|')
for j,r in rs.items():
    print('|'+ '|'.join(map(str,[*j,r['base']['hits'],' '.join(str(x['hits']) for x in r['nine']),r['selected']['step'],r['near']['hits'],r['questions']['hits']]))+'|')
print()
for e in ['mamba','gdn']:
    for w in [64,128]:
        g=[r for j,r in rs.items() if j[2:]==(w,e)]
        print('*',e,w,'median elapsed per worker %.1f s'%statistics.median(r['seconds'] for r in g),'median selected file',statistics.median(r['size'] for r in g),'bytes')

