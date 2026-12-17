# Round 11 CPU results
Each row covers 3 worlds x 3 seeds. Scores count exact 6-byte answers. Near and question probes use the selected checkpoint.

|Engine|Width|8/8 runs|Selected /81|9/9 runs|Final /81|Final 9/9 runs|Near /81|Questions /81|
|---|---|---|---|---|---|---|---|---|
|mamba|64|2|68|1|45|0|49|1|
|mamba|128|7|73|3|64|2|54|0|
|gdn|64|0|49|0|33|0|43|0|
|gdn|128|8|77|5|71|2|66|0|

* mamba selected width 128 vs 64 paired wins/ties/losses 5/3/1 delta 5 /81
* mamba final width 128 vs 64 paired wins/ties/losses 6/2/1 delta 19 /81
* gdn selected width 128 vs 64 paired wins/ties/losses 9/0/0 delta 28 /81
* gdn final width 128 vs 64 paired wins/ties/losses 9/0/0 delta 38 /81

|World|Seed|Width|Engine|Base /8|Five probes /9|Peak step|Near|Q|
|---|---|---|---|---|---|---|---|---|
|ship|5|64|mamba|8|6 6 7 9 2|2040|7|0|
|ship|5|64|gdn|4|3 5 2 6 3|1720|6|0|
|ship|5|128|mamba|8|6 8 8 7 6|1860|4|0|
|ship|5|128|gdn|7|6 5 8 7 9|1810|7|0|
|ship|17|64|mamba|7|5 7 7 8 5|1880|7|0|
|ship|17|64|gdn|7|1 2 0 2 4|1970|4|0|
|ship|17|128|mamba|8|8 7 6 7 4|1770|8|0|
|ship|17|128|gdn|8|8 7 8 8 8|1290|7|0|
|ship|43|64|mamba|6|6 4 5 5 7|1810|5|0|
|ship|43|64|gdn|6|3 4 2 4 4|1860|4|0|
|ship|43|128|mamba|8|6 6 7 7 7|1950|6|0|
|ship|43|128|gdn|8|8 7 8 7 8|1610|8|0|
|stage|5|64|mamba|6|3 5 5 7 7|2040|3|0|
|stage|5|64|gdn|5|3 4 7 6 2|1950|6|0|
|stage|5|128|mamba|8|6 7 7 7 7|1860|4|0|
|stage|5|128|gdn|8|8 9 9 6 8|1540|7|0|
|stage|17|64|mamba|7|8 5 7 4 4|2090|6|0|
|stage|17|64|gdn|7|4 6 4 5 5|1540|5|0|
|stage|17|128|mamba|7|7 4 9 8 9|1950|7|0|
|stage|17|128|gdn|8|6 6 7 8 6|1560|7|0|
|stage|43|64|mamba|7|3 4 7 7 5|2270|5|0|
|stage|43|64|gdn|5|5 3 4 8 5|2360|6|0|
|stage|43|128|mamba|8|8 7 7 8 7|1610|6|0|
|stage|43|128|gdn|8|8 8 8 9 7|1560|7|0|
|farm|5|64|mamba|7|7 3 6 1 6|1450|6|1|
|farm|5|64|gdn|4|1 2 4 1 1|1470|3|0|
|farm|5|128|mamba|7|8 7 6 8 9|2290|6|0|
|farm|5|128|gdn|8|6 9 8 9 9|1700|8|0|
|farm|17|64|mamba|8|5 3 7 4 3|1630|4|0|
|farm|17|64|gdn|6|3 6 3 4 5|2020|5|0|
|farm|17|128|mamba|8|6 6 8 6 7|2270|6|0|
|farm|17|128|gdn|8|7 9 9 8 8|1860|8|0|
|farm|43|64|mamba|7|6 6 7 8 6|1880|6|0|
|farm|43|64|gdn|6|4 2 2 4 4|1450|4|0|
|farm|43|128|mamba|8|7 7 9 8 8|1950|7|0|
|farm|43|128|gdn|8|5 8 8 5 8|1540|7|0|

* mamba 64 median elapsed per worker 116.4 s median selected file 938477 bytes
* mamba 128 median elapsed per worker 141.2 s median selected file 2900953 bytes
* gdn 64 median elapsed per worker 40.3 s median selected file 714938 bytes
* gdn 128 median elapsed per worker 58.4 s median selected file 2136686 bytes
