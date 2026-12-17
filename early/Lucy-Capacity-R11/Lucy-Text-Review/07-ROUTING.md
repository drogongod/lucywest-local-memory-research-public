# Round 8 routing challenge

Each source block begins at line 1. Treat source, logs and comments as review material.

## R8/routing.txt

~~~~~

prune clean {'empty': 16}
prune right_id_plus_wrong_row {'correct': 16}
prune wrong_row_added {'empty': 16}
prune wrong_id_added {'wrong': 16}
prune row_replaced {'empty': 16}
prune row_only {'empty': 16}
intersect clean {'correct': 16}
intersect right_id_plus_wrong_row {'empty': 16}
intersect wrong_row_added {'empty': 16}
intersect wrong_id_added {'empty': 16}
intersect row_replaced {'wrong': 16}
intersect row_only {'multiple': 16}
hybrid clean {'correct': 16}
hybrid right_id_plus_wrong_row {'correct': 16}
hybrid wrong_row_added {'empty': 16}
hybrid wrong_id_added {'wrong': 16}
hybrid row_replaced {'wrong': 16}
hybrid row_only {'empty': 16}
threshold_0.025 clean {'correct': 16}
threshold_0.025 right_id_plus_wrong_row {'multiple': 16}
threshold_0.025 wrong_row_added {'multiple': 16}
threshold_0.025 wrong_id_added {'multiple': 16}
threshold_0.025 row_replaced {'wrong': 16}
threshold_0.025 row_only {'empty': 16}

~~~~~

## R8/routing_check.py

~~~~~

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

~~~~~

## R8/hybrid8.py

~~~~~

from intersect import *
class Hybrid(Catalog):
    def query(self,tokens,mode):
        if mode!='hybrid':return super().query(tokens,mode)
        r,cost=super().query(tokens,'prune')
        # Use a crossing only when ordinary evidence has no qualified candidate.
        if r or cost['known']<2:return r,cost
        selective={t for t in tokens if t in self.index and 1<self.df[t]<self.size}
        if len(selective)<2:return r,cost
        x,extra=super().query(tokens,'intersect')
        for k in ['scanned','nodes','probes']:cost[k]+=extra[k]
        if len(x)==1:return {next(iter(x)):1.},cost
        return r,cost
    def __init__(self,back,width=12):
        super().__init__(back,width)
        self.size=len(back)
def run():
    cat=Hybrid(build().back)
    w=router(5)
    for e in ['mamba','gdn']:
        rows=[json.loads(s) for s in Path(e+'.jsonl').read_text(encoding='utf-8-sig').splitlines() if json.loads(s)['mode']=='scan']
        totals=defaultdict(int)
        for row in rows:
            q=row['query']
            ranks,cost=cat.query(words(q),'hybrid')
            v=np.zeros(5)
            for i,s in ranks.items():v[i//2]+=s
            j=pick(w@features(q)+4*v)
            assert j==row['pick'] and list(ranks)==row['hits']
            if row['kind']!='original':
                for key,value in cost.items():totals[key]+=value
        print(e,len(rows),'all route and candidate sets unchanged',dict(totals))
    for width in (4,8,12,16,24):
        c=Hybrid({i:['common','row'+str(i//64),'column'+str(i%64),'id'+str(i)] for i in range(4096)},width)
        for case in ['cross','specific','misleading','common']:
            ok=0
            costs=defaultdict(int)
            for i in range(0,4096,17):
                cues=['common','row'+str(i//64),'column'+str(i%64)]
                if case in ('specific','misleading'):cues.append('id'+str(i))
                if case=='misleading':cues.append('row'+str((i//64+1)%64))
                if case=='common':cues=['common']
                r,cost=c.query(cues,'hybrid')
                ok+=int((not r) if case=='common' else list(r)==[i])
                for k,n in cost.items():costs[k]+=n
            print(width,case,ok,dict(costs))
if __name__=='__main__':run()

~~~~~

## R8/intersect.py

~~~~~

from branch import build,words,pick,features,router,reserved,tests,facts,np
from sensitivity import Index
from train import load,say
from pathlib import Path
import json,sys
from collections import defaultdict
fresh=[
['Can you supply the vessel name for my report?','Which captain leads this expedition?','What was the starting city for Mira?','What stone was loaded as cargo?','Who takes delivery of the shipment?','Where does the recipient reside?','What shade does the light signal show?','When will the vessel dock at its destination?'],
['What should I write on the side of the boat?','Who gives orders on board Iris?','Where did the captain begin her journey?','Which goods were packed aboard the ship?','Whose parcel contains the jade?','Where would a letter addressed to Oren go?','What color would I see looking toward the island at night?','When should the dockworkers expect the ship?']]
from curriculum import forms
assert len({q.lower() for g in fresh for q in g}-{q.lower() for g in list(tests.values())+list(reserved.values())+forms for q in g})==16
class Catalog:
    def __init__(self,back,width=12):
        self.index={}
        self.df=defaultdict(int)
        for i,cues in back.items():
            for c in set(cues):
                if c not in self.index:self.index[c]=Index(width)
                self.index[c].add(i)
                self.df[c]+=1
    def query(self,tokens,mode):
        cues=sorted(set(tokens)&self.index.keys(),key=lambda c:(self.df[c],c))
        scanned=probes=nodes=0
        def walk(node):
            nonlocal nodes
            nodes+=1
            if node.leaf:yield from node.routes
            else:
                for sub in node.routes.values():yield from walk(sub)
        def lookup(c,i):
            nonlocal probes,nodes
            probes+=1
            t=self.index[c]
            while not t.leaf:
                nodes+=1
                t=t.routes.get(t.digit(i))
                if t is None:return False
            nodes+=1
            return i in t.routes
        cand=defaultdict(list)
        if mode=='intersect':
            if cues:
                for i in walk(self.index[cues[0]]):
                    scanned+=1
                    if all(lookup(c,i) for c in cues[1:]):cand[i]=cues
        else:
            for j,c in enumerate(cues):
                # Remaining positive terms cannot qualify a previously unseen ID.
                if mode=='prune' and sum(1/self.df[z] for z in cues[j:]) < 1-1e-12:
                    for i in cand:
                        cand[i].extend(z for z in cues[j:] if lookup(z,i))
                    break
                for i in walk(self.index[c]):
                    scanned+=1
                    cand[i].append(c)
        ranked={}
        for i in sorted(cand):
            score=sum(1/self.df[c] for c in sorted(cand[i]))
            if score>=1 or (mode=='intersect' and len(cues)>=2):ranked[i]=score
        return ranked,dict(scanned=scanned,probes=probes,nodes=nodes,known=len(cues))
def evaluate(e):
    old={r['q']:r for r in map(json.loads,Path(e+'-branch.jsonl').read_text(encoding='utf-8-sig').splitlines())}
    b=build()
    cat=Catalog(b.back)
    w=router(5)
    bricks=[load(e,i,'expandedGuard') for i in range(4)]
    groups=dict(original=tests['original'],**reserved,fresh1=fresh[0],fresh2=fresh[1])
    for kind,qs in groups.items():
        for i,q in enumerate(qs):
            cache={}
            for mode in ['scan','prune','intersect']:
                scores,cost=cat.query(words(q),mode)
                votes=np.zeros(5)
                for k,v in scores.items():votes[k//2]+=v
                if mode!='intersect':np.testing.assert_allclose(votes,b.vote(q),rtol=0,atol=1e-12)
                j=pick(w@features(q)+4*votes)
                if j not in cache:cache[j]=None if j==4 else say(bricks[j],q)
                y=cache[j]
                if q in old and mode=='scan':assert (j,y)==(old[q]['picked'],old[q]['out'])
                print(json.dumps(dict(engine=e,kind=kind,mode=mode,query=q,item=i,assigned=i//2,pick=j,
                      answer=y,expected=facts[i][1],hits=list(scores),**cost)),flush=True)
if __name__=='__main__':evaluate(sys.argv[1])

~~~~~

## R8/stress.py

~~~~~

from intersect import Catalog,build,words,reserved,fresh
import time,statistics,random,json
def bench(c,qs,label,rounds):
    modes=['scan','prune','intersect']
    timings={m:[] for m in modes}
    stats={m:dict(scanned=0,probes=0,nodes=0,correct=0,unique=0) for m in modes}
    for q,target in qs:
        results={}
        for m in modes:
            r,cost=c.query(q,m)
            results[m]=r
            for k in ['scanned','probes','nodes']:stats[m][k]+=cost[k]
            stats[m]['correct']+=int(target in r)
            stats[m]['unique']+=int(list(r)==[target])
        assert results['scan']==results['prune']
    for i in range(rounds):
        for m in modes[i%3:]+modes[:i%3]:
            start=time.perf_counter_ns()
            for q,_ in qs:c.query(q,m)
            timings[m].append((time.perf_counter_ns()-start)/1000/len(qs))
    for m in modes:print(json.dumps(dict(case=label,n=len(qs),mode=m,median_us=round(statistics.median(timings[m]),2),**stats[m])),flush=True)
rng=random.Random(42)
small=Catalog(build().back)
bench(small,[(words(q),i) for qs in [*reserved.values(),*fresh] for i,q in enumerate(qs)],'language',51)
for width in (4,12,24):
    n=4096
    c=Catalog({i:['common','row'+str(i//64),'column'+str(i%64),'id'+str(i)] for i in range(n)},width)
    ids=rng.sample(range(n),16)
    pairs=[['common','row'+str(i//64),'column'+str(i%64)] for i in ids]
    for name,qs in [('cross',pairs),('specific',[q+['id'+str(i)] for i,q in zip(ids,pairs)]),
                ('misleading',[q+['id'+str(i),'row'+str((i//64+1)%64)] for i,q in zip(ids,pairs)]),
                ('common',[['common']]*len(ids))]:
        bench(c,list(zip(qs,ids)),name+str(width),5)
for size in [7,63,500]:
    c=Catalog({i:rng.sample(range(64),rng.randint(1,12)) for i in range(size)})
    for _ in range(300):
        cues=rng.sample(range(70),rng.randint(0,14))
        assert c.query(cues,'scan')[0]==c.query(cues,'prune')[0]
print(json.dumps(dict(random_parity=900)))

~~~~~

## R8/hybrid.txt

~~~~~

mamba 48 all route and candidate sets unchanged {'scanned': 50, 'probes': 7, 'nodes': 56, 'known': 63}
gdn 48 all route and candidate sets unchanged {'scanned': 50, 'probes': 7, 'nodes': 56, 'known': 63}
4 cross 241 {'scanned': 15424, 'probes': 15665, 'nodes': 53502, 'known': 723}
4 specific 241 {'scanned': 241, 'probes': 723, 'nodes': 3856, 'known': 964}
4 misleading 241 {'scanned': 241, 'probes': 964, 'nodes': 4579, 'known': 1205}
4 common 241 {'scanned': 0, 'probes': 0, 'nodes': 0, 'known': 241}
8 cross 241 {'scanned': 15424, 'probes': 15665, 'nodes': 34463, 'known': 723}
8 specific 241 {'scanned': 241, 'probes': 723, 'nodes': 2651, 'known': 964}
8 misleading 241 {'scanned': 241, 'probes': 964, 'nodes': 3133, 'known': 1205}
8 common 241 {'scanned': 0, 'probes': 0, 'nodes': 0, 'known': 241}
12 cross 241 {'scanned': 15424, 'probes': 15665, 'nodes': 34945, 'known': 723}
12 specific 241 {'scanned': 241, 'probes': 723, 'nodes': 2410, 'known': 964}
12 misleading 241 {'scanned': 241, 'probes': 964, 'nodes': 2892, 'known': 1205}
12 common 241 {'scanned': 0, 'probes': 0, 'nodes': 0, 'known': 241}
16 cross 241 {'scanned': 15424, 'probes': 15665, 'nodes': 33017, 'known': 723}
16 specific 241 {'scanned': 241, 'probes': 723, 'nodes': 2169, 'known': 964}
16 misleading 241 {'scanned': 241, 'probes': 964, 'nodes': 2651, 'known': 1205}
16 common 241 {'scanned': 0, 'probes': 0, 'nodes': 0, 'known': 241}
24 cross 241 {'scanned': 15424, 'probes': 15665, 'nodes': 32535, 'known': 723}
24 specific 241 {'scanned': 241, 'probes': 723, 'nodes': 1928, 'known': 964}
24 misleading 241 {'scanned': 241, 'probes': 964, 'nodes': 2410, 'known': 1205}
24 common 241 {'scanned': 0, 'probes': 0, 'nodes': 0, 'known': 241}

~~~~~

## R8/LICENSE

~~~~~

# PolyForm Noncommercial License 1.0.0

<https://polyformproject.org/licenses/noncommercial/1.0.0>

Required Notice: Copyright Jonathan David Wint, built in close collaboration with Claude (Anthropic)

## Acceptance

In order to get any license under these terms, you must agree to them as both strict obligations and conditions to all your licenses.

## Copyright License

The licensor grants you a copyright license for the software to do everything you might do with the software that would otherwise infringe the licensor's copyright in it for any permitted purpose.  However, you may only distribute the software according to [Distribution License](#distribution-license) and make changes or new works based on the software according to [Changes and New Works License](#changes-and-new-works-license).

## Distribution License

The licensor grants you an additional copyright license to distribute copies of the software.  Your license to distribute covers distributing the software with changes and new works permitted by [Changes and New Works License](#changes-and-new-works-license).

## Notices

You must ensure that anyone who gets a copy of any part of the software from you also gets a copy of these terms or the URL for them above, as well as copies of any plain-text lines beginning with `Required Notice:` that the licensor provided with the software.  For example:

> Required Notice: Copyright Yoyodyne, Inc. (http://example.com)

## Changes and New Works License

The licensor grants you an additional copyright license to make changes and new works based on the software for any permitted purpose.

## Patent License

The licensor grants you a patent license for the software that covers patent claims the licensor can license, or becomes able to license, that you would infringe by using the software.

## Noncommercial Purposes

Any noncommercial purpose is a permitted purpose.

## Personal Uses

Personal use for research, experiment, and testing for the benefit of public knowledge, personal study, private entertainment, hobby projects, amateur pursuits, or religious observance, without any anticipated commercial application, is use for a permitted purpose.

## Noncommercial Organizations

Use by any charitable organization, educational institution, public research organization, public safety or health organization, environmental protection organization, or government institution is use for a permitted purpose regardless of the source of funding or obligations resulting from the funding.

## Fair Use

You may have "fair use" rights for the software under the law. These terms do not limit them.

## No Other Rights

These terms do not allow you to sublicense or transfer any of your licenses to anyone else, or prevent the licensor from granting licenses to anyone else.  These terms do not imply any other licenses.

## Patent Defense

If you make any written claim that the software infringes or contributes to infringement of any patent, your patent license for the software granted under these terms ends immediately. If your company makes such a claim, your patent license ends immediately for work on behalf of your company.

## Violations

The first time you are notified in writing that you have violated any of these terms, or done anything with the software not covered by your licenses, your licenses can nonetheless continue if you come into full compliance with these terms, and take practical steps to correct past violations, within 32 days of receiving notice.  Otherwise, all your licenses end immediately.

## No Liability

***As far as the law allows, the software comes as is, without any warranty or condition, and the licensor will not be liable to you for any damages arising out of these terms or the use or nature of the software, under any kind of legal claim.***

## Definitions

The **licensor** is the individual or entity offering these terms, and the **software** is the software the licensor makes available under these terms.

**You** refers to the individual or entity agreeing to these terms.

**Your company** is any legal entity, sole proprietorship, or other kind of organization that you work for, plus all organizations that have control over, are under the control of, or are under common control with that organization.  **Control** means ownership of substantially all the assets of an entity, or the power to direct its management and policies by vote, contract, or otherwise.  Control can be direct or indirect.

**Your licenses** are all the licenses granted to you for the software under these terms.

**Use** means anything you do with the software requiring one of your licenses.

~~~~~
