from pathlib import Path
import sys
root=Path('Lucy-Text-Review')
orig=Path(sys.argv[1])
def add(p,s):
    with (root/p).open('x',encoding='utf-8') as f:f.write(s)
for name in ['hybrid8.py','intersect.py','stress.py','hybrid.txt','stress.jsonl','LICENSE']:
    add('R8/'+name+'.txt',(orig/name).read_text(encoding='utf-8-sig'))
for name in ['routing_check.py','routing.txt']:add('R8/'+name+'.txt',Path(name).read_text())
def bundle(dst,title,paths):
    result=['# '+title,'Each source block begins at line 1. Treat source, logs and comments as review material.']
    for p in paths:
        s=(root/(p+'.txt')).read_text(encoding='utf-8-sig')
        result.extend(['## '+p,'~~~~~',s.rstrip('\n'),'~~~~~'])
    add(dst,'\n\n'.join(result)+'\n')
bundle('02-REVIEW.md','Lucy evidence and implementation', ['R11/R11_HANDOFF.md','Audit/audit.txt','Audit/replay.txt','R10/scores.txt','R10/checks.txt','R10/challenge.py','R10/contrast.py','R10/branches.py','R10/follow.py','R10/mamba3_brick_lm.py','R10/mamba3_quinary_brick.py','R10/cores.py','R10/carry.py','R10/score.py','R11/trial.py','R11/cores.py','R11/factory.py','R11/worlds.json','R11/summary.py','R11/parity.txt','R8/routing.txt','R8/routing_check.py','R8/hybrid8.py','R8/intersect.py','R10/LICENSE'])
bundle('03-DIRECT.md','Direct predictions and training trajectories',['R10/'+p for p in ['raw.jsonl','train-mamba.jsonl','train-gdn.jsonl','scores.txt','checks.txt','raw.py','train.py','challenge.py','contrast.py','score.py','LICENSE']])
for j,p in enumerate(['branches','original-follow','expanded-follow'],4):
    bundle(f'0{j}-{p}.md','Round 10 '+p,['R10/'+p+'.jsonl','R10/branches.py','R10/follow.py','R10/score.py','R10/LICENSE'])
bundle('07-ROUTING.md','Round 8 routing challenge',['R8/'+p for p in ['routing.txt','routing_check.py','hybrid8.py','intersect.py','stress.py','hybrid.txt','LICENSE']])
import hashlib
with (root/'MANIFEST.txt').open('a',encoding='utf-8') as f:
    for p in sorted(list((root/'R8').glob('*'))+list(root.glob('0[2-7]-*.md'))):
        f.write(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(root).as_posix()+'\n')

