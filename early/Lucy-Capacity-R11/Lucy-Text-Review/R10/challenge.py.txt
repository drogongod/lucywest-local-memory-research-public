from train import facts
# Each record has two labelled mentions. The model gets only the string.
import itertools,json
aliases=[
 ('ship name','captain','departure port','cargo','recipient','island','beacon color','arrival time'),
 ('vessel name','skipper','starting port','shipment','consignee','home island','signal color','docking time')]
train_styles=['Ignore the {d}. Give me the {t}?','Give me the {t}. Ignore the {d}.',
              'Skip the {d}; report the {t}.','Report the {t}; skip the {d}.']
test_styles=['Forget the {d}. Please give me the {t}.','Please give me the {t}. Forget the {d}.',
             'Which is the {t}, not the {d}?','Not the {d}, which is the {t}?',
             'I know the {d}; what about the {t}?','What about the {t}? I know the {d}.',
             'The {d} is irrelevant. I need the {t}.','I need the {t}. The {d} is irrelevant.']
def example(t,d,s,alias=0):
    q=s.format(t=aliases[alias][t],d=aliases[alias][d])
    return dict(q=q,t=t,d=d,a=facts[t][1],wrong=facts[d][1])
def practice():
    for i in range(8):
        for d in (i^1,(i+2)%8,(i+6)%8):
            for s in train_styles:yield example(i,d,s)
def test():
    # Same pair and template with opposite targets. Order before/after balanced.
    for k,s in enumerate(test_styles):
        for i in range(4):
            x=2*i
            y=x+1 if k<4 else (x+5)%8
            for t,d in [(x,y),(y,x)]:
                yield dict(example(t,d,s,k//4),group=k,pair=i)
if __name__=='__main__':
    tr=list(practice());ts=list(test())
    assert not {r['q'] for r in tr}&{r['q'] for r in ts}
    for filename,rows in [('practice',tr),('sealed_test',ts)]:
        with open(filename+'.jsonl','x') as f:
            for r in rows: print(json.dumps(r),file=f)

