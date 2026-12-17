from pathlib import Path as P
import sys,zipfile,hashlib,re
desk=P(sys.argv[1])
def put(p,b):
 with p.open('xb') as f:f.write(b)
 assert p.read_bytes()==b
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for folder in ['base','locks','side','fallback','plans']:
 for p in P(folder).glob('*'):assert sha(p)==sha(P('../Lucy-Foothold-R15')/p)
for file in ['train','reload']:
 assert len(P(file+'.log').read_text().splitlines())==18 and not P(file+'.err').read_bytes()
for name in ['frozen.txt','choices.txt']:
 pairs=re.findall(r'Hash\s+: (\w+)\s+Path\s+: ([^\n]+)',P(name).read_text())
 print(name,len(pairs))
 assert pairs and all(sha(P(p))==h.lower() for h,p in pairs)
doc=P('R16_HANDOFF.md').read_bytes()+b'\n'+P('verified.md').read_bytes()
master=desk/'HANDOFF.md';old=master.read_bytes()
assert b'## Round 16 |' not in old
z=desk/'Lucy-R16-review.zip'
files=[p for p in sorted(P('.').rglob('*')) if p.is_file() and p.name not in ('report.py','ledger.md','predictions.txt') and p.suffix not in ['.dll','.pyc']]
with zipfile.ZipFile(z,'x',zipfile.ZIP_DEFLATED,compresslevel=2) as f:
 for p in files:f.write(p,p.as_posix())
with zipfile.ZipFile(z) as f:
 assert all(f.read(p.as_posix())==p.read_bytes() for p in files)
put(P(str(z)+'.sha256'),(sha(z)+'  '+z.name+'\n').encode())
put(desk/'Lucy-R16-START.txt',doc)
put(desk/'Lucy-R16-REVIEW.md',doc+b''.join(('\n\n### '+p.name+'\n\n~~~python\n').encode()+p.read_bytes()+b'\n~~~\n' for p in files if p.suffix=='.py'))
put(desk/'Lucy-R16-predictions.txt',P('verified-predictions.txt').read_bytes())
assert master.read_bytes()==old
with master.open('ab') as f:f.write(b'\n\n'+doc)
assert master.read_bytes()==old+b'\n\n'+doc
print(len(files),sha(z))
