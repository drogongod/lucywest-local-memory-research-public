# Lucy on the Linux PDA • Round 10 independent review
14 December 2026 — for Kenny, Quinn, DeepSeek and Claude

**Decision requested from each reviewer.** Can Lucy learn to select a requested fact in the presence of a competing mention without overwriting earlier memories? What experiment would distinguish limited capacity, poor credit assignment, wrong training objective and a retrieval error? Please make your first diagnosis independently, then compare. This document and the accompanying archive are sufficient to start without the chat history.

## Executive result

A positive request cue and a separate distractor detector sometimes converged on the wrong answer. Both models learned some practice strings, but after direct training only 3/8 old completions still worked per model. Neither direct model improved on the strongest criterion, switching correctly in both directions when the requested and incidental topics exchanged roles. **Preserve the previous models. Do not promote these new contrast checkpoints.** No PDA deployment, external model request, publication or change to the home training jobs.

## Jonathan's goals and evidence boundary

Jonathan wants a native Linux Note20 PDA with an 8 GB memory budget, an offline Lucy that grows through local learning, and separate host models that can help teach and verify. He describes his own recall as associations converging on bounded indexes. The example widths are approximate. He proposed memory tiers, bit packing and spillover. His present hypothesis is that demonstrated successes identify learnable capacity that may grow with training and model size. This round was implemented by Astra (Codex). The independent reviews are pending.

Earlier CPU work established a concrete lower bound. One Mamba brick regenerated nine related six-byte answers at a selected 2,040-update checkpoint. A tenth did not pass the next five scheduled probes. The selected eight-fact run went from 8/8 to 5/8 under continued replay. These are historical context from Round 3, with supporting logs under prior/. A brick can store those mappings simultaneously. It does not follow that it can infer which relation is requested, that more units will solve this, or that one successful prompt excludes a shortcut. A deterministic reload verifies persistence, not independent statistical replication. This round holds width fixed. It cannot establish a scaling law.

## System map

* The experimental fusion uses WampYr-style local byte generators and LucyWEST native balanced Base 5 digits {-2,-1,0,1,2}. The two CPU implementations are a Mamba-3 SISO brick and a small trainable Gated DeltaNet recreation of a local Qwen3.5 NumPy recurrence. No pretrained Qwen model is in these tests. See cores.py, mamba3_quinary_brick.py, mamba3_brick_lm.py and carry.py.
* Four 64-wide bricks per engine, two facts each. Learned digits use fixed scales. Updates include integer momentum and residual carry with saturation accounting. Floating point activations, gradients and local autograd remain. Separate supervision for the recurrent core and detached output head, with no full temporal gradient. There are no Adam or floating master weights. The experimental packed and Egyptian arithmetic paths are not enabled here.
* Earlier tiers were software policies for ordinary updates, fading access, protected but explicitly removable records and write-once behavior. This round isolates request selection and does not rerun deletion or tier stress. Recurrent state resets per forward pass. The stored model is its trained parameters and carry.
* Round 7 expandedGuard checkpoints are the starting point. Round 9 explicit cueing chose 11/24 clean questions correctly and followed the wrong embedded cue in 18/24 cases. Raw generation and cue-based readout are different tests. Earlier results use different prompts. Do not subtract scores between rounds.

## Round 10 protocol

The fictional expedition yields four pairs in this order: ship Iris and captain Mira, departure Lima and cargo jade, recipient Oren and home island Nilo, signal blue and arrival dawn. Each exact completion includes a leading space and period. No free-stopping claim. The controlled inputs name two categories. For example, "Which is the ship name, not the captain?" must return Iris. Swapping the nouns must return Mira. Neither answer is in that prompt. The pair only passes when both match. A fixed answer, a lucky hit or a successful refusal cannot pass both. Role order is balanced within the template set.

**A. Direct learning in the same brick.** challenge.py defines 96 practice examples. contrast.py uses the 32 where both facts share a brick, four styles and both directions, plus the original two stems per brick. Each brick gets 240 updates in a fixed ten-example cycle with the same storage budget. No selection by test data or rollback. raw.py loads both checkpoints and gives the correct brick the complete question, six greedy bytes, no route lookup. This removes cross-brick routing as an excuse for failure. Test consists of 32 prompts in 16 reversals. Incomplete or garbled bytes count as wrong.

| Engine | Old recall before → after | Practice before → after | Held-out singles before → after | Both directions before → after | Decoy hits before → after |
|---|---|---|---|---|---|
| Mamba-3 | 8 → 3 of 8 | 9 → 13 of 32 | 10 → 11 of 32 | 1 → 1 of 16 | 8 → 13 of 32 |
| Gated DeltaNet | 8 → 3 of 8 | 8 → 10 of 32 | 8 → 9 of 32 | 2 → 0 of 16 | 8 → 9 of 32 |

For Mamba the one post-training reversal was the recipient and island brick. This deserves investigation. Re-run with changed names, reassigned values, different order and seeds before interpreting it as reliable learning. See checks.txt, scores.txt, raw.jsonl, train-mamba.jsonl and train-gdn.jsonl. The new weights are retained only as evidence.

**B. Separately built association probes on the unmodified bricks.** branches.py gives the system a category lexicon including aliases and splits clauses at punctuation. It masks the topic and scores the role of each clause. The positive probe uses word and trigram features. The exclusion probe pools mean and final recurrent features across the four frozen bricks on that engine. Signed prototype differences become five-level readout weights. Each uses its own hand-authored cue and neutral examples. Pick the stronger request and the less excluded topic. If the selections differ, abstain. Then use the selected category's original stem to retrieve a learned completion. This front end assumes two recognized spans. It has no general parser for unrestricted language. Neither host supplied an answer.

These probes have different inputs to their scoring functions and disjoint training phrases, but **their errors are not independent**. Both depend on the same segmentation and topic lexicon. With two candidates, agreement effectively requires both to be right or both to be wrong. The lexical channel is identical across architectures.

| 64 prompts, 32 reversals | Positive alone correct | Exclusion alone correct | Agree correct | Agree wrong | Abstain | Reversals solved |
|---|---:|---:|---:|---:|---:|---:|
| Mamba-3 | 32 | 32 | 16 | 16 | 32 | 8 |
| Gated DeltaNet | 32 | 48 | 32 | 16 | 16 | 16 |

The first 32 prompts are exactly the same-brick direct test. Agreement scored 16/32 on Mamba and 32/32 on GDN there. The extra 32 change both alias style and brick pairing and both systems scored zero correct on them. This confound prevents attributing failure to either variable. On GDN, agreement removed 16 correct decisions and no errors compared with exclusion alone. The probes were worse than the stronger channel on this set.

**C. Follow-up after seeing failures.** Four request and four exclusion phrases from the first evaluation became development examples. follow.py compares the original and expanded probes on a separate set of 128 prompts with eight new clause patterns, plus 16 no-request controls. The original test is no longer blind for the expanded probes. Phrases repeat across different facts. The effective diversity is much smaller than the row count.

| Both curricula gave these counts | Correct | Wrong | Abstain | Reversals solved | False decisions when neither requested |
|---|---:|---:|---:|---:|---:|
| Mamba-3 | 48 | 32 | 48 | 24/64 | 8/16 |
| Gated DeltaNet | 32 | 16 | 80 | 16/64 | 8/16 |

Both exclusion-only probes got 80/128. Each agreement success clustered by syntax, three of eight families for Mamba and two for GDN. No gain from adding those eight phrases. The control generator assigns placeholder target fields to format examples. Filter neither=true before scoring answers. There is no correct target on such rows.

## PDA training design and pushback

Jonathan's private group-room proposal separates Lucy's persistent state from two proposed hosts, Bonsai for language and LFM3-Omni for sensory interpretation and second review. Preserve a stable question ID, Lucy's unaided output, each host's blind response, corrections, versions, provenance and uncertainty. Queue offline. At home let Qwen review blind before seeing votes. Keep checkpoint backup separate. No evidence that the two hosts will both fit alongside Lucy at once. Measure total RSS, context, power, heat and latency on the actual phone. Start sequentially and use idle charging periods for bounded replay. Keep raw personal conversations out of the training export by default.

My recommendation is to train a specific behavior before increasing width. Ask one host to propose minimally different questions and another to independently identify target and decoy. Rotate roles. Require a trusted fact table, observed outcome or human decision as the verifier. An agreed error should remain an error. For synthetic prompts the generator knows which field was requested. Score both reversals, no-request abstention, retained neighbors and held-out syntax. Give credit for solving new variants, not copying the hosts. Include decoy swaps, negation, both/neither cases and questions without punctuation. Freeze evaluation families before proposal. Store only verified lessons with lineage. Never silently reclassify failures as gold data.

The [Absolute Zero paper](https://arxiv.org/abs/2505.03335) trains proposal and solving with an executable verifier. A two-host teaching loop is an adaptation. Lucy should eventually propose and solve some tasks herself if the aim is learning to learn. Separately, [I-JEPA](https://arxiv.org/abs/2301.08243) predicts target representations from context. A possible language experiment is to predict a withheld relation embedding from a masked context. Compare to shuffled targets and test whether embeddings collapse. Two models voting alone do not implement JEPA. Neither proposed host system was run here.

### Falsifiable next comparison

1. Freeze new fictional worlds and evaluate label permutations, unseen synonyms, unseen syntax and unsupported requests. Keep all variants of a template family in one split. Score complete reversals and independent worlds. Report abstentions, coverage, wrong-confident rate and lost old facts. One held-out hit is not a scaling trend.
2. Compare 64 versus 128 width on both engines with the same training data, then with matched compute. Use several initializations and randomized orders. GDN dimensions are currently hard-coded. Parameterize and verify oracle parity before claiming a width test. Include equal-size single-probe, separately trained probe and shared-parser controls.
3. At each size compare ordinary byte loss against direct requested-versus-mentioned supervision. Include a no-request class. Separate owner-known generation, free routing and stem-assisted retrieval. Preserve checkpoints and carry through a restart. Reject promotion if original recall regresses or gains vanish on role reversals.
4. If larger models improve only practice recall, prioritize supervision and representation. If several seeds improve reversal performance on new worlds at matched compute without harming retention, the capacity explanation gains support.

## Reader assignments and response format

Kenny: audit the learning rule, gradient locality and size controls. Quinn: inspect query interpretation, correlated errors and what a genuine independent branch would require. DeepSeek: propose an ARM64-feasible implementation, memory budget and decisive ablations. Claude: try a cold reproduction and inspect the pair counters and split boundaries. All reviewers should challenge any assumption, including these assignments. Please return the exact file and line, observed failure, competing explanation, smallest discriminating test and what result would change your mind.

### Reproduce offline

Tested with Python 3.10, NumPy 1.26.4, PyTorch 2.5.1 CPU on Windows. Read LICENSE and preserve notices. Extract the archive to a disposable folder. No external service, admin privileges, private drive or GPU is required for these commands. First run python -B score.py to recount the shipped observations. To regenerate into a disposable copy use PowerShell 7. Keep shipped data for comparison.

~~~powershell
$env:CUDA_VISIBLE_DEVICES=''
$env:OMP_NUM_THREADS='1'
$env:MKL_NUM_THREADS='1'
python -B cores.py
foreach ($e in 'mamba','gdn') { python -B -u contrast.py $e > "train-$e.jsonl" }
python -B raw.py > raw.jsonl
python -B branches.py > branches.jsonl
python -B follow.py
python -B score.py
~~~

challenge.py creates practice.jsonl and sealed_test.jsonl only in a new directory with those names absent. export_data.py likewise requires lucy-practice-v1.jsonl to be absent. The exported 96 fictional examples have no exact question duplicates in either evaluation set. Only 32 were used for the direct run. Treat role-practice.jsonl as development material since it includes follow-up phrases from the first evaluation. Do not ingest the whole archive. The optional training-only file uses prompt and completion, plus metadata, distractor and decoy_answer as explicit negative fields. Never train the decoy as the answer. Create new blind tests for future versions.

The reviewed CPU work is isolated in H:\Sol LAB\PDA\Lucy-Corroboration-R10. The separate Desktop review ZIP is a distribution candidate for Jonathan to inspect. No outside contact or upload was performed. Leave the fork unused to revert.

