# Round 17 | Can clove memory help LucyWEST after sleep?

16 December 2026. **Hold promotion.** Both generators retained every previously correct canonical completion. Both lost some previously correct answers on new wording. The high-scoring experimental routes were unsafe on excluded topics. No GPU or live host was used. No production files or trained colony data were changed.

## Results after separate-process reload

Three nine-fact worlds (ship, stage, farm), seeds 5, 17, 43 for each width-128 generator. Scores are exact six-byte outputs including leading space and period. Each engine has 81 original, 324 new answerable and 81 new no-answer trials. There are 108 distinct new answerable questions and 27 null controls, repeated across model seeds. The clove seed is fixed at 17. Do not treat repeated questions as independent evidence. A null success requires the generator to emit the explicit NONE response. A skipped clove route falls back to the generator.

| Engine and condition | Original /81 | New answerable /324 | Correct null /81 | New answerable lost / gained vs pre |
| --- | ---: | ---: | ---: | ---: |
| GDN before | 77 | 30 | 6 | — |
| GDN sleep + audit, either backend | 77 | 30 | 6 | 1 / 1 |
| GDN sleep + brick rehearsal | 77 | 33 | 6 | 1 / 4 |
| GDN sleep + quinary rehearsal | 77 | 30 | 6 | 1 / 1 |
| Mamba before | 73 | 23 | 20 | — |
| Mamba sleep + audit, either backend | 73 | 20 | 21 | 3 / 0 |
| Mamba sleep + brick rehearsal | 73 | 24 | 21 | 4 / 5 |
| Mamba sleep + quinary rehearsal | 73 | 20 | 21 | 3 / 0 |

The 12 wrong originals predated sleep. No previously correct original was traded away. Stable totals can hide individual reversals. New answerable breakdown for brick rehearsal was GDN 21/81 near, 7/81 synonym, 5/162 competing and Mamba 15/81, 1/81, 8/162. The same routing with pre-sleep generator weights scored 33 and 27. Sleep has no demonstrated advantage over adding these retrieval cues alone.

## What the integration does

This is a modular retrieval experiment. Fresh copies of Claude's actual ColonyMemory.learn, recall, audit and both backends supply clove IDs. IDs redirect a question to the generator's original learned prompt. The generator's own precomputed prediction for that prompt from the same world, seed and endpoint is the response. Misses use its prediction for the question. No answer string from memory substitutes for a generated answer. This deterministic composition uses cached inference outputs. It does not inject embeddings into the recurrence or jointly train the clove and core. The two tasks can fail independently.

Copied Round 16 pre-release checkpoints and retrained its direct and staged sleep-release policies locally, 36 sleep releases. We regenerated predictions without the saved fallback answer cache. All 144 registered and development outputs were checked against each run's initial and final ledger. Two independent process evaluations matched for every endpoint in 18 jobs. New questions were frozen after fitting and before scoring, with exact-string exclusion against the copied split and rehearsal prompts. Topic vocabulary and some phrasing patterns were shared. No claim of fully unseen concepts.

Trained 27 original and 27 rehearsal cloves per backend across three separate worlds using synthetic facts only. The auxiliary bank rephrased each fact as “What is the [topic]?” The original clove has priority. The audit's deterministic host supplied the original fact and the judge reinforced exact matches. This deliberately isolates agreement, without a live model, contradictory evidence or destructive fates. Audit changed weights but no observed retrieval. The bank was trained on known labels in a separate offline step. It is not a learned dream generator. Reloaded clove choices, confidence and gate measurements matched pre-save evaluations exactly. The Nomic model was SHA-checked and run by an isolated CPU-only llama.cpp runtime. Frozen 768-dimensional embeddings replaced the live HTTP call, keeping the colony's own 128-coordinate truncation and scaling. Reload tests reuse those vectors. Ollama numerical parity was not measured.

## Where the gate fails

Both original banks returned 27/27 correct stored facts but zero of 135 new prompts. 107 failed similarity, four failed the runner-up margin and 24 failed final verification. After adding the question bank, bricks had 2 correct routes and quinary had 0. For bricks, 32 missed similarity, 25 missed margin and 76 failed final verification. Quinary had 78 final failures. These refusals are not all mistakes. Some were nulls or misleading requests.

**Exploratory tests chosen after seeing gate failures.** Verify reconstruction on the candidate's own learned key after the usual query similarity and margin checks. This checks storage integrity while weakening the test of relevance. Both backends now route 78/135, 61 correct, eight wrong competing targets and nine false requests. Generated answerable scores rose to 183/324 GDN and 168/324 Mamba, but correct nulls fell to 3 and 13. That trade is unsafe.

Require a single matching topic phrase as well. This selects 27/27 near forms correctly and nothing else new. GDN gets 89/324 and Mamba 82/324, losing one and six previously correct answerable cases. **A phrase-only control made identical decisions on all 135 prompts.** We have no evidence that crossing itself caused the improvement. The two channels share topic wording and are not independent.

A second exploratory control retains the pre-sleep generator as fallback and switches only on one topic with a correct canonical post-sleep generation verified against known training facts. On this set GDN gained 59 and Mamba 65, with zero losses. This requires retaining the previous model and uses the lexical rule. It is not evidence that the old foothold is safe to release.

**Fresh router-only falsification.** We then froze a further 81 questions. The crossing rule selected the right topic for all 27 polite requests. It also fired on 26/27 “Please do not tell me the [topic]” and 15/27 “I no longer need the [topic]”. That is 41/54 false activations. Lexical matching alone fired on 54/54. These are route decisions, not 81 additional end-to-end generations. Neither policy is ready for permanent writes. Require independent evidence of a positive request and test one-topic negation before granting credit.

## Reproduction and evidence

Use a fresh working copy. The scripts create new files exclusively. Keep CUDA_VISIBLE_DEVICES=-1, PURE=1, and OMP_NUM_THREADS, OPENBLAS_NUM_THREADS and MKL_NUM_THREADS at 1. CPU libraries are local. Run from this directory. Source hashes in source.csv and frozen/before.csv. Original fit called sleep16.train(j) for each j in sleep16.jobs using the copied split. design.py froze wording. encode.py and foil.py used the separate CPU executable in cpu/ and local Nomic blob. The frozen vectors suffice for replay.

- python -B colony.py restart checks all saved colony states against frozen/*.json. Only load these locally created pickle files.
- engines.py eval and engines.py check were run separately. Use a fresh empty named output folder to recompute. Existing jobs are skipped. fit.log, runs/, eval/ and check/ hold the evidence.
- python -B cross.py recount writes recount-outputs.jsonl and recount-routes.jsonl. trial.txt and trial-*.jsonl contain the reported run. score.py is an earlier subset.
- python -B audit.py checks the frozen hashes and recounts changes. python -B controls17.py checks the lexical comparison and new negative controls. See audit.txt, controls.txt and FOR_CLAUDE_CROSSING.md.
- Historical reference only: H:\Sol LAB\PDA\Lucy-Sleep-R16 and H:\models\Vampire_mamba-3. The copied upstream source retains its original defaults. Use colony.py with explicit local paths, not the upstream self-test. No original colony pickle was loaded.
