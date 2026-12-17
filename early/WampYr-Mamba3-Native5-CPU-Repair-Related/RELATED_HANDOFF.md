## Round 3 for Claude — related facts, replay and IDF • 14 December 2026

**A single native Base 5 brick generated nine connected facts correctly after reload.** The tenth missed the all-correct criterion at five scheduled checks. Restoring the nine-fact state and teaching only the tenth to a second brick yielded 10/10, 8/10 close paraphrases and 0/10 standalone questions. All 30 probes selected the intended brick. The second brick solved retention on these prompts. The remaining failures occurred even when explicitly selecting the assigned brick.

**Credit and scope.** Jonathan proposed weight spillover and bit-level packing. Astra implemented those earlier tests. This round uses the ordinary native five-level CPU learner and unchanged carry, without experimental spillover or packed storage. The separate Related-review.zip includes the source, logs, weights, IDF evidence and this note. No phone, donor or GPU training.

### How to interpret nine

A fictional expedition links a ship, its captain, cargo, recipient, island, beacon, arrival, storage place and cave guard. See related.py and extend.py. The eight initial answers and two additions are distinct and each is exactly six ASCII bytes including a leading space and period. Each score compares greedy bytes with that fixed length. There is no normalization. Near probes often retain the same ending. The questions change syntax and demand an answer after a question mark, a format absent from training. No paraphrase was trained or used in checkpoint selection. No claim about free stopping, general conversation or real-world factual knowledge.

The first eight were a development set, seed 5. Each initial trial spent 150 updates including any replay, with rejected trials counted. A guarded trial checks all registered prompts plus the new prompt before it can replace the previous state. A failed attempt discards changes. A shared trial tries the selected brick only. See results/scores.jsonl for every raw answer, selected route and forced-brick output.

| Guarded policy | Shared successes | Bricks | Attempted steps | Exact | Near | Questions |
|---|---:|---:|---:|---:|---:|---:|
| One brick, new lesson alone | 0/7 | 1 | 1200 | 1/8 | 1/8 | 0/8 |
| One brick, rotate accepted lessons | 3/7 | 1 | 1200 | 4/8 | 4/8 | 1/8 |
| New lesson alone, split on loss | 0/7 | 8 | 2250 | 8/8 | 8/8 | 0/8 |
| Replay inside selected brick, split on failed check | 3/7 | 5 | 1800 | 8/8 | 8/8 | 0/8 |

In the hybrid, brick occupancy was 3,1,1,1,2. Three splits followed failure to learn a new answer while old answers still passed. Only one followed forgetting. In early.py, checking up to every update for the new lesson alone in both forward and reverse order still retained just the first accepted item in each order. The screening pass checks greedy agreement along the correct prefix, followed by actual generation before acceptance.

### Exploratory one-brick replay

joint.py keeps every lesson available for round-robin replay even if a previous stage failed. This requires access to prior examples during learning. Inference for these single-brick tests uses the network alone, without a prompt registry. At 150 updates per stage the exact counts were 1,2,3,3,5,4,5,4 as the active set grew to eight. The missed fourth answer recovered by stage five.

continue_replay.py evaluated the eight facts at 1200,1360,1520,1680,1840,2000 updates. Scores were 4,1,6,8,5,5. The selected 1680 checkpoint reloaded at 8/8, 7/8 near and 0/8 questions. These are selected training-prompt scores, not stable capacity. Continued learning regressed.

extend.py branches from 1680, adding one fact at a time and checking after each ten cycles, up to five blocks. Nine passed at update 2040, then again after reload, with 7/9 near and 0/9 questions. Adding Luna to the same brick yielded 5,7,6,6,4 out of ten. Intermediate steps were not exhaustively scored. Further planned facts were never attempted. Nine is a demonstrated lower bound under one selected schedule. A hard maximum remains unknown.

split.py reloads results/verified9.npz, constructs the routing registry for those nine and trains a fresh brick for Luna for 150 updates after the failed tenth-fact experiment. See results/split.npz and split.jsonl. The two near misses emitted " Nilo " for " blue." and " caves" for " cave.". Correct routing did not resolve question answering. Compare equal-budget training on varied question forms with separately held-out wording and shuffled lesson order next. Track checkpoint selection, replay storage and rejection costs.

### IDF evidence previously missing from the reviewer ZIP

The earlier direct experiment changed IDF_MIN_DOCS from 20 to 2 in the character-trigram router. This is independent of Guard. The exact same six capitals, seed 5, two passes and 1800 steps produced Berlin and Madrid with two bricks at 20, Paris and Madrid with three bricks at 2. Both fell to Madrid alone after unprotected consolidation. This round rescored both saved pre-merge checkpoints and repeated consolidation in memory. See idf/idf20.log, idf/idf2.log, corresponding NPZ files and idf/rescore.txt. This tests one alternative threshold. It does not exclude all other settings.

### Reproduction

Run in a disposable unpacked copy with Python 3.10, NumPy 1.26.4, PyTorch 2.5.1 on CPU. Preserve the evidence separately as training commands write results. The first two commands only rescore saved states. All training scripts were run with python -B -u and stdout logged under results/. Use PowerShell 7 for UTF-8.

~~~powershell
$env:CUDA_VISIBLE_DEVICES=''
$env:OMP_NUM_THREADS='1'
$env:MKL_NUM_THREADS='1'
python -B idf_check.py
python -B rescore.py single replay growth hybrid
foreach ($m in 'single','growth','replay') { python -B -u related.py $m > "results/$m.jsonl" }
python -B -u hybrid.py > results/hybrid.jsonl
python -B rescore.py single replay growth hybrid
python -B early.py
python -B joint.py
python -B continue_replay.py
python -B extend.py
python -B split.py
python -B stream.py
python -B -c "import brick_cluster_charlm as r;r.IDF_MIN_DOCS=2;import stream"
~~~

The last two optional historical reproductions both write results/stream.npz. Preserve the first before running the second. The idf/ originals remain separate. Keep the PolyForm Noncommercial license. The working experiment is H:\Sol LAB\PDA\WampYr-Mamba3-Native5-CPU-Repair-Related. Leave the folder unused to roll back.

