from pathlib import Path
import sys,json,numpy as np,shutil
import quinary_reptile_mind
import fly_clove_colony as f
assert Path(quinary_reptile_mind.__file__).parent==Path.cwd()
with np.load('frozen/vectors.npz',allow_pickle=False) as v:bank=dict(zip(v['q'],v['v']))
f._embed_raw=lambda t:bank[t].copy()
f.log=lambda *a:None
D=json.loads(Path('frozen/design.json').read_text())
def query(c,q):
 a,conf,i,extra=c.recall(q)
 sims=sorted([float(f.keyvec(f.embed_text(q,f.INPUT_RMS))@x['key']) for x in c.cloves],reverse=True)
 reason='hit' if i!=None else 'low' if sims[0]<f.SIM_THRESHOLD else 'margin' if sims[0]-sims[1]<f.MARGIN_THRESHOLD else 'verify'
 return dict(i=i,answer=a,conf=conf,best=sims[0],gap=sims[0]-sims[1],reason=reason)
for w,d in D.items():
 for b in ['bricks','quinary']:
  p='frozen/'+w+b
  rows=d['rows'];facts=rows[:9];known={x['q']:x['a'] for x in facts}
  out={}
  for mode in ['base','audit','alias']:
   fn=p+mode+'.pkl'
   if sys.argv[1]=='fit':
    assert not Path(fn).exists()
    if mode=='audit':shutil.copyfile(p+'base.pkl',fn)
    c=f.ColonyMemory(path=fn,seed=17)
    if mode=='audit':
     assert c.audit(known.get,lambda q,a,pair,n:('REINFORCE',None) if a==pair[1] else ('WEAKEN',None))==9
    else:
     for i,x in enumerate(facts):
      assert c.learn(d['rehearsal'][i] if mode=='alias' else x['q'],x['a'],source=w,backend=b)==i
   else:c=f.ColonyMemory(path=fn,seed=17)
   assert len(c.cloves)==9 and all(np.isfinite(x['train_rms_err']) for x in c.cloves)
   out[mode]=[query(c,x['q']) for x in rows]
   print(w,b,mode,sum(x['i']!=None for x in out[mode]),flush=True)
  assert out['base']==out['audit']
  if sys.argv[1]=='fit':Path(p+'.json').open('x').write(json.dumps(out))
  else:assert json.loads(Path(p+'.json').read_text())==out
