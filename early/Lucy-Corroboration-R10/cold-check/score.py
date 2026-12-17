from pathlib import Path
import json
def rows(s):return [json.loads(x) for x in Path(s+'.jsonl').read_text(encoding='utf-8-sig').splitlines()]
def report(ls,key):
    k='a' if key=='out' else 't'
    d='wrong' if key=='out' else 'd'
    assert all(x['t']==y['d'] and x['d']==y['t'] for x,y in zip(ls[::2],ls[1::2]))
    hits=[r[key]==r[k] for r in ls]
    print(key,'n/correct/distractor/abstain/both',len(ls),sum(hits),sum(r[key]==r[d] for r in ls),sum(r[key]==None for r in ls),sum(x and y for x,y in zip(hits[::2],hits[1::2])))
for e in ['mamba','gdn']:
    print(e)
    for mode in ['expandedGuard','contrast']:
        print(mode)
        report([r for r in rows('raw') if r['engine']==e and r['mode']==mode],'out')
    for file in ['branches','original-follow','expanded-follow']:
        ls=[r for r in rows(file) if r['engine']==e]
        assert len(ls)==(64 if file=='branches' else 144)
        a=[r for r in ls if not r.get('neither')]
        print(file)
        for k in ['lex','neural','both']:report(a,k)
        if file!='branches':
            print('false decisions/16',sum(r['both']!=None for r in ls if r.get('neither')))
            print('families both',*[sum(r['both']==r['t'] for r in a if r['group']==j) for j in range(8)])

