import subprocess,sys,shutil,json,hashlib
from pathlib import Path
src=Path(sys.argv[1]).resolve()
dest=Path('replay10')
dest.mkdir()
for p in [*src.glob('*.py'),src/'LICENSE']:
    shutil.copy2(p,dest)
shutil.copytree(src/'models',dest/'models')
def run(name,capture=False):
    out=subprocess.check_output([sys.executable,'-B',name+'.py'],cwd=dest)
    if capture:(dest/(name+'.jsonl')).write_bytes(out)
run('raw',True)
run('branches',True)
run('follow')
for key in ['raw','branches','original-follow','expanded-follow','role-practice']:
    def rows(folder):return [json.loads(line) for line in (folder/(key+'.jsonl')).read_text(encoding='utf-8-sig').splitlines()]
    before,after=rows(src),rows(dest)
    assert before==after,key
    print(key,len(after),'fresh records equal')
for p in sorted((dest/'models').glob('*.npz')):
    assert p.read_bytes()==(src/'models'/p.name).read_bytes()
    print(p.name,hashlib.sha256(p.read_bytes()).hexdigest())
