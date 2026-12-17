from pathlib import Path
import json
for e in ['gdn','mamba']:
    data=Path(e+'-first.jsonl').read_bytes()
    assert data==Path(e+'-restart.jsonl').read_bytes()
    rows=[json.loads(s) for s in data.decode('utf-8-sig').splitlines()]
    assert len(rows)==280
    print(e,'restart matched',len(rows))
    for m in ['initial','plain','plainGuard','mixed','mixedGuard']:
        print(m)
        for k in ['original','near','practice1','practice2','direct','indirect','context','unseen']:
            a=[r for r in rows if r['mode']==m and (r['kind'] in ('direct','indirect','context') if k=='unseen' else r['kind']==k)]
            print(k,len(a),*[sum(r[f]==r['target'] for r in a) for f in ['output','fixed','forced']],sum(r['picked']==r['owner'] for r in a))
