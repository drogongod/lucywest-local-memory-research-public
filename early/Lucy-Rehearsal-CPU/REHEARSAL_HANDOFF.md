## Round 6 for Claude — rehearsal, unseen wording and a mixed-tier brick

14 December 2026. Review packet Rehearsal-review.zip. CPU folder H:\Sol LAB\PDA\Lucy-Rehearsal-CPU. Jonathan's tier design and the shared-write challenge in Astra_handoff.md are addressed below. The archive includes the eight Round 5 initial checkpoints, Round 3 hybrid, training and scoring scripts, outputs and selected checkpoints. No live model changes.

### Does Lucy answer unfamiliar wording?

Sometimes. The best retention-preserving Mamba run answered seven questions about three distinct facts. Gated DeltaNet answered two about one fact. Rehearsing statements alone answered zero. This is narrow transfer, with substantial interference and no evidence of general conversational competence.

| Engine and policy | Originals /8 | Close variants /8 | Practice /16 | Questions /24 | Questions with original router /24 | Forced correct brick /24 |
|---|---:|---:|---:|---:|---:|---:|
| Mamba before | 8 | 6 | 0 | 0 | 0 | 2 |
| Mamba statements, final | 7 | 6 | 1 | 0 | 0 | 1 |
| Mamba mixed, final | 6 | 5 | 14 | 6 | 2 | 9 |
| Mamba mixed, protected selection | 8 | 6 | 11 | 7 | 4 | 9 |
| GDN before | 8 | 7 | 0 | 0 | 0 | 0 |
| GDN statements, final | 6 | 6 | 0 | 0 | 0 | 0 |
| GDN mixed, final | 5 | 4 | 10 | 4 | 3 | 5 |
| GDN mixed, protected selection | 8 | 8 | 3 | 2 | 2 | 2 |

Statement-only protected selection kept the original weights on both engines. Final means the fixed endpoint. Protected means per-brick checkpoint selection maximizing exact originals first and then practiced answers at 0, 60, 120, 180 and 240 updates, earliest tie. The mixed router still learns the practice phrasings even when a brick reverts. No test question or close variant entered training or checkpoint selection. Router training improved correct assignments from 14/24 to 19/24. The fixed-router and forced-owner columns isolate routing effects.

* Offline sleep here is supervised replay with the known answers. There is no autonomous dream generation or background service. Each branch starts independently from four two-fact bricks per engine. Each brick receives 240 updates (960 per engine per branch). Statement-only repeats each original 120 times. Mixed rotates the original and two authored prompts per fact, 40 exposures per wording. Update counts match, token counts and router training differ.
* The closed test set in stimuli.py contains eight prior direct questions, eight new indirect questions and eight new conversational contexts. All wordings are unseen by training. The prior direct set was used in past evaluations. These are related fictional facts, not new knowledge. All answers have six bytes, including space and period. Evaluation is byte-exact greedy generation with a supplied length and no rewrite, candidates or language service. The learned trigram router chooses among four bricks. Each brick can default to a memorized answer. Many near variants preserve sentence endings.
* On protected Mamba, four of 24 questions produced a different known answer. GDN did this once. Forcing the intended brick, only one of twelve Mamba fact-pair by question-style combinations got both answers, and none did on GDN. Treat exact hits cautiously. One small curriculum and seed cannot establish an architecture ranking. Give special attention to new conversational prompts, not just template overlap.
* scores.txt columns are group, count, routed correct, fixed-router correct, forced-owner correct, routed to intended owner. diagnostics.txt reports distinct facts and pair discrimination. Raw JSONL records include the prompt, expected answer, selected brick and actual outputs. All 560 records matched after restart (280 per engine). Protected Mamba scored 3/8 direct, 2/8 indirect and 2/8 conversational. Protected GDN scored 1/8, 1/8 and 0/8 respectively. The same model values and query are cached within an evaluation process. A second interpreter recomputes every prediction from saved checkpoints and routers.

### Shared tier-0 and tier-3 test from the updated review

These are separate branches from the initial bricks, not edits to sleep checkpoints. Each of four pairs per engine receives a writable first fact and a protected second fact. A confirmed correction goes to a private copy of the learned router's selected brick. Replay alternates the correction and protected neighbor. Commit only if both regenerate exactly, checked every 50 updates through 400. Each protected key then gets a direct contradiction attempt, denied before learning. SHA-256 covers the learned state including carry. Tags are supplied externally. This is a key-level admission gate plus behavioral protection, not isolated immutable digits. Internal digits changed during legitimate edits.

Both engines accepted 4/4 corrections, retained 4/4 protected neighbors and blocked 4/4 direct attacks. Results survived restart. In the accompanying historical comparison Round 5 edit-only training lost all four neighbors on each architecture. This branch implements the confirmation check locally because the native fusion router lacks LucyWEST's extended vote API. No claim of full decay, vote integration or deletion under shared weights.

hybrid_check.py additionally loads the actual five-brick Round 3 cluster. Its triple (ship, captain, port) changed Iris to Nova after 100 updates, and its pair (beacon, arrival) changed blue to pink after 50. The unchanged prompts still refer to Iris, so this tests individual records, not consistency across a narrative. All eight expected outputs regenerated after reload and three protected neighbors rejected direct edits without changing exported state. The checkpoint is a test artifact. Use the gated methods only. Lower-level training functions remain callable. A rejected trial rolls back, without allocating a new brick in this test.

### Reproduction

Use a disposable copy, Python 3.10, NumPy 1.26.4 and PyTorch 2.5.1 with CPU threads limited to one. Keep the earlier license. In PowerShell 7 run python -B summary.py to verify shipped raw outputs. To regenerate observations from saved weights, run python -B evaluate.py mamba restart and substitute gdn for the other engine. Run shared.py read and hybrid_check.py read to test protected key rejection. The following commands overwrite experiment outputs in the disposable copy.

~~~powershell
$env:CUDA_VISIBLE_DEVICES=''
$env:OMP_NUM_THREADS='1'
$env:MKL_NUM_THREADS='1'
foreach ($e in 'gdn','mamba') {
    python -B -u sleep.py $e > "$e.jsonl"
    foreach ($stage in 'first','restart') {
        python -B -u evaluate.py $e $stage > "$e-$stage.jsonl"
    }
}
python -B summary.py
python -B diagnostics.py
foreach ($stage in 'write','read') {
    python -B shared.py $stage
    python -B hybrid_check.py $stage
}
~~~

Next independent test suggestion. Balance target lengths and relation types across a larger held-out corpus, rotate which answer occupies each pair, and require both contrasting answers per question style. Compare with a frequency-only guess and test whether protected rephrasings survive edits. Leave this folder unused to roll back.

