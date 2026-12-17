from roles import *
import collections
extra=[('R','Kindly supply the @.'),('R','I cannot remember the @; could you help?'),('R','Don’t forget to tell me the @.'),('M','A footnote refers to the @.'),('M','Our previous conversation covered the @.'),('M','The @ is already familiar to me.'),('X','Keep the @ to yourself.'),('X','I would rather not hear about the @.'),('X','No need to disclose the @.')]
stats=collections.defaultdict(collections.Counter)
foils=s.read('frozen/foils.json')
for job in s.jobs:
 w,seed,e=job;name=s.stem(*job);world=P['worlds'][w]
 idx=list(D).index(w)
 test=[('R17','RXX'[i%3],q) for i,q in enumerate(foils[idx*27:idx*27+27])]
 test += [('fresh',role,q.replace('@',t)) for role,q in extra for t in world['names']]
 assert len(set(q for _,_,q in test))==len(test)
 assert not set(q for g,r,q in test if g=='fresh')&{x['q'] for x in world['rows']}
 seq=[list(fields(q,world['names']))[0][1] for g,r,q in test]
 core=s.features(s.load(job),list(dict.fromkeys(seq)))
 for arm in ['lex','model']:
  for phase in ['wake','sleep']:
   with np.load(f'models/{name}-{arm}-{phase}.npz') as p:st=Carry.restore(p,3*(len(vocab)+256))
   for frag,(g,r,q) in zip(seq,test):
    cues=set(grams(frag))
    v=np.array([x in cues for x in vocab],'f')
    z=np.r_[v,core[frag][[0,-1]].flatten()*(.18 if arm=='model' else 0)]@st.level.reshape(-1,3)
    guess='RMX'[z.argmax()] if z.max()>np.sort(z)[-2] else '?'
    stats[e,arm,phase,g][r+guess]+=1
for k,c in sorted(stats.items()):print(*k,dict(c))
