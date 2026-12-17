from pathlib import Path
import hashlib,json
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
if __name__=='__main__':
 root=Path(__file__).resolve().parent
 entries=[s.split('  ',1) for s in (root/'FILES.sha256').read_text('utf8').splitlines()]
 expected={n:h for h,n in entries}
 actual={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}-{'FILES.sha256'}
 if len(expected)!=len(entries) or actual!=set(expected):raise RuntimeError(actual^set(expected))
 for n,h in expected.items():
  if sha(root/n)!=h:raise RuntimeError(n)
 rows=json.loads((root/'ORIGINS.json').read_text('utf8'))
 for src,n,size,h in rows:
  if expected[n]!=h or (root/n).stat().st_size!=size:raise RuntimeError(n)
 print('Verified',len(expected),'manifest entries and',len(rows),'copied source records.')

