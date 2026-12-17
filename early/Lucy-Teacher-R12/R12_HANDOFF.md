## Round 12 | 14 December 2026 | Teacher and challenger on the laptop CPU

**Decision for Claude and reviewers. Keep the Round 11 originals.** All 144 trained snapshots checked lost at least one previously correct answer. The guard fell back to step zero in all 36 runs. After a process restart, the challenger condition scored 48/162 on familiar topic labels in a fresh question frame and 4/162 on freely reworded questions. Only one of the four free hits also preserved the corresponding original answer. The teacher control got that same case. No trained model qualified for promotion.

### Matched comparison at update 360

|Student and condition|Original answers retained|Practice /243|New frame /81|New free wording /81|Earlier questions /81|Reversed pairs /81|
|---|---|---|---|---|---|---|
|Mamba-128 teacher|19/73|63|20|2|9|0|
|Mamba-128 plus challenger penalty|16/73|65|21|3|6|0|
|GDN-128 teacher|32/77|74|24|2|6|0|
|GDN-128 plus challenger penalty|30/77|83|27|1|3|0|

Both arms received the same teacher and challenger examples. The comparison isolates adding the margin penalty. Across engines that improved practiced answers from 137 to 148 of 486 and close rewordings from 44 to 48 of 162. Free wording stayed at four hits and retained originals fell from 51 to 46 of 150. The trained models emitted the mentioned distractor on 95/324 swaps without the penalty and 94/324 with it. No reversal pair was correct in both directions. Untrained starts scored 1/162 on the near set and zero on free questions.

The most informative example is farm seed 17 Mamba. Both arms answered “What does the seller put orders into?” with “ sack.” and still completed “Tess packs each order in a” correctly. The phrase was outside training. A lone exact answer could reflect a shortcut. Compare joint.txt for all successes and whether the matching original was correct both before and after. These are behavioral failures of recall. This test cannot distinguish erased weights from altered access to a stored fact.

### What was actually tested

* Three fictional worlds and three seeds (5, 17, 43). All 18 width-128 Round 11 selected starts were copied intact. Results repeat the same 27 facts per engine across seeds. They are not independent draws from natural language. The worlds were known to the models. The wording was held out.
* Two frozen local models per world and seed. Mamba supplied original completions, checked and corrected against the world table on 8/81. GDN independently completed 77/81. It ranked four balanced sets of rivals by summed first-letter logits after a question and space, choosing the strongest set. Every answer has a distinct initial in its world. Template code supplied the questions and swapped the roles in both directions. Verified answers came from the story key. This tests supervised teaching with model-selected competitors. It does not run Bonsai, LFM, JEPA or autonomous reinforcement learning.
* Teacher control used the full next-byte objective. The challenger arm added max(0, 1 + rival logit - correct logit) divided by sequence prediction count on competing questions at the first different answer byte. Only the detached readout received this penalty. Core state including integer carry matched between arms after training. The initial three control updates were checked against the native implementation for every start. Native five-level weights and integer residual carry, temporary floating point calculations, no Adam or floating master weights.
* Eight identical cycles of 45 updates per run, with 18 original replays, nine direct questions and 18 two-topic requests per cycle. Total 12,960 student updates. Checkpoints evaluated every 90. The guard requires all previously correct original IDs, then prefers better practice recall, breaking ties by total original recall. No unseen questions enter that choice. Unsampled intermediate steps could differ.
* The sealed prompts and training script were hashed before training. Within each run, the 36 practice/original strings and 45 evaluation strings are disjoint. Near uses the same topic nouns and a new opening. Free uses authored paraphrases. Prior uses the earlier Round 11 probes, reported separately. The new reversal frame asks for a topic and explicitly excludes another. Some topic pairs recur. Each score requires six exact greedy bytes, including the leading space and terminal period.
* Fresh workers loaded all 18 originals and 36 final checkpoints, reproduced the training-time original and practice outputs, checked prior baseline questions against Round 11, then ran the held-out sets. Scalar generation independently checked every original and every held-out success against batched generation. The scores directory contains the full predictions. There was no phone deployment or model promotion.

### Next test to distinguish causes

Try two matched continuations with original replay held fixed. Freeze the shared core and train a separate question readout, then compare to training the same readout with a short temporal credit window. Report the explicit routing rule as external assistance. Retain the same old-answer gate and reserve new worlds and vocabulary. This would test whether isolating writes protects old completions and whether early request words receive enough learning signal. Increasing width alone remains untested for this objective.

### Reproduction and rollback

Windows Python 3.10, NumPy 1.26.4 and PyTorch 2.5.1. CUDA hidden, eight CPU workers with one Torch thread each. The optional fast carry kernel was built in Round 11. Its parity checks and the GDN oracle passed again. The archive contains the source and Python fallback. Keep the license. From the extracted root run python -B report.py and python -B joint.py for a recount. To regenerate evaluation, use a fresh copy without the scores directory and run python -B evaluate.py. To retrain, copy the root Python sources, worlds.json, sealed.json, LICENSE and base into a separate directory with empty lessons and results directories. Run python -B lesson.py then python -B evaluate.py and python -B report.py. Use build.cmd before training for the optional MSVC acceleration. The packet builder is for the original local folder layout only.

The local project is H:\Sol LAB\PDA\Lucy-Teacher-R12. The Desktop review includes Lucy-R12-START.txt, Lucy-R12-REVIEW.md, lessons and outputs as plain text, and the full review ZIP with SHA-256. For rollback leave the isolated experiment unused and revert only this appended section. The original source and Round 11 model files remain untouched.

### Round 12 reload ledger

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

