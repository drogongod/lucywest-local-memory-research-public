from lightning import *
import copy
def spill(states,order):
    # Same byte and position, disjoint pairs of active paths. One threshold.
    count=0
    for i,j in zip(order[::2],order[1::2]):
        a,b=states[i],states[j];t=500*a.divisor
        assert t==500*b.divisor
        for x,y in [(a,b),(b,a)]:
            mask=(np.abs(x.rest)>=t)&(x.level==-2*np.sign(x.rest))&(np.sign(x.rest)==np.sign(y.rest))&(np.abs(y.rest)<t)&(y.level!=x.level)
            if not mask.any():continue
            before=x.rest[mask]+y.rest[mask]-t*(x.level[mask].astype('int64')+y.level[mask])
            sign=np.sign(x.rest[mask]);x.rest[mask]-=sign*t;y.level[mask]-=sign.astype('i1')
            assert np.array_equal(before,x.rest[mask]+y.rest[mask]-t*(x.level[mask].astype('int64')+y.level[mask]))
            count+=int(mask.sum())
    return count
def dig(job):
    w,s,e=job;tag=stem(*job)
    t=topics[w];f=worlds[w]
    a,b=(0,1)
    def makeq(x,y,style):
        q=style.format(t[x],t[y])
        return dict(q=q,a=f[x][1],neg=f[y][1])
    template='I am asking for the {}. Pass over the {}.'
    rows=[makeq(a,b,template),makeq(a,b,'I want to know the {}. Exclude the {}.'),makeq(b,a,template)]
    ns,old,_,_=unpack('init/'+tag+'-seek48.npz')
    X=np.stack(list(features(load(job),[r['q'] for r in rows]).values()))
    gates=activation(X,ns)
    orders=[np.argsort(-g,kind='stable')[:min(HOPS,np.count_nonzero(g))].tolist() for g in gates]
    assert min(map(len,orders))>0
    def z(st,k):return sum(gates[k,j]*levels(st[j]) for j in orders[k])
    def test(st):return [response(z(st,i)) for i in range(3)]
    def attempt(st,k,mode):
        log=[];changed=transferred=0
        for n in range(385):
            scores=z(st,k);y=response(scores);a=rows[k]['a']
            log.append([y,prefix(y,a),cost(scores,rows[k]),changed,transferred])
            if y==a or n==384:break
            err=grad(scores,rows[k]);changed=0;transferred=0
            for j in orders[k]:
                before=st[j].level.copy()
                st[j].step((gates[k,j]*err).flatten().astype('f'))
                if mode=='reset':st[j].rest.fill(0)
                changed+=int(np.count_nonzero(before!=st[j].level))
            if mode=='spill':transferred=spill(st,orders[k])
        return dict(hit=y==a,steps=n,curve=log,probe=test(st))
    results={}
    for label in ['existing','blank']:
        original=old if label=='existing' else [Carry(np.zeros(1536,'i1'),32) for _ in old]
        for mode in ['reset','carry','spill']:
            st=copy.deepcopy(original)
            if mode=='reset':
                for x in st:x.rest.fill(0)
            res=[attempt(st,i,mode) for i in range(3)]
            # Independent retries of the second and reversed requests with no earlier training.
            cold=[attempt(copy.deepcopy(original),i,mode) for i in (1,2)] if mode!='reset' else []
            results[label+'-'+mode]=dict(sequence=res,cold=cold)
    save('depth/'+tag+'.json',dict(prompts=rows,paths=orders,results=results))
    return tag
if __name__=='__main__':
    with ProcessPoolExecutor(7) as p:
        for x in p.map(dig,jobs):print(x,flush=True)
