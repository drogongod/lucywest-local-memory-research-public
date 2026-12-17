from pathlib import Path
import hashlib,sys,zipfile
desk=Path(sys.argv[1])
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def new(p,b):
    with p.open('xb') as f:f.write(b)
    assert p.read_bytes()==b
for p in Path('base').iterdir():assert sha(p)==sha(Path('../Lucy-Fork-R13/base')/p.name)
for p in Path('init').iterdir():assert sha(p)==sha(Path('../Lucy-Fork-R13/forks')/p.name)
for p in ['lightning.py','sealed.json']:assert sha(Path(p)) in Path('frozen.txt').read_text().lower()
for p in Path('.').glob('*.err'):assert not p.read_bytes(),p
assert len(list(Path('credit').glob('*.json')))==18
doc=Path('R14_HANDOFF.md').read_bytes()
tables=b'\n\n'.join(Path(s).read_bytes() for s in 'side.md credit.txt progress.md depth.md selective.md ledger.md'.split())
sources=b'\n'.join(b'## '+s.encode()+b'\n~~~~\n'+Path(s).read_bytes()+b'\n~~~~\n' for s in 'credit.py side.py progress.py selective.py depth.py lightning.py design.py test14.py bounded.py carry.py LICENSE'.split())
new(desk/'Lucy-R14-START.txt',doc)
new(desk/'Lucy-R14-REVIEW.md',doc+b'\n\n'+tables+b'\n\n'+sources)
new(desk/'Lucy-R14-credit.txt',Path('merits.txt').read_bytes())
z=desk/'Lucy-R14-review.zip'
files=sorted(p for p in Path('.').rglob('*') if p.is_file() and p.suffix not in ['.dll','.pyc'] and '__pycache__' not in p.parts and p.name not in ['audit.py','follow.md'])
with zipfile.ZipFile(z,'x',zipfile.ZIP_DEFLATED,compresslevel=2) as f:
    for p in files:f.write(p,p.as_posix())
with zipfile.ZipFile(z) as f:
    assert len(files)==len(f.infolist())
    for p in files:assert f.read(p.as_posix())==p.read_bytes()
new(z.with_suffix('.sha256'),(sha(z)+'  '+z.name+'\n').encode())
p=desk/'HANDOFF.md';old=p.read_bytes();add=b'\r\n\r\n'+doc
assert b'## Round 14 |' not in old
with p.open('ab') as f:f.write(add)
assert p.read_bytes()==old+add
print(len(files),'files checked',z.stat().st_size,'bytes',sha(z),len(old),'handoff bytes preserved')
