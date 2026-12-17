from related import *
def evaluate(mode):
    c=Guard.read('results/'+mode+'.npz')
    log=[json.loads(s) for s in Path('results/'+mode+'.jsonl').read_text(encoding='utf-8-sig').splitlines()]
    attempts=[r for r in log if 'accept' in r]
    shared=[r for r in attempts if not r['fresh']]
    assert sum(r['accept'] for r in attempts)==len(c.records)
    totals=dict(mode=mode,bricks=len(c.bricks),accepted=len(c.records),steps=150*len(attempts),
        shared=len(shared),shared_pass=sum(r['accept'] for r in shared),per_brick=[sum(v[0]==i for v in c.records.values()) for i in range(len(c.bricks))])
    for tag,idx in [('exact',0),('near',2),('question',3)]:
        correct=registered=routed=oracle=0
        for k,f in enumerate(facts):
            q,a=f[:2]
            p=f[idx]
            output=c.ask(p,6)
            target=c.records[q][0] if q in c.records else None
            selected=c.locate(p)
            forced=say(c.bricks[target],p) if target is not None else None
            correct+=output==a
            if target is not None:
                registered+=output==a
                routed+=selected==target
                oracle+=forced==a
                if tag=='exact':assert output==a
            print(json.dumps(dict(mode=mode,item=k,kind=tag,prompt=p,expected=a,output=output,assigned=target,selected=selected,forced=forced)))
        totals[tag]=dict(all8=correct,accepted_only=registered,right_route=routed,forced=oracle)
    print(json.dumps(totals),flush=True)
if __name__=='__main__':
    for m in sys.argv[1:]:evaluate(m)

