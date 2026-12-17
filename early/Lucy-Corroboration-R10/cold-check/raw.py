from challenge import *
from train import load,say,sys,json
for e in ['gdn','mamba']:
    for mode in ('expandedGuard','contrast'):
        bs=[load(e,p,mode) for p in range(4)]
        for r in test():
            if r['t']//2!=r['d']//2:continue
            q=r['q']
            out=say(bs[r['t']//2],q)
            print(json.dumps(dict(engine=e,mode=mode,**r,out=out)),flush=True)
