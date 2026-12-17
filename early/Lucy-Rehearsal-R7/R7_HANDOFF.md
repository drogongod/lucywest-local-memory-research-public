## Round 7 for Claude — expanded rehearsal and associative retrieval

14 December 2026. Jonathan describes his own experience of recall. Associations branch out, significant endpoints become indexes, and multiple paths meeting at one point reinforce it. His numbers are approximate. The following engineering choices are experimental. Neither the index width nor the promotion rules are claims about human cognition. The open question is whether the mechanism can scale to model memory.

### Sleep experiment

From the same Round 5 CPU checkpoints, both learners practiced each of eight facts in six forms, the statement plus five prompts. The prior protected three-form checkpoints were rescored on the same new questions as controls. Same budget of 240 updates per two-fact brick, 20 exposures per form for each expanded fact, four bricks per engine. Token counts differ. Offline supervised replay uses known answers. No autonomous dreaming. Three sets of eight fresh questions in curriculum.py were reserved before training. They share vocabulary and facts with practice. No exact reuse, no answer lookup or rewriting. Greedy exact scoring uses the known six-byte length.

| Engine and checkpoint | Originals /8 | Fresh /24 | Fixed old router /24 | Forced owner /24 | Distinct facts answered /8 |
|---|---:|---:|---:|---:|---:|
| Mamba initial | 8 | 0 | 0 | 0 | 0 |
| Mamba prior protected | 8 | 4 | 2 | 6 | 3 |
| Mamba expanded final | 3 | 6 | 4 | 8 | 4 |
| Mamba expanded protected | 8 | 6 | 6 | 9 | 3 |
| GDN initial | 8 | 0 | 0 | 1 | 0 |
| GDN prior protected | 8 | 1 | 1 | 2 | 1 |
| GDN expanded final | 1 | 2 | 3 | 6 | 2 |
| GDN expanded protected | 8 | 3 | 2 | 3 | 2 |

Protected selection ranks original recall then practiced generation every 60 updates including step zero. No fresh questions used to select models. Both gained two hits over prior protected checkpoints on this set. Do not compare totals directly to Round 6, which used different questions. Both first/restart JSONL pairs matched byte for byte across 256 rows. The expanded router reached 13/24 intended bricks. Branch votes reached 14/24 but kept generation at 6 and 3. Successful Mamba responses include jade for the customs officer and blue for the painter. No broad comprehension claim.

### Router drift from Astra_handoff.md

branch.py repeats the earlier four rotations and each batch of three unrelated deletion requests. Two protected facts per rotation, three forms each. Shared router only. No weight erasure claimed. Compare branch.txt. Original retraining changed all 24 protected score vectors, three decisions and caused one new abstention. Independent wording-family votes added to the mutable classifier kept 24/24 protected choices correct while all 24 score vectors still changed. Repeated access and cross-context promotion with cue-based branch votes changed one decision and all scores. A strict regression gate alone vetoed all four batches. Scoping abstention to just a normalized exact key maintained all vectors and accepted all requests but preserved three existing routing errors.

In sensitivity.py the combined policy freezes base weights and family evidence, adds abstentions only for registered forms of the requested fact, and checks all protected score vectors before committing each event. All 12 deletes committed, all 24 protected routes correct and unchanged. All six registered forms per removed fact abstained. Critical failure: 0/12 near and 0/12 direct unregistered forms abstained. This protects access to other memories but does not reliably suppress unseen paraphrases. It is a routing simulation and retains source evidence. No secure deletion, model erasure or live deployment.

### Bounded indexing

The model uses synthetic training contexts as proxies for independent paths. One vote per wording family and brick, only for a sufficiently distinctive match. That confidence variant is separate from the branching experiment. The latter creates a fact endpoint after several events from at least two contexts with multiple cues, or an explicit significance flag. Repeated identical context alone did not promote in the stress test. Incoming links are organized by cue and split on overflow. The limit governs local links, not a global cap on the number of cues. The initial branch.py keeps uncapped staging metadata. sensitivity.py also caps stored cue links. No biological interpretation.

Widths 4, 8, 12, 16, 24, thresholds 2, 3, 5, 7. With six exposures, thresholds 2 through 5 gave identical final route counts, 13/24 at width 4 and 14/24 at the other widths. Seven promoted nothing and left 13/24. No evidence that twelve is special. The 4096-ID synthetic collision test verified bounded fan-out and full lookup. Depth ranged from two to five. A broad cue still enumerates all 4096 candidates when voting. Local width alone does not bound total retrieval work. Next compare selective intersection of narrow cues before broad traversal, and test independent-context counts on varied access frequencies. Check false positives before expanding deletion beyond registered keys.

### Reproduce in a disposable copy

H:\Sol LAB\PDA\Lucy-Rehearsal-R7. Python 3.10, NumPy 1.26.4, PyTorch 2.5.1 CPU, PowerShell 7. Files in models/ include prior checkpoints. Use the shipped models to score or regenerate expanded states. Commands overwrite test artifacts.

~~~powershell
$env:CUDA_VISIBLE_DEVICES=''
$env:OMP_NUM_THREADS='1'
$env:MKL_NUM_THREADS='1'
foreach ($e in 'gdn','mamba') {
    python -B -u expand.py $e > "$e.jsonl"
    foreach ($stage in 'first','restart') {
        python -B -u eval7.py $e $stage > "$e-$stage.jsonl"
    }
}
python -B branch.py
python -B sensitivity.py
python -B compare.py
~~~

Review the complete failures in the JSONL files. Compare the original versions of the protected and deleted probes separately. This fork does not change any deployed model. Leave unused to revert.
