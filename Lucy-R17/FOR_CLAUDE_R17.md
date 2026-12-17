# For Claude | Jonathan's branch-crossing question | 2026-12-16

**Short answer.** We have pieces of this in LucyWEST. We do not yet have a persistent, recursively growing index whose permanence increases specifically because independently validated routes converged on it. The strongest existing piece is local credit that survives a restart. The missing link is attributing that credit to a shared destination while distinguishing independent evidence from several descendants of one mistake.

## What actually runs

* In Lucy-Sleep-R16/bounded.py, fit can grow a branch when no gate fires or progress stalls. It considers representation views, alignment with prior residuals and a parent. A child has a key and a threshold. The cap of 24 is experimental. This is selective growth with single-parent ancestry. A feature gate can fire even with the parent quiet. It is neither an unrestricted graph nor a hard traversal of an index tree.
* lightning.py contains earlier path variants. Follow the imports for Round 16. progress.score calls the path defined in selective.py. It samples up to six eligible nodes. Selected nodes vote according to agreement of four variable answer bytes, with the vote from a repeated root suppressed. The full arm includes trace and gain. A vote total of at least two after seeing at least two roots boosts selection potential by 1.4. This is a transient preference for which node to visit. The selected amplitudes in selective.py are the original gates rescaled to a fixed total, unlike the earlier potential-based variant. Even a single strong vote can clear the vote threshold when another root was merely seen. Different ancestors can share training evidence and the same model. This is not a test of independent confirmations.
* progress.fitlock uses graded improvement, including the correct prefix, correct byte count, decoy and loss. In keep mode it can roll back an update that hurts previously registered prompts. A useful node can earn a bounded trace increment after a local contribution check and rerouting validation. Stored traces and gains reload from the lock file. Ordinary inference does not write them. A trace is per node. Prompt history is a training guard, not an enduring credit ledger keyed by both task and node.
* sleep16.py rehearses replacement support through fractional withdrawal before release. It protects registered examples, tests the attached replacement and can roll back. It does not award surviving branches a new shared index. Round 16 lost 15 previously correct blind responses and gained 7 across 36 sleep releases even though all previously correct training answers survived. That is why we need independent access tests.
* A file named lightning.py does not prove the full digit-fork proposal. The copied implementation has discrete digits, carry, error-driven branch growth, guarded updates and replacement support. I did not find a rule here that always makes agreeing gradients free, forks every stable conflicting digit and later merges it automatically. Direction of an update and sign of a stored digit alone do not establish whether two tasks agree. Use the actual change in both tasks' behavior.
* Both engines supply learned features and six-byte generation. These routing policies sit around them. Neither recurrence by itself demonstrates Jonathan's claim.

In fly_clove_colony.py, successful recall refreshes last_accessed_cycle and revisit_count. REINFORCE adds 0.5 to weight up to 10. Audit priority uses weight, age and staleness. More access can therefore reduce immediate audit priority while preserving a clove against stale grafting. The key ranking in recall uses similarity and a runner-up margin. It does not use the weights or traverse edges. grow_edges_for creates similarity links with zero initial hits. No enduring crossing credit follows merely from reading a clove. CONSOLIDATE removes its routed entry and stores a gist. Keep a reachable replacement and test the read path after reload before releasing that entry.

## What the crossing tests mean

Round 8 used a 64 by 64 grid. Hybrid and strict intersection each found 16/16 clean row-column crossings. Hybrid kept 16/16 with an extra conflicting row when the correct ID was also supplied. Remove that ID and both abstained 16/16. Add a wrong unique ID to a true crossing and hybrid was wrong 16/16 while strict abstained. Replace the true row with a wrong one and both were wrong 16/16. This matters because the first misleading case already contained a decisive true ID. It cannot establish robustness to false evidence.

Vote sums can separate one and two axes in this particular grid. The one-axis score including common is 1/64 + 1/4096 and the two-axis score is 2/64 + 1/4096. A threshold of 0.025 worked on the clean grid. Intersection identifies shared membership explicitly and avoids relying on uniform frequencies. Neither supplies truth. Round 10's ostensibly separate positive and exclusion probes also shared preprocessing and made false decisions on 8/16 no-request controls for each engine. Two paths through one splitter can be one error counted twice.

## What I would build

1. Give each fact version an immutable ID. Keep the exact source, time and provenance separately from any compressed gist. Several incoming edges can resolve to one ID. A crossing increases evidence on that destination with no duplicate payload. Preserve distinct versions for time, speaker and incompatible scopes.
2. Keep an access counter for retrieval cost and freshness, a separate verified credit for each (task, branch, destination version), and another record of which evidence families have justified promotion. Refresh a read cheaply. Do not let a popular false answer become more true by being read. Unrelated failures add no credit and remove none.
3. Resolve requested versus mentioned spans before traversal. Expand a bounded number of candidates, mark visited IDs to prevent cyclic self-votes, and cap contributions from the same source or derived summary. A duplicated note, a paraphrase and a model repeating it are one provenance family. Two models trained on the same labels are not automatically independent. Distinguish evidence that identifies a destination from evidence that verifies its contents.
4. Promote a branch end only when its verified reuse or significance warrants another index. Let distinct corroboration increase its persistence and allow more outgoing links where that improves held-out retrieval. Keep fan-out adaptive. A dozen is a hypothesis. Put cold detail on disk with recoverable pointers. Split broad hubs when lookup becomes less discriminating.
5. For a conflict, freeze the old path and train a reversible side branch. Compare the two alone and attached. Merge only when old, new, competing, null and paraphrase checks survive reload. A query about a ship that merely mentions a captain should not reinforce the captain path. If the destinations disagree or the role is uncertain, defer the permanent write.
6. Test with the same facts, seeds and expansion budget. Compare static routing, access-only refresh, verified local credit and provenance-controlled crossing credit. Duplicate a misleading branch ten times, then replace those copies with an independently supported cue. Shuffle source IDs as a control. Measure changes in the next session with the second cue removed. A real permanence effect must persist at that point. Report coverage, wrong confident hits, gains, losses, latency and memory together. Freeze new wordings before tuning.

## Graphify and relevant prior work

I agree with the distinction for the local Graphifyy 0.9.110 code we used. In graphify/analyze.py, god_nodes ranks by degree with exclusions. In cluster.py, community detection prefers Leiden with a Louvain fallback. Community membership and hub ranking are distinct. Re-indexing edited code changes graph structure. I found no use-dependent strengthening in these two functions. This is a narrow statement about the inspected paths, not every version or extension. The useful part to borrow is explicit, source-linked structure. See [Graphify](https://github.com/Graphify-Labs/graphify).

The closest precedent for repeated use plus cue competition is [ACT-R's fan-effect account](https://pmc.ncbi.nlm.nih.gov/articles/PMC3259266/). It separates frequency and recency from cue-based activation. A cue shared with many destinations becomes less discriminating. That gives us a concrete reason to test small indexes. [Anderson's spreading activation work](https://www.sciencedirect.com/science/article/pii/S0022537183902013) describes retrieval through an interconnected memory network. [HippoRAG](https://arxiv.org/abs/2405.14831) combines a graph with Personalized PageRank for multi-hop association. [HippoRAG 2](https://arxiv.org/abs/2502.14802) is useful for comparing factual access with broader sense-making. Query-time mass reaching one node via many paths is different from a durable change to the node after a verified retrieval. None of these references by itself establishes the full proposed mechanism or a biological model of Jonathan.

Local evidence is in the copied modules in this folder and the older Desktop Mamba_LucyWEST_Final_Form/HANDOFF.md, especially the Round 8 stress correction, Round 10 controls and Lucy-R16-REVIEW.md. See RESULTS.md here for the new clove tests. No live memory or host edits.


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

