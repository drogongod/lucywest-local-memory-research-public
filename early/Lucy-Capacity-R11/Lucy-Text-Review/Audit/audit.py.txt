from pathlib import Path
import json,sys,collections,math,subprocess,hashlib
src=Path(sys.argv[1]).resolve()
def rows(file):return [json.loads(x) for x in (src/(file+'.jsonl')).read_text(encoding='utf-8-sig').splitlines()]
train=rows('lucy-practice-v1')
test=rows('sealed_test')
assert len(set(x['prompt'] for x in train))==len(train)==96
assert not {x['prompt'] for x in train}&{x['q'] for x in test}
for k in ('requested','distractor'):assert collections.Counter(x[k] for x in train)==dict.fromkeys(range(8),12)
values=[' '+x+'.' for x in 'Iris Mira Lima jade Oren Nilo blue dawn'.split()]
for x in train:
    i,j=x['requested'],x['distractor']
    assert x['completion']==values[i] and x['decoy_answer']==values[j] and x['used_in_direct_trial']==(i//2==j//2)
print('R10 verified practice 96 unique and balanced, direct',sum(x['used_in_direct_trial'] for x in train),'ending in ?',sum(x['prompt'].endswith('?') for x in train),'exact overlap 0')
def norm(p):return p.read_text(encoding='utf-8-sig').splitlines()
for p in sorted(src.glob('*.jsonl')):
    assert norm(p)==norm(src/'cold-check'/p.name),p.name
proc=subprocess.check_output([sys.executable,'-B','score.py'],cwd=src).decode()
assert proc.strip().splitlines()==(src/'scores.txt').read_text(encoding='utf-8-sig').strip().splitlines()
print('All top-level JSONL files equal the saved cold-check line by line. Fresh score.py matches scores.txt.')
for eng in ['mamba','gdn']:
    print(eng)
    raw=[x for x in rows('raw') if x['engine']==eng]
    print('raw group, before/after [correct, decoy, pair successes] out of 8 singles and 4 swaps')
    for g in range(4):
        ls=[x for x in raw if x['group']==g]
        def metrics(mode):
            a=[x for x in ls if x['mode']==mode]
            hits=[x['out']==x['a'] for x in a]
            assert len(a)==8
            return [sum(hits),sum(x['out']==x['wrong'] for x in a),sum(i and j for i,j in zip(hits[::2],hits[1::2]))]
        print(g,metrics('expandedGuard'),metrics('contrast'))
    print('dataset n, both right / lex only / neural only / both missed, phi of misses, joint false decisions on nulls')
    for f in ['branches','original-follow','expanded-follow']:
        ls=[x for x in rows(f) if x['engine']==eng]
        a=[x for x in ls if not x.get('neither')]
        counts=collections.Counter((x['lex']==x['t'],x['neural']==x['t']) for x in a)
        b,c,d,e=[counts[z] for z in [(1,1),(1,0),(0,1),(0,0)]]
        den=math.sqrt((b+c)*(b+d)*(e+c)*(e+d))
        print(f,len(a),[b,c,d,e],round((b*e-c*d)/den,3) if den else 'undefined',sum(x['both']!=None for x in ls if x.get('neither')) if f!='branches' else '-')
        assert all(x['both']==(x['lex'] if x['lex']==x['neural'] else None) for x in ls)
print('Raw swaps by item. Entries are exact JSON strings. + target, - distractor, . other')
for eng in ['mamba','gdn']:
    r=[x for x in rows('raw') if x['engine']==eng]
    a,b=r[:32],r[32:]
    for u,v in zip(a,b):
        assert u['q']==v['q'] and u['mode']=='expandedGuard' and v['mode']=='contrast'
        def fmt(x):return ('+' if x['out']==x['a'] else '-' if x['out']==x['wrong'] else '.')+json.dumps(x['out'])
        print(eng,u['group'],u['t'],u['d'],fmt(u),fmt(v),u['q'])
