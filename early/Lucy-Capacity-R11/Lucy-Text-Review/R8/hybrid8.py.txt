from intersect import *
class Hybrid(Catalog):
    def query(self,tokens,mode):
        if mode!='hybrid':return super().query(tokens,mode)
        r,cost=super().query(tokens,'prune')
        # Use a crossing only when ordinary evidence has no qualified candidate.
        if r or cost['known']<2:return r,cost
        selective={t for t in tokens if t in self.index and 1<self.df[t]<self.size}
        if len(selective)<2:return r,cost
        x,extra=super().query(tokens,'intersect')
        for k in ['scanned','nodes','probes']:cost[k]+=extra[k]
        if len(x)==1:return {next(iter(x)):1.},cost
        return r,cost
    def __init__(self,back,width=12):
        super().__init__(back,width)
        self.size=len(back)
def run():
    cat=Hybrid(build().back)
    w=router(5)
    for e in ['mamba','gdn']:
        rows=[json.loads(s) for s in Path(e+'.jsonl').read_text(encoding='utf-8-sig').splitlines() if json.loads(s)['mode']=='scan']
        totals=defaultdict(int)
        for row in rows:
            q=row['query']
            ranks,cost=cat.query(words(q),'hybrid')
            v=np.zeros(5)
            for i,s in ranks.items():v[i//2]+=s
            j=pick(w@features(q)+4*v)
            assert j==row['pick'] and list(ranks)==row['hits']
            if row['kind']!='original':
                for key,value in cost.items():totals[key]+=value
        print(e,len(rows),'all route and candidate sets unchanged',dict(totals))
    for width in (4,8,12,16,24):
        c=Hybrid({i:['common','row'+str(i//64),'column'+str(i%64),'id'+str(i)] for i in range(4096)},width)
        for case in ['cross','specific','misleading','common']:
            ok=0
            costs=defaultdict(int)
            for i in range(0,4096,17):
                cues=['common','row'+str(i//64),'column'+str(i%64)]
                if case in ('specific','misleading'):cues.append('id'+str(i))
                if case=='misleading':cues.append('row'+str((i//64+1)%64))
                if case=='common':cues=['common']
                r,cost=c.query(cues,'hybrid')
                ok+=int((not r) if case=='common' else list(r)==[i])
                for k,n in cost.items():costs[k]+=n
            print(width,case,ok,dict(costs))
if __name__=='__main__':run()

