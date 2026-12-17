"""Explicit teaching only, CPU, one writer. Separate checkpoint from historical tests."""
from guarded import Guard
from pathlib import Path
import argparse,torch
torch.set_num_threads(1)
from wording import normalize
p=argparse.ArgumentParser()
p.add_argument('--normalize',action='store_true')
p.add_argument('prompt')
p.add_argument('--teach')
p.add_argument('--bytes',type=int,default=8)
p.add_argument('--merge',action='store_true')
a=p.parse_args()
path=Path(__file__).resolve().with_name('live-guarded.npz')
c=Guard.read(path) if path.exists() else Guard(256,64,5)
if a.teach is not None:
    i=c.teach(a.prompt,a.teach)
    if i is None:raise SystemExit('Rejected update. Previous checkpoint unchanged.')
    c.write(path)
if a.merge:
    n=c.consolidate()
    print('accepted merges',n)
    if n:c.write(path)
print(ascii(c.ask(normalize(c,a.prompt) if a.normalize else a.prompt,a.bytes).encode('latin1').decode(errors='replace')))


