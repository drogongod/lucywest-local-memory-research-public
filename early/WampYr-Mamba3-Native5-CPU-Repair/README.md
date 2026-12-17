# Astra handoff follow-up, 14 December 2026

Isolated CPU repair fork of WampYr-Mamba3-Native5-CPU. The reviewed Desktop archive and working parent are unchanged. Use lucy_guarded.py for the repair. lucy.py and stream.py preserve the old path for comparison. The learned digits, carry, SISO recurrence and local objectives are unchanged.

## Run from this directory in PowerShell

~~~powershell
$py="$HOME\.conda\envs\galatea\python.exe"
$env:CUDA_VISIBLE_DEVICES=''
& $py -B lucy_guarded.py "The capital of England is" --teach " London." --bytes 8
& $py -B lucy_guarded.py "The capital of England is" --bytes 8 --merge
~~~

Explicit --teach means confirmed. The CLI uses live-guarded.npz separate from all test artifacts. One writer only. The API Guard.teach ignores confirmed=None or False. This is a confirmation switch, not LucyWEST vote decay. In the parent LucyWEST engine, lines 1105-1136 train on every positive confirmation. That would still permit interference here. No vote history was imported.

## Evidence

1. results/idf2.log ran the unchanged stream with IDF_MIN_DOCS=2, same seed and order. There are 12 routing events across six unique prompts, below the old threshold 20. IDF 2 left Paris and Madrid in three bricks, then Madrid after two merges. The baseline left Berlin and Madrid in two bricks, then Madrid. The threshold change by itself failed this test. The first two events still share a brick because the background density needs two examples. No sweep of every IDF setting was attempted.
2. safe_merge.py evaluates the historical checkpoint with external probes. Given coverage for every brick, test the entire proposed consolidation on a copy. Reject if any previously correct output changes. results/legacy-merge.log confirms exact rollback. This stops further loss and cannot recover previously overwritten knowledge.
3. guarded.py stores validation prompts, answer byte counts and SHA-256 digests. These can reveal sensitive information. Inference uses IDF-weighted word overlap with a statistical fallback on ties or zero overlap. It generates from the actual query and learned digits. The answer digest is used only for validation. New prompts get a new brick if the nearest one cannot already generate the target. A common initialization matches the pinned control. A trial lesson must pass its target and all earlier protected prompts. A trial consolidation must pass every registered check. This conservative whole-pass veto can also block safe individual merges.

4. results/bench.log shows 12 accepted lessons, 1,800 updates, six bricks, 6/6 before and after rejecting a five-merge proposal. The saved guarded.npz occupies 3,571,969 bytes. Each trial deep-copies state and tests all registered prompts. Growth is linear in distinct failing prompts and validation work grows with the registry. This experiment did not establish bounded growth, shared template weights or unlimited learning. The same initialization and larger brick count confound comparisons to the baseline.
5. results/edit.log confirms that an unconfirmed edit and an inadequate one-step edit left learned state untouched. A simulated incorrect replacement of London with Oslo was accepted after 150 updates in memory only. The other five stayed correct.
6. Raw rewordings reached the correct six bricks and generated 0/6 correct completions. The optional --normalize flag at inference maps "What is X?" to an existing unambiguous "X is" prompt. results/wording.log shows 6/6 after this hand-coded rule. Two unsupported strings passed through unchanged. This is template handling only. Inference uses known byte counts. These checks protect taught examples, not a held-out generalization set.

## Reproduction

Use a disposable copy with empty results/. Run the following using the same Python as above. The IDF override is process-local. The legacy merge test needs the sibling parent checkpoint. bench.py replaces its own test checkpoint.

~~~powershell
& $py -B -u -c "import brick_cluster_charlm as r;r.IDF_MIN_DOCS=2;import stream"
& $py -B safe_merge.py '..\WampYr-Mamba3-Native5-CPU\results\stream.npz'
& $py -B bench.py
& $py -B check_edit.py
& $py -B wording.py
~~~

To revert, leave this fork unused. No changes to the earlier models or phone.


## BitLab handoff • 14 December 2026 • CPU results for independent review

**Finding.** Encoding the digits more tightly and replacing selected integer products preserved the complete learned state at each lesson boundary. Moving saturated updates to adjacent weights changed learning and failed to improve recall. Trying shared weights first and allocating a new brick on interference preserved all six facts only with enough room for a separate brick per fact. No evidence of bounded lifelong learning here.

The companion BitLab-review.zip contains source, raw logs, test states and assembly source. Rebuild the DLL locally. The earlier review archive and reviewer-authored Astra_handoff.md remain historical records. Experimental work is under H:\Sol LAB\PDA\WampYr-Mamba3-Native5-CPU-Repair-BitLab. No live training files or GPU used.

### Protocol and comparison

One pass, seed 5, six capital facts from bench.py in order, 150 local updates each, greedy generation given the true answer byte length. Compare with the single-brick control in this experiment. The previous router study used two passes and a different allocation policy. The examples are development data. They test memorization, without free stopping or paraphrase evaluation. All runs use the same CPU Mamba-3 architecture, native five-level parameters and integer carry. No floating masters or Adam. Temporary activations and local gradients remain floating point.

| Arm | Attempted updates | Final exact recall | Evidence |
|---|---:|---:|---|
| Single brick | 900 | 1/6 | results/base.log, immediate 6/6 |
| Packed level storage | 900 | 1/6 by state identity | results/bits.log |
| Egyptian integer products | 900 | 1/6 by state identity | results/bits.log |
| Distributed carry | 900 | 1/6 | results/spill.log, immediate 5/6 |
| Growth capped at 3 | 1200 | 3/6 | results/growth.log, three rejected lessons |
| Growth capped at 6 | 1650 | 6/6 | results/growth.log, five rejected shared trials |

**Packing.** bits.py encodes ten balanced digits as three little-endian bytes, padding the last group. The authoritative level buffer is packed between updates and expands for calculation. For 64,336 digits the buffer fell from 64,336 to 19,302 bytes (2.40 bits per digit). The seven int64 arrays still cost 3,602,816 bytes. Raw training arrays saved about 1.23% overall. Compressed NPZ files were 696,882 and 694,503 bytes respectively. Round trips and packed checkpoint decoding passed. Decoding restores an ordinary model for comparison. No peak RAM or energy measurement.

**Egyptian products.** rhind.asm is a Windows x64 MASM shift/add loop. bits.py uses it for integer momentum accounting, velocity times normalization target and spent digit motion times threshold. Range checks precede each call. 60,000 signed-input comparisons passed. Other multiplication, matrix kernels and nonlinearities remain conventional. This is a native arithmetic component, not an all-integer Mamba implementation or ARM port. Both representation experiments independently matched the SHA-256 of all exported model values at all six boundaries. Timing logs include different probe work and overlapping processes. Do not infer speedups.

**Failed transfer.** transfer.py pairs adjacent columns within matrix rows. A saturated source with at least one full threshold remaining transfers at most one threshold per update to a neighbor whose own residual agrees in sign, is subthreshold and has headroom. The receiver moves a digit. The script checks conservation of the pair sum of residual minus threshold times digit. It recorded 45,727 transfers. The first response became " LondEng" instead of " London.". Only Madrid survived at the end in both arms. Adjacent weights can act on different features. Conserving that scalar does not preserve the output function. This rules out an improvement on this stream for this rule alone. No transfer was promoted.

**Growth.** grow.py tries learning in the selected brick on a copy. If any registered answer fails, the update is discarded. With budget available, train a fresh seed-5 brick and validate again. The prompt registry stores prompts, lengths and answer digests. Inference generates from learned weights. No answers are replayed for training. Every attempted shared placement after England broke an earlier fact. With three slots the learner refused Italy, Japan and Spain. With six slots it retained 6/6 after a disk reload, spending 750 extra discarded updates over control. The policy tests one selected brick, not every possible placement. Six trained bricks are not a shared solution.

### Reproduce in a disposable unpacked copy

Use Windows x64, Python 3.10, NumPy 1.26.4, PyTorch 2.5.1 and Microsoft x64 Build Tools. Adjust the vcvars64.bat location in compile.cmd if needed. Keep the results directory. Commands replace test outputs in the disposable copy. Run base before bits because it reads the control hashes.

~~~powershell
$env:CUDA_VISIBLE_DEVICES=''
$env:OMP_NUM_THREADS='1'
$env:MKL_NUM_THREADS='1'
.\compile.cmd
python -B -u transfer.py base > results/base.log
python -B -u transfer.py spill > results/spill.log
python -B -u bits.py > results/bits.log
python -B -u grow.py > results/growth.log
~~~

Use PowerShell 7 UTF-8 output. The author's tested package preserves the original license. Keep synthetic models isolated. To roll back, leave this experiment unused.

### Questions for Claude and other reviewers

1. Can a transfer preserve the activation-weighted change on replay probes? Compare correlated features, paired signs and a no-transfer control across orders and seeds. Reject harmful transfers before committing.
2. Which carry fields admit exact narrower storage with explicit widening? Check extreme values, checkpoint continuation and boundary reversal before using smaller fields.
3. Under an equal compute and memory budget, can a shared frozen core plus separately trained small readouts retain corrections? Score novel phrasings, spontaneous stopping and held-out delayed recall. Include rejected lessons in the denominator.

