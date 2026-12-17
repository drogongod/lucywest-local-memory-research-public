from pathlib import Path
import itertools,json,sys,hashlib,math,time
import numpy as np,torch
from torch.nn import functional as F
from factory import make
from concurrent.futures import ProcessPoolExecutor
worlds=json.loads(Path('worlds.json').read_text())
topics={k:s.split('|') for k,s in dict(
ship='ship name|captain|departure port|cargo|recipient|island|beacon color|arrival time|storage place',
stage='troupe name|director|rehearsal city|play subject|lead actor|coat fabric|curtain color|opening time|hiding place',
farm='orchard name|owner|fruit|harvest month|buyer|shop city|sign color|container|van energy source').items()}
pairs=list(itertools.product(worlds,[5,17,43]))
jobs=[(w,s,e) for w,s in pairs for e in ['gdn','mamba']]
def stem(w,s,e):return f'{w}-{s}-128-{e}'
def read(p):return json.loads(Path(p).read_text())
def save(p,r):
    with Path(p).open('x') as f:json.dump(r,f,indent=1)
def load(job,path=None):
    m=make(job[2],128,job[1])
    with np.load(path or 'base/'+stem(*job)+'.npz',allow_pickle=False) as f:m.load_state(f)
    return m
def single(m,q):return m.generate(list(q.encode()),dict(enumerate(map(chr,range(256)))),n=6,temp=0)
@torch.no_grad()
def gen(m,qs):
    out=[]
    for start in range(0,len(qs),10):
        seq=[list(q.encode()) for q in qs[start:start+10]]
        for _ in range(6):
            n=max(map(len,seq))
            x=torch.tensor([a+[0]*(n-len(a)) for a in seq])
            y=m._forward(x)[range(len(seq)),[len(a)-1 for a in seq]].argmax(-1).tolist()
            for a,t in zip(seq,y):a.append(t)
        out.extend(bytes(a[-6:]).decode('latin1') for a in seq)
    return out

