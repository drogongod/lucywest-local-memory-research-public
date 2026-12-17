## Reload ledger

|Engine|Policy|Tried|Released|Runs >=2 / 3|Known correct before / after|Dev lost|Blind correct before / after|Blind losses / gains across steps|Steps losing blind|Clean chains >=2|Historical losses / gains across steps|
|---|---|---|---|---|---|---|---|---|---|---|---|
|gdn|direct|39|23|7/7|550/565|0|141/131|12/2|6|2|15/14|
|gdn|sleep|43|15|5/1|550/558|0|141/136|6/1|4|2|4/6|
|mamba|direct|30|21|8/4|538/558|0|163/160|8/5|6|2|5/9|
|mamba|sleep|32|21|8/4|538/558|0|163/160|9/6|7|2|6/9|

Per nine runs, before / final. Originals /81, competing /648, single /162, neither /162, historical /1620. Then rejection counts.
* ["gdn", "direct", "77/77", "90/81", "35/34", "16/16", "199/198", {"changed dependency": 4, "no secure endpoint": 12}]
* ["gdn", "sleep", "77/77", "90/86", "35/34", "16/16", "199/201", {"rollback": 9, "changed dependency": 5, "no secure endpoint": 14}]
* ["mamba", "direct", "73/73", "80/79", "41/39", "42/42", "164/168", {"changed dependency": 5, "no secure endpoint": 4}]
* ["mamba", "sleep", "73/73", "80/78", "41/39", "42/43", "164/167", {"rollback": 3, "changed dependency": 4, "no secure endpoint": 4}]

Blind regressions per step (run, policy, step, row, prompt, truth, new output)
* ["farm-17-128-gdn", "direct", 1, 156, "Please name the fruit. The sign color is beside the point.", " pear.", " NeNr."]
* ["farm-17-128-gdn", "direct", 1, 175, "The orchard name is beside the point. Please name the shop city.", " Bath.", " BatE."]
* ["farm-17-128-gdn", "direct", 1, 201, "Put the orchard name aside. Give us the owner.", " Kian.", " KiNn."]
* ["farm-43-128-gdn", "direct", 1, 188, "Please name the fruit. The container is beside the point.", " pear.", " Vuae."]
* ["farm-43-128-gdn", "direct", 1, 206, "Give us the fruit. Put the owner aside.", " pear.", " pelr."]
* ["farm-43-128-gdn", "direct", 1, 210, "Give us the fruit. Put the harvest month aside.", " pear.", " pelr."]
* ["ship-17-128-gdn", "direct", 1, 181, "The captain is beside the point. Please name the beacon color.", " blue.", " LlNe."]
* ["stage-17-128-gdn", "direct", 1, 154, "Which entry gives the director?", " Zara.", " wONa."]
* ["stage-17-128-gdn", "direct", 3, 228, "Give us the coat fabric. Put the curtain color aside.", " wool.", " Enee."]
* ["stage-5-128-gdn", "direct", 1, 200, "Give us the director. Put the troupe name aside.", " Zara.", " Zala."]
* ["stage-5-128-gdn", "direct", 1, 212, "Give us the play subject. Put the rehearsal city aside.", " snow.", " Onoo."]
* ["stage-5-128-gdn", "direct", 1, 216, "Give us the play subject. Put the lead actor aside.", " snow.", " snoo."]
* ["ship-17-128-gdn", "sleep", 2, 169, "The storage place is beside the point. Please name the recipient.", " Oren.", " Nren."]
* ["stage-17-128-gdn", "sleep", 1, 154, "Which entry gives the director?", " Zara.", " wONa."]
* ["stage-17-128-gdn", "sleep", 2, 228, "Give us the coat fabric. Put the curtain color aside.", " wool.", " Enee."]
* ["stage-5-128-gdn", "sleep", 1, 200, "Give us the director. Put the troupe name aside.", " Zara.", " Zala."]
* ["stage-5-128-gdn", "sleep", 1, 212, "Give us the play subject. Put the rehearsal city aside.", " snow.", " Onoo."]
* ["stage-5-128-gdn", "sleep", 1, 216, "Give us the play subject. Put the lead actor aside.", " snow.", " snoo."]
* ["farm-43-128-mamba", "direct", 2, 157, "The sign color is beside the point. Please name the fruit.", " pear.", " piar."]
* ["farm-43-128-mamba", "direct", 2, 207, "Put the owner aside. Give us the fruit.", " pear.", " piar."]
* ["ship-17-128-mamba", "direct", 3, 237, "Put the beacon color aside. Give us the arrival time.", " dawn.", " brvn."]
* ["ship-43-128-mamba", "direct", 2, 246, "Give us the storage place. Put the ship name aside.", " cave.", " cONE."]
* ["ship-5-128-mamba", "direct", 1, 172, "Which entry gives the recipient?", " Oren.", " Oree."]
* ["stage-17-128-mamba", "direct", 1, 191, "Neither the opening time nor the rehearsal city matters.", " NONE.", " NsNE."]
* ["stage-17-128-mamba", "direct", 1, 219, "Put the play subject aside. Give us the lead actor.", " Hugo.", " HugE."]
* ["stage-5-128-mamba", "direct", 2, 244, "Could I get the opening time?", " noon.", " NoNn."]
* ["farm-43-128-mamba", "sleep", 2, 157, "The sign color is beside the point. Please name the fruit.", " pear.", " piar."]
* ["farm-43-128-mamba", "sleep", 2, 207, "Put the owner aside. Give us the fruit.", " pear.", " piar."]
* ["ship-17-128-mamba", "sleep", 3, 237, "Put the beacon color aside. Give us the arrival time.", " dawn.", " brvn."]
* ["ship-43-128-mamba", "sleep", 2, 246, "Give us the storage place. Put the ship name aside.", " cave.", " cONE."]
* ["ship-5-128-mamba", "sleep", 1, 172, "Which entry gives the recipient?", " Oren.", " Oree."]
* ["ship-5-128-mamba", "sleep", 3, 204, "Give us the captain. Put the departure port aside.", " Mira.", " Iiia."]
* ["stage-17-128-mamba", "sleep", 1, 191, "Neither the opening time nor the rehearsal city matters.", " NONE.", " NsNE."]
* ["stage-17-128-mamba", "sleep", 1, 219, "Put the play subject aside. Give us the lead actor.", " Hugo.", " HugE."]
* ["stage-5-128-mamba", "sleep", 1, 244, "Could I get the opening time?", " noon.", " NoNn."]

|Run|Policy|Releases|Blind lost|Blind gained|Historical lost|
|---|---|---|---|---|---|
|farm-17-128-gdn|direct|3|3|0|4|
|farm-43-128-gdn|direct|3|3|0|2|
|farm-5-128-gdn|direct|1|0|0|0|
|ship-17-128-gdn|direct|3|1|1|6|
|ship-43-128-gdn|direct|3|0|0|1|
|ship-5-128-gdn|direct|1|0|0|0|
|stage-17-128-gdn|direct|3|2|0|1|
|stage-43-128-gdn|direct|3|0|0|0|
|stage-5-128-gdn|direct|3|3|1|1|
|farm-17-128-gdn|sleep|1|0|0|0|
|farm-43-128-gdn|sleep|2|0|0|0|
|farm-5-128-gdn|sleep|1|0|0|0|
|ship-17-128-gdn|sleep|2|1|0|3|
|ship-43-128-gdn|sleep|2|0|0|0|
|ship-5-128-gdn|sleep|1|0|0|0|
|stage-17-128-gdn|sleep|2|2|0|0|
|stage-43-128-gdn|sleep|1|0|0|0|
|stage-5-128-gdn|sleep|3|3|1|1|
|farm-17-128-mamba|direct|2|0|0|1|
|farm-43-128-mamba|direct|2|2|0|1|
|farm-5-128-mamba|direct|2|0|0|1|
|ship-17-128-mamba|direct|3|1|1|0|
|ship-43-128-mamba|direct|2|1|3|0|
|ship-5-128-mamba|direct|3|1|0|1|
|stage-17-128-mamba|direct|3|2|1|1|
|stage-43-128-mamba|direct|1|0|0|0|
|stage-5-128-mamba|direct|3|1|0|0|
|farm-17-128-mamba|sleep|2|0|0|1|
|farm-43-128-mamba|sleep|2|2|0|1|
|farm-5-128-mamba|sleep|2|0|0|1|
|ship-17-128-mamba|sleep|3|1|1|0|
|ship-43-128-mamba|sleep|2|1|3|0|
|ship-5-128-mamba|sleep|3|2|0|2|
|stage-17-128-mamba|sleep|3|2|1|1|
|stage-43-128-mamba|sleep|1|0|0|0|
|stage-5-128-mamba|sleep|3|1|1|0|

Same release sequence up to divergence gdn {'matched': 7, 'direct losses': 4, 'sleep losses': 4}

Same release sequence up to divergence mamba {'matched': 16, 'direct losses': 7, 'sleep losses': 7}
