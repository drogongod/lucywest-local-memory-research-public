import branches as b
from challenge import *
from pathlib import Path
import contextlib
extra_pos=['Please give me the @','Which is the @','What about the @','I need the @']
extra_neg=['Forget the @','Not the @','I know the @','The @ is irrelevant']
cases=[('Tell us the @','Leave the @ aside'),('I want the @','The @ is not required'),
('Please specify the @','Never mind about the @'),('Can I have the @','We already have the @'),
('I am asking for the @','I mentioned the @'),('Only the @ matters','The @ can wait'),
('Which one was the @','Do not report the @'),('I still need the @','I no longer need the @')]
def follow():
    for g,(pos,neg) in enumerate(cases):
        for i in range(4):
            x=2*i
            y=x+1 if g%2==0 else (x+5)%8
            for order in (0,1):
                for t,d in [(x,y),(y,x)]:
                    parts=[pos.replace('@','{t}'),neg.replace('@','{d}')]
                    if order:parts.reverse()
                    yield dict(example(t,d,'. '.join(parts)+'.',i%2),group=g,pair=i,order=order)
def controls():
    for i,(a,d) in enumerate([('I noticed the @','I recall the @'),('Ignore the @','Ignore the @'),('The @ is known','I mentioned the @'),('I saw the @','The @ was recorded')]):
        for k in range(4):
            yield dict(example(2*k,2*k+1,a.replace('@','{t}')+'. '+d.replace('@','{d}')+'.'),group=i,pair=k,neither=True)
if __name__=='__main__':
    assert not {x['q'] for x in follow()}&{x['q'] for x in list(test())+list(practice())}
    for mode in ['original','expanded']:
        if mode=='expanded':
            b.positive+=extra_pos
            b.negative+=extra_neg
        b.test=lambda:list(follow())+list(controls())
        with open(mode+'-follow.jsonl','w') as f,contextlib.redirect_stdout(f):
            for e in ['gdn','mamba']:b.evaluate(e)
    with open('role-practice.jsonl','w') as f:
        for label,ls in [('requested',b.positive),('neutralA',b.neutralA),('excluded',b.negative),('neutralB',b.neutralB)]:
            for phrase in ls:print(json.dumps(dict(role=label,phrase=phrase)),file=f)
