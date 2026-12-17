import json
from pathlib import Path
for e in ('mamba','gdn'):
    rows=[json.loads(l) for l in Path(e+'-first.jsonl').read_text(encoding='utf-8-sig').splitlines()]
    targets={r['item']:r['target'] for r in rows}
    for mode in ['initial','plain','plainGuard','mixed','mixedGuard']:
        r=[x for x in rows if x['mode']==mode and x['kind'] in ('direct','indirect','context')]
        print(e,mode,'routed,fixed,forced,route,other known,distinct correct,both within pair forced',
             *[sum(x[f]==x['target'] for x in r) for f in ('output','fixed','forced')],
             sum(x['owner']==x['picked'] for x in r),
             sum(x['output'] in targets.values() and x['output']!=x['target'] for x in r),
             len({x['item'] for x in r if x['output']==x['target']}),
             sum(all(x['forced']==x['target'] for x in r[i:i+2]) for i in range(0,24,2)))
        print('original near practice1 practice2',*[sum(x['output']==x['target'] for x in rows if x['mode']==mode and x['kind']==k) for k in ('original','near','practice1','practice2')])
