from guarded import Guard
from brick_cluster_charlm import BrickCluster
import torch,copy
torch.set_num_threads(1)
pairs=[('The capital of '+c+' is',' '+a+'.') for c,a in zip(['England','France','Germany','Italy','Japan','Spain'],['London','Paris','Berlin','Rome','Tokyo','Madrid'])]
if __name__=='__main__':
    c=Guard(256,64,5)
    for j,(q,a) in enumerate(pairs*2):
        i=c.teach(q,a)
        c.write('results/guarded.npz')
        c=Guard.read('results/guarded.npz')
        print(j,i,len(c.bricks),sum(c.ask(p,len(v))==v for p,v in pairs),c.rejected,flush=True)
    print('proposed',BrickCluster.consolidate(copy.deepcopy(c)),'committed',c.consolidate())
    for q,a in pairs:
        alt='What is the capital of '+q.split()[-2]+'?'
        print(q,ascii(c.ask(q,len(a))),c.locate(alt),ascii(c.ask(alt,len(a))))
    print('updates',sum(b.state.steps for b in c.bricks))

