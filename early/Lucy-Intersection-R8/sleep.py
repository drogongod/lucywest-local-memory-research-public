from train import load,save,enc,say,facts,sys,json,np
from stimuli import practice
def run(e,p,mode):
    b=load(e,p,'initial')
    idx=[p*2,p*2+1]
    def check(step):
        exact=sum(say(b,facts[i][0])==facts[i][1] for i in idx)
        pract=sum(say(b,q)==facts[i][1] for i in idx for q in practice[i]) if mode=='mixed' else 0
        print(json.dumps(dict(engine=e,pair=p,mode=mode,step=step,exact=exact,practice=pract)),flush=True)
        return exact,pract
    best=check(0)
    save(b,e,p,mode+'Guard')
    for step in range(1,241):
        i=idx[(step-1)%2]
        q,a=facts[i][:2]
        if mode=='mixed':
            q=(q,*practice[i])[(step-1)//2%3]
        b.learn_batch([enc(q+a)])
        if step%60==0:
            score=check(step)
            if score>best:
                best=score
                save(b,e,p,mode+'Guard')
    save(b,e,p,mode)
if __name__=='__main__':
    for mode in ['plain','mixed']:
        for p in range(4):run(sys.argv[1],p,mode)
