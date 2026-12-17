import sys,random
from collections import Counter
from pathlib import Path
sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
from hybrid8 import Hybrid
back={i:['common','row'+str(i//64),'column'+str(i%64),'id'+str(i)] for i in range(4096)}
c=Hybrid(back,12)
rng=random.Random(42)
rng.sample(range(4096),16)
ids=rng.sample(range(4096),16)
for mode in ['prune','intersect','hybrid','threshold_0.025']:
    for case in ['clean','right_id_plus_wrong_row','wrong_row_added','wrong_id_added','row_replaced','row_only']:
        buckets=Counter()
        for i in ids:
            other=(i+64)%4096
            common,row,col,ident=back[i]
            bad=back[other][1]
            cues=dict(clean=[common,row,col],right_id_plus_wrong_row=[common,row,col,ident,bad],
                wrong_row_added=[common,row,col,bad],wrong_id_added=[common,row,col,back[other][3]],
                row_replaced=[common,bad,col],row_only=[common,row])[case]
            if mode.startswith('threshold'):
                r=[j for j,terms in back.items() if sum(1/c.df[t] for t in cues if t in terms)>=0.025]
            else:r=list(c.query(cues,mode)[0])
            buckets['empty' if not r else 'multiple' if len(r)>1 else 'correct' if r==[i] else 'wrong']+=1
        print(mode,case,dict(buckets))

