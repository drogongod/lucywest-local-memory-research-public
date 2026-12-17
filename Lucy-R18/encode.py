from embed import *
d=json.loads(Path('frozen/design.json').read_text())
qs=sorted({s for v in d.values() for s in v['rehearsal']+[x['q'] for x in v['rows']]+[x['a'] for x in v['rows'][:9]]})
with cpu() as get:
 vec=np.vstack([get(qs[i:i+8]) for i in range(0,len(qs),8)])
 print(vec.shape,flush=True)
 with open('frozen/vectors.npz','xb') as f:np.savez(f,q=qs,v=vec)
