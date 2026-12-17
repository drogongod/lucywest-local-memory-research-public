from lesson import *
def tests(w):
    t=topics[w];f=worlds[w]
    alt=dict(ship='What was the vessel called?|Who was in charge aboard the ship?|Which city did the voyage start in?|What was the ship transporting?|Who took delivery of the cargo?|Where is the recipient living?|What hue does the beacon shine?|At what time did the voyage end?|Where was the cargo put away?',
    stage='What do the performers call their company?|Who is in charge of the troupe?|In which city do they practice?|What is the theme of the performance?|Who is the star of the play?|What material makes up the costume coat?|Which shade are the stage drapes?|What time does the performance start?|Behind what does the lead actor hide?',
    farm='What do they call the fruit farm?|Who runs the orchard?|Which crop is being grown?|In which month is the crop picked?|Who purchases the harvest?|In what town is the store located?|Which hue is on the store sign?|What does the seller put orders into?|What does the van need to run?')[w].split('|')
    def row(i,q,j=None):return dict(i=i,q=q,a=f[i][1],j=j,decoy=None if j is None else f[j][1])
    swap=[]
    for i in range(9):
        j=(i+1)%9
        for a,b in [(i,j),(j,i)]:
            swap.append(row(a,f'Which is the {t[a]}, not the {t[b]}?',b))
    out=dict(near=[row(i,f'Can you tell me the {x}?') for i,x in enumerate(t)],free=[row(i,x) for i,x in enumerate(alt)],prior=[row(i,x[3]) for i,x in enumerate(f)],swap=swap)
    assert len(set(x['q'] for rows in out.values() for x in rows))==45
    return out
if __name__=='__main__':save('sealed.json',{w:tests(w) for w in worlds})

