"""Optional deterministic question normalization. No learned paraphrase claim."""
import re

def normalize(c,q):
    if q in c.records:return q
    m=re.fullmatch(r'what is\s+(.+?)\s*\?',q.strip(),re.I)
    if not m:return q
    wanted=(m.group(1)+' is').casefold()
    candidates=[s for s in c.records if s.casefold()==wanted]
    return candidates[0] if len(candidates)==1 else q

if __name__=='__main__':
    from bench import Guard,pairs
    c=Guard.read('results/guarded.npz')
    for q,a in pairs:
        alt='What is the capital of '+q.split()[-2]+'?'
        s=normalize(c,alt)
        print(alt,s,ascii(c.ask(s,len(a))))
        assert s==q and c.ask(s,len(a))==a
    for s in ['What is the capital of Atlantis?','Who founded Rome?']:
        assert normalize(c,s)==s
    print('6 matched, 2 unsupported unchanged')
