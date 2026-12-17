import os,ctypes
if os.name=='nt':assert ctypes.windll.kernel32.SetPriorityClass(ctypes.c_void_p(-1),0x4000)
from side import *
def design(w):
    d=read('sealed.json')[w];u=topics[w];f=worlds[w]
    train=list({x['q']:x for x in d['train']}.values())
    def make(frame,k,ask,null):
        rows=[]
        for i in range(9):
            j=(i+k)%9
            for x,y in [(i,j),(j,i)]:
                for rev in (False,True):
                    parts=[frame[0].format(u[x]),frame[1].format(u[y])]
                    rows.append(dict(q=' '.join(parts[::-1] if rev else parts),a=f[x][1],neg=f[y][1]))
            rows.append(dict(q=ask.format(u[i]),a=f[i][1],neg=None))
            rows.append(dict(q=null.format(u[i],u[j]),a=NONE,neg=None))
        return rows
    dev=make(['Specify the {}.','Forget about the {}.'],3,'What was recorded for the {}?','Leave the {} and the {} out.')
    blind=make(['Please name the {}.','The {} is beside the point.'],4,'Which entry gives the {}?','Neither the {} nor the {} matters.')
    blind+=make(['Give us the {}.','Put the {} aside.'],1,'Could I get the {}?','No need for the {} or the {}.')
    hist=sum([v for k,v in d['test'].items() if k!='old'],[])
    assert len({x['q'] for x in train+dev+blind+hist})==len(train+dev+blind+hist)
    return dict(train=train,dev=dev,blind=blind,hist=hist)
class Context:
    def __init__(self,job,test):
        self.tag=name=stem(*job);self.model=load(job)
        d=read('split.json')[job[0]];self.rows=d['train']+d['dev']
        if test:self.rows+=d['blind']+d['hist']
        self.nodes,st,self.t,self.a=unpack('locks/'+name+'-keep.npz')
        self.L=np.stack([levels(x) for x in st]);self.root=roots(self.nodes)
        self.fb=read('fallback/'+name+'.json')
        self.X=[];self.g=[];self.N=[]
        with np.load('side/'+name+'.npz',allow_pickle=False) as p:
            keys=unit(p['keys'].astype('f'));cuts=p['cuts']/100000
            inc=np.stack([p[f'{i}_level'].reshape(6,256) for i in range(len(keys))]).astype('f')
        self.extra=[]
        for group in (['train','dev','blind','hist'] if test else ['train','dev']):
            feat=features(self.model,[r['q'] for r in d[group]])
            x=matrices(feat);self.X.extend(x)
            self.g.extend(activation(np.stack(list(feat.values())),self.nodes))
            for q,sims in zip(feat,np.einsum('ik,jk->ij',x,keys)):
                self.N.append(seednoise(job,'blind'+q,len(self.nodes)))
                self.extra.append(inc[sims>cuts].sum(0))
        self.X=np.stack(self.X);self.g=np.stack(self.g);self.cache={}
        self.eligible=[x['j'] for x in read('plans/'+name+'.json')['candidates'] if len(x['lost'])==1 and x['lost']==x['unsafe']][:5]
    def raw(self,i,drops):
        key=(i,tuple((j,s) for j,s in drops if self.g[i,j]>0))
        if key not in self.cache:
            g=self.g[i].copy()
            for j,s in key[1]:g[j]*=1-s
            z=score(g,self.L,self.root,self.t,self.a,self.N[i])[2]
            if z is None:
                q=self.rows[i]['q']
                if q not in self.fb:self.fb[q]=single(self.model,q)
                self.cache[key]=self.fb[q]
            else:self.cache[key]=z+self.extra[i]
        return self.cache[key]
    def run(self,drops,spares,which):
        results=[]
        for i in which:
            z=self.raw(i,drops)
            if not isinstance(z,str):
                for k,cut,c,amp in spares:
                    if float((self.X[i]*self.X[k]).sum())>cut/100000:z=z+amp*levels(c)
            results.append(z)
        return results
def answer(z):return z if isinstance(z,str) else response(z)
def losses(c,old,new):
    return [i for i,(a,b) in enumerate(zip(old,new)) if answer(a)==c.rows[i]['a'] and answer(b)!=answer(a)]
def save_state(p,ss):
    obj={'keys':np.array([(i,cut) for i,cut,s,w in ss],dtype='i4')}
    for k,(_,_,s,_) in enumerate(ss):obj.update({str(k)+a:v for a,v in s.export().items()})
    with open(p+'.npz','xb') as f:np.savez_compressed(f,**obj)
def restore(p):
    with np.load(p+'.npz',allow_pickle=False) as f:
        return [(int(i),int(cut),Carry.restore({a:f[str(k)+a] for a in (*Carry.fields,'steps','divisor')},1536),1.) for k,(i,cut) in enumerate(f['keys'])]
def train(job):
    c=Context(job,False);name=c.tag;out={}
    for mode in ['direct','sleep']:
        drops=[];ss=[];events=[];n=90 if mode=='direct' else 144
        old=c.run([],[],range(n));initial=list(map(answer,old))
        for j in c.eligible:
            if len(drops)>=3:break
            event=dict(j=j);events.append(event)
            removed=drops+[(j,1.)]
            before=c.run(removed,ss,range(n))
            need=[i for i in losses(c,old,before) if i<90]
            event['dependencies']=need
            if len(need)!=1:event['result']='changed dependency';continue
            i=need[0];a=old[i];b=before[i];r=c.rows[i]
            if isinstance(a,str) or isinstance(b,str):event['result']='no route';continue
            sim=(c.X[:90]*c.X[i]).sum(1)
            cut=int(np.ceil((np.delete(sim,i).max()+.00001)*100000))
            if cut>=99999:event['result']='ambiguous gate';continue
            unitstate=Carry(np.zeros(1536,'i1'),1);stages=[]
            event['stages']=stages;failed=False
            for fraction in ([1.] if mode=='direct' else [.25,.50,.75,1.]):
                # Rehearse both endpoints, independent of the transition path.
                for step in range(12):
                    v=levels(unitstate)
                    if better(a+v,a,r) and better(b+v,a,r,False) and (mode=="direct" or step>=2):break
                    trial=copy.deepcopy(unitstate)
                    trial.step(((grad(a+v,r)+grad(b+v,r))*.5).flatten().astype('f'))
                    delta=levels(trial)
                    if cost(a+delta,r)+cost(b+delta,r)<=cost(a+v,r)+cost(b+v,r)+1e-6 or mode=='direct':unitstate=trial
                    else:break
                v=levels(unitstate)
                secure=bool(better(a+v,a,r) and better(b+v,a,r,False))
                event['updates']=unitstate.steps
                if not secure:event['result']='no secure endpoint';failed=True;break
                candidate=ss+[(i,cut,unitstate,fraction)]
                new=c.run(drops+[(j,fraction)],candidate,range(n))
                bad=losses(c,old,new);stages.append(dict(share=fraction,losses=bad))
                if bad:event['result']='rollback';failed=True;break
            if failed:continue
            if mode=='sleep':
                # Check a fully independent withdrawal with the replacement fully on.
                attached=c.run(drops,candidate,range(n))
                bad=losses(c,old,attached)+losses(c,attached,new)
                if bad:event.update(result='attachment rollback',lost=bad);continue
            drops=removed;ss=candidate;old=new;event['result']='released'
        p='runs/'+name+'-'+mode
        save_state(p,ss);save(p+'.json',dict(events=events,initial=initial,final=list(map(answer,old)),drops=drops))
        out[mode]=len(drops)
    print(name,out,flush=True)
def test(job):
    c=Context(job,True);name=c.tag;idx=range(len(c.rows))
    baseline=list(map(answer,c.run([],[],idx)))
    result=dict(baseline=baseline)
    for mode in ['direct','sleep']:
        p='runs/'+name+'-'+mode;rec=read(p+'.json');ss=restore(p)
        assert baseline[:len(rec['initial'])]==rec['initial']
        assert len(ss)==len(rec['drops'])
        variants=[baseline]
        for k in range(1,len(ss)+1):
            variants.append(list(map(answer,c.run(rec['drops'][:k],ss[:k],idx))))
        assert variants[-1][:len(rec['final'])]==rec['final']
        result[mode]=variants[1:]
    save('eval/'+name+'.json',result);print(name,flush=True)
if __name__=='__main__':
    assert torch.get_num_threads()==1 and not torch.cuda.is_initialized()
    if 'test' not in sys.argv:save('split.json',{w:design(w) for w in worlds})
    for job in jobs:(test if 'test' in sys.argv else train)(job)
