from report import *
import zipfile
desk=Path(sys.argv[1])
def write(p,b):
    with p.open('xb') as f:f.write(b)
    assert p.read_bytes()==b
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for file in ['control.py','protocol.json']:assert sha(Path(file)) in Path('frozen.txt').read_text().lower()
for p in Path('base').iterdir():assert sha(p)==sha(Path('../Lucy-Teacher-R12/base')/p.name)
for k in ['train','test','fork','extra','fork-reload','extra-reload','random48','random48-reload']:
    assert len(Path(k+'.log').read_text().splitlines())==18
    assert not Path(k+'.err').read_bytes()
notes=Path('R13_HANDOFF.md').read_bytes()
ledger=Path('compare_final.md').read_bytes()+b'\n'+Path('ledger.md').read_bytes()
assert b'## Round 13' in notes
items=[]
for job in jobs:
    sets=datasets(job);pred=allscores(job);pred['random48']={k:x['out'] for k,x in read('scores/'+stem(*job)+'-random48.json')['random'].items()}
    for k,rows in sets.items():
        for i,x in enumerate(rows):
            items.append(dict(job=job,group=k,index=i,**x,outputs={a:y[k][i] for a,y in pred.items()}))
write(desk/'Lucy-R13-predictions.txt',''.join(json.dumps(x)+'\n' for x in items).encode())
write(desk/'Lucy-R13-START.txt',notes)
write(desk/'Lucy-R13-REVIEW.md',notes+b'\n'+ledger+b'\n'+b'\n'.join(b'## '+k.encode()+b'\n~~~~\n'+Path(k).read_bytes()+b'\n~~~~\n' for k in ['compare_final.py','random48.py','control.py','fork.py','extra.py','test_controls.py','report.py','shared.py','carry.py','LICENSE']))
z=desk/'Lucy-R13-review.zip'
files=sorted(p for p in Path('.').rglob('*') if p.is_file() and p.suffix not in ['.dll','.pyc'] and '__pycache__' not in p.parts)
with zipfile.ZipFile(z,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=2) as a:
    for p in files:a.write(p,p.as_posix())
with zipfile.ZipFile(z) as a:
    assert len(a.infolist())==len(files)
    for p in files:assert a.read(p.as_posix())==p.read_bytes()
write(z.with_suffix('.sha256'),(sha(z)+'  '+z.name+'\n').encode())
master=desk/'HANDOFF.md'
old=master.read_bytes()
assert b'## Round 13 |' not in old
addition=b'\r\n\r\n'+notes+b'\n'+ledger.split(b'## Per start')[0]
with master.open('ab') as f:f.write(addition)
assert master.read_bytes()==old+addition
print('Verified',len(files),'archive members',len(items),'prediction rows',z.stat().st_size,'zip bytes',len(old),'prior handoff bytes',sha(z))
