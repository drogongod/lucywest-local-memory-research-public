from train import facts
practice=[
('What is the ship called?','Name the expedition vessel.'),
('Who is the captain of Iris?','Name the skipper.'),
('What is the departure port?','Name the port Mira leaves.'),
('What is the cargo of Iris?','Name the cargo.'),
('Who gets the jade?','Name the recipient.'),
('What is the island called?','Name the island where Oren lives.'),
('What is the beacon color?','Name the color of the beacon.'),
('What is the arrival time?','Name the time Iris reaches Nilo.')]
# Reserved before learning. Never imported as training examples.
indirect=[
'By what name do sailors know the expedition vessel?',
'Under whose command does the ship sail?',
'From which port did the expedition set sail?',
'Which mineral is on board the vessel?',
'To whom is the shipment addressed?',
'On which island would I find Oren?',
'Which hue would a sailor see from the beacon?',
'At what time of day will the vessel reach the island?']
context=[
'I am filling out the log. Can you identify the ship?',
'I need to talk to the person in charge aboard Iris. Who should I ask for?',
'I want to retrace the voyage. Where did it start?',
'If I open the hold of Iris, what will I find?',
'I have the jade. Who should I hand it to?',
'I plan to visit Oren at home. Where should I sail?',
'I saw the signal from Nilo. What shade was it?',
'If I meet Iris at the dock on Nilo, when should I be there?']
tests={'original':[f[0] for f in facts],'near':[f[2] for f in facts],
       'direct':[f[3] for f in facts],'indirect':indirect,'context':context,
       'practice1':[p[0] for p in practice],'practice2':[p[1] for p in practice]}
assert len(set(q.lower() for qs in tests.values() for q in qs))==56

