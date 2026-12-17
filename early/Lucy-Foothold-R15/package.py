from pathlib import Path
import json,sys,zipfile,hashlib
desk=Path(sys.argv[1])
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,data):
    with p.open('xb') as f:f.write(data)
    assert p.read_bytes()==data
def read(p):return json.loads(Path(p).read_text())
for folder in ['base','locks','side','fallback']:
    for p in Path(folder).glob('*'):assert sha(p)==sha(Path('../Lucy-Lightning-R14')/p)
for f in ['plan','test','spare','check']:
    assert len(Path(f+'.log').read_text().splitlines())==18 and not Path(f+'.err').read_bytes()
rows=[]
for path in sorted(Path('plans').glob('*.json')):
    tag=path.stem
    assert sha(path) in Path('decisions.txt').read_text().lower()
    assert sha(Path('reserve',path.name)) in Path('spare.txt').read_text().lower()
    p=read(path);d=read('tests/'+path.name);r=read('reserve/'+path.name)
    u=read('reserve/'+tag+'-check.json')
    for k,ls in d['rows'].items():
        for i,x in enumerate(ls):
            old=d['results']['None'][k][i]
            v={policy:d['results'][str(j)][k][i] for policy,j in p['selected'].items()}
            t=u['registered'][i] if k=='training' else u['test'][k][i]
            assert t[0]==old and t[1]==d['results'][str(r['target'])][k][i]
            rows.append(dict(start=tag,group=k,prompt=x['q'],truth=x['a'],before=old,choices=v,secured=r['secure'],takeover=t))
assert len(rows)==18*(90+9+180+45)
doc=Path('R15_HANDOFF.md').read_bytes();ledger=Path('ledger.md').read_bytes()
sources=b'\n'.join(b'## '+p.encode()+b'\n~~~~\n'+Path(p).read_bytes()+b'\n~~~~\n' for p in ['trial.py','replace_test.py','report.py','progress.py','selective.py','LICENSE'])
put(desk/'Lucy-R15-START.txt',doc)
put(desk/'Lucy-R15-REVIEW.md',doc+b'\n'+ledger+b'\n'+sources)
put(desk/'Lucy-R15-predictions.txt',''.join(json.dumps(x)+'\n' for x in rows).encode())
z=desk/'Lucy-R15-review.zip'
files=sorted(p for p in Path('.').rglob('*') if p.is_file() and p.name not in ['release.py','reserve.py','reserve.err','reserve.log','train.err','train.log','frozen.txt'] and p.suffix!='.pyc')
with zipfile.ZipFile(z,'x',zipfile.ZIP_DEFLATED,compresslevel=2) as f:
    for p in files:f.write(p,p.as_posix())
with zipfile.ZipFile(z) as f:
    assert len(f.infolist())==len(files)
    for p in files:assert f.read(p.as_posix())==p.read_bytes()
put(z.with_suffix('.sha256'),(sha(z)+'  '+z.name+'\n').encode())
p=desk/'HANDOFF.md';old=p.read_bytes()
assert b'## Round 15 |' not in old
addition=b'\r\n\r\n'+doc+b'\n'+ledger
with p.open('ab') as f:f.write(addition)
assert p.read_bytes()==old+addition
print(len(rows),'records',len(files),'verified',sha(z),len(old),'handoff bytes preserved')
