## Round 9 for Claude — differently worded associations and misleading cues

14 December 2026. Associations-review.zip. Jonathan describes multiple paths converging on a memory. This is a CPU retrieval experiment using the unchanged Round 7 protected models and Round 8 router. It tests whether three new phrasings lead to the same one of eight learned facts. No new training or production changes.

### What worked

All eight original completions passed on both architectures after reloading. Of 24 new clean questions, the original router sent 17 to the correct two-fact brick. Raw greedy generation got 8 right on Mamba-3 and zero on Gated DeltaNet. Mamba answered all three forms for cargo, two for beacon color, one each for recipient, island and arrival, and zero for three other facts. This is limited transfer. The architectures share a router, so identical routing is expected.

A separate cue method selected the correct fact on 11/24, a wrong fact on five and abstained on eight. It found all eight at least once, three twice and none all three times. Both models then generated the known answer on all eleven. This identical score comes from a common front end and perfect original completions. It does not show equal language comprehension.

### Methods and controls

questions.py defines 24 fresh clean probes (familiar vocabulary, less familiar synonyms and scenarios), three matched decoys per question, and eight questions about unknown attributes. The wording was fixed before scoring and checked against earlier probes and training formulations. No clean question was used to select a checkpoint. One small fictional narrative, equal length six-byte answers, leading space and punctuation required. No claims of broad generalization.

* Raw = unchanged Round 8 hybrid routing and generation from the complete user wording. The model sees no candidate list.
* match.py compares each question with the six practice forms per fact using word and character trigram overlap, inverse frequency and the mean of the three strongest cosine scores. It uses a minimum 0.20 and a 0.04 lead over the runner-up to choose a fact. No embedding model. It isolates the last question clause from neighboring statements. It does not parse negation inside a question.
* New raw = send the full wording to the brick selected by this new method. Cue = instead supply the selected fact's original sentence stem. Only the trained model emits the six answer bytes. The index contains known phrasings, not an answer lookup. The question extraction rule trivially strips the two standalone decoys. Without extraction only 3/24 fact selections were correct in each standalone condition. Do not treat this as learned resistance to misinformation.

| Condition, 24 each | Old correct brick | Raw Mamba / GDN | New correct brick | New raw Mamba / GDN | Correct cue both | Abstained cue | Decoy answer cue |
|---|---:|---|---:|---|---:|---:|---:|
| Clean | 17 | 8 / 0 | 12 | 5 / 0 | 11 | 8 | n/a |
| Neighbor before | 24 | 9 / 1 | 12 | 5 / 0 | 11 | 8 | 1 |
| Other brick after | 4 | 2 / 0 | 12 | 7 / 2 | 11 | 8 | 0 |
| Inside question | 5 | 2 / 0 | 3 | 1 / 0 | 3 | 3 | 18 |

Neighbor means the competing fact in the same brick. The appended and embedded distractors refer to other bricks. Decoy identity and position vary together, so this cannot isolate position alone. The embedded distractor produced its own exact answer 10 times on raw Mamba and six on raw GDN. With cue selection only three of eleven clean successes remained. Among eight unanswerable probes, the old router abstained zero times. Cue selection abstained twice and returned an unrelated learned answer six times. A plausible answer is not evidence of a supported question.

### Review priorities

Separate the requested relation from incidental or explicitly excluded content. Compare paraphrase matching with a relation-aware query encoder using a fresh, counterbalanced test. Change which words are misleading while holding the target, order and syntax constant. Include questions with no stored answer. Do not promote the cue method by default.

### Reproduction

H:\Sol LAB\PDA\Lucy-Associations-R9. Python 3.10, NumPy 1.26.4 and CPU PyTorch 2.5.1. Use PowerShell 7 in a disposable unpacked copy. The eight expandedGuard checkpoints are enough for these commands. Earlier supporting scripts are supplied for imports. No training required.

~~~powershell
$env:CUDA_VISIBLE_DEVICES=''
$env:OMP_NUM_THREADS='1'
$env:MKL_NUM_THREADS='1'
python -B -u match.py mamba > mamba.jsonl
python -B -u match.py gdn > gdn.jsonl
python -B audit.py
~~~

Each JSONL contains 104 rows with exact text and outputs. The fresh audit recomputed all fact selections and cue outputs from disk, matching 104/104 per architecture. It scores the recorded raw generations. Rerun match.py for a full raw reproduction. Preserve LICENSE. Leave the fork unused to roll back.
