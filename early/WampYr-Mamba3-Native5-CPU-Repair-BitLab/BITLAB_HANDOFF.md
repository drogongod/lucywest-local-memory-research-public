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

