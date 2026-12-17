import json
from pathlib import Path
facts=json.loads(Path('breakfast.json').read_text())
# The experiment receives content bytes, no record numbers or assigned categories.
def make(f):return json.dumps(['English breakfast menu entry for '+f[0],f[2]],separators=(',',':'))
def probes(i):
 a,b,_,c=facts[i];d,e,_,_=facts[(i+1)%20]
 return [
 ('canonical',f'For {a}, what did the kitchen put down?'),
 ('alias',f'Could you read back the choice beside {b}?'),
 ('alias',f'On that breakfast list, {b} was which one?'),
 ('novel',f'What do they have under {c} this week?'),
 ('distractor',f'Ignore {d}. Read the value beside {b}.'),
 ('distractor',f'I want {a}, not {e}.'),
 ('distractor',f'{e} was discussed before. My request concerns {b}.'),
 ('distractor',f'Tell me about {c} instead of {e}.')]
def episodes(f):
 a,b,_,_=f
 return [f'Which {a} does the cafe serve?', f'Which {b} does the cafe serve?', f'Breakfast choice for {a}',f'This morning I want details on {b}']
def build():
 out=[dict(content=make(f),events=episodes(f),test=probes(i)) for i,f in enumerate(facts)]
 assert len(set(r['content'] for r in out))==20
 train={q for r in out for q in r['events']+[json.loads(r['content'])[0]]}
 test=[q for r in out for k,q in r['test']]
 assert len(set(test))==160 and not train.intersection(test)
 Path('protocol21.json').open('x').write(json.dumps(out,indent=1))
if __name__=='__main__':build()

