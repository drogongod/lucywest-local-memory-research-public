from related import *
def attempt(c,j,fresh,replay):
    q,a,*_=facts[j]
    t=copy.deepcopy(c)
    if fresh:
        i=t._spawn()
        t.bricks[i]=LM(256,64,5)
    else:i=t.locate(q)
    t.records[q]=[i,*mark(a)]
    f=t.tfidf_sparse(q)
    t.brick_pos[i].update(f)
    t.neg.update(f)
    t._update_doc_freq(q)
    lessons=[j]
    if replay:lessons += [k for k,(p,*_) in enumerate(facts) if p in c.records and c.records[p][0]==i]
    for step in range(150):
        p,v,*_=facts[lessons[step%len(lessons)]]
        t.bricks[i].learn_batch([enc(p+v)])
    outputs={k:t.ask(p,6) for k,(p,*_) in enumerate(facts) if p in t.records}
    broken=[k for k,y in outputs.items() if y!=facts[k][1] and k!=j]
    ok=outputs[j]==a and not broken
    print(json.dumps(dict(j=j,fresh=fresh,brick=i,broken=broken,new_ok=outputs[j]==a,outputs=outputs,accept=ok)),flush=True)
    return (t if ok else None),broken
def train(mode):
    c=Guard(256,64,5)
    for j in range(len(facts)):
        trial,lost=attempt(c,j,not c.bricks,True)
        if trial is None and c.bricks:
            trial,_=attempt(c,j,True,False)
        if trial is not None:c=trial
        print(json.dumps(dict(stage=j,bricks=len(c.bricks),retained=len(c.records))),flush=True)
    c.write('results/'+mode+'.npz')

train('hybrid')
