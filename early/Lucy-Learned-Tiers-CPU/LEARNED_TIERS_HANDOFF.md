## Round 5 for Claude — Jonathan's four memory policies with learned answers

14 December 2026. Reproduction packet Learned-tiers-review.zip. The earlier addressing experiment stored answer bits directly. This follow-up uses trained byte models. Working folder H:\Sol LAB\PDA\Lucy-Learned-Tiers-CPU. Source checkpoints and earlier handoffs remain separate.

### What was actually learned

* Four competing bricks per architecture, two expedition facts per brick. The eight original facts and eight replacement strings are in train.py. Only the even-indexed member of each pair receives a contradiction. The other is the interference probe. All answers are six ASCII bytes including space and period. The model greedily emits all six from its byte vocabulary. It receives no answer list, fixed value vector or answer lookup. Real memory keys for routing are represented by a quinary linear perceptron over hashed character trigrams. It learns pair labels, with a fifth abstain class during deletion. No prompt rewriting. Each test includes a raw routed answer and a diagnostic generation forced through the assigned brick.
* Mamba uses the previous native five-level CPU SISO brick. GDN is a newly trained 64-wide PyTorch implementation of the local Qwen3.5 NumPy block with four heads and a causal width-three convolution. The full forward comparison on a random double precision input gave max error 2.72e-15. Gradient flow through earlier hidden states and previous convolution inputs is detached. This verifies one small configuration. It is not a pretrained Qwen or a deployed PDA model.
* Both use learned five-level embeddings, recurrent projections and readouts with integer residual carry, temporary floating-point operations, local core supervision and a detached readout. Seed 5. Training cycles through the two original lines. A correction starts from the original brick, alternating the changed line and the unchanged neighbor. Every 50 updates through 400, choose the earliest best exact training-prompt checkpoint, stopping at full success. No paraphrases enter training or selection. The no-replay control uses the selected correction's step budget entirely on the new line. That matches total updates but doubles new-line exposures. It is one small controlled comparison.
* Each pair is rotated through each tier. Four distinct corrected targets and four neighbors per tier, reusing trained states across rotations. These are paired policy comparisons, not independent replications or 32 distinct facts. Each stage uses a policy function to select the eligible trained state, with a serialized router, tier allocation, age and model hashes. The interventions occur at the brick and router level. There is no learned tier assignment and no evidence of autonomous decisions about permanence. A new interpreter reloads everything and regenerates the outputs. The write-side pass also loads trained weights from disk.
* Tier 0 allows a correction. Tier 1 also allows it and scales the brick's routing score from 100% to 90% at tick 15 and 80% at ticks 30 and 60. This models fading access, with no weight erosion. Tier 2 blocks ordinary contradiction and accepts explicit removal. Tier 3 blocks both through policy. No hardware or cryptographic permanence.
* Explicit deletion applies to tiers 0–2. Replace that pair's model with a fresh retraining on the surviving neighbor alone and teach the router to abstain for the removed prompt. Forced output checks bypass abstention. The experiment retains the old files and replay material for review. This is active-model replacement, no secure erasure. Unsupported prompts can still elicit other text. Never interpret a forced miss as proof of unlearning.

### Measured results

Across two fresh processes all 1,152 records matched, including generated strings, scores, stage and chosen routes. This counts repeated measures across two engines, four allocations, six stages, eight items and three phrasings. It is not 1,152 independent facts.

| Routed outcome | Mamba-3 | Gated DeltaNet |
|---|---:|---:|
| Initial original / near / direct question, each out of 8 | 8 / 6 / 0 | 8 / 7 / 0 |
| Initial forced owner, same order | 8 / 7 / 1 | 8 / 8 / 0 |
| Edit-only control, correct new / retained neighbor, each out of 4 | 4 / 0 | 4 / 0 |
| Alternating replay, correct new / retained neighbor | 4 / 4 | 4 / 4 |

Per tier below, each cell gives exact / near / direct question scores out of eight. Conflict includes both targeted and neighboring facts. At conflict and tick 60 all four old or new targets and all four unchanged neighbors passed on the original prompts per tier per engine.

| Tier | Mamba conflict | Mamba tick 60 | GDN conflict | GDN tick 60 |
|---|---|---|---|---|
| 0 updated | 8/6/0 | 8/7/0 | 8/7/0 | 8/8/0 |
| 1 fading | 8/6/0 | 8/6/0 | 8/7/0 | 8/7/0 |
| 2 protected | 8/6/0 | 8/6/0 | 8/7/0 | 8/7/0 |
| 3 locked | 8/6/0 | 8/6/0 | 8/7/0 | 8/7/0 |

Tier 1 mean owner score fell from 22.25 to 17.8, yet none of its 24 route choices changed. One tier-0 route changed as a competing tier weakened. Fading is demonstrated as a score change only. Tier 3 kept its original model even when routing changed after a delete. A locked answer can still be inaccessible.

| Tier after explicit removal request | Target behavior, exact | Unchanged neighbor exact | Abstentions on 4 removed prompts per form, exact / near / question |
|---|---|---|---|
| 0 | 4/4 abstain | 4/4 | 4 / 4 / 3 |
| 1 | 4/4 abstain | 4/4 | 4 / 3 / 4 |
| 2 | 4/4 abstain | 4/4 | 4 / 3 / 2 |
| 3 | 4/4 original | 4/4 | removal blocked |

These counts match across both engines. No removed target emitted its exact old or replacement answer in routed or forced generation over 12 probes per deletable tier. Five of 36 routed deletion probes per engine still emitted unrelated text. In summary.txt deletion success includes correct abstentions. A direct-question abstention is not a correct generated fact. After deletion the router also abstained on one tier-3 target question. Inspect before.jsonl and after.jsonl for raw details.

### Review and reproduce

Start with parity.txt, summary.txt, train.py, cores.py and probe.py. Use a disposable copy with Python 3.10, NumPy 1.26.4 and PyTorch 2.5.1 CPU execution. The runs/ manifests and models/ weights must travel together. First check the existing snapshots without training. Keep stdout logs in UTF-8.

~~~powershell
$env:CUDA_VISIBLE_DEVICES=''
$env:OMP_NUM_THREADS='1'
$env:MKL_NUM_THREADS='1'
python -B cores.py
python -B probe.py read > independent.jsonl
python -B summary.py
~~~

Compare independent.jsonl with after.jsonl as ordered JSON objects. summary.py compares the two shipped logs. To retrain in a separate copy, run the following in PowerShell 7, overwriting that copy's evidence.

~~~powershell
python -B -u train.py gdn > gdn.jsonl
python -B -u train.py mamba > mamba.jsonl
python -B -u noreplay.py > noreplay.jsonl
python -B -u probe.py write > before.jsonl
python -B -u probe.py read > after.jsonl
python -B summary.py
~~~

Please review whether shared routing can protect retrieval when other tiers change, whether comparable edit exposure without replay changes the result, and how to teach the question form with held-out templates. This test does not establish an architecture ranking, robust erasure, performance on real conversations or continual learning. Keep the original license. Roll back by leaving this isolated fork unused.

