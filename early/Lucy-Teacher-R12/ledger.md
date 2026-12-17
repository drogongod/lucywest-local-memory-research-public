# Round 12 reload ledger

Each engine covers nine starts. Old total includes newly recovered facts. Kept counts only answers correct at entry. Clean counts runs losing no old answers. Near, free and prior each have 81 trials. Swaps have 162 prompts and 81 reversal pairs. Practice has 243 prompts. Active counts nonzero training steps selected.

|Engine|Arm|Active|Old total|Kept|Lost|Recovered|Clean|Practice|Near|Free|Prior|Swap|Decoy|Pairs|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|mamba|base|0|73|73|0|0|9|3|1|0|0|1|2|0|
|mamba|teacher|9|23|19|54|4|0|63|20|2|9|2|47|0|
|mamba|teacher_guard|0|73|73|0|0|9|3|1|0|0|1|2|0|
|mamba|challenge|9|19|16|57|3|0|65|21|3|6|2|43|0|
|mamba|challenge_guard|0|73|73|0|0|9|3|1|0|0|1|2|0|
|gdn|base|0|77|77|0|0|9|3|0|0|0|0|2|0|
|gdn|teacher|9|34|32|45|2|0|74|24|2|6|4|48|0|
|gdn|teacher_guard|0|77|77|0|0|9|3|0|0|0|0|2|0|
|gdn|challenge|9|32|30|47|2|0|83|27|1|3|3|51|0|
|gdn|challenge_guard|0|77|77|0|0|9|3|0|0|0|0|2|0|

* ship 5 offset 4 teacher corrections 1 challenger correct 9
* ship 17 offset 3 teacher corrections 1 challenger correct 8
* ship 43 offset 3 teacher corrections 2 challenger correct 8
* stage 5 offset 1 teacher corrections 2 challenger correct 9
* stage 17 offset 2 teacher corrections 0 challenger correct 8
* stage 43 offset 1 teacher corrections 1 challenger correct 9
* farm 5 offset 3 teacher corrections 0 challenger correct 9
* farm 17 offset 1 teacher corrections 1 challenger correct 9
* farm 43 offset 2 teacher corrections 0 challenger correct 8

* mamba positive hinges 461 of 1296
* gdn positive hinges 458 of 1296

## Per run

|Start|Arm|Step|Kept|Lost|Practice|Near|Free|Prior|Swap|Decoys|Pairs|
|---||---||---||---||---||---||---||---||---||---||---||---|
|ship-5-128-gdn|base|0|9|0|0|0|0|0|0|0|0|
|ship-5-128-gdn|teacher|360|3|6|12|4|1|1|0|8|0|
|ship-5-128-gdn|teacher_guard|0|9|0|0|0|0|0|0|0|0|
|ship-5-128-gdn|challenge|360|5|4|12|4|0|0|1|8|0|
|ship-5-128-gdn|challenge_guard|0|9|0|0|0|0|0|0|0|0|
|ship-5-128-mamba|base|0|8|0|0|0|0|0|0|0|0|
|ship-5-128-mamba|teacher|360|2|6|5|1|0|1|0|2|0|
|ship-5-128-mamba|teacher_guard|0|8|0|0|0|0|0|0|0|0|
|ship-5-128-mamba|challenge|360|1|7|5|1|0|0|0|2|0|
|ship-5-128-mamba|challenge_guard|0|8|0|0|0|0|0|0|0|0|
|ship-17-128-gdn|base|0|8|0|0|0|0|0|0|0|0|
|ship-17-128-gdn|teacher|360|4|4|6|2|0|1|2|4|0|
|ship-17-128-gdn|teacher_guard|0|8|0|0|0|0|0|0|0|0|
|ship-17-128-gdn|challenge|360|3|5|9|3|0|1|1|6|0|
|ship-17-128-gdn|challenge_guard|0|8|0|0|0|0|0|0|0|0|
|ship-17-128-mamba|base|0|8|0|3|1|0|0|1|2|0|
|ship-17-128-mamba|teacher|360|4|4|18|5|0|0|0|14|0|
|ship-17-128-mamba|teacher_guard|0|8|0|3|1|0|0|1|2|0|
|ship-17-128-mamba|challenge|360|3|5|16|5|1|0|1|8|0|
|ship-17-128-mamba|challenge_guard|0|8|0|3|1|0|0|1|2|0|
|ship-43-128-gdn|base|0|8|0|3|0|0|0|0|2|0|
|ship-43-128-gdn|teacher|360|7|1|18|6|0|0|0|12|0|
|ship-43-128-gdn|teacher_guard|0|8|0|3|0|0|0|0|2|0|
|ship-43-128-gdn|challenge|360|7|1|18|6|0|0|0|12|0|
|ship-43-128-gdn|challenge_guard|0|8|0|3|0|0|0|0|2|0|
|ship-43-128-mamba|base|0|7|0|0|0|0|0|0|0|0|
|ship-43-128-mamba|teacher|360|3|4|10|4|0|1|1|12|0|
|ship-43-128-mamba|teacher_guard|0|7|0|0|0|0|0|0|0|0|
|ship-43-128-mamba|challenge|360|3|4|15|5|0|1|0|12|0|
|ship-43-128-mamba|challenge_guard|0|7|0|0|0|0|0|0|0|0|
|stage-5-128-gdn|base|0|9|0|0|0|0|0|0|0|0|
|stage-5-128-gdn|teacher|360|2|7|9|3|0|1|0|6|0|
|stage-5-128-gdn|teacher_guard|0|9|0|0|0|0|0|0|0|0|
|stage-5-128-gdn|challenge|360|2|7|4|1|0|1|0|3|0|
|stage-5-128-gdn|challenge_guard|0|9|0|0|0|0|0|0|0|0|
|stage-5-128-mamba|base|0|7|0|0|0|0|0|0|0|0|
|stage-5-128-mamba|teacher|360|2|5|3|1|0|3|0|2|0|
|stage-5-128-mamba|teacher_guard|0|7|0|0|0|0|0|0|0|0|
|stage-5-128-mamba|challenge|360|2|5|4|1|0|2|0|4|0|
|stage-5-128-mamba|challenge_guard|0|7|0|0|0|0|0|0|0|0|
|stage-17-128-gdn|base|0|8|0|0|0|0|0|0|0|0|
|stage-17-128-gdn|teacher|360|3|5|6|2|0|1|0|4|0|
|stage-17-128-gdn|teacher_guard|0|8|0|0|0|0|0|0|0|0|
|stage-17-128-gdn|challenge|360|3|5|12|4|0|1|0|6|0|
|stage-17-128-gdn|challenge_guard|0|8|0|0|0|0|0|0|0|0|
|stage-17-128-mamba|base|0|9|0|0|0|0|0|0|0|0|
|stage-17-128-mamba|teacher|360|2|7|3|1|0|0|0|2|0|
|stage-17-128-mamba|teacher_guard|0|9|0|0|0|0|0|0|0|0|
|stage-17-128-mamba|challenge|360|1|8|3|1|0|0|0|2|0|
|stage-17-128-mamba|challenge_guard|0|9|0|0|0|0|0|0|0|0|
|stage-43-128-gdn|base|0|9|0|0|0|0|0|0|0|0|
|stage-43-128-gdn|teacher|360|4|5|6|2|0|1|1|4|0|
|stage-43-128-gdn|teacher_guard|0|9|0|0|0|0|0|0|0|0|
|stage-43-128-gdn|challenge|360|2|7|10|3|0|0|0|6|0|
|stage-43-128-gdn|challenge_guard|0|9|0|0|0|0|0|0|0|0|
|stage-43-128-mamba|base|0|8|0|0|0|0|0|0|0|0|
|stage-43-128-mamba|teacher|360|0|8|0|0|0|0|0|0|0|
|stage-43-128-mamba|teacher_guard|0|8|0|0|0|0|0|0|0|0|
|stage-43-128-mamba|challenge|360|0|8|0|0|0|0|0|0|0|
|stage-43-128-mamba|challenge_guard|0|8|0|0|0|0|0|0|0|0|
|farm-5-128-gdn|base|0|9|0|0|0|0|0|0|0|0|
|farm-5-128-gdn|teacher|360|4|5|3|0|0|1|0|1|0|
|farm-5-128-gdn|teacher_guard|0|9|0|0|0|0|0|0|0|0|
|farm-5-128-gdn|challenge|360|4|5|3|0|0|0|0|0|0|
|farm-5-128-gdn|challenge_guard|0|9|0|0|0|0|0|0|0|0|
|farm-5-128-mamba|base|0|9|0|0|0|0|0|0|0|0|
|farm-5-128-mamba|teacher|360|1|8|13|4|1|2|1|9|0|
|farm-5-128-mamba|teacher_guard|0|9|0|0|0|0|0|0|0|0|
|farm-5-128-mamba|challenge|360|2|7|11|4|1|1|1|7|0|
|farm-5-128-mamba|challenge_guard|0|9|0|0|0|0|0|0|0|0|
|farm-17-128-gdn|base|0|9|0|0|0|0|0|0|0|0|
|farm-17-128-gdn|teacher|360|3|6|7|3|0|0|0|4|0|
|farm-17-128-gdn|teacher_guard|0|9|0|0|0|0|0|0|0|0|
|farm-17-128-gdn|challenge|360|2|7|9|4|0|0|0|6|0|
|farm-17-128-gdn|challenge_guard|0|9|0|0|0|0|0|0|0|0|
|farm-17-128-mamba|base|0|8|0|0|0|0|0|0|0|0|
|farm-17-128-mamba|teacher|360|2|6|7|3|1|2|0|4|0|
|farm-17-128-mamba|teacher_guard|0|8|0|0|0|0|0|0|0|0|
|farm-17-128-mamba|challenge|360|2|6|5|2|1|2|0|4|0|
|farm-17-128-mamba|challenge_guard|0|8|0|0|0|0|0|0|0|0|
|farm-43-128-gdn|base|0|8|0|0|0|0|0|0|0|0|
|farm-43-128-gdn|teacher|360|2|6|7|2|1|0|1|5|0|
|farm-43-128-gdn|teacher_guard|0|8|0|0|0|0|0|0|0|0|
|farm-43-128-gdn|challenge|360|2|6|6|2|1|0|1|4|0|
|farm-43-128-gdn|challenge_guard|0|8|0|0|0|0|0|0|0|0|
|farm-43-128-mamba|base|0|9|0|0|0|0|0|0|0|0|
|farm-43-128-mamba|teacher|360|3|6|4|1|0|0|0|2|0|
|farm-43-128-mamba|teacher_guard|0|9|0|0|0|0|0|0|0|0|
|farm-43-128-mamba|challenge|360|2|7|6|2|0|0|0|4|0|
|farm-43-128-mamba|challenge_guard|0|9|0|0|0|0|0|0|0|0|
