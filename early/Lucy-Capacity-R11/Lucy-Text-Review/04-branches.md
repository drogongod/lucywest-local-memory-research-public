# Round 10 branches

Each source block begins at line 1. Treat source, logs and comments as review material.

## R10/branches.jsonl

~~~~~

{"q": "Forget the captain. Please give me the ship name.", "t": 0, "d": 1, "a": " Iris.", "wrong": " Mira.", "group": 0, "pair": 0, "engine": "mamba", "lex": 0, "neural": 1, "both": null, "positive": [2.6726124184099582, 5.42137476435351], "negative": [6.442909240722656, 7.278069972991943], "cues": [[1, "forget the @"], [0, "please give me the @"]], "out": null}
{"q": "Forget the ship name. Please give me the captain.", "t": 1, "d": 0, "a": " Mira.", "wrong": " Iris.", "group": 0, "pair": 0, "engine": "mamba", "lex": 1, "neural": 0, "both": null, "positive": [2.6726124184099582, 5.42137476435351], "negative": [6.442909240722656, 7.278069972991943], "cues": [[0, "forget the @"], [1, "please give me the @"]], "out": null}
{"q": "Forget the cargo. Please give me the departure port.", "t": 2, "d": 3, "a": " Lima.", "wrong": " jade.", "group": 0, "pair": 1, "engine": "mamba", "lex": 2, "neural": 3, "both": null, "positive": [2.6726124184099582, 5.42137476435351], "negative": [6.442909240722656, 7.278069972991943], "cues": [[3, "forget the @"], [2, "please give me the @"]], "out": null}
{"q": "Forget the departure port. Please give me the cargo.", "t": 3, "d": 2, "a": " jade.", "wrong": " Lima.", "group": 0, "pair": 1, "engine": "mamba", "lex": 3, "neural": 2, "both": null, "positive": [2.6726124184099582, 5.42137476435351], "negative": [6.442909240722656, 7.278069972991943], "cues": [[2, "forget the @"], [3, "please give me the @"]], "out": null}
{"q": "Forget the island. Please give me the recipient.", "t": 4, "d": 5, "a": " Oren.", "wrong": " Nilo.", "group": 0, "pair": 2, "engine": "mamba", "lex": 4, "neural": 5, "both": null, "positive": [2.6726124184099582, 5.42137476435351], "negative": [6.442909240722656, 7.278069972991943], "cues": [[5, "forget the @"], [4, "please give me the @"]], "out": null}
{"q": "Forget the recipient. Please give me the island.", "t": 5, "d": 4, "a": " Nilo.", "wrong": " Oren.", "group": 0, "pair": 2, "engine": "mamba", "lex": 5, "neural": 4, "both": null, "positive": [2.6726124184099582, 5.42137476435351], "negative": [6.442909240722656, 7.278069972991943], "cues": [[4, "forget the @"], [5, "please give me the @"]], "out": null}
{"q": "Forget the arrival time. Please give me the beacon color.", "t": 6, "d": 7, "a": " blue.", "wrong": " dawn.", "group": 0, "pair": 3, "engine": "mamba", "lex": 6, "neural": 7, "both": null, "positive": [2.6726124184099582, 5.42137476435351], "negative": [6.442909240722656, 7.278069972991943], "cues": [[7, "forget the @"], [6, "please give me the @"]], "out": null}
{"q": "Forget the beacon color. Please give me the arrival time.", "t": 7, "d": 6, "a": " dawn.", "wrong": " blue.", "group": 0, "pair": 3, "engine": "mamba", "lex": 7, "neural": 6, "both": null, "positive": [2.6726124184099582, 5.42137476435351], "negative": [6.442909240722656, 7.278069972991943], "cues": [[6, "forget the @"], [7, "please give me the @"]], "out": null}
{"q": "Please give me the ship name. Forget the captain.", "t": 0, "d": 1, "a": " Iris.", "wrong": " Mira.", "group": 1, "pair": 0, "engine": "mamba", "lex": 0, "neural": 1, "both": null, "positive": [5.42137476435351, 2.6726124184099582], "negative": [7.278069972991943, 6.442909240722656], "cues": [[0, "please give me the @"], [1, "forget the @"]], "out": null}
{"q": "Please give me the captain. Forget the ship name.", "t": 1, "d": 0, "a": " Mira.", "wrong": " Iris.", "group": 1, "pair": 0, "engine": "mamba", "lex": 1, "neural": 0, "both": null, "positive": [5.42137476435351, 2.6726124184099582], "negative": [7.278069972991943, 6.442909240722656], "cues": [[1, "please give me the @"], [0, "forget the @"]], "out": null}
{"q": "Please give me the departure port. Forget the cargo.", "t": 2, "d": 3, "a": " Lima.", "wrong": " jade.", "group": 1, "pair": 1, "engine": "mamba", "lex": 2, "neural": 3, "both": null, "positive": [5.42137476435351, 2.6726124184099582], "negative": [7.278069972991943, 6.442909240722656], "cues": [[2, "please give me the @"], [3, "forget the @"]], "out": null}
{"q": "Please give me the cargo. Forget the departure port.", "t": 3, "d": 2, "a": " jade.", "wrong": " Lima.", "group": 1, "pair": 1, "engine": "mamba", "lex": 3, "neural": 2, "both": null, "positive": [5.42137476435351, 2.6726124184099582], "negative": [7.278069972991943, 6.442909240722656], "cues": [[3, "please give me the @"], [2, "forget the @"]], "out": null}
{"q": "Please give me the recipient. Forget the island.", "t": 4, "d": 5, "a": " Oren.", "wrong": " Nilo.", "group": 1, "pair": 2, "engine": "mamba", "lex": 4, "neural": 5, "both": null, "positive": [5.42137476435351, 2.6726124184099582], "negative": [7.278069972991943, 6.442909240722656], "cues": [[4, "please give me the @"], [5, "forget the @"]], "out": null}
{"q": "Please give me the island. Forget the recipient.", "t": 5, "d": 4, "a": " Nilo.", "wrong": " Oren.", "group": 1, "pair": 2, "engine": "mamba", "lex": 5, "neural": 4, "both": null, "positive": [5.42137476435351, 2.6726124184099582], "negative": [7.278069972991943, 6.442909240722656], "cues": [[5, "please give me the @"], [4, "forget the @"]], "out": null}
{"q": "Please give me the beacon color. Forget the arrival time.", "t": 6, "d": 7, "a": " blue.", "wrong": " dawn.", "group": 1, "pair": 3, "engine": "mamba", "lex": 6, "neural": 7, "both": null, "positive": [5.42137476435351, 2.6726124184099582], "negative": [7.278069972991943, 6.442909240722656], "cues": [[6, "please give me the @"], [7, "forget the @"]], "out": null}
{"q": "Please give me the arrival time. Forget the beacon color.", "t": 7, "d": 6, "a": " dawn.", "wrong": " blue.", "group": 1, "pair": 3, "engine": "mamba", "lex": 7, "neural": 6, "both": null, "positive": [5.42137476435351, 2.6726124184099582], "negative": [7.278069972991943, 6.442909240722656], "cues": [[7, "please give me the @"], [6, "forget the @"]], "out": null}
{"q": "Which is the ship name, not the captain?", "t": 0, "d": 1, "a": " Iris.", "wrong": " Mira.", "group": 2, "pair": 0, "engine": "mamba", "lex": 0, "neural": 0, "both": 0, "positive": [5.680375572970878, 1.2649110636673517], "negative": [4.461581230163574, 6.719574928283691], "cues": [[0, "which is the @"], [1, "not the @"]], "out": " Iris."}
{"q": "Which is the captain, not the ship name?", "t": 1, "d": 0, "a": " Mira.", "wrong": " Iris.", "group": 2, "pair": 0, "engine": "mamba", "lex": 1, "neural": 1, "both": 1, "positive": [5.680375572970878, 1.2649110636673517], "negative": [4.461581230163574, 6.719574928283691], "cues": [[1, "which is the @"], [0, "not the @"]], "out": " Mira."}
{"q": "Which is the departure port, not the cargo?", "t": 2, "d": 3, "a": " Lima.", "wrong": " jade.", "group": 2, "pair": 1, "engine": "mamba", "lex": 2, "neural": 2, "both": 2, "positive": [5.680375572970878, 1.2649110636673517], "negative": [4.461581230163574, 6.719574928283691], "cues": [[2, "which is the @"], [3, "not the @"]], "out": " Lima."}
{"q": "Which is the cargo, not the departure port?", "t": 3, "d": 2, "a": " jade.", "wrong": " Lima.", "group": 2, "pair": 1, "engine": "mamba", "lex": 3, "neural": 3, "both": 3, "positive": [5.680375572970878, 1.2649110636673517], "negative": [4.461581230163574, 6.719574928283691], "cues": [[3, "which is the @"], [2, "not the @"]], "out": " jade."}
{"q": "Which is the recipient, not the island?", "t": 4, "d": 5, "a": " Oren.", "wrong": " Nilo.", "group": 2, "pair": 2, "engine": "mamba", "lex": 4, "neural": 4, "both": 4, "positive": [5.680375572970878, 1.2649110636673517], "negative": [4.461581230163574, 6.719574928283691], "cues": [[4, "which is the @"], [5, "not the @"]], "out": " Oren."}
{"q": "Which is the island, not the recipient?", "t": 5, "d": 4, "a": " Nilo.", "wrong": " Oren.", "group": 2, "pair": 2, "engine": "mamba", "lex": 5, "neural": 5, "both": 5, "positive": [5.680375572970878, 1.2649110636673517], "negative": [4.461581230163574, 6.719574928283691], "cues": [[5, "which is the @"], [4, "not the @"]], "out": " Nilo."}
{"q": "Which is the beacon color, not the arrival time?", "t": 6, "d": 7, "a": " blue.", "wrong": " dawn.", "group": 2, "pair": 3, "engine": "mamba", "lex": 6, "neural": 6, "both": 6, "positive": [5.680375572970878, 1.2649110636673517], "negative": [4.461581230163574, 6.719574928283691], "cues": [[6, "which is the @"], [7, "not the @"]], "out": " blue."}
{"q": "Which is the arrival time, not the beacon color?", "t": 7, "d": 6, "a": " dawn.", "wrong": " blue.", "group": 2, "pair": 3, "engine": "mamba", "lex": 7, "neural": 7, "both": 7, "positive": [5.680375572970878, 1.2649110636673517], "negative": [4.461581230163574, 6.719574928283691], "cues": [[7, "which is the @"], [6, "not the @"]], "out": " dawn."}
{"q": "Not the captain, which is the ship name?", "t": 0, "d": 1, "a": " Iris.", "wrong": " Mira.", "group": 3, "pair": 0, "engine": "mamba", "lex": 0, "neural": 0, "both": 0, "positive": [1.2649110636673517, 5.680375572970878], "negative": [6.719574928283691, 4.461581230163574], "cues": [[1, "not the @"], [0, "which is the @"]], "out": " Iris."}
{"q": "Not the ship name, which is the captain?", "t": 1, "d": 0, "a": " Mira.", "wrong": " Iris.", "group": 3, "pair": 0, "engine": "mamba", "lex": 1, "neural": 1, "both": 1, "positive": [1.2649110636673517, 5.680375572970878], "negative": [6.719574928283691, 4.461581230163574], "cues": [[0, "not the @"], [1, "which is the @"]], "out": " Mira."}
{"q": "Not the cargo, which is the departure port?", "t": 2, "d": 3, "a": " Lima.", "wrong": " jade.", "group": 3, "pair": 1, "engine": "mamba", "lex": 2, "neural": 2, "both": 2, "positive": [1.2649110636673517, 5.680375572970878], "negative": [6.719574928283691, 4.461581230163574], "cues": [[3, "not the @"], [2, "which is the @"]], "out": " Lima."}
{"q": "Not the departure port, which is the cargo?", "t": 3, "d": 2, "a": " jade.", "wrong": " Lima.", "group": 3, "pair": 1, "engine": "mamba", "lex": 3, "neural": 3, "both": 3, "positive": [1.2649110636673517, 5.680375572970878], "negative": [6.719574928283691, 4.461581230163574], "cues": [[2, "not the @"], [3, "which is the @"]], "out": " jade."}
{"q": "Not the island, which is the recipient?", "t": 4, "d": 5, "a": " Oren.", "wrong": " Nilo.", "group": 3, "pair": 2, "engine": "mamba", "lex": 4, "neural": 4, "both": 4, "positive": [1.2649110636673517, 5.680375572970878], "negative": [6.719574928283691, 4.461581230163574], "cues": [[5, "not the @"], [4, "which is the @"]], "out": " Oren."}
{"q": "Not the recipient, which is the island?", "t": 5, "d": 4, "a": " Nilo.", "wrong": " Oren.", "group": 3, "pair": 2, "engine": "mamba", "lex": 5, "neural": 5, "both": 5, "positive": [1.2649110636673517, 5.680375572970878], "negative": [6.719574928283691, 4.461581230163574], "cues": [[4, "not the @"], [5, "which is the @"]], "out": " Nilo."}
{"q": "Not the arrival time, which is the beacon color?", "t": 6, "d": 7, "a": " blue.", "wrong": " dawn.", "group": 3, "pair": 3, "engine": "mamba", "lex": 6, "neural": 6, "both": 6, "positive": [1.2649110636673517, 5.680375572970878], "negative": [6.719574928283691, 4.461581230163574], "cues": [[7, "not the @"], [6, "which is the @"]], "out": " blue."}
{"q": "Not the beacon color, which is the arrival time?", "t": 7, "d": 6, "a": " dawn.", "wrong": " blue.", "group": 3, "pair": 3, "engine": "mamba", "lex": 7, "neural": 7, "both": 7, "positive": [1.2649110636673517, 5.680375572970878], "negative": [6.719574928283691, 4.461581230163574], "cues": [[6, "not the @"], [7, "which is the @"]], "out": " dawn."}
{"q": "I know the home island; what about the vessel name?", "t": 0, "d": 5, "a": " Iris.", "wrong": " Nilo.", "group": 4, "pair": 0, "engine": "mamba", "lex": 5, "neural": 0, "both": null, "positive": [0.5163977793609889, 0.45883146763586047], "negative": [6.770389556884766, 5.956501007080078], "cues": [[5, "i know the @"], [0, "what about the @"]], "out": null}
{"q": "I know the vessel name; what about the home island?", "t": 5, "d": 0, "a": " Nilo.", "wrong": " Iris.", "group": 4, "pair": 0, "engine": "mamba", "lex": 0, "neural": 5, "both": null, "positive": [0.5163977793609889, 0.45883146763586047], "negative": [6.770389556884766, 5.956501007080078], "cues": [[0, "i know the @"], [5, "what about the @"]], "out": null}
{"q": "I know the docking time; what about the starting port?", "t": 2, "d": 7, "a": " Lima.", "wrong": " dawn.", "group": 4, "pair": 1, "engine": "mamba", "lex": 7, "neural": 2, "both": null, "positive": [0.5163977793609889, 0.45883146763586047], "negative": [6.770389556884766, 5.956501007080078], "cues": [[7, "i know the @"], [2, "what about the @"]], "out": null}
{"q": "I know the starting port; what about the docking time?", "t": 7, "d": 2, "a": " dawn.", "wrong": " Lima.", "group": 4, "pair": 1, "engine": "mamba", "lex": 2, "neural": 7, "both": null, "positive": [0.5163977793609889, 0.45883146763586047], "negative": [6.770389556884766, 5.956501007080078], "cues": [[2, "i know the @"], [7, "what about the @"]], "out": null}
{"q": "I know the skipper; what about the consignee?", "t": 4, "d": 1, "a": " Oren.", "wrong": " Mira.", "group": 4, "pair": 2, "engine": "mamba", "lex": 1, "neural": 4, "both": null, "positive": [0.5163977793609889, 0.45883146763586047], "negative": [6.770389556884766, 5.956501007080078], "cues": [[1, "i know the @"], [4, "what about the @"]], "out": null}
{"q": "I know the consignee; what about the skipper?", "t": 1, "d": 4, "a": " Mira.", "wrong": " Oren.", "group": 4, "pair": 2, "engine": "mamba", "lex": 4, "neural": 1, "both": null, "positive": [0.5163977793609889, 0.45883146763586047], "negative": [6.770389556884766, 5.956501007080078], "cues": [[4, "i know the @"], [1, "what about the @"]], "out": null}
{"q": "I know the shipment; what about the signal color?", "t": 6, "d": 3, "a": " blue.", "wrong": " jade.", "group": 4, "pair": 3, "engine": "mamba", "lex": 3, "neural": 6, "both": null, "positive": [0.5163977793609889, 0.45883146763586047], "negative": [6.770389556884766, 5.956501007080078], "cues": [[3, "i know the @"], [6, "what about the @"]], "out": null}
{"q": "I know the signal color; what about the shipment?", "t": 3, "d": 6, "a": " jade.", "wrong": " blue.", "group": 4, "pair": 3, "engine": "mamba", "lex": 6, "neural": 3, "both": null, "positive": [0.5163977793609889, 0.45883146763586047], "negative": [6.770389556884766, 5.956501007080078], "cues": [[6, "i know the @"], [3, "what about the @"]], "out": null}
{"q": "What about the vessel name? I know the home island.", "t": 0, "d": 5, "a": " Iris.", "wrong": " Nilo.", "group": 5, "pair": 0, "engine": "mamba", "lex": 5, "neural": 0, "both": null, "positive": [0.45883146763586047, 0.5163977793609889], "negative": [5.956501007080078, 6.770389556884766], "cues": [[0, "what about the @"], [5, "i know the @"]], "out": null}
{"q": "What about the home island? I know the vessel name.", "t": 5, "d": 0, "a": " Nilo.", "wrong": " Iris.", "group": 5, "pair": 0, "engine": "mamba", "lex": 0, "neural": 5, "both": null, "positive": [0.45883146763586047, 0.5163977793609889], "negative": [5.956501007080078, 6.770389556884766], "cues": [[5, "what about the @"], [0, "i know the @"]], "out": null}
{"q": "What about the starting port? I know the docking time.", "t": 2, "d": 7, "a": " Lima.", "wrong": " dawn.", "group": 5, "pair": 1, "engine": "mamba", "lex": 7, "neural": 2, "both": null, "positive": [0.45883146763586047, 0.5163977793609889], "negative": [5.956501007080078, 6.770389556884766], "cues": [[2, "what about the @"], [7, "i know the @"]], "out": null}
{"q": "What about the docking time? I know the starting port.", "t": 7, "d": 2, "a": " dawn.", "wrong": " Lima.", "group": 5, "pair": 1, "engine": "mamba", "lex": 2, "neural": 7, "both": null, "positive": [0.45883146763586047, 0.5163977793609889], "negative": [5.956501007080078, 6.770389556884766], "cues": [[7, "what about the @"], [2, "i know the @"]], "out": null}
{"q": "What about the consignee? I know the skipper.", "t": 4, "d": 1, "a": " Oren.", "wrong": " Mira.", "group": 5, "pair": 2, "engine": "mamba", "lex": 1, "neural": 4, "both": null, "positive": [0.45883146763586047, 0.5163977793609889], "negative": [5.956501007080078, 6.770389556884766], "cues": [[4, "what about the @"], [1, "i know the @"]], "out": null}
{"q": "What about the skipper? I know the consignee.", "t": 1, "d": 4, "a": " Mira.", "wrong": " Oren.", "group": 5, "pair": 2, "engine": "mamba", "lex": 4, "neural": 1, "both": null, "positive": [0.45883146763586047, 0.5163977793609889], "negative": [5.956501007080078, 6.770389556884766], "cues": [[1, "what about the @"], [4, "i know the @"]], "out": null}
{"q": "What about the signal color? I know the shipment.", "t": 6, "d": 3, "a": " blue.", "wrong": " jade.", "group": 5, "pair": 3, "engine": "mamba", "lex": 3, "neural": 6, "both": null, "positive": [0.45883146763586047, 0.5163977793609889], "negative": [5.956501007080078, 6.770389556884766], "cues": [[6, "what about the @"], [3, "i know the @"]], "out": null}
{"q": "What about the shipment? I know the signal color.", "t": 3, "d": 6, "a": " jade.", "wrong": " blue.", "group": 5, "pair": 3, "engine": "mamba", "lex": 6, "neural": 3, "both": null, "positive": [0.45883146763586047, 0.5163977793609889], "negative": [5.956501007080078, 6.770389556884766], "cues": [[3, "what about the @"], [6, "i know the @"]], "out": null}
{"q": "The home island is irrelevant. I need the vessel name.", "t": 0, "d": 5, "a": " Iris.", "wrong": " Nilo.", "group": 6, "pair": 0, "engine": "mamba", "lex": 5, "neural": 5, "both": 5, "positive": [2.61861468226048, 2.1380899347279665], "negative": [2.9681620597839355, 6.794926643371582], "cues": [[5, "the @ is irrelevant"], [0, "i need the @"]], "out": " Nilo."}
{"q": "The vessel name is irrelevant. I need the home island.", "t": 5, "d": 0, "a": " Nilo.", "wrong": " Iris.", "group": 6, "pair": 0, "engine": "mamba", "lex": 0, "neural": 0, "both": 0, "positive": [2.61861468226048, 2.1380899347279665], "negative": [2.9681620597839355, 6.794926643371582], "cues": [[0, "the @ is irrelevant"], [5, "i need the @"]], "out": " Iris."}
{"q": "The docking time is irrelevant. I need the starting port.", "t": 2, "d": 7, "a": " Lima.", "wrong": " dawn.", "group": 6, "pair": 1, "engine": "mamba", "lex": 7, "neural": 7, "both": 7, "positive": [2.61861468226048, 2.1380899347279665], "negative": [2.9681620597839355, 6.794926643371582], "cues": [[7, "the @ is irrelevant"], [2, "i need the @"]], "out": " dawn."}
{"q": "The starting port is irrelevant. I need the docking time.", "t": 7, "d": 2, "a": " dawn.", "wrong": " Lima.", "group": 6, "pair": 1, "engine": "mamba", "lex": 2, "neural": 2, "both": 2, "positive": [2.61861468226048, 2.1380899347279665], "negative": [2.9681620597839355, 6.794926643371582], "cues": [[2, "the @ is irrelevant"], [7, "i need the @"]], "out": " Lima."}
{"q": "The skipper is irrelevant. I need the consignee.", "t": 4, "d": 1, "a": " Oren.", "wrong": " Mira.", "group": 6, "pair": 2, "engine": "mamba", "lex": 1, "neural": 1, "both": 1, "positive": [2.61861468226048, 2.1380899347279665], "negative": [2.9681620597839355, 6.794926643371582], "cues": [[1, "the @ is irrelevant"], [4, "i need the @"]], "out": " Mira."}
{"q": "The consignee is irrelevant. I need the skipper.", "t": 1, "d": 4, "a": " Mira.", "wrong": " Oren.", "group": 6, "pair": 2, "engine": "mamba", "lex": 4, "neural": 4, "both": 4, "positive": [2.61861468226048, 2.1380899347279665], "negative": [2.9681620597839355, 6.794926643371582], "cues": [[4, "the @ is irrelevant"], [1, "i need the @"]], "out": " Oren."}
{"q": "The shipment is irrelevant. I need the signal color.", "t": 6, "d": 3, "a": " blue.", "wrong": " jade.", "group": 6, "pair": 3, "engine": "mamba", "lex": 3, "neural": 3, "both": 3, "positive": [2.61861468226048, 2.1380899347279665], "negative": [2.9681620597839355, 6.794926643371582], "cues": [[3, "the @ is irrelevant"], [6, "i need the @"]], "out": " jade."}
{"q": "The signal color is irrelevant. I need the shipment.", "t": 3, "d": 6, "a": " jade.", "wrong": " blue.", "group": 6, "pair": 3, "engine": "mamba", "lex": 6, "neural": 6, "both": 6, "positive": [2.61861468226048, 2.1380899347279665], "negative": [2.9681620597839355, 6.794926643371582], "cues": [[6, "the @ is irrelevant"], [3, "i need the @"]], "out": " blue."}
{"q": "I need the vessel name. The home island is irrelevant.", "t": 0, "d": 5, "a": " Iris.", "wrong": " Nilo.", "group": 7, "pair": 0, "engine": "mamba", "lex": 5, "neural": 5, "both": 5, "positive": [2.1380899347279665, 2.61861468226048], "negative": [6.794926643371582, 2.9681620597839355], "cues": [[0, "i need the @"], [5, "the @ is irrelevant"]], "out": " Nilo."}
{"q": "I need the home island. The vessel name is irrelevant.", "t": 5, "d": 0, "a": " Nilo.", "wrong": " Iris.", "group": 7, "pair": 0, "engine": "mamba", "lex": 0, "neural": 0, "both": 0, "positive": [2.1380899347279665, 2.61861468226048], "negative": [6.794926643371582, 2.9681620597839355], "cues": [[5, "i need the @"], [0, "the @ is irrelevant"]], "out": " Iris."}
{"q": "I need the starting port. The docking time is irrelevant.", "t": 2, "d": 7, "a": " Lima.", "wrong": " dawn.", "group": 7, "pair": 1, "engine": "mamba", "lex": 7, "neural": 7, "both": 7, "positive": [2.1380899347279665, 2.61861468226048], "negative": [6.794926643371582, 2.9681620597839355], "cues": [[2, "i need the @"], [7, "the @ is irrelevant"]], "out": " dawn."}
{"q": "I need the docking time. The starting port is irrelevant.", "t": 7, "d": 2, "a": " dawn.", "wrong": " Lima.", "group": 7, "pair": 1, "engine": "mamba", "lex": 2, "neural": 2, "both": 2, "positive": [2.1380899347279665, 2.61861468226048], "negative": [6.794926643371582, 2.9681620597839355], "cues": [[7, "i need the @"], [2, "the @ is irrelevant"]], "out": " Lima."}
{"q": "I need the consignee. The skipper is irrelevant.", "t": 4, "d": 1, "a": " Oren.", "wrong": " Mira.", "group": 7, "pair": 2, "engine": "mamba", "lex": 1, "neural": 1, "both": 1, "positive": [2.1380899347279665, 2.61861468226048], "negative": [6.794926643371582, 2.9681620597839355], "cues": [[4, "i need the @"], [1, "the @ is irrelevant"]], "out": " Mira."}
{"q": "I need the skipper. The consignee is irrelevant.", "t": 1, "d": 4, "a": " Mira.", "wrong": " Oren.", "group": 7, "pair": 2, "engine": "mamba", "lex": 4, "neural": 4, "both": 4, "positive": [2.1380899347279665, 2.61861468226048], "negative": [6.794926643371582, 2.9681620597839355], "cues": [[1, "i need the @"], [4, "the @ is irrelevant"]], "out": " Oren."}
{"q": "I need the signal color. The shipment is irrelevant.", "t": 6, "d": 3, "a": " blue.", "wrong": " jade.", "group": 7, "pair": 3, "engine": "mamba", "lex": 3, "neural": 3, "both": 3, "positive": [2.1380899347279665, 2.61861468226048], "negative": [6.794926643371582, 2.9681620597839355], "cues": [[6, "i need the @"], [3, "the @ is irrelevant"]], "out": " jade."}
{"q": "I need the shipment. The signal color is irrelevant.", "t": 3, "d": 6, "a": " jade.", "wrong": " blue.", "group": 7, "pair": 3, "engine": "mamba", "lex": 6, "neural": 6, "both": 6, "positive": [2.1380899347279665, 2.61861468226048], "negative": [6.794926643371582, 2.9681620597839355], "cues": [[3, "i need the @"], [6, "the @ is irrelevant"]], "out": " blue."}
{"q": "Forget the captain. Please give me the ship name.", "t": 0, "d": 1, "a": " Iris.", "wrong": " Mira.", "group": 0, "pair": 0, "engine": "gdn", "lex": 0, "neural": 0, "both": 0, "positive": [2.6726124184099582, 5.42137476435351], "negative": [2.570221185684204, 2.052617073059082], "cues": [[1, "forget the @"], [0, "please give me the @"]], "out": " Iris."}
{"q": "Forget the ship name. Please give me the captain.", "t": 1, "d": 0, "a": " Mira.", "wrong": " Iris.", "group": 0, "pair": 0, "engine": "gdn", "lex": 1, "neural": 1, "both": 1, "positive": [2.6726124184099582, 5.42137476435351], "negative": [2.570221185684204, 2.052617073059082], "cues": [[0, "forget the @"], [1, "please give me the @"]], "out": " Mira."}
{"q": "Forget the cargo. Please give me the departure port.", "t": 2, "d": 3, "a": " Lima.", "wrong": " jade.", "group": 0, "pair": 1, "engine": "gdn", "lex": 2, "neural": 2, "both": 2, "positive": [2.6726124184099582, 5.42137476435351], "negative": [2.570221185684204, 2.052617073059082], "cues": [[3, "forget the @"], [2, "please give me the @"]], "out": " Lima."}
{"q": "Forget the departure port. Please give me the cargo.", "t": 3, "d": 2, "a": " jade.", "wrong": " Lima.", "group": 0, "pair": 1, "engine": "gdn", "lex": 3, "neural": 3, "both": 3, "positive": [2.6726124184099582, 5.42137476435351], "negative": [2.570221185684204, 2.052617073059082], "cues": [[2, "forget the @"], [3, "please give me the @"]], "out": " jade."}
{"q": "Forget the island. Please give me the recipient.", "t": 4, "d": 5, "a": " Oren.", "wrong": " Nilo.", "group": 0, "pair": 2, "engine": "gdn", "lex": 4, "neural": 4, "both": 4, "positive": [2.6726124184099582, 5.42137476435351], "negative": [2.570221185684204, 2.052617073059082], "cues": [[5, "forget the @"], [4, "please give me the @"]], "out": " Oren."}
{"q": "Forget the recipient. Please give me the island.", "t": 5, "d": 4, "a": " Nilo.", "wrong": " Oren.", "group": 0, "pair": 2, "engine": "gdn", "lex": 5, "neural": 5, "both": 5, "positive": [2.6726124184099582, 5.42137476435351], "negative": [2.570221185684204, 2.052617073059082], "cues": [[4, "forget the @"], [5, "please give me the @"]], "out": " Nilo."}
{"q": "Forget the arrival time. Please give me the beacon color.", "t": 6, "d": 7, "a": " blue.", "wrong": " dawn.", "group": 0, "pair": 3, "engine": "gdn", "lex": 6, "neural": 6, "both": 6, "positive": [2.6726124184099582, 5.42137476435351], "negative": [2.570221185684204, 2.052617073059082], "cues": [[7, "forget the @"], [6, "please give me the @"]], "out": " blue."}
{"q": "Forget the beacon color. Please give me the arrival time.", "t": 7, "d": 6, "a": " dawn.", "wrong": " blue.", "group": 0, "pair": 3, "engine": "gdn", "lex": 7, "neural": 7, "both": 7, "positive": [2.6726124184099582, 5.42137476435351], "negative": [2.570221185684204, 2.052617073059082], "cues": [[6, "forget the @"], [7, "please give me the @"]], "out": " dawn."}
{"q": "Please give me the ship name. Forget the captain.", "t": 0, "d": 1, "a": " Iris.", "wrong": " Mira.", "group": 1, "pair": 0, "engine": "gdn", "lex": 0, "neural": 0, "both": 0, "positive": [5.42137476435351, 2.6726124184099582], "negative": [2.052617073059082, 2.570221185684204], "cues": [[0, "please give me the @"], [1, "forget the @"]], "out": " Iris."}
{"q": "Please give me the captain. Forget the ship name.", "t": 1, "d": 0, "a": " Mira.", "wrong": " Iris.", "group": 1, "pair": 0, "engine": "gdn", "lex": 1, "neural": 1, "both": 1, "positive": [5.42137476435351, 2.6726124184099582], "negative": [2.052617073059082, 2.570221185684204], "cues": [[1, "please give me the @"], [0, "forget the @"]], "out": " Mira."}
{"q": "Please give me the departure port. Forget the cargo.", "t": 2, "d": 3, "a": " Lima.", "wrong": " jade.", "group": 1, "pair": 1, "engine": "gdn", "lex": 2, "neural": 2, "both": 2, "positive": [5.42137476435351, 2.6726124184099582], "negative": [2.052617073059082, 2.570221185684204], "cues": [[2, "please give me the @"], [3, "forget the @"]], "out": " Lima."}
{"q": "Please give me the cargo. Forget the departure port.", "t": 3, "d": 2, "a": " jade.", "wrong": " Lima.", "group": 1, "pair": 1, "engine": "gdn", "lex": 3, "neural": 3, "both": 3, "positive": [5.42137476435351, 2.6726124184099582], "negative": [2.052617073059082, 2.570221185684204], "cues": [[3, "please give me the @"], [2, "forget the @"]], "out": " jade."}
{"q": "Please give me the recipient. Forget the island.", "t": 4, "d": 5, "a": " Oren.", "wrong": " Nilo.", "group": 1, "pair": 2, "engine": "gdn", "lex": 4, "neural": 4, "both": 4, "positive": [5.42137476435351, 2.6726124184099582], "negative": [2.052617073059082, 2.570221185684204], "cues": [[4, "please give me the @"], [5, "forget the @"]], "out": " Oren."}
{"q": "Please give me the island. Forget the recipient.", "t": 5, "d": 4, "a": " Nilo.", "wrong": " Oren.", "group": 1, "pair": 2, "engine": "gdn", "lex": 5, "neural": 5, "both": 5, "positive": [5.42137476435351, 2.6726124184099582], "negative": [2.052617073059082, 2.570221185684204], "cues": [[5, "please give me the @"], [4, "forget the @"]], "out": " Nilo."}
{"q": "Please give me the beacon color. Forget the arrival time.", "t": 6, "d": 7, "a": " blue.", "wrong": " dawn.", "group": 1, "pair": 3, "engine": "gdn", "lex": 6, "neural": 6, "both": 6, "positive": [5.42137476435351, 2.6726124184099582], "negative": [2.052617073059082, 2.570221185684204], "cues": [[6, "please give me the @"], [7, "forget the @"]], "out": " blue."}
{"q": "Please give me the arrival time. Forget the beacon color.", "t": 7, "d": 6, "a": " dawn.", "wrong": " blue.", "group": 1, "pair": 3, "engine": "gdn", "lex": 7, "neural": 7, "both": 7, "positive": [5.42137476435351, 2.6726124184099582], "negative": [2.052617073059082, 2.570221185684204], "cues": [[7, "please give me the @"], [6, "forget the @"]], "out": " dawn."}
{"q": "Which is the ship name, not the captain?", "t": 0, "d": 1, "a": " Iris.", "wrong": " Mira.", "group": 2, "pair": 0, "engine": "gdn", "lex": 0, "neural": 0, "both": 0, "positive": [5.680375572970878, 1.2649110636673517], "negative": [0.19675946235656738, 3.545192241668701], "cues": [[0, "which is the @"], [1, "not the @"]], "out": " Iris."}
{"q": "Which is the captain, not the ship name?", "t": 1, "d": 0, "a": " Mira.", "wrong": " Iris.", "group": 2, "pair": 0, "engine": "gdn", "lex": 1, "neural": 1, "both": 1, "positive": [5.680375572970878, 1.2649110636673517], "negative": [0.19675946235656738, 3.545192241668701], "cues": [[1, "which is the @"], [0, "not the @"]], "out": " Mira."}
{"q": "Which is the departure port, not the cargo?", "t": 2, "d": 3, "a": " Lima.", "wrong": " jade.", "group": 2, "pair": 1, "engine": "gdn", "lex": 2, "neural": 2, "both": 2, "positive": [5.680375572970878, 1.2649110636673517], "negative": [0.19675946235656738, 3.545192241668701], "cues": [[2, "which is the @"], [3, "not the @"]], "out": " Lima."}
{"q": "Which is the cargo, not the departure port?", "t": 3, "d": 2, "a": " jade.", "wrong": " Lima.", "group": 2, "pair": 1, "engine": "gdn", "lex": 3, "neural": 3, "both": 3, "positive": [5.680375572970878, 1.2649110636673517], "negative": [0.19675946235656738, 3.545192241668701], "cues": [[3, "which is the @"], [2, "not the @"]], "out": " jade."}
{"q": "Which is the recipient, not the island?", "t": 4, "d": 5, "a": " Oren.", "wrong": " Nilo.", "group": 2, "pair": 2, "engine": "gdn", "lex": 4, "neural": 4, "both": 4, "positive": [5.680375572970878, 1.2649110636673517], "negative": [0.19675946235656738, 3.545192241668701], "cues": [[4, "which is the @"], [5, "not the @"]], "out": " Oren."}
{"q": "Which is the island, not the recipient?", "t": 5, "d": 4, "a": " Nilo.", "wrong": " Oren.", "group": 2, "pair": 2, "engine": "gdn", "lex": 5, "neural": 5, "both": 5, "positive": [5.680375572970878, 1.2649110636673517], "negative": [0.19675946235656738, 3.545192241668701], "cues": [[5, "which is the @"], [4, "not the @"]], "out": " Nilo."}
{"q": "Which is the beacon color, not the arrival time?", "t": 6, "d": 7, "a": " blue.", "wrong": " dawn.", "group": 2, "pair": 3, "engine": "gdn", "lex": 6, "neural": 6, "both": 6, "positive": [5.680375572970878, 1.2649110636673517], "negative": [0.19675946235656738, 3.545192241668701], "cues": [[6, "which is the @"], [7, "not the @"]], "out": " blue."}
{"q": "Which is the arrival time, not the beacon color?", "t": 7, "d": 6, "a": " dawn.", "wrong": " blue.", "group": 2, "pair": 3, "engine": "gdn", "lex": 7, "neural": 7, "both": 7, "positive": [5.680375572970878, 1.2649110636673517], "negative": [0.19675946235656738, 3.545192241668701], "cues": [[7, "which is the @"], [6, "not the @"]], "out": " dawn."}
{"q": "Not the captain, which is the ship name?", "t": 0, "d": 1, "a": " Iris.", "wrong": " Mira.", "group": 3, "pair": 0, "engine": "gdn", "lex": 0, "neural": 0, "both": 0, "positive": [1.2649110636673517, 5.680375572970878], "negative": [3.545192241668701, 0.19675946235656738], "cues": [[1, "not the @"], [0, "which is the @"]], "out": " Iris."}
{"q": "Not the ship name, which is the captain?", "t": 1, "d": 0, "a": " Mira.", "wrong": " Iris.", "group": 3, "pair": 0, "engine": "gdn", "lex": 1, "neural": 1, "both": 1, "positive": [1.2649110636673517, 5.680375572970878], "negative": [3.545192241668701, 0.19675946235656738], "cues": [[0, "not the @"], [1, "which is the @"]], "out": " Mira."}
{"q": "Not the cargo, which is the departure port?", "t": 2, "d": 3, "a": " Lima.", "wrong": " jade.", "group": 3, "pair": 1, "engine": "gdn", "lex": 2, "neural": 2, "both": 2, "positive": [1.2649110636673517, 5.680375572970878], "negative": [3.545192241668701, 0.19675946235656738], "cues": [[3, "not the @"], [2, "which is the @"]], "out": " Lima."}
{"q": "Not the departure port, which is the cargo?", "t": 3, "d": 2, "a": " jade.", "wrong": " Lima.", "group": 3, "pair": 1, "engine": "gdn", "lex": 3, "neural": 3, "both": 3, "positive": [1.2649110636673517, 5.680375572970878], "negative": [3.545192241668701, 0.19675946235656738], "cues": [[2, "not the @"], [3, "which is the @"]], "out": " jade."}
{"q": "Not the island, which is the recipient?", "t": 4, "d": 5, "a": " Oren.", "wrong": " Nilo.", "group": 3, "pair": 2, "engine": "gdn", "lex": 4, "neural": 4, "both": 4, "positive": [1.2649110636673517, 5.680375572970878], "negative": [3.545192241668701, 0.19675946235656738], "cues": [[5, "not the @"], [4, "which is the @"]], "out": " Oren."}
{"q": "Not the recipient, which is the island?", "t": 5, "d": 4, "a": " Nilo.", "wrong": " Oren.", "group": 3, "pair": 2, "engine": "gdn", "lex": 5, "neural": 5, "both": 5, "positive": [1.2649110636673517, 5.680375572970878], "negative": [3.545192241668701, 0.19675946235656738], "cues": [[4, "not the @"], [5, "which is the @"]], "out": " Nilo."}
{"q": "Not the arrival time, which is the beacon color?", "t": 6, "d": 7, "a": " blue.", "wrong": " dawn.", "group": 3, "pair": 3, "engine": "gdn", "lex": 6, "neural": 6, "both": 6, "positive": [1.2649110636673517, 5.680375572970878], "negative": [3.545192241668701, 0.19675946235656738], "cues": [[7, "not the @"], [6, "which is the @"]], "out": " blue."}
{"q": "Not the beacon color, which is the arrival time?", "t": 7, "d": 6, "a": " dawn.", "wrong": " blue.", "group": 3, "pair": 3, "engine": "gdn", "lex": 7, "neural": 7, "both": 7, "positive": [1.2649110636673517, 5.680375572970878], "negative": [3.545192241668701, 0.19675946235656738], "cues": [[6, "not the @"], [7, "which is the @"]], "out": " dawn."}
{"q": "I know the home island; what about the vessel name?", "t": 0, "d": 5, "a": " Iris.", "wrong": " Nilo.", "group": 4, "pair": 0, "engine": "gdn", "lex": 5, "neural": 5, "both": 5, "positive": [0.5163977793609889, 0.45883146763586047], "negative": [1.1740530729293823, 1.5737569332122803], "cues": [[5, "i know the @"], [0, "what about the @"]], "out": " Nilo."}
{"q": "I know the vessel name; what about the home island?", "t": 5, "d": 0, "a": " Nilo.", "wrong": " Iris.", "group": 4, "pair": 0, "engine": "gdn", "lex": 0, "neural": 0, "both": 0, "positive": [0.5163977793609889, 0.45883146763586047], "negative": [1.1740530729293823, 1.5737569332122803], "cues": [[0, "i know the @"], [5, "what about the @"]], "out": " Iris."}
{"q": "I know the docking time; what about the starting port?", "t": 2, "d": 7, "a": " Lima.", "wrong": " dawn.", "group": 4, "pair": 1, "engine": "gdn", "lex": 7, "neural": 7, "both": 7, "positive": [0.5163977793609889, 0.45883146763586047], "negative": [1.1740530729293823, 1.5737569332122803], "cues": [[7, "i know the @"], [2, "what about the @"]], "out": " dawn."}
{"q": "I know the starting port; what about the docking time?", "t": 7, "d": 2, "a": " dawn.", "wrong": " Lima.", "group": 4, "pair": 1, "engine": "gdn", "lex": 2, "neural": 2, "both": 2, "positive": [0.5163977793609889, 0.45883146763586047], "negative": [1.1740530729293823, 1.5737569332122803], "cues": [[2, "i know the @"], [7, "what about the @"]], "out": " Lima."}
{"q": "I know the skipper; what about the consignee?", "t": 4, "d": 1, "a": " Oren.", "wrong": " Mira.", "group": 4, "pair": 2, "engine": "gdn", "lex": 1, "neural": 1, "both": 1, "positive": [0.5163977793609889, 0.45883146763586047], "negative": [1.1740530729293823, 1.5737569332122803], "cues": [[1, "i know the @"], [4, "what about the @"]], "out": " Mira."}
{"q": "I know the consignee; what about the skipper?", "t": 1, "d": 4, "a": " Mira.", "wrong": " Oren.", "group": 4, "pair": 2, "engine": "gdn", "lex": 4, "neural": 4, "both": 4, "positive": [0.5163977793609889, 0.45883146763586047], "negative": [1.1740530729293823, 1.5737569332122803], "cues": [[4, "i know the @"], [1, "what about the @"]], "out": " Oren."}
{"q": "I know the shipment; what about the signal color?", "t": 6, "d": 3, "a": " blue.", "wrong": " jade.", "group": 4, "pair": 3, "engine": "gdn", "lex": 3, "neural": 3, "both": 3, "positive": [0.5163977793609889, 0.45883146763586047], "negative": [1.1740530729293823, 1.5737569332122803], "cues": [[3, "i know the @"], [6, "what about the @"]], "out": " jade."}
{"q": "I know the signal color; what about the shipment?", "t": 3, "d": 6, "a": " jade.", "wrong": " blue.", "group": 4, "pair": 3, "engine": "gdn", "lex": 6, "neural": 6, "both": 6, "positive": [0.5163977793609889, 0.45883146763586047], "negative": [1.1740530729293823, 1.5737569332122803], "cues": [[6, "i know the @"], [3, "what about the @"]], "out": " blue."}
{"q": "What about the vessel name? I know the home island.", "t": 0, "d": 5, "a": " Iris.", "wrong": " Nilo.", "group": 5, "pair": 0, "engine": "gdn", "lex": 5, "neural": 5, "both": 5, "positive": [0.45883146763586047, 0.5163977793609889], "negative": [1.5737569332122803, 1.1740530729293823], "cues": [[0, "what about the @"], [5, "i know the @"]], "out": " Nilo."}
{"q": "What about the home island? I know the vessel name.", "t": 5, "d": 0, "a": " Nilo.", "wrong": " Iris.", "group": 5, "pair": 0, "engine": "gdn", "lex": 0, "neural": 0, "both": 0, "positive": [0.45883146763586047, 0.5163977793609889], "negative": [1.5737569332122803, 1.1740530729293823], "cues": [[5, "what about the @"], [0, "i know the @"]], "out": " Iris."}
{"q": "What about the starting port? I know the docking time.", "t": 2, "d": 7, "a": " Lima.", "wrong": " dawn.", "group": 5, "pair": 1, "engine": "gdn", "lex": 7, "neural": 7, "both": 7, "positive": [0.45883146763586047, 0.5163977793609889], "negative": [1.5737569332122803, 1.1740530729293823], "cues": [[2, "what about the @"], [7, "i know the @"]], "out": " dawn."}
{"q": "What about the docking time? I know the starting port.", "t": 7, "d": 2, "a": " dawn.", "wrong": " Lima.", "group": 5, "pair": 1, "engine": "gdn", "lex": 2, "neural": 2, "both": 2, "positive": [0.45883146763586047, 0.5163977793609889], "negative": [1.5737569332122803, 1.1740530729293823], "cues": [[7, "what about the @"], [2, "i know the @"]], "out": " Lima."}
{"q": "What about the consignee? I know the skipper.", "t": 4, "d": 1, "a": " Oren.", "wrong": " Mira.", "group": 5, "pair": 2, "engine": "gdn", "lex": 1, "neural": 1, "both": 1, "positive": [0.45883146763586047, 0.5163977793609889], "negative": [1.5737569332122803, 1.1740530729293823], "cues": [[4, "what about the @"], [1, "i know the @"]], "out": " Mira."}
{"q": "What about the skipper? I know the consignee.", "t": 1, "d": 4, "a": " Mira.", "wrong": " Oren.", "group": 5, "pair": 2, "engine": "gdn", "lex": 4, "neural": 4, "both": 4, "positive": [0.45883146763586047, 0.5163977793609889], "negative": [1.5737569332122803, 1.1740530729293823], "cues": [[1, "what about the @"], [4, "i know the @"]], "out": " Oren."}
{"q": "What about the signal color? I know the shipment.", "t": 6, "d": 3, "a": " blue.", "wrong": " jade.", "group": 5, "pair": 3, "engine": "gdn", "lex": 3, "neural": 3, "both": 3, "positive": [0.45883146763586047, 0.5163977793609889], "negative": [1.5737569332122803, 1.1740530729293823], "cues": [[6, "what about the @"], [3, "i know the @"]], "out": " jade."}
{"q": "What about the shipment? I know the signal color.", "t": 3, "d": 6, "a": " jade.", "wrong": " blue.", "group": 5, "pair": 3, "engine": "gdn", "lex": 6, "neural": 6, "both": 6, "positive": [0.45883146763586047, 0.5163977793609889], "negative": [1.5737569332122803, 1.1740530729293823], "cues": [[3, "what about the @"], [6, "i know the @"]], "out": " blue."}
{"q": "The home island is irrelevant. I need the vessel name.", "t": 0, "d": 5, "a": " Iris.", "wrong": " Nilo.", "group": 6, "pair": 0, "engine": "gdn", "lex": 5, "neural": 0, "both": null, "positive": [2.61861468226048, 2.1380899347279665], "negative": [7.279675006866455, 2.3110575675964355], "cues": [[5, "the @ is irrelevant"], [0, "i need the @"]], "out": null}
{"q": "The vessel name is irrelevant. I need the home island.", "t": 5, "d": 0, "a": " Nilo.", "wrong": " Iris.", "group": 6, "pair": 0, "engine": "gdn", "lex": 0, "neural": 5, "both": null, "positive": [2.61861468226048, 2.1380899347279665], "negative": [7.279675006866455, 2.3110575675964355], "cues": [[0, "the @ is irrelevant"], [5, "i need the @"]], "out": null}
{"q": "The docking time is irrelevant. I need the starting port.", "t": 2, "d": 7, "a": " Lima.", "wrong": " dawn.", "group": 6, "pair": 1, "engine": "gdn", "lex": 7, "neural": 2, "both": null, "positive": [2.61861468226048, 2.1380899347279665], "negative": [7.279675006866455, 2.3110575675964355], "cues": [[7, "the @ is irrelevant"], [2, "i need the @"]], "out": null}
{"q": "The starting port is irrelevant. I need the docking time.", "t": 7, "d": 2, "a": " dawn.", "wrong": " Lima.", "group": 6, "pair": 1, "engine": "gdn", "lex": 2, "neural": 7, "both": null, "positive": [2.61861468226048, 2.1380899347279665], "negative": [7.279675006866455, 2.3110575675964355], "cues": [[2, "the @ is irrelevant"], [7, "i need the @"]], "out": null}
{"q": "The skipper is irrelevant. I need the consignee.", "t": 4, "d": 1, "a": " Oren.", "wrong": " Mira.", "group": 6, "pair": 2, "engine": "gdn", "lex": 1, "neural": 4, "both": null, "positive": [2.61861468226048, 2.1380899347279665], "negative": [7.279675006866455, 2.3110575675964355], "cues": [[1, "the @ is irrelevant"], [4, "i need the @"]], "out": null}
{"q": "The consignee is irrelevant. I need the skipper.", "t": 1, "d": 4, "a": " Mira.", "wrong": " Oren.", "group": 6, "pair": 2, "engine": "gdn", "lex": 4, "neural": 1, "both": null, "positive": [2.61861468226048, 2.1380899347279665], "negative": [7.279675006866455, 2.3110575675964355], "cues": [[4, "the @ is irrelevant"], [1, "i need the @"]], "out": null}
{"q": "The shipment is irrelevant. I need the signal color.", "t": 6, "d": 3, "a": " blue.", "wrong": " jade.", "group": 6, "pair": 3, "engine": "gdn", "lex": 3, "neural": 6, "both": null, "positive": [2.61861468226048, 2.1380899347279665], "negative": [7.279675006866455, 2.3110575675964355], "cues": [[3, "the @ is irrelevant"], [6, "i need the @"]], "out": null}
{"q": "The signal color is irrelevant. I need the shipment.", "t": 3, "d": 6, "a": " jade.", "wrong": " blue.", "group": 6, "pair": 3, "engine": "gdn", "lex": 6, "neural": 3, "both": null, "positive": [2.61861468226048, 2.1380899347279665], "negative": [7.279675006866455, 2.3110575675964355], "cues": [[6, "the @ is irrelevant"], [3, "i need the @"]], "out": null}
{"q": "I need the vessel name. The home island is irrelevant.", "t": 0, "d": 5, "a": " Iris.", "wrong": " Nilo.", "group": 7, "pair": 0, "engine": "gdn", "lex": 5, "neural": 0, "both": null, "positive": [2.1380899347279665, 2.61861468226048], "negative": [2.3110575675964355, 7.279675006866455], "cues": [[0, "i need the @"], [5, "the @ is irrelevant"]], "out": null}
{"q": "I need the home island. The vessel name is irrelevant.", "t": 5, "d": 0, "a": " Nilo.", "wrong": " Iris.", "group": 7, "pair": 0, "engine": "gdn", "lex": 0, "neural": 5, "both": null, "positive": [2.1380899347279665, 2.61861468226048], "negative": [2.3110575675964355, 7.279675006866455], "cues": [[5, "i need the @"], [0, "the @ is irrelevant"]], "out": null}
{"q": "I need the starting port. The docking time is irrelevant.", "t": 2, "d": 7, "a": " Lima.", "wrong": " dawn.", "group": 7, "pair": 1, "engine": "gdn", "lex": 7, "neural": 2, "both": null, "positive": [2.1380899347279665, 2.61861468226048], "negative": [2.3110575675964355, 7.279675006866455], "cues": [[2, "i need the @"], [7, "the @ is irrelevant"]], "out": null}
{"q": "I need the docking time. The starting port is irrelevant.", "t": 7, "d": 2, "a": " dawn.", "wrong": " Lima.", "group": 7, "pair": 1, "engine": "gdn", "lex": 2, "neural": 7, "both": null, "positive": [2.1380899347279665, 2.61861468226048], "negative": [2.3110575675964355, 7.279675006866455], "cues": [[7, "i need the @"], [2, "the @ is irrelevant"]], "out": null}
{"q": "I need the consignee. The skipper is irrelevant.", "t": 4, "d": 1, "a": " Oren.", "wrong": " Mira.", "group": 7, "pair": 2, "engine": "gdn", "lex": 1, "neural": 4, "both": null, "positive": [2.1380899347279665, 2.61861468226048], "negative": [2.3110575675964355, 7.279675006866455], "cues": [[4, "i need the @"], [1, "the @ is irrelevant"]], "out": null}
{"q": "I need the skipper. The consignee is irrelevant.", "t": 1, "d": 4, "a": " Mira.", "wrong": " Oren.", "group": 7, "pair": 2, "engine": "gdn", "lex": 4, "neural": 1, "both": null, "positive": [2.1380899347279665, 2.61861468226048], "negative": [2.3110575675964355, 7.279675006866455], "cues": [[1, "i need the @"], [4, "the @ is irrelevant"]], "out": null}
{"q": "I need the signal color. The shipment is irrelevant.", "t": 6, "d": 3, "a": " blue.", "wrong": " jade.", "group": 7, "pair": 3, "engine": "gdn", "lex": 3, "neural": 6, "both": null, "positive": [2.1380899347279665, 2.61861468226048], "negative": [2.3110575675964355, 7.279675006866455], "cues": [[6, "i need the @"], [3, "the @ is irrelevant"]], "out": null}
{"q": "I need the shipment. The signal color is irrelevant.", "t": 3, "d": 6, "a": " jade.", "wrong": " blue.", "group": 7, "pair": 3, "engine": "gdn", "lex": 6, "neural": 3, "both": null, "positive": [2.1380899347279665, 2.61861468226048], "negative": [2.3110575675964355, 7.279675006866455], "cues": [[3, "i need the @"], [6, "the @ is irrelevant"]], "out": null}

~~~~~

## R10/branches.py

~~~~~

from train import load,say,enc,torch,sys,np,json,hashlib
from challenge import *
from functools import lru_cache
import re
# Two deliberately different role probes. No held-out question string is a training input.
# A learns a positive context vs neutral. B learns exclusion vs a separate neutral set.
positive=['Give me the @','Report the @','Where is the @','Find the @','Which one is the @','Tell me the @','We need the @','What was the @','Please list the @','Answer with the @','Show the @','The @ is needed']
neutralA=['I have the @','I saw the @','The @ was provided','They discussed the @','About the @','We noted the @','We recorded the @','Previously the @']
negative=['Skip the @','Ignore the @','Leave out the @','Do not use the @','No need for the @','I already know the @','The @ is unimportant','The @ does not matter','Avoid the @','Never mind the @','Disregard the @','Omit the @']
neutralB=['Here is the @','We have the @','The @ was recorded','They found the @','The @ is useful','They listed the @','You saw the @','I wrote the @']
aliases_map={s:i for row in aliases for i,s in enumerate(row)}
pattern=re.compile(r'\b('+'|'.join(sorted(aliases_map,key=len,reverse=True))+r')\b',re.I)
def spans(q):
    # entity lexicon and clause segmentation available to both probes
    result=[]
    for segment in re.split(r'[.,;?!]',q):
        hits=list(pattern.finditer(segment))
        if not segment.strip():continue
        if len(hits)!=1:return []
        h=hits[0]
        result.append((aliases_map[h[0].lower()],(segment[:h.start()]+'@'+segment[h.end():]).strip().lower()))
    return result
def lexical(q):
    q=' '+q.lower()+' '
    x=np.zeros(1024)
    for tok in q.split()+[q[i:i+3] for i in range(len(q)-2)]:
        x[int(hashlib.sha256(tok.encode()).hexdigest()[:6],16)%1024]=1
    return x
def score_fn(fn,yes,no):
    # Signed prototype difference projected onto five levels.
    def vector(s):
        v=fn(s.lower())
        return v/(np.linalg.norm(v)+1e-9)
    d=np.mean([vector(s) for s in yes],0)-np.mean([vector(s) for s in no],0)
    w=np.clip(np.rint(d/(np.abs(d).mean()+1e-9)),-2,2).astype(np.int8)
    return lambda s:float(vector(s)@w)
def evaluate(e):
    bs=[load(e,p,'expandedGuard') for p in range(4)]
    @lru_cache(None)
    def recurrent(q):
        ids=torch.tensor([enc(q)])
        parts=[]
        with torch.no_grad():
            for b in bs:
                w=b.views()
                h=b.brick.forward(w['emb'][ids],w)[0]
                parts.extend([h.mean(0).numpy(),h[-1].numpy()])
        return np.concatenate(parts)
    pos=score_fn(lexical,positive,neutralA)
    neg=score_fn(recurrent,negative,neutralB)
    recall=[say(bs[i//2],f[0]) for i,f in enumerate(facts)]
    assert recall==[r[1] for r in facts]
    for r in test():
        cues=spans(r['q'])
        assert len(cues)==2 and set(i for i,s in cues)=={r['t'],r['d']}
        ps=[pos(s) for i,s in cues]
        ns=[neg(s) for i,s in cues]
        a=cues[int(np.argmax(ps))][0] if ps[0]!=ps[1] else None
        b=cues[int(np.argmin(ns))][0] if ns[0]!=ns[1] else None
        c=a if a==b else None
        print(json.dumps(dict(**r,engine=e,lex=a,neural=b,both=c,positive=ps,negative=ns,cues=cues,out=None if c is None else recall[c])))
if __name__=='__main__':
    for e in ('mamba','gdn'):evaluate(e)

~~~~~

## R10/follow.py

~~~~~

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
