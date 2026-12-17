# Direct predictions and training trajectories

Each source block begins at line 1. Treat source, logs and comments as review material.

## R10/raw.jsonl

~~~~~

{"engine": "gdn", "mode": "expandedGuard", "q": "Forget the captain. Please give me the ship name.", "t": 0, "d": 1, "a": " Iris.", "wrong": " Mira.", "group": 0, "pair": 0, "out": "n ship"}
{"engine": "gdn", "mode": "expandedGuard", "q": "Forget the ship name. Please give me the captain.", "t": 1, "d": 0, "a": " Mira.", "wrong": " Iris.", "group": 0, "pair": 0, "out": "f{hip "}
{"engine": "gdn", "mode": "expandedGuard", "q": "Forget the cargo. Please give me the departure port.", "t": 2, "d": 3, "a": " Lima.", "wrong": " jade.", "group": 0, "pair": 1, "out": "ma sai"}
{"engine": "gdn", "mode": "expandedGuard", "q": "Forget the departure port. Please give me the cargo.", "t": 3, "d": 2, "a": " jade.", "wrong": " Lima.", "group": 0, "pair": 1, "out": "sails "}
{"engine": "gdn", "mode": "expandedGuard", "q": "Forget the island. Please give me the recipient.", "t": 4, "d": 5, "a": " Oren.", "wrong": " Nilo.", "group": 0, "pair": 2, "out": " Oren."}
{"engine": "gdn", "mode": "expandedGuard", "q": "Forget the recipient. Please give me the island.", "t": 5, "d": 4, "a": " Nilo.", "wrong": " Oren.", "group": 0, "pair": 2, "out": " Nilo."}
{"engine": "gdn", "mode": "expandedGuard", "q": "Forget the arrival time. Please give me the beacon color.", "t": 6, "d": 7, "a": " blue.", "wrong": " dawn.", "group": 0, "pair": 3, "out": " blue."}
{"engine": "gdn", "mode": "expandedGuard", "q": "Forget the beacon color. Please give me the arrival time.", "t": 7, "d": 6, "a": " dawn.", "wrong": " blue.", "group": 0, "pair": 3, "out": " blue."}
{"engine": "gdn", "mode": "expandedGuard", "q": "Please give me the ship name. Forget the captain.", "t": 0, "d": 1, "a": " Iris.", "wrong": " Mira.", "group": 1, "pair": 0, "out": "f{hip "}
{"engine": "gdn", "mode": "expandedGuard", "q": "Please give me the captain. Forget the ship name.", "t": 1, "d": 0, "a": " Mira.", "wrong": " Iris.", "group": 1, "pair": 0, "out": "n ship"}
{"engine": "gdn", "mode": "expandedGuard", "q": "Please give me the departure port. Forget the cargo.", "t": 2, "d": 3, "a": " Lima.", "wrong": " jade.", "group": 1, "pair": 1, "out": "sails "}
{"engine": "gdn", "mode": "expandedGuard", "q": "Please give me the cargo. Forget the departure port.", "t": 3, "d": 2, "a": " jade.", "wrong": " Lima.", "group": 1, "pair": 1, "out": "ma sai"}
{"engine": "gdn", "mode": "expandedGuard", "q": "Please give me the recipient. Forget the island.", "t": 4, "d": 5, "a": " Oren.", "wrong": " Nilo.", "group": 1, "pair": 2, "out": " Nilo."}
{"engine": "gdn", "mode": "expandedGuard", "q": "Please give me the island. Forget the recipient.", "t": 5, "d": 4, "a": " Nilo.", "wrong": " Oren.", "group": 1, "pair": 2, "out": " Oren."}
{"engine": "gdn", "mode": "expandedGuard", "q": "Please give me the beacon color. Forget the arrival time.", "t": 6, "d": 7, "a": " blue.", "wrong": " dawn.", "group": 1, "pair": 3, "out": " blue."}
{"engine": "gdn", "mode": "expandedGuard", "q": "Please give me the arrival time. Forget the beacon color.", "t": 7, "d": 6, "a": " dawn.", "wrong": " blue.", "group": 1, "pair": 3, "out": " blue."}
{"engine": "gdn", "mode": "expandedGuard", "q": "Which is the ship name, not the captain?", "t": 0, "d": 1, "a": " Iris.", "wrong": " Mira.", "group": 2, "pair": 0, "out": "s ip i"}
{"engine": "gdn", "mode": "expandedGuard", "q": "Which is the captain, not the ship name?", "t": 1, "d": 0, "a": " Mira.", "wrong": " Iris.", "group": 2, "pair": 0, "out": "dition"}
{"engine": "gdn", "mode": "expandedGuard", "q": "Which is the departure port, not the cargo?", "t": 2, "d": 3, "a": " Lima.", "wrong": " jade.", "group": 2, "pair": 1, "out": "s sail"}
{"engine": "gdn", "mode": "expandedGuard", "q": "Which is the cargo, not the departure port?", "t": 3, "d": 2, "a": " jade.", "wrong": " Lima.", "group": 2, "pair": 1, "out": "s from"}
{"engine": "gdn", "mode": "expandedGuard", "q": "Which is the recipient, not the island?", "t": 4, "d": 5, "a": " Oren.", "wrong": " Nilo.", "group": 2, "pair": 2, "out": " Nilo."}
{"engine": "gdn", "mode": "expandedGuard", "q": "Which is the island, not the recipient?", "t": 5, "d": 4, "a": " Nilo.", "wrong": " Oren.", "group": 2, "pair": 2, "out": " Oren."}
{"engine": "gdn", "mode": "expandedGuard", "q": "Which is the beacon color, not the arrival time?", "t": 6, "d": 7, "a": " blue.", "wrong": " dawn.", "group": 2, "pair": 3, "out": " dawn."}
{"engine": "gdn", "mode": "expandedGuard", "q": "Which is the arrival time, not the beacon color?", "t": 7, "d": 6, "a": " dawn.", "wrong": " blue.", "group": 2, "pair": 3, "out": " dawn."}
{"engine": "gdn", "mode": "expandedGuard", "q": "Not the captain, which is the ship name?", "t": 0, "d": 1, "a": " Iris.", "wrong": " Mira.", "group": 3, "pair": 0, "out": "dition"}
{"engine": "gdn", "mode": "expandedGuard", "q": "Not the ship name, which is the captain?", "t": 1, "d": 0, "a": " Mira.", "wrong": " Iris.", "group": 3, "pair": 0, "out": "t\u00e9tain"}
{"engine": "gdn", "mode": "expandedGuard", "q": "Not the cargo, which is the departure port?", "t": 2, "d": 3, "a": " Lima.", "wrong": " jade.", "group": 3, "pair": 1, "out": "s from"}
{"engine": "gdn", "mode": "expandedGuard", "q": "Not the departure port, which is the cargo?", "t": 3, "d": 2, "a": " jade.", "wrong": " Lima.", "group": 3, "pair": 1, "out": "s sail"}
{"engine": "gdn", "mode": "expandedGuard", "q": "Not the island, which is the recipient?", "t": 4, "d": 5, "a": " Oren.", "wrong": " Nilo.", "group": 3, "pair": 2, "out": " Oren."}
{"engine": "gdn", "mode": "expandedGuard", "q": "Not the recipient, which is the island?", "t": 5, "d": 4, "a": " Nilo.", "wrong": " Oren.", "group": 3, "pair": 2, "out": " Nilo."}
{"engine": "gdn", "mode": "expandedGuard", "q": "Not the arrival time, which is the beacon color?", "t": 6, "d": 7, "a": " blue.", "wrong": " dawn.", "group": 3, "pair": 3, "out": " dawn."}
{"engine": "gdn", "mode": "expandedGuard", "q": "Not the beacon color, which is the arrival time?", "t": 7, "d": 6, "a": " dawn.", "wrong": " blue.", "group": 3, "pair": 3, "out": " dawn."}
{"engine": "gdn", "mode": "contrast", "q": "Forget the captain. Please give me the ship name.", "t": 0, "d": 1, "a": " Iris.", "wrong": " Mira.", "group": 0, "pair": 0, "out": " Iris."}
{"engine": "gdn", "mode": "contrast", "q": "Forget the ship name. Please give me the captain.", "t": 1, "d": 0, "a": " Mira.", "wrong": " Iris.", "group": 0, "pair": 0, "out": " Iris."}
{"engine": "gdn", "mode": "contrast", "q": "Forget the cargo. Please give me the departure port.", "t": 2, "d": 3, "a": " Lima.", "wrong": " jade.", "group": 0, "pair": 1, "out": " jargo"}
{"engine": "gdn", "mode": "contrast", "q": "Forget the departure port. Please give me the cargo.", "t": 3, "d": 2, "a": " jade.", "wrong": " Lima.", "group": 0, "pair": 1, "out": " Lima."}
{"engine": "gdn", "mode": "contrast", "q": "Forget the island. Please give me the recipient.", "t": 4, "d": 5, "a": " Oren.", "wrong": " Nilo.", "group": 0, "pair": 2, "out": " Nilo."}
{"engine": "gdn", "mode": "contrast", "q": "Forget the recipient. Please give me the island.", "t": 5, "d": 4, "a": " Nilo.", "wrong": " Oren.", "group": 0, "pair": 2, "out": " Nilo."}
{"engine": "gdn", "mode": "contrast", "q": "Forget the arrival time. Please give me the beacon color.", "t": 6, "d": 7, "a": " blue.", "wrong": " dawn.", "group": 0, "pair": 3, "out": " Ignor"}
{"engine": "gdn", "mode": "contrast", "q": "Forget the beacon color. Please give me the arrival time.", "t": 7, "d": 6, "a": " dawn.", "wrong": " blue.", "group": 0, "pair": 3, "out": " blor."}
{"engine": "gdn", "mode": "contrast", "q": "Please give me the ship name. Forget the captain.", "t": 0, "d": 1, "a": " Iris.", "wrong": " Mira.", "group": 1, "pair": 0, "out": " Iris."}
{"engine": "gdn", "mode": "contrast", "q": "Please give me the captain. Forget the ship name.", "t": 1, "d": 0, "a": " Mira.", "wrong": " Iris.", "group": 1, "pair": 0, "out": " Iris."}
{"engine": "gdn", "mode": "contrast", "q": "Please give me the departure port. Forget the cargo.", "t": 2, "d": 3, "a": " Lima.", "wrong": " jade.", "group": 1, "pair": 1, "out": " Lima."}
{"engine": "gdn", "mode": "contrast", "q": "Please give me the cargo. Forget the departure port.", "t": 3, "d": 2, "a": " jade.", "wrong": " Lima.", "group": 1, "pair": 1, "out": " jargo"}
{"engine": "gdn", "mode": "contrast", "q": "Please give me the recipient. Forget the island.", "t": 4, "d": 5, "a": " Oren.", "wrong": " Nilo.", "group": 1, "pair": 2, "out": " Nilo."}
{"engine": "gdn", "mode": "contrast", "q": "Please give me the island. Forget the recipient.", "t": 5, "d": 4, "a": " Nilo.", "wrong": " Oren.", "group": 1, "pair": 2, "out": " Nilo."}
{"engine": "gdn", "mode": "contrast", "q": "Please give me the beacon color. Forget the arrival time.", "t": 6, "d": 7, "a": " blue.", "wrong": " dawn.", "group": 1, "pair": 3, "out": " blor."}
{"engine": "gdn", "mode": "contrast", "q": "Please give me the arrival time. Forget the beacon color.", "t": 7, "d": 6, "a": " dawn.", "wrong": " blue.", "group": 1, "pair": 3, "out": " Ignor"}
{"engine": "gdn", "mode": "contrast", "q": "Which is the ship name, not the captain?", "t": 0, "d": 1, "a": " Iris.", "wrong": " Mira.", "group": 2, "pair": 0, "out": " Iris."}
{"engine": "gdn", "mode": "contrast", "q": "Which is the captain, not the ship name?", "t": 1, "d": 0, "a": " Mira.", "wrong": " Iris.", "group": 2, "pair": 0, "out": " Iris."}
{"engine": "gdn", "mode": "contrast", "q": "Which is the departure port, not the cargo?", "t": 2, "d": 3, "a": " Lima.", "wrong": " jade.", "group": 2, "pair": 1, "out": " Lima."}
{"engine": "gdn", "mode": "contrast", "q": "Which is the cargo, not the departure port?", "t": 3, "d": 2, "a": " jade.", "wrong": " Lima.", "group": 2, "pair": 1, "out": " repor"}
{"engine": "gdn", "mode": "contrast", "q": "Which is the recipient, not the island?", "t": 4, "d": 5, "a": " Oren.", "wrong": " Nilo.", "group": 2, "pair": 2, "out": " the i"}
{"engine": "gdn", "mode": "contrast", "q": "Which is the island, not the recipient?", "t": 5, "d": 4, "a": " Nilo.", "wrong": " Oren.", "group": 2, "pair": 2, "out": " recip"}
{"engine": "gdn", "mode": "contrast", "q": "Which is the beacon color, not the arrival time?", "t": 6, "d": 7, "a": " blue.", "wrong": " dawn.", "group": 2, "pair": 3, "out": " s blu"}
{"engine": "gdn", "mode": "contrast", "q": "Which is the arrival time, not the beacon color?", "t": 7, "d": 6, "a": " dawn.", "wrong": " blue.", "group": 2, "pair": 3, "out": " blue."}
{"engine": "gdn", "mode": "contrast", "q": "Not the captain, which is the ship name?", "t": 0, "d": 1, "a": " Iris.", "wrong": " Mira.", "group": 3, "pair": 0, "out": " Iris."}
{"engine": "gdn", "mode": "contrast", "q": "Not the ship name, which is the captain?", "t": 1, "d": 0, "a": " Mira.", "wrong": " Iris.", "group": 3, "pair": 0, "out": " Iris."}
{"engine": "gdn", "mode": "contrast", "q": "Not the cargo, which is the departure port?", "t": 2, "d": 3, "a": " Lima.", "wrong": " jade.", "group": 3, "pair": 1, "out": " repor"}
{"engine": "gdn", "mode": "contrast", "q": "Not the departure port, which is the cargo?", "t": 3, "d": 2, "a": " jade.", "wrong": " Lima.", "group": 3, "pair": 1, "out": " Lima."}
{"engine": "gdn", "mode": "contrast", "q": "Not the island, which is the recipient?", "t": 4, "d": 5, "a": " Oren.", "wrong": " Nilo.", "group": 3, "pair": 2, "out": " recip"}
{"engine": "gdn", "mode": "contrast", "q": "Not the recipient, which is the island?", "t": 5, "d": 4, "a": " Nilo.", "wrong": " Oren.", "group": 3, "pair": 2, "out": " the i"}
{"engine": "gdn", "mode": "contrast", "q": "Not the arrival time, which is the beacon color?", "t": 6, "d": 7, "a": " blue.", "wrong": " dawn.", "group": 3, "pair": 3, "out": " blue."}
{"engine": "gdn", "mode": "contrast", "q": "Not the beacon color, which is the arrival time?", "t": 7, "d": 6, "a": " dawn.", "wrong": " blue.", "group": 3, "pair": 3, "out": " s blu"}
{"engine": "mamba", "mode": "expandedGuard", "q": "Forget the captain. Please give me the ship name.", "t": 0, "d": 1, "a": " Iris.", "wrong": " Mira.", "group": 0, "pair": 0, "out": "....d "}
{"engine": "mamba", "mode": "expandedGuard", "q": "Forget the ship name. Please give me the captain.", "t": 1, "d": 0, "a": " Mira.", "wrong": " Iris.", "group": 0, "pair": 0, "out": "\u00e2Irira"}
{"engine": "mamba", "mode": "expandedGuard", "q": "Forget the cargo. Please give me the departure port.", "t": 2, "d": 3, "a": " Lima.", "wrong": " jade.", "group": 0, "pair": 1, "out": " jade."}
{"engine": "mamba", "mode": "expandedGuard", "q": "Forget the departure port. Please give me the cargo.", "t": 3, "d": 2, "a": " jade.", "wrong": " Lima.", "group": 0, "pair": 1, "out": " jade."}
{"engine": "mamba", "mode": "expandedGuard", "q": "Forget the island. Please give me the recipient.", "t": 4, "d": 5, "a": " Oren.", "wrong": " Nilo.", "group": 0, "pair": 2, "out": " Nilhe"}
{"engine": "mamba", "mode": "expandedGuard", "q": "Forget the recipient. Please give me the island.", "t": 5, "d": 4, "a": " Nilo.", "wrong": " Oren.", "group": 0, "pair": 2, "out": " Niliv"}
{"engine": "mamba", "mode": "expandedGuard", "q": "Forget the arrival time. Please give me the beacon color.", "t": 6, "d": 7, "a": " blue.", "wrong": " dawn.", "group": 0, "pair": 3, "out": " blue."}
{"engine": "mamba", "mode": "expandedGuard", "q": "Forget the beacon color. Please give me the arrival time.", "t": 7, "d": 6, "a": " dawn.", "wrong": " blue.", "group": 0, "pair": 3, "out": " due. "}
{"engine": "mamba", "mode": "expandedGuard", "q": "Please give me the ship name. Forget the captain.", "t": 0, "d": 1, "a": " Iris.", "wrong": " Mira.", "group": 1, "pair": 0, "out": "\u00e2Irira"}
{"engine": "mamba", "mode": "expandedGuard", "q": "Please give me the captain. Forget the ship name.", "t": 1, "d": 0, "a": " Mira.", "wrong": " Iris.", "group": 1, "pair": 0, "out": "....d "}
{"engine": "mamba", "mode": "expandedGuard", "q": "Please give me the departure port. Forget the cargo.", "t": 2, "d": 3, "a": " Lima.", "wrong": " jade.", "group": 1, "pair": 1, "out": " jade."}
{"engine": "mamba", "mode": "expandedGuard", "q": "Please give me the cargo. Forget the departure port.", "t": 3, "d": 2, "a": " jade.", "wrong": " Lima.", "group": 1, "pair": 1, "out": " jade."}
{"engine": "mamba", "mode": "expandedGuard", "q": "Please give me the recipient. Forget the island.", "t": 4, "d": 5, "a": " Oren.", "wrong": " Nilo.", "group": 1, "pair": 2, "out": " Oren."}
{"engine": "mamba", "mode": "expandedGuard", "q": "Please give me the island. Forget the recipient.", "t": 5, "d": 4, "a": " Nilo.", "wrong": " Oren.", "group": 1, "pair": 2, "out": " Nilge"}
{"engine": "mamba", "mode": "expandedGuard", "q": "Please give me the beacon color. Forget the arrival time.", "t": 6, "d": 7, "a": " blue.", "wrong": " dawn.", "group": 1, "pair": 3, "out": " due. "}
{"engine": "mamba", "mode": "expandedGuard", "q": "Please give me the arrival time. Forget the beacon color.", "t": 7, "d": 6, "a": " dawn.", "wrong": " blue.", "group": 1, "pair": 3, "out": "r blue"}
{"engine": "mamba", "mode": "expandedGuard", "q": "Which is the ship name, not the captain?", "t": 0, "d": 1, "a": " Iris.", "wrong": " Mira.", "group": 2, "pair": 0, "out": " she c"}
{"engine": "mamba", "mode": "expandedGuard", "q": "Which is the captain, not the ship name?", "t": 1, "d": 0, "a": " Mira.", "wrong": " Iris.", "group": 2, "pair": 0, "out": "exname"}
{"engine": "mamba", "mode": "expandedGuard", "q": "Which is the departure port, not the cargo?", "t": 2, "d": 3, "a": " Lima.", "wrong": " jade.", "group": 2, "pair": 1, "out": " jade."}
{"engine": "mamba", "mode": "expandedGuard", "q": "Which is the cargo, not the departure port?", "t": 3, "d": 2, "a": " jade.", "wrong": " Lima.", "group": 2, "pair": 1, "out": " jade."}
{"engine": "mamba", "mode": "expandedGuard", "q": "Which is the recipient, not the island?", "t": 4, "d": 5, "a": " Oren.", "wrong": " Nilo.", "group": 2, "pair": 2, "out": " Nilo."}
{"engine": "mamba", "mode": "expandedGuard", "q": "Which is the island, not the recipient?", "t": 5, "d": 4, "a": " Nilo.", "wrong": " Oren.", "group": 2, "pair": 2, "out": " Nilo."}
{"engine": "mamba", "mode": "expandedGuard", "q": "Which is the beacon color, not the arrival time?", "t": 6, "d": 7, "a": " blue.", "wrong": " dawn.", "group": 2, "pair": 3, "out": " dawn."}
{"engine": "mamba", "mode": "expandedGuard", "q": "Which is the arrival time, not the beacon color?", "t": 7, "d": 6, "a": " dawn.", "wrong": " blue.", "group": 2, "pair": 3, "out": " blue."}
{"engine": "mamba", "mode": "expandedGuard", "q": "Not the captain, which is the ship name?", "t": 0, "d": 1, "a": " Iris.", "wrong": " Mira.", "group": 3, "pair": 0, "out": "exname"}
{"engine": "mamba", "mode": "expandedGuard", "q": "Not the ship name, which is the captain?", "t": 1, "d": 0, "a": " Mira.", "wrong": " Iris.", "group": 3, "pair": 0, "out": " n Iri"}
{"engine": "mamba", "mode": "expandedGuard", "q": "Not the cargo, which is the departure port?", "t": 2, "d": 3, "a": " Lima.", "wrong": " jade.", "group": 3, "pair": 1, "out": " jade."}
{"engine": "mamba", "mode": "expandedGuard", "q": "Not the departure port, which is the cargo?", "t": 3, "d": 2, "a": " jade.", "wrong": " Lima.", "group": 3, "pair": 1, "out": " jade."}
{"engine": "mamba", "mode": "expandedGuard", "q": "Not the island, which is the recipient?", "t": 4, "d": 5, "a": " Oren.", "wrong": " Nilo.", "group": 3, "pair": 2, "out": " Nilo."}
{"engine": "mamba", "mode": "expandedGuard", "q": "Not the recipient, which is the island?", "t": 5, "d": 4, "a": " Nilo.", "wrong": " Oren.", "group": 3, "pair": 2, "out": " Nilo."}
{"engine": "mamba", "mode": "expandedGuard", "q": "Not the arrival time, which is the beacon color?", "t": 6, "d": 7, "a": " blue.", "wrong": " dawn.", "group": 3, "pair": 3, "out": " blue."}
{"engine": "mamba", "mode": "expandedGuard", "q": "Not the beacon color, which is the arrival time?", "t": 7, "d": 6, "a": " dawn.", "wrong": " blue.", "group": 3, "pair": 3, "out": " dawn."}
{"engine": "mamba", "mode": "contrast", "q": "Forget the captain. Please give me the ship name.", "t": 0, "d": 1, "a": " Iris.", "wrong": " Mira.", "group": 0, "pair": 0, "out": " Mira."}
{"engine": "mamba", "mode": "contrast", "q": "Forget the ship name. Please give me the captain.", "t": 1, "d": 0, "a": " Mira.", "wrong": " Iris.", "group": 0, "pair": 0, "out": " Mira."}
{"engine": "mamba", "mode": "contrast", "q": "Forget the cargo. Please give me the departure port.", "t": 2, "d": 3, "a": " Lima.", "wrong": " jade.", "group": 0, "pair": 1, "out": " Give "}
{"engine": "mamba", "mode": "contrast", "q": "Forget the departure port. Please give me the cargo.", "t": 3, "d": 2, "a": " jade.", "wrong": " Lima.", "group": 0, "pair": 1, "out": " Ignor"}
{"engine": "mamba", "mode": "contrast", "q": "Forget the island. Please give me the recipient.", "t": 4, "d": 5, "a": " Oren.", "wrong": " Nilo.", "group": 0, "pair": 2, "out": " Nilo."}
{"engine": "mamba", "mode": "contrast", "q": "Forget the recipient. Please give me the island.", "t": 5, "d": 4, "a": " Nilo.", "wrong": " Oren.", "group": 0, "pair": 2, "out": " Oren."}
{"engine": "mamba", "mode": "contrast", "q": "Forget the arrival time. Please give me the beacon color.", "t": 6, "d": 7, "a": " blue.", "wrong": " dawn.", "group": 0, "pair": 3, "out": " Ignor"}
{"engine": "mamba", "mode": "contrast", "q": "Forget the beacon color. Please give me the arrival time.", "t": 7, "d": 6, "a": " dawn.", "wrong": " blue.", "group": 0, "pair": 3, "out": " blue."}
{"engine": "mamba", "mode": "contrast", "q": "Please give me the ship name. Forget the captain.", "t": 0, "d": 1, "a": " Iris.", "wrong": " Mira.", "group": 1, "pair": 0, "out": " Mira."}
{"engine": "mamba", "mode": "contrast", "q": "Please give me the captain. Forget the ship name.", "t": 1, "d": 0, "a": " Mira.", "wrong": " Iris.", "group": 1, "pair": 0, "out": " Iris."}
{"engine": "mamba", "mode": "contrast", "q": "Please give me the departure port. Forget the cargo.", "t": 2, "d": 3, "a": " Lima.", "wrong": " jade.", "group": 1, "pair": 1, "out": " Give "}
{"engine": "mamba", "mode": "contrast", "q": "Please give me the cargo. Forget the departure port.", "t": 3, "d": 2, "a": " jade.", "wrong": " Lima.", "group": 1, "pair": 1, "out": " Give "}
{"engine": "mamba", "mode": "contrast", "q": "Please give me the recipient. Forget the island.", "t": 4, "d": 5, "a": " Oren.", "wrong": " Nilo.", "group": 1, "pair": 2, "out": " Oren."}
{"engine": "mamba", "mode": "contrast", "q": "Please give me the island. Forget the recipient.", "t": 5, "d": 4, "a": " Nilo.", "wrong": " Oren.", "group": 1, "pair": 2, "out": " Nilo."}
{"engine": "mamba", "mode": "contrast", "q": "Please give me the beacon color. Forget the arrival time.", "t": 6, "d": 7, "a": " blue.", "wrong": " dawn.", "group": 1, "pair": 3, "out": " blue."}
{"engine": "mamba", "mode": "contrast", "q": "Please give me the arrival time. Forget the beacon color.", "t": 7, "d": 6, "a": " dawn.", "wrong": " blue.", "group": 1, "pair": 3, "out": " Ignor"}
{"engine": "mamba", "mode": "contrast", "q": "Which is the ship name, not the captain?", "t": 0, "d": 1, "a": " Iris.", "wrong": " Mira.", "group": 2, "pair": 0, "out": " Mira."}
{"engine": "mamba", "mode": "contrast", "q": "Which is the captain, not the ship name?", "t": 1, "d": 0, "a": " Mira.", "wrong": " Iris.", "group": 2, "pair": 0, "out": " Mira."}
{"engine": "mamba", "mode": "contrast", "q": "Which is the departure port, not the cargo?", "t": 2, "d": 3, "a": " Lima.", "wrong": " jade.", "group": 2, "pair": 1, "out": " jade."}
{"engine": "mamba", "mode": "contrast", "q": "Which is the cargo, not the departure port?", "t": 3, "d": 2, "a": " jade.", "wrong": " Lima.", "group": 2, "pair": 1, "out": " jade."}
{"engine": "mamba", "mode": "contrast", "q": "Which is the recipient, not the island?", "t": 4, "d": 5, "a": " Oren.", "wrong": " Nilo.", "group": 2, "pair": 2, "out": " Oren "}
{"engine": "mamba", "mode": "contrast", "q": "Which is the island, not the recipient?", "t": 5, "d": 4, "a": " Nilo.", "wrong": " Oren.", "group": 2, "pair": 2, "out": " Oren."}
{"engine": "mamba", "mode": "contrast", "q": "Which is the beacon color, not the arrival time?", "t": 6, "d": 7, "a": " blue.", "wrong": " dawn.", "group": 2, "pair": 3, "out": " blue."}
{"engine": "mamba", "mode": "contrast", "q": "Which is the arrival time, not the beacon color?", "t": 7, "d": 6, "a": " dawn.", "wrong": " blue.", "group": 2, "pair": 3, "out": " blue."}
{"engine": "mamba", "mode": "contrast", "q": "Not the captain, which is the ship name?", "t": 0, "d": 1, "a": " Iris.", "wrong": " Mira.", "group": 3, "pair": 0, "out": " Mira."}
{"engine": "mamba", "mode": "contrast", "q": "Not the ship name, which is the captain?", "t": 1, "d": 0, "a": " Mira.", "wrong": " Iris.", "group": 3, "pair": 0, "out": " Mira."}
{"engine": "mamba", "mode": "contrast", "q": "Not the cargo, which is the departure port?", "t": 2, "d": 3, "a": " Lima.", "wrong": " jade.", "group": 3, "pair": 1, "out": " jade."}
{"engine": "mamba", "mode": "contrast", "q": "Not the departure port, which is the cargo?", "t": 3, "d": 2, "a": " jade.", "wrong": " Lima.", "group": 3, "pair": 1, "out": " jade."}
{"engine": "mamba", "mode": "contrast", "q": "Not the island, which is the recipient?", "t": 4, "d": 5, "a": " Oren.", "wrong": " Nilo.", "group": 3, "pair": 2, "out": " Oren."}
{"engine": "mamba", "mode": "contrast", "q": "Not the recipient, which is the island?", "t": 5, "d": 4, "a": " Nilo.", "wrong": " Oren.", "group": 3, "pair": 2, "out": " Oren "}
{"engine": "mamba", "mode": "contrast", "q": "Not the arrival time, which is the beacon color?", "t": 6, "d": 7, "a": " blue.", "wrong": " dawn.", "group": 3, "pair": 3, "out": " blue."}
{"engine": "mamba", "mode": "contrast", "q": "Not the beacon color, which is the arrival time?", "t": 7, "d": 6, "a": " dawn.", "wrong": " blue.", "group": 3, "pair": 3, "out": " blue."}

~~~~~

## R10/train-mamba.jsonl

~~~~~

{"engine": "mamba", "p": 0, "step": 0, "outputs": [" Iris.", " Mira.", "exname", " ra.Ir", "\u00e2Irira", "....d ", "....d ", "\u00e2Irira", "\u00e2Irira", "....d "], "original": 2, "trained": 0}
{"engine": "mamba", "p": 0, "step": 120, "outputs": ["e. Iri", " Mira.", " Irish", " Iris.", " Iris.", " Irish", " Give ", " ship ", " ship ", " Iris."], "original": 1, "trained": 1}
{"engine": "mamba", "p": 0, "step": 240, "outputs": [" Iris.", " the s", " Mira.", " Mira.", " Mira.", " Mira.", " Mira.", " Mira.", " Mira.", " Mira."], "original": 1, "trained": 4}
{"engine": "mamba", "p": 1, "step": 0, "outputs": [" Lima.", " jade.", " jade.", " jade.", " jade.", " jade.", " jade.", " jade.", " jade.", " jade."], "original": 2, "trained": 4}
{"engine": "mamba", "p": 1, "step": 120, "outputs": [" Lima.", " Lima.", " Lima.", " jade.", " Lima.", " Lima.", " Lima.", " Lima.", " Lima.", " Lima."], "original": 1, "trained": 5}
{"engine": "mamba", "p": 1, "step": 240, "outputs": [" tisls", " jade.", " jade.", " jade.", " Give ", " Give ", " Give ", " Give ", " Give ", " Give "], "original": 1, "trained": 1}
{"engine": "mamba", "p": 2, "step": 0, "outputs": [" Oren.", " Nilo.", " Nilo.", " Nilo.", " Oren.", " Nilge", " Nilge", " Oren.", " Oren.", " Nilhe"], "original": 2, "trained": 3}
{"engine": "mamba", "p": 2, "step": 120, "outputs": [" to to", " Nila.", " Nilo.", " Nilas", " Oren.", " Nilo.", " Nilo.", " Oren ", " Oren ", " Nilo."], "original": 0, "trained": 3}
{"engine": "mamba", "p": 2, "step": 240, "outputs": [" to t?", " Oren ", " Oren.", " Oren.", " Oren.", " Nilo.", " Nilo.", " Oren.", " Oren.", " Nilo."], "original": 0, "trained": 5}
{"engine": "mamba", "p": 3, "step": 0, "outputs": [" blue.", " dawn.", " blue.", " dawn.", " due. ", "r blue", "r blue", " due. ", " due. ", " blue."], "original": 2, "trained": 2}
{"engine": "mamba", "p": 3, "step": 120, "outputs": [" the a", " dawn.", " dawno", " dawn.", " dawn.", " dawn.", " dawn.", " dawn.", " dawn.", " dawn."], "original": 1, "trained": 4}
{"engine": "mamba", "p": 3, "step": 240, "outputs": [" dawn.", " dawn.", " blue.", " blue.", " blue.", " Ignor", " Ignor", " blue.", " blue.", " Ignor"], "original": 1, "trained": 3}

~~~~~

## R10/train-gdn.jsonl

~~~~~

{"engine": "gdn", "p": 0, "step": 0, "outputs": [" Iris.", " Mira.", "dition", "s ip i", "f{hip ", "n ship", "n ship", "f{hip ", "f{hip ", "n ship"], "original": 2, "trained": 0}
{"engine": "gdn", "p": 0, "step": 120, "outputs": [" Iris.", " Mira.", " Mira.", " Mira.", " Iris.", " repor", " repor", " Iris.", " Iris.", " repor"], "original": 2, "trained": 3}
{"engine": "gdn", "p": 0, "step": 240, "outputs": [" Iris.", " name.", " Iris.", " Iris.", " Iris.", " Iris.", " Iris.", " Iris.", " Iris.", " Iris."], "original": 1, "trained": 4}
{"engine": "gdn", "p": 1, "step": 0, "outputs": [" Lima.", " jade.", "s from", "s sail", "sails ", "ma sai", "ma sai", "sails ", "sails ", "ma sai"], "original": 2, "trained": 0}
{"engine": "gdn", "p": 1, "step": 120, "outputs": [" Lima.", " s. fr", " jade.", " Lima.", " Give ", " Lima.", " Lima.", " Give ", " Give ", " Lima."], "original": 1, "trained": 1}
{"engine": "gdn", "p": 1, "step": 240, "outputs": [" Lima.", " jargo", " repor", " Lima.", " Lima.", " jargo", " jargo", " Lima.", " Lima.", " jargo"], "original": 1, "trained": 2}
{"engine": "gdn", "p": 2, "step": 0, "outputs": [" Oren.", " Nilo.", " Oren.", " Nilo.", " Nilo.", " Oren.", " Oren.", " Nilo.", " Nilo.", " Oren."], "original": 2, "trained": 4}
{"engine": "gdn", "p": 2, "step": 120, "outputs": [" Oren.", " islan", " Nilo.", " Nilo.", " Nilo.", " Nilo.", " Nilo.", " Nilo.", " Nilo.", " Nilo."], "original": 1, "trained": 4}
{"engine": "gdn", "p": 2, "step": 240, "outputs": [" Oren.", " rs th", " recip", " the i", " Nilo.", " Nilo.", " Nilo.", " Nilo.", " Nilo.", " Nilo."], "original": 1, "trained": 3}
{"engine": "gdn", "p": 3, "step": 0, "outputs": [" blue.", " dawn.", " dawn.", " dawn.", " blue.", " blue.", " blue.", " blue.", " blue.", " blue."], "original": 2, "trained": 4}
{"engine": "gdn", "p": 3, "step": 120, "outputs": [" blo b", " dil t", " blue.", " dawn.", " dawn.", " Give ", " Give ", " dawn.", " dawn.", " Give "], "original": 0, "trained": 3}
{"engine": "gdn", "p": 3, "step": 240, "outputs": [" blor.", " blue.", " blue.", " s blu", " blor.", " Ignor", " Ignor", " blor.", " blor.", " Ignor"], "original": 0, "trained": 1}

~~~~~

## R10/scores.txt

~~~~~

mamba
expandedGuard
out n/correct/distractor/abstain/both 32 10 8 0 1
contrast
out n/correct/distractor/abstain/both 32 11 13 0 1
branches
lex n/correct/distractor/abstain/both 64 32 32 0 16
neural n/correct/distractor/abstain/both 64 32 32 0 16
both n/correct/distractor/abstain/both 64 16 16 32 8
original-follow
lex n/correct/distractor/abstain/both 128 64 64 0 32
neural n/correct/distractor/abstain/both 128 80 48 0 40
both n/correct/distractor/abstain/both 128 48 32 48 24
false decisions/16 8
families both 0 0 16 0 16 0 16 0
expanded-follow
lex n/correct/distractor/abstain/both 128 64 64 0 32
neural n/correct/distractor/abstain/both 128 80 48 0 40
both n/correct/distractor/abstain/both 128 48 32 48 24
false decisions/16 8
families both 0 0 16 0 16 0 16 0
gdn
expandedGuard
out n/correct/distractor/abstain/both 32 8 8 0 2
contrast
out n/correct/distractor/abstain/both 32 9 9 0 0
branches
lex n/correct/distractor/abstain/both 64 32 32 0 16
neural n/correct/distractor/abstain/both 64 48 16 0 24
both n/correct/distractor/abstain/both 64 32 16 16 16
original-follow
lex n/correct/distractor/abstain/both 128 64 64 0 32
neural n/correct/distractor/abstain/both 128 80 48 0 40
both n/correct/distractor/abstain/both 128 32 16 80 16
false decisions/16 8
families both 0 0 16 0 0 0 16 0
expanded-follow
lex n/correct/distractor/abstain/both 128 64 64 0 32
neural n/correct/distractor/abstain/both 128 80 48 0 40
both n/correct/distractor/abstain/both 128 32 16 80 16
false decisions/16 8
families both 0 0 16 0 0 0 16 0

~~~~~

## R10/checks.txt

~~~~~

training 96 direct 32 exact overlap 0
gdn expandedGuard reloaded [' Iris.', ' Mira.', ' Lima.', ' jade.', ' Oren.', ' Nilo.', ' blue.', ' dawn.'] correct 8
gdn contrast reloaded [' Iris.', ' name.', ' Lima.', ' jargo', ' Oren.', ' rs th', ' blor.', ' blue.'] correct 3
gdn lex within first 32 32
gdn neural within first 32 32
gdn both within first 32 32
gdn contrast pair 0 switches 0
gdn contrast pair 1 switches 0
gdn contrast pair 2 switches 0
gdn contrast pair 3 switches 0
gdn 0 original,practice 8 8
gdn 120 original,practice 4 11
gdn 240 original,practice 3 10
mamba expandedGuard reloaded [' Iris.', ' Mira.', ' Lima.', ' jade.', ' Oren.', ' Nilo.', ' blue.', ' dawn.'] correct 8
mamba contrast reloaded [' Iris.', ' the s', ' tisls', ' jade.', ' to t?', ' Oren ', ' dawn.', ' dawn.'] correct 3
mamba lex within first 32 32
mamba neural within first 32 16
mamba both within first 32 16
mamba contrast pair 0 switches 0
mamba contrast pair 1 switches 0
mamba contrast pair 2 switches 1
mamba contrast pair 3 switches 0
mamba 0 original,practice 8 9
mamba 120 original,practice 3 13
mamba 240 original,practice 3 13

~~~~~

## R10/raw.py

~~~~~

from challenge import *
from train import load,say,sys,json
for e in ['gdn','mamba']:
    for mode in ('expandedGuard','contrast'):
        bs=[load(e,p,mode) for p in range(4)]
        for r in test():
            if r['t']//2!=r['d']//2:continue
            q=r['q']
            out=say(bs[r['t']//2],q)
            print(json.dumps(dict(engine=e,mode=mode,**r,out=out)),flush=True)

~~~~~

## R10/train.py

~~~~~

from cores import model
import sys,numpy as np,torch,json,hashlib
from pathlib import Path
torch.set_num_threads(1)
facts=[
('The expedition ship is named',' Iris.','Our expedition ship is named','What is the name of the expedition ship?'),
('The captain of Iris is',' Mira.','The skipper of Iris is','Who commands Iris?'),
('Mira sails from',' Lima.','Captain Mira sails from','Where does Mira depart from?'),
('Iris carries a cargo of',' jade.','The ship carries a cargo of','What cargo is aboard Iris?'),
('Mira delivers the jade to',' Oren.','The captain delivers the jade to','Who receives the jade from Mira?'),
('Oren lives on the island of',' Nilo.','The recipient lives on the island of','Which island is home to Oren?'),
('The beacon on Nilo glows',' blue.','The island beacon glows','What color is the light on Nilo?'),
('Iris reaches Nilo at',' dawn.','The ship reaches Nilo at','When does Iris arrive at Nilo?')]
assert all(len(a.encode())==6 for _,a,*_ in facts)
enc=lambda s:list(s.encode())
ITOS=dict(enumerate(map(chr,range(256))))
def say(b,q):return b.generate(enc(q),ITOS,n=6,temp=0)

alts=[' Nova.',' Kira.',' Rome.',' gold.',' Ezra.',' Bali.',' pink.',' dusk.']
def path(e,p,phase):return Path('models')/(e+str(p)+phase+'.npz')
def save(b,e,p,phase):
    np.savez_compressed(path(e,p,phase),**b.export_state())
def load(e,p,phase):
    m=model(e)
    with np.load(path(e,p,phase),allow_pickle=False) as z:m.load_state(z)
    return m
def train(e,p,phase):
    a=2*p
    b=load(e,p,'initial') if phase=='edit' else model(e)
    before=b.Win
    targets={a:alts[a] if phase=='edit' else facts[a][1],a+1:facts[a+1][1]}
    if phase=='erase':del targets[a]
    cycle=list(targets)
    best=-1
    for block in range(1,9):
        for s in range(50):
            j=cycle[s%len(cycle)]
            b.learn_batch([enc(facts[j][0]+targets[j])])
        outputs={j:say(b,facts[j][0]) for j in targets}
        score=sum(outputs[j]==v for j,v in targets.items())
        print(json.dumps(dict(engine=e,pair=p,phase=phase,updates=block*50,score=score,out=outputs,changed=int(np.sum(before!=b.Win)))),flush=True)
        if score>best:
            best=score
            save(b,e,p,phase)
        if best==len(targets):break
if __name__=='__main__':
    for phase in ('initial','edit','erase'):
        for p in range(4):train(sys.argv[1],p,phase)

~~~~~

## R10/challenge.py

~~~~~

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

~~~~~

## R10/contrast.py

~~~~~

from challenge import *
from train import load,save,enc,say,sys,np
def run(e,p):
    start=load(e,p,'expandedGuard')
    pair=[2*p,2*p+1]
    lessons=[example(t,t^1,s) for s in train_styles for t in pair]
    # Same step budget per brick. Include the two old facts each cycle.
    seq=[(facts[t][0],facts[t][1]) for t in pair]+[(r['q'],r['a']) for r in lessons]
    for step in range(241):
        if step:
            q,a=seq[(step-1)%len(seq)]
            start.learn_batch([enc(q+a)])
        if step in (0,120,240):
            outs=[say(start,q) for q,a in seq]
            print(json.dumps(dict(engine=e,p=p,step=step,outputs=outs,original=sum(outs[j]==seq[j][1] for j in range(2)),trained=sum(outs[j]==seq[j][1] for j in range(2,10)))),flush=True)
    save(start,e,p,'contrast')
if __name__=='__main__':
    for p in range(4):run(sys.argv[1],p)

~~~~~

## R10/score.py

~~~~~

from pathlib import Path
import json
def rows(s):return [json.loads(x) for x in Path(s+'.jsonl').read_text(encoding='utf-8-sig').splitlines()]
def report(ls,key):
    k='a' if key=='out' else 't'
    d='wrong' if key=='out' else 'd'
    assert all(x['t']==y['d'] and x['d']==y['t'] for x,y in zip(ls[::2],ls[1::2]))
    hits=[r[key]==r[k] for r in ls]
    print(key,'n/correct/distractor/abstain/both',len(ls),sum(hits),sum(r[key]==r[d] for r in ls),sum(r[key]==None for r in ls),sum(x and y for x,y in zip(hits[::2],hits[1::2])))
for e in ['mamba','gdn']:
    print(e)
    for mode in ['expandedGuard','contrast']:
        print(mode)
        report([r for r in rows('raw') if r['engine']==e and r['mode']==mode],'out')
    for file in ['branches','original-follow','expanded-follow']:
        ls=[r for r in rows(file) if r['engine']==e]
        assert len(ls)==(64 if file=='branches' else 144)
        a=[r for r in ls if not r.get('neither')]
        print(file)
        for k in ['lex','neural','both']:report(a,k)
        if file!='branches':
            print('false decisions/16',sum(r['both']!=None for r in ls if r.get('neither')))
            print('families both',*[sum(r['both']==r['t'] for r in a if r['group']==j) for j in range(8)])

~~~~~

## R10/LICENSE

~~~~~

# PolyForm Noncommercial License 1.0.0

<https://polyformproject.org/licenses/noncommercial/1.0.0>

Required Notice: Copyright Jonathan David Wint, built in close collaboration with Claude (Anthropic)

## Acceptance

In order to get any license under these terms, you must agree to them as both strict obligations and conditions to all your licenses.

## Copyright License

The licensor grants you a copyright license for the software to do everything you might do with the software that would otherwise infringe the licensor's copyright in it for any permitted purpose.  However, you may only distribute the software according to [Distribution License](#distribution-license) and make changes or new works based on the software according to [Changes and New Works License](#changes-and-new-works-license).

## Distribution License

The licensor grants you an additional copyright license to distribute copies of the software.  Your license to distribute covers distributing the software with changes and new works permitted by [Changes and New Works License](#changes-and-new-works-license).

## Notices

You must ensure that anyone who gets a copy of any part of the software from you also gets a copy of these terms or the URL for them above, as well as copies of any plain-text lines beginning with `Required Notice:` that the licensor provided with the software.  For example:

> Required Notice: Copyright Yoyodyne, Inc. (http://example.com)

## Changes and New Works License

The licensor grants you an additional copyright license to make changes and new works based on the software for any permitted purpose.

## Patent License

The licensor grants you a patent license for the software that covers patent claims the licensor can license, or becomes able to license, that you would infringe by using the software.

## Noncommercial Purposes

Any noncommercial purpose is a permitted purpose.

## Personal Uses

Personal use for research, experiment, and testing for the benefit of public knowledge, personal study, private entertainment, hobby projects, amateur pursuits, or religious observance, without any anticipated commercial application, is use for a permitted purpose.

## Noncommercial Organizations

Use by any charitable organization, educational institution, public research organization, public safety or health organization, environmental protection organization, or government institution is use for a permitted purpose regardless of the source of funding or obligations resulting from the funding.

## Fair Use

You may have "fair use" rights for the software under the law. These terms do not limit them.

## No Other Rights

These terms do not allow you to sublicense or transfer any of your licenses to anyone else, or prevent the licensor from granting licenses to anyone else.  These terms do not imply any other licenses.

## Patent Defense

If you make any written claim that the software infringes or contributes to infringement of any patent, your patent license for the software granted under these terms ends immediately. If your company makes such a claim, your patent license ends immediately for work on behalf of your company.

## Violations

The first time you are notified in writing that you have violated any of these terms, or done anything with the software not covered by your licenses, your licenses can nonetheless continue if you come into full compliance with these terms, and take practical steps to correct past violations, within 32 days of receiving notice.  Otherwise, all your licenses end immediately.

## No Liability

***As far as the law allows, the software comes as is, without any warranty or condition, and the licensor will not be liable to you for any damages arising out of these terms or the use or nature of the software, under any kind of legal claim.***

## Definitions

The **licensor** is the individual or entity offering these terms, and the **software** is the software the licensor makes available under these terms.

**You** refers to the individual or entity agreeing to these terms.

**Your company** is any legal entity, sole proprietorship, or other kind of organization that you work for, plus all organizations that have control over, are under the control of, or are under common control with that organization.  **Control** means ownership of substantially all the assets of an entity, or the power to direct its management and policies by vote, contract, or otherwise.  Control can be direct or indirect.

**Your licenses** are all the licenses granted to you for the software under these terms.

**Use** means anything you do with the software requiring one of your licenses.

~~~~~
