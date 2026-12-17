from match import *
from pathlib import Path
for e in ['mamba','gdn']:
    rows=[json.loads(s) for s in Path(e+'.jsonl').read_text(encoding='utf-8-sig').splitlines()]
    assert len(rows)==len(set(r['q'] for r in rows))==104
    bs=[load(e,i,'expandedGuard') for i in range(4)]
    recall=[say(bs[i//2],f[0]) for i,f in enumerate(facts)]
    assert recall==[f[1] for f in facts]
    for r in rows:
        a=match(focus(r['q']))[0]
        assert a==r['selected'] and r['cue']==(None if a is None else recall[a])
    print(e,'original 8/8; cue and selection parity 104/104')
    for k in ['clean','neighbor','other','embedded','unknown']:
        a=[r for r in rows if r['kind']==k]
        if k=='unknown':
            print('unknown abstain raw, cue',*[sum(r[x] is None for r in a) for x in ['raw','cue']])
            continue
        print(k,'n,old route,raw,new route,new raw,cue,abstain,wrong fact cue,no focus,decoy raw,decoy cue',len(a),
            sum(r['legacy']==r['item']//2 for r in a),sum(r['raw']==r['target'] for r in a),
            sum(r['selected']!=None and r['selected']//2==r['item']//2 for r in a),
            sum(r['focused_route_raw']==r['target'] for r in a),sum(r['cue']==r['target'] for r in a),
            sum(r['cue']==None for r in a),sum(r['cue']!=None and r['cue']!=r['target'] for r in a),
            sum(r['unfiltered']==r['item'] for r in a),
            *[sum(r['decoy']!=None and r[x]==recall[r['decoy']] for r in a) for x in ['raw','cue']])
    clean=[r for r in rows if r['kind']=='clean']
    for family in range(3):
        print('family',family,'raw,cue',*[sum(r[f]==r['target'] for r in clean if r['family']==family) for f in ['raw','cue']])
    for f in ['raw','cue']:
        print('clean hits per fact',f,[sum(r[f]==r['target'] for r in clean if r['item']==i) for i in range(8)])
    print('clean hits surviving embedded',sum(r['cue']==r['target'] and s['cue']==s['target'] for r,s in zip(clean,[r for r in rows if r['kind']=='embedded'])))

