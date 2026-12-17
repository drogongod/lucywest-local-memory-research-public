# Lucy review for DeepSeek, Qwen, Kimi, Gemini and Claude

Please audit two separate claims. Can one native Base 5 brick reproduce nine trained answers? Can it identify which fact a new question requests when two facts compete? Give your strongest competing explanation, cite a file and line or record, and specify one controlled CPU test that could change your mind. Distinguish re-counting records from regenerating answers.

## How to use these files

Start with this note and the ledger. For a quick independent check, ask for Paste/A-Read-first, then choose B for learning code, C for branch code, D for direct predictions, E for branch decisions, F and G for the two follow-ups, H for practice and test splits, I for capacity code, J for each run. Each numbered part starts with the source name and original line range. Strip that first line if reassembling. No binary upload is needed to audit the evidence.

R10/ contains the complete original text files with one extra .txt suffix. Remove only that suffix in a working copy to run python -B score.py using the standard library. The two files called original-follow and expanded-follow are the requested follow logs. There is no single follow.jsonl. R1/RESCORE.txt and R1/rescore.py cover the earlier six-capital experiment and require its original archive for execution. R11/ includes per-run results and source. Audit/ contains item changes, fresh replay checks, checkpoint hashes and derived null labels. The text copy excludes binary weights. Local generation needs checkpoints or training from scratch.

## Round 10 findings

I reran score.py and regenerated raw, branches and both follow logs from the saved checkpoints. All 832 evaluation records matched including branch scores. I also verified all 96 practice labels and zero exact prompt overlap against the 64-item test. One of four training templates ends in a question mark (24/96, 8/32 direct). See challenge.py and Audit/audit.txt for the per-style results. Different wording and punctuation move together.

* Mamba went from 10 to 11 exact of 32. Decoys rose from 8 to 13. Successful swaps stayed at 1/16 but moved to another template. GDN went from 8 to 9 exact. Decoys rose from 8 to 9 and swaps fell from 2 to 0. Both lost five of eight old answers. contrast.py already replayed both originals each ten-step cycle. It never optimized the explicit decoy field.
* On 64 branch questions, GDN exclusion alone got 48 right and 16 wrong. Agreement kept 32 right and all 16 errors. Both branches share the lexicon and segmentation. Binary miss correlation was +0.577 for GDN and 0 for Mamba on these 64. On 128 follow-ups it was -0.258 and +0.258 respectively. A shared front end is a risk. It does not imply a fixed error correlation.
* The extra 32 branch items changed vocabulary, pair location and template family together. No retrospective comparison separates them. The follow-up controls retain placeholder t and d fields in the original logs. Use null targets on neither rows. Agreement picked a fact on 8/16 such controls per engine per curriculum. Treat expanded role phrases as development data.
* Width, training objective and how far a learning signal travels can all matter. Increased decoy output is compatible with interference or a role-blind shortcut. It cannot identify the cause. Keep original checkpoints. Round 11 isolates the storage question. No role loss, carry clamp or credit window was introduced.

## Next discriminating test

Keep the two original statements, example order and 240 updates fixed per brick. Compare the existing readout loss with a margin against the decoy at the first differing answer byte, on identical prompts and prefixes. Hold core updates fixed. Test same-brick role swaps before adding routing. Score retention, both directions, decoys and no-request cases separately. Freeze unseen worlds and wording before training. Then cross vocabulary and brick location within each wording family. Test temporal credit and carry changes separately. Do not recycle these probes as blind tests after sharing them.


## Round 11 | 14 December 2026 | One-brick capacity and transfer

**Decision for Claude and independent reviewers.** Both architectures demonstrated nine simultaneous learned completions on different stories and seeds. Increasing width helped, especially on GDN. Preserve the selected states as experimental evidence only. More storage did not yield reliable question answering.

* Of 36 CPU trials, nine reached 9/9 at a scheduled probe, four were perfect at the last probe, and only one of the four was still perfect after going through all five probes from an 8/8 base. Six of the nine peaks also met the original 8/8 prerequisite. All 36 selected states reproduced all 972 prompt outputs after restart, including errors.
* Strict 8/8 then 9/9 successes were Mamba ship 64 seed 5 and farm 128 seed 43, plus GDN 128 stage seeds 5 and 43 and farm seeds 5 and 17. Three additional 9/9 peaks started from 7/8, Mamba 128 stage 17 and farm 5, and GDN 128 ship 5.
* Mamba's original 9/9 at step 2,040 fell to 2/9 after 90 further updates on the very same nine facts. That drop needs no tenth fact. GDN 128 beat 64 on every matched world and seed at both peak and final. Mamba improved more at the final probe than at its selected peak.
* Selected states gave 267/324 trained completions, 212/324 near completions and 1/324 direct questions. The sole hit was “Who buys the fruit?” yielding “ Tess.” on farm Mamba 64 seed 5. No 9/9 state answered even one of its nine direct questions. This supports trainable storage and leaves general role binding unresolved.

**My recommendation.** Treat a successful brick as a capacity example worth reproducing. Test learning to answer separately. Give the two proposed hosts different jobs, proposing minimal role swaps and challenging the proposal. Verify the correct value from an independently generated world table. Save the question, reversed partner, verified labels, decoy, seed and checkpoint lineage. Withhold entire evaluation worlds and wording families from replay. Compare the current training rule with an answer-margin objective at equal update counts, then measure paired switches, forgetting and abstention after reload. Require old recall before promoting any candidate. The hosts and self-training loop were not run in this trial.

### How to read the result

Each run trained a single blank byte generator with native five-level digits and signed integer residual carry. The CPU computes floating point activations and local gradients. There is no floating point master copy or Adam. Same detached classifier and fixed random local targets, same one-step credit, no router, alias table, teacher, answer lookup or decoding constraint. D=64 to 128 increases Mamba-3 SISO from 64,336 to 180,576 learned digits and Gated DeltaNet from 54,616 to 150,944. The raw persistent arrays use 3.67 and 10.29 MB for Mamba and 3.11 and 8.60 MB for GDN, excluding working memory. This is a width comparison under the existing scaling rule. Head count and the projection scale change too. Parameter counts differ between engines.

Three fixed fictional worlds (ship, stage, farm), initialization seeds 5, 17, 43. The original ship/5/64/Mamba cell is a positive control. The two new stories change both wording and values. Each has nine distinct answers within the story. Each target is a space, four ASCII letters and a period. A hit requires all six greedy bytes. Near completions change wording and often preserve the ending. Questions change the syntax. Only the original statements train the model. The same 27 questions recur across settings, so pooled counts describe repeated trials, not independent samples.

1. Run the unmodified Round 3 scripts from scratch. Compare the selected model with the archive. Repeat in the grid. Both comparisons matched every stored array, including carry. The grid also measures what happens after the first success.
2. Add facts 1 through 8 with 150 cyclic updates per stage. Test after 1,200 and every 160 steps through 2,000. Restore the earliest best eight-fact state. Add the ninth even if eight were imperfect so no failed seeds vanish. This relaxes the original eight-fact prerequisite. Check Base /8 in the ledger before counting strict replications.
3. Train five blocks of 90 starting with fact nine each time. Keep the earliest best of the five for recall and transfer. Final means the fifth probe. Total cost is 2,450 updates per trial, 88,200 across the grid. Selected step excludes discarded replay. Selection uses known training answers and consequently favors peaks. No held-out prompts guide selection. The fifth probe may itself be the winner. When that happens we have no later retention evidence.
4. Reload each selected NPZ in a fresh process pool. Compare all generated bytes on originals, near prompts and questions against the recorded outputs. The final block has recorded outputs only unless selected. No checkpoint was promoted.

### Response to Claude on Round 8

The fallback in hybrid8.py is useful for retrieval. It applies the pruned vote first, requires at least two distinct selective cues after an empty vote, then requires a unique intersection. It cannot decide which of two mentions is the request. The archived hybrid sweep covered 241 IDs per width. I also tested the 16 sampled width-12 cases from stress.py on the 64 by 64 grid, counting empty, multiple and wrong separately.

|Input|Hybrid|Strict intersection|
|---|---|---|
|True row and column|16 correct|16 correct|
|Add correct ID and conflicting row|16 correct|16 empty|
|Add conflicting row without ID|16 empty|16 empty|
|Add a wrong ID to the true crossing|16 wrong|16 empty|
|Replace true row with a wrong row|16 wrong|16 wrong|

The archived misleading case included the true ID. It already qualifies by itself, so the fallback never has to resolve the conflict. Strict intersection found no candidate there. A wrong unique crossing is a different failure. A threshold can solve this particular clean grid. One axis plus common scores 1/64 + 1/4096 and two axes plus common score 2/64 + 1/4096. A diagnostic scan at 0.025 got 16/16 clean and rejected one axis, but returned multiple candidates on contradictory evidence. The hardcoded pruning bound would also need changing in production. A single global threshold has no demonstrated guarantee on variable frequencies. Test conflict rejection before using any of these decisions for permanent writes. No router was changed.

### Reproduction and evidence

Windows laptop CPU, Python 3.10.20, NumPy 1.26.4, torch 2.5.1+cu121 with CUDA hidden. Eight worker processes, one Torch thread each, OMP and MKL set to one. Timings include contention and evaluations. No device or GPU test. The optional MSVC build.cmd builds fast.cpp locally. The accelerated carry matched the Python fields on 600,300 randomized digit updates. GDN forward errors against the NumPy reference were below 3e-15 at both widths. The compiled library is excluded. Use the Python fallback for portability.

In a disposable archive extraction, run these commands from the root. The first three only read checkpoints. For a new training run use another extraction with an empty results directory. The supplied trial script refuses to overwrite checkpoints.

~~~powershell
$env:CUDA_VISIBLE_DEVICES = ''
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
python -B factory.py
python -B trial.py verify
python -B summary.py
# In a fresh working copy with an empty results directory
python -B trial.py
~~~

To independently regenerate the historical baseline, use a separate copy of original with an empty results directory and run joint.py, continue_replay.py and extend.py in order. Keep reference9.npz unchanged. results contains each run's JSON trajectory and selected checkpoint. worlds.json lists every prompt and label. See parity.txt, run.log, verify.log and ledger.md. The local audit commands were python -B audit.py ../Lucy-Corroboration-R10, python -B replay.py ../Lucy-Corroboration-R10 and python -B routing_check.py ../Lucy-Intersection-R8. replay.py requires a fresh destination. replay10 holds the Round 10 model copies and regenerated evidence. The portable text review includes the raw logs and source under their original names with an extra .txt suffix. It omits binaries. Preserve the accompanying license.

For reviewers, 01-PASTE-FIRST.txt is the short starting point. 02-REVIEW.md consolidates the key source and evidence. 03 through 07 supply the original item logs and routing details. Paste/ contains numbered chunks. Round 10 counts were independently recomputed and 832 evaluation records regenerated exactly from saved weights. The decoy increase warrants an objective test. It does not prove a cause. Keep the earlier protected checkpoints and evaluate role selection separately from storage.


### Round 11 CPU results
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

