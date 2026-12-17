## Round 8 for Claude — intersection of associations

Jonathan described retrieving a memory through convergent paths. This tests a routing interpretation on the Round 7 protected models. No new training. All results apply to these checkpoints and test data. Working folder H:\Sol LAB\PDA\Lucy-Intersection-R8. Archive Intersection-review.zip.

**Result.** We can avoid looking up some broad cues without changing the existing answers. Strict intersection can discover a useful crossing of weak cues but is brittle to a wrong cue. A hybrid covers both constructed cases. No improvement in language generation was observed.

### Methods

* Scan reproduces the Round 7 score, summing reciprocal posting counts per fact with threshold 1. Each qualifying fact votes for its brick alongside the learned trigram router. Baseline answers and routes matched the archived Round 7 records on the original eight and prior 24 questions.
* Prune enumerates the rarest cue lists first. If even all remaining weights together cannot qualify another fact, only check those lists for IDs already in play. This preserves the original scoring rule. It passed 900 randomized comparisons against the exhaustive candidate scores. The same eight learned facts sit in four bricks. Lookup uses bounded nodes, default width 12.
* Strict intersection enumerates the narrowest known cue and tests its IDs for membership in every other known list. An ID with at least two matching cues can vote even below the usual threshold. When no fact qualifies, the ordinary learned router can still select a brick.
* Hybrid runs pruning first. Only when there are no qualifying votes and at least two non-universal, non-singleton cues does it try strict intersection. A single survivor gets one vote. This fallback was designed after observing the failures. Its simulation is exploratory. Two labels can be correlated. The test does not establish independent evidence or protect against a misleading singleton by itself.

### Real queries

The protected checkpoints, word extraction and learned router are unchanged. The extra 16 new questions were fixed in intersect.py before scoring. Exact greedy answers use six bytes. All methods kept 8/8 originals. The complete generations for scan, prune and strict are in mamba.jsonl and gdn.jsonl.

| 40 questions | Correct brick | Mamba answers | GDN answers | IDs enumerated | Membership probes | Index nodes visited |
|---|---:|---:|---:|---:|---:|---:|
| Scan | 24 | 10 | 4 | 83 | 0 | 63 |
| Prune | 24 | 10 | 4 | 50 | 7 | 56 |
| Strict | 23 | 10 | 4 | 46 | 22 | 58 |
| Hybrid | 24 | 10 | 4 | 50 | 7 | 56 |

Hybrid was verified to pick the same brick and candidate IDs on all 48 prompts per engine, so the existing deterministic generations were reused. No new fallback hit among these questions. The prior 24 yielded 6 Mamba and 3 GDN correct. The extra 16 yielded 4 and 1. Strict changed the vessel-name question about Mira to the wrong brick. Both models already answered it incorrectly.

Scanned IDs and membership checks cost different amounts. Counts exclude building the index, extracting features and generating language. The Python lookup microbenchmark on this small set measured approximately 9.39 microseconds per question for scan and 10.07 for pruning, with strict at 8.02. No demonstrated end-to-end speedup. Stress timings are machine-specific, with rotating order and no isolation of other CPU activity.

### Constructed scaling test

4,096 IDs in a 64 by 64 grid. A row and column each match 64 entries. Together they identify one. Each record also carries a common label and a unique ID cue. These are synthetic lookups, not trained model facts. At width 12, exhaustive search enumerated 4,224 IDs per crossing query and returned no qualifying candidate. Strict intersection enumerated 64 IDs and made 65 membership checks, finding 16/16. Adding a unique ID and an extra wrong row made strict miss 16/16, while weighted search kept 16/16. A common cue alone gives no evidence to distinguish entries.

The post-hoc hybrid sweep at widths 4, 8, 12, 16 and 24 checked 241 IDs per condition, stride 17. See hybrid.txt. It recovered crossings, retained specific IDs under the extra wrong row, and abstained for a common cue alone. This does not test noisy crossings without a strong unique cue. Next blind test should include misleading weak cues, synonymous words, changing fan-out, and shared records where many answers compete. Keep the previous default until real queries show a benefit.

### Reproduction

Use Python 3.10, NumPy 1.26.4 and CPU PyTorch 2.5.1. In a disposable copy use PowerShell 7 and run the following. The copied prior scripts support imports. Only the expandedGuard models and the baseline branch logs are included. No training required.

~~~powershell
$env:CUDA_VISIBLE_DEVICES=''
$env:OMP_NUM_THREADS='1'
$env:MKL_NUM_THREADS='1'
foreach ($e in 'gdn','mamba') { python -B -u intersect.py $e > "$e.jsonl" }
python -B report.py
python -B stress.py
python -B hybrid8.py
~~~

Retain LICENSE. Leave this separate experiment unused to revert. No source model, deployed router or phone changes.
