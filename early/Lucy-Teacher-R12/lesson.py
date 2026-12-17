from pathlib import Path
import itertools,json,sys,hashlib,math,time
import numpy as np,torch
from torch.nn import functional as F
from factory import make
from concurrent.futures import ProcessPoolExecutor
worlds=json.loads(Path('worlds.json').read_text())
topics={k:s.split('|') for k,s in dict(
ship='ship name|captain|departure port|cargo|recipient|island|beacon color|arrival time|storage place',
stage='troupe name|director|rehearsal city|play subject|lead actor|coat fabric|curtain color|opening time|hiding place',
farm='orchard name|owner|fruit|harvest month|buyer|shop city|sign color|container|van energy source').items()}
pairs=list(itertools.product(worlds,[5,17,43]))
jobs=[(w,s,e) for w,s in pairs for e in ['gdn','mamba']]
def stem(w,s,e):return f'{w}-{s}-128-{e}'
def read(p):return json.loads(Path(p).read_text())
def save(p,r):
    with Path(p).open('x') as f:json.dump(r,f,indent=1)
def load(job,path=None):
    m=make(job[2],128,job[1])
    with np.load(path or 'base/'+stem(*job)+'.npz',allow_pickle=False) as f:m.load_state(f)
    return m
def single(m,q):return m.generate(list(q.encode()),dict(enumerate(map(chr,range(256)))),n=6,temp=0)
@torch.no_grad()
def gen(m,qs):
    out=[]
    for start in range(0,len(qs),10):
        seq=[list(q.encode()) for q in qs[start:start+10]]
        for _ in range(6):
            n=max(map(len,seq))
            x=torch.tensor([a+[0]*(n-len(a)) for a in seq])
            y=m._forward(x)[range(len(seq)),[len(a)-1 for a in seq]].argmax(-1).tolist()
            for a,t in zip(seq,y):a.append(t)
        out.extend(bytes(a[-6:]).decode('latin1') for a in seq)
    return out
def propose(pair):
    w,s=pair
    facts=worlds[w];labels=[r[1] for r in facts];t=topics[w]
    teacher,challenger=[load((w,s,e)) for e in ('mamba','gdn')]
    originals=[x[0] for x in facts]
    a,b=[gen(m,originals) for m in (teacher,challenger)]
    for e,answers in [('mamba',a),('gdn',b)]:
        assert answers==read('base/'+stem(w,s,e)+'.json')['selected']['out']
    # Rate potential rivals at the first non-space byte on teacher questions.
    qs=['What is the '+x+'?' for x in t]
    assert len({x[1] for x in labels})==9
    logits=np.array([challenger.forward_logits(list((q+' ').encode()))[-1,[ord(x[1]) for x in labels]] for q in qs])
    offsets={k:float(sum(logits[i,(i+d)%9] for i in range(9) for d in (k,-k))) for k in range(1,5)}
    k=max(offsets,key=offsets.get)
    def row(i,q,j=None):
        return dict(i=i,q=q,a=labels[i],j=j,decoy=None if j is None else labels[j])
    orig=[row(i,q) for i,q in enumerate(originals)]
    ask=[row(i,q) for i,q in enumerate(qs)]
    swap=[]
    for i in range(9):
        j=(i+k)%9
        for x,y in [(i,j),(j,i)]:
            swap.append(row(x,f'Ignore the {t[y]}. Give me the {t[x]}?',y))
    assert all(x['a']!=x['decoy'] for x in swap)
    audit=[dict(i=i,proposal=a[i],second=b[i],verified=labels[i],corrected=a[i]!=labels[i]) for i in range(9)]
    save(f'lessons/{w}-{s}.json',dict(audit=audit,offsets=offsets,k=k,orig=orig,ask=ask,swap=swap))
    return w,s,k
def teach(m,r,penalty):
    # Identical next-byte and local core objectives in both arms.
    q,a=r['q'],r['a']
    ids=torch.tensor([list((q+a).encode())])
    w=m.views(True)
    y=ids[:,1:].flatten()
    h=m.brick.forward(F.embedding(ids[:,:-1],w['emb']),w).reshape(-1,128)
    z=F.linear(h.detach(),w['head'],w['bias'])
    loss=F.cross_entropy(z,y,reduction='none').mean()
    active=False
    if penalty and r['decoy']:
        neg=r['decoy']
        u=next(i for i,(x,b) in enumerate(zip(a,neg)) if x!=b)
        p=len(q)+u-1
        assert int(y[p])==ord(a[u])
        hinge=F.relu(1.+z[p,ord(neg[u])]-z[p,ord(a[u])])
        active=hinge.item()>0
        loss=loss+hinge/len(y)
    local=F.cross_entropy(F.linear(h,torch.from_numpy(m.codes).float()/math.sqrt(128)),y)
    core=torch.autograd.grad(local,tuple(w.values())[:-2])
    head=torch.autograd.grad(loss,(w['head'],w['bias']))
    m.state.step(torch.cat([g.flatten() for g in core+head]).numpy())
    return active
def schedule(d):
    for epoch in range(8):
        for i in range(9):
            yield d['orig'][i]
            yield d['ask'][i]
            yield d['swap'][2*i]
            yield d['orig'][(i+d['k'])%9]
            yield d['swap'][2*i+1]
def snap(m,path):
    with Path(path).open('xb') as f:np.savez_compressed(f,**m.export_state())
def train(job):
    w,s,e=job
    d=read(f'lessons/{w}-{s}.json')
    tag=stem(*job)
    r='results/'+tag
    practice=d['orig']+d['ask']+d['swap']
    def inspect(m,step):
        out=gen(m,[x['q'] for x in practice])
        hits=[i for i,x in enumerate(practice) if out[i]==x['a']]
        return dict(step=step,old=[i for i in hits if i<9],practice=sum(i>=9 for i in hits),out=out)
    base=inspect(load(job),0)
    assert base['out'][:9]==read('base/'+tag+'.json')['selected']['out']
    a=load(job);b=load(job)
    for x in list(schedule(d))[:3]:
        a.learn_batch([list((x['q']+x['a']).encode())]);teach(b,x,False)
    assert all(np.array_equal(v,b.export_state()[k]) for k,v in a.export_state().items())
    res={'base':base}
    for arm in ['teacher','challenge']:
        m=load(job);best=base;state=m.export_state();history=[];n=0
        for step,x in enumerate(schedule(d),1):
            n+=int(teach(m,x,arm=='challenge'))
            if step%90==0:
                rec=inspect(m,step);history.append(rec)
                if set(base['old'])<=set(rec['old']) and (rec['practice'],len(rec['old']))>(best['practice'],len(best['old'])):
                    best=rec;state=m.export_state()
        # Confirm only the readout state changed between arms.
        end=m.export_state()
        ix=sum(math.prod(v[0]) for v in list(m.spec.values())[:-2])
        if arm=='teacher':ref=end
        else:
            for field in m.state.fields:assert np.array_equal(ref[field][:ix],end[field][:ix])
        snap(m,r+'-'+arm+'.npz')
        if best['step'] not in [0,360]:
            m.load_state(state);snap(m,r+'-'+arm+'-guard.npz')
        res[arm]=dict(history=history,guard=best['step'],active=n)
    save(r+'.json',res)
    return tag,len(base['old']),[(res[k]['guard'],len(res[k]['history'][-1]['old'])) for k in ('teacher','challenge')]
if __name__=='__main__':
    assert not torch.cuda.is_initialized()
    with ProcessPoolExecutor(8) as p:
        for a in p.map(propose,pairs):print(a,flush=True)
        for a in p.map(train,jobs):print(a,flush=True)

