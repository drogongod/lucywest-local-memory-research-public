from challenge import *
from train import load,save,enc,say,sys,np
def run(e,p):
    start=load(e,p,'expandedGuard')
    pair=[2*p,2*p+1]
    lessons=[example(t,t^1,s) for s in train_styles for t in pair]
    # Same step budget per brick. Include the two old facts each cycle.
    seq=[(facts[t][0],facts[t][1]) for t in pair]+[(r['q'],r['a']) for r in lessons]
    for step in range(241):
        if step:
            q,a=seq[(step-1)%len(seq)]
            start.learn_batch([enc(q+a)])
        if step in (0,120,240):
            outs=[say(start,q) for q,a in seq]
            print(json.dumps(dict(engine=e,p=p,step=step,outputs=outs,original=sum(outs[j]==seq[j][1] for j in range(2)),trained=sum(outs[j]==seq[j][1] for j in range(2,10)))),flush=True)
    save(start,e,p,'contrast')
if __name__=='__main__':
    for p in range(4):run(sys.argv[1],p)

