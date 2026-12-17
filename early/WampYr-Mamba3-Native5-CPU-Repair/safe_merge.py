"""Check a proposed consolidation as a single transaction on a legacy cluster."""
from copy import deepcopy
from mamba3_lutgtlm_ingest import enc,ITOS,load_or_init

def passing(c,tests):
    return {(q,a) for q,a in tests if c.generate(enc(q),ITOS,q,n=len(enc(a)),temp=0).encode('latin1')==a.encode()}

def safe_merge(c,tests):
    tests=list(tests)
    before=passing(c,tests)
    owners={c.route(c.tfidf_sparse(q),False) for q,a in before}
    if owners!=set(range(len(c.bricks))):return c,0
    trial=deepcopy(c)
    count=trial.consolidate()
    if before-passing(trial,tests):return c,0
    return trial,count

if __name__=='__main__':
    from bench import pairs
    import sys,numpy as np
    c,_,_=load_or_init(sys.argv[1])
    before=passing(c,pairs)
    state={k:np.array(x).copy() for k,x in c.export_state().items()}
    unsafe=deepcopy(c)
    print('before',sorted(before),'unsafe merges',unsafe.consolidate(),'after',sorted(passing(unsafe,pairs)))
    g,n=safe_merge(c,pairs)
    print('accepted',n,'after',sorted(passing(g,pairs)))
    assert len(before)==2 and len(passing(unsafe,pairs))==1
    assert g is c and n==0 and passing(g,pairs)==before
    assert all(np.array_equal(v,g.export_state()[k]) for k,v in state.items())
    print('rollback identical')

