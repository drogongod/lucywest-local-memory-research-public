from pathlib import Path
import hashlib,sys,zipfile,shutil
desk=Path(sys.argv[1])
folder=Path('Lucy-Text-Review')
doc=desk/'HANDOFF.md'
old=doc.read_bytes()
report=Path('R11_HANDOFF.md').read_bytes()
assert b'## Round 11' not in old and len(report)>1500
manifest=(folder/'MANIFEST.txt').read_text().splitlines()
for line in manifest:
    digest,name=line.split('  ',1)
    assert hashlib.sha256((folder/name).read_bytes()).hexdigest()==digest
paths=[p for p in folder.rglob('*') if p.is_file()]
assert len(paths)==len(manifest)+1 and all(p.suffix in ['.md','.txt'] for p in paths)
for p in paths:p.read_text(encoding='utf-8-sig')
z=desk/'Lucy-R11-review.zip'
files=sorted(p for p in Path('.').rglob('*') if p.is_file() and p.suffix not in ('.dll','.exp','.obj','.lib','.pyc') and '__pycache__' not in p.parts)
with zipfile.ZipFile(z,'x',zipfile.ZIP_DEFLATED) as a:
    for p in files:a.write(p,p.as_posix())
with zipfile.ZipFile(z) as a:
    assert a.testzip() is None and len(files)==len(a.infolist())
    for p in files:assert p.read_bytes()==a.read(p.as_posix())
with z.with_suffix('.sha256').open('x') as f:f.write(hashlib.sha256(z.read_bytes()).hexdigest()+'  '+z.name+'\n')
shutil.copytree(folder,desk/folder)
for p in paths:assert (desk/p).read_bytes()==p.read_bytes()
with doc.open('ab') as f:f.write(b'\r\n\r\n'+report)
assert doc.read_bytes()==old+b'\r\n\r\n'+report
print('Verified text files',len(paths),'archive members',len(files),'ZIP bytes',z.stat().st_size,'handoff original bytes preserved',len(old))
