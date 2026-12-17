from hybrid8 import Hybrid,build,words,router,pick,features,tests,reserved,fresh
from curriculum import forms
from train import facts
# Three distinct variants per relation. No answers used in query construction.
probes=[
['What do we call our expedition ship?','Who is the skipper aboard Iris?','Which port was the point of departure?','What kind of cargo does the ship transport?','Who takes receipt of the jade?','Which island does Oren call home?','What color is the glow of the beacon?','When is the arrival of Iris scheduled?'],
['How is the boat identified?','Who has command of the voyage?','Where did the crossing originate?','Which gemstone is stowed below deck?','Who is the intended addressee?','Where is the customer settled?','What hue does the lamp emit?','At what hour does the journey end?'],
['If I radio the ship, what name should I use?','Whom should the crew approach for orders?','From which harbor did the captain set out?','What will the dock team unload from the hold?','Whose hands will the cargo end up in?','Where would someone go to visit the consignee?','Which shade should I use to draw the signal light?','When should I expect the vessel to come ashore?']]
decoy=['the expedition ship name','the crew captain','the port of departure','the cargo in the hold','the shipment recipient','the island where the recipient lives','the beacon color','the arrival time']
unknown=['How much does the cargo weigh?','What is the captain wearing?','How old is the ship?','How tall is the beacon?','What is the population of the island?','How many crew members are there?','What was the cost of shipping?','When was the vessel built?']
def examples():
    prev={q.casefold() for qs in list(tests.values())+list(reserved.values())+fresh+forms for q in qs}
    assert len({q.casefold() for qs in probes for q in qs}-prev)==24
    for j,qs in enumerate(probes):
        for i,q in enumerate(qs):
            yield j,i,'clean',q,None
            d=i^1
            yield j,i,'neighbor','Ignore '+decoy[d]+'. '+q,d
            d=(i+3)%8
            yield j,i,'other',q+' Set aside '+decoy[d]+'.',d
            d=(i+4)%8
            yield j,i,'embedded',q[:-1]+', regardless of '+decoy[d]+'?',d
    for i,q in enumerate(unknown):yield 3,None,'unknown',q,None
