from embed import *
d=json.loads(Path('frozen/design.json').read_text())
qs=[]
for w,v in d.items():
 for i,q in enumerate(v['rehearsal']):
  t=q[len('What is the '):-1]
  qs.extend([f'What is the {t}, please?',f'Please do not tell me the {t}.',f'I no longer need the {t}.'])
assert len(set(qs))==81
Path('frozen/foils.json').open('x').write(json.dumps(qs))
with cpu() as get:
 vec=np.vstack([get(qs[i:i+8]) for i in range(0,len(qs),8)])
 with open('frozen/foil.npz','xb') as f:np.savez(f,q=qs,v=vec)
 print(vec.shape)
