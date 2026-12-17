from pathlib import Path
import hashlib,zipfile,json,sys
desk=Path(sys.argv[1])
doc=Path('R12_HANDOFF.md').read_bytes()
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert len(list(Path('scores').glob('*.json')))==18
for p in Path('base').glob('*'):assert digest(p)==digest(Path('../Lucy-Capacity-R11/results')/p.name)
for p in ['lesson.py','sealed.json']:assert digest(Path(p)) in Path('frozen.txt').read_text().lower()
def new(path,body):
    with path.open('xb') as f:f.write(body)
    assert path.read_bytes()==body
review=desk/'Lucy-R12-REVIEW.md'
new(review,doc+b'\n'+b'\n'.join(b'## '+p.encode()+b'\n\n~~~~\n'+Path(p).read_bytes()+b'\n~~~~\n' for p in ['lesson.py','seal.py','evaluate.py','report.py','parity.txt','reload.log','LICENSE']))
for name,folder in [('lessons','lessons'),('outputs','scores')]:
    lines=[]
    for path in sorted(Path(folder).glob('*.json')):
        r=json.loads(path.read_text())
        if folder=='lessons':
            for key in ['orig','ask','swap','audit']:
                for x in r[key]:lines.append(dict(start=path.stem,kind=key,**x))
        else:
            for k in ['base','teacher','challenge']:
                for group,x in r[k]['sets'].items():lines.append(dict(start=path.stem,arm=k,kind=group,**x))
    body=''.join(json.dumps(x)+'\n' for x in lines).encode()
    new(Path(name+'.txt'),body)
    new(desk/('Lucy-R12-'+name+'.txt'),body)
new(desk/'Lucy-R12-START.txt',doc)
files=sorted(p for p in Path('.').rglob('*') if p.is_file() and p.suffix not in ['.dll','.pyc'] and '__pycache__' not in p.parts)
z=desk/'Lucy-R12-review.zip'
with zipfile.ZipFile(z,'x',compression=zipfile.ZIP_DEFLATED) as a:
    for p in files:a.write(p,p.as_posix())
with zipfile.ZipFile(z) as a:
    assert a.testzip()==None and len(files)==len(a.infolist())
    for p in files:assert a.read(p.as_posix())==p.read_bytes()
new(z.with_suffix('.sha256'),(digest(z)+'  '+z.name+'\n').encode())
master=desk/'HANDOFF.md';old=master.read_bytes()
assert b'## Round 12 |' not in old
with master.open('ab') as f:f.write(b'\r\n\r\n'+doc)
assert master.read_bytes()==old+b'\r\n\r\n'+doc
print('Verified',len(files),'files',z.stat().st_size,'bytes. Preserved',len(old),'handoff bytes.',digest(z))
