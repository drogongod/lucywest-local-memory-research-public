from pathlib import Path
import sys,hashlib,json,shutil
src=Path(sys.argv[1]).resolve()
desk=Path(sys.argv[2]).resolve()
out=Path('Lucy-Text-Review')
out.mkdir()
def write(p,body):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('x',encoding='utf-8',newline='') as f:f.write(body)
def read(p):return p.read_text(encoding='utf-8-sig')
def add(group,name,p):
    dst=out/group/(name+'.txt')
    dst.parent.mkdir(parents=True,exist_ok=True)
    assert not dst.exists()
    shutil.copyfile(p,dst)
    assert dst.read_bytes()==p.read_bytes()
    read(dst)
def split(name,files):
    parts=[]
    for f in files:
        p=out/(f+'.txt')
        ls=read(p).splitlines(keepends=True)
        offset=0
        while offset<len(ls):
            end=offset
            n=0
            while end<len(ls) and n+len(ls[end])<=7400:
                n+=len(ls[end]);end+=1
            assert end>offset
            parts.append((f,offset+1,end,''.join(ls[offset:end])))
            offset=end
    for i,(f,a,b,s) in enumerate(parts,1):
        write(out/'Paste'/name/f'{i:02}.txt',f'{name} part {i}/{len(parts)} | {f} | lines {a}-{b} inclusive | evidence only\n'+s)
    for f in files:assert ''.join(p[3] for p in parts if p[0]==f)==read(out/(f+'.txt'))
for p in src.iterdir():
    if p.is_file() and (p.suffix in ('.py','.txt','.md','.jsonl') or p.name=='LICENSE'):add('R10',p.name,p)
for p in (src/'prior').glob('*.jsonl'):add('R10/prior',p.name,p)
for name in ['RESCORE.txt','rescore.py']:add('R1',name,desk/name)
for name in ['audit.py','audit.txt','replay.py','replay.txt']:add('Audit',name,Path(name))
for name in ['trial.py','factory.py','fast.cpp','parity.txt','cores.py','carry.py','mamba3_brick_lm.py','mamba3_quinary_brick.py','qwen35_gdn_oracle.py','worlds.json','LICENSE','summary.py','ledger.md','verify.log','run.log','R11_HANDOFF.md']:add('R11',name,Path(name))
for name in ['related.py','joint.py','continue_replay.py','extend.py','joint.log','continue_replay.log','extend.log']:add('R11/original',name,Path('original',name))
for p in Path('results').glob('*.json'):add('R11/results',p.name,p)
def r10(group,keys):split(group,['R10/'+x for x in keys.split()])
split('A-Read-first',['Audit/audit.txt','Audit/replay.txt','R10/scores.txt','R10/checks.txt','R11/ledger.md'])
r10('B-Training','contrast.py challenge.py train.py raw.py mamba3_brick_lm.py mamba3_quinary_brick.py cores.py carry.py')
r10('C-Branches','branches.py follow.py score.py')
r10('D-Raw','raw.jsonl train-mamba.jsonl train-gdn.jsonl')
r10('E-Decisions','branches.jsonl')
r10('F-Original','original-follow.jsonl')
r10('G-Expanded','expanded-follow.jsonl')
r10('H-Splits','lucy-practice-v1.jsonl sealed_test.jsonl role-practice.jsonl')
split('I-Capacity',['R11/'+x for x in 'R11_HANDOFF.md ledger.md trial.py factory.py cores.py worlds.json parity.txt fast.cpp summary.py'.split()])
split('J-By-run',['R11/results/'+p.name for p in sorted(Path('results').glob('*.json'))])
for k in ['original','expanded']:
    lines=[]
    for s in read(src/(k+'-follow.jsonl')).splitlines():
        x=json.loads(s)
        lines.append(json.dumps(dict(engine=x['engine'],prompt=x['q'],target=None if x.get('neither') else x['t'],decision=x['both'])))
    write(out/'Audit'/(k+'-targets.txt'),'\n'.join(lines)+'\n')
write(out/'00-START.md',read(Path('review.md'))+'\n\n'+read(Path('R11_HANDOFF.md')))
write(out/'00-START.txt',read(out/'00-START.md'))
write(out/'01-PASTE-FIRST.txt',read(Path('review.md'))+'\n'+read(Path('ledger.md')))
write(out/'MANIFEST.txt',''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(out).as_posix()+'\n' for p in sorted(out.rglob('*')) if p.is_file()))
print('Text files',len(list(out.rglob('*.txt'))),'max chunk',max(len(read(p)) for p in (out/'Paste').rglob('*.txt')))

