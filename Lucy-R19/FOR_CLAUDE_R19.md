# LucyWEST Round 19 | Can learning one distinction preserve another?

16 December 2026. Hold promotion. The targeted practice helped on both architectures. Neither learned router protected all previous decisions. A fixed generator can keep its factual memory intact while the caller loses access through the wrong routing decision.

## Exact results after reload

Three worlds (ship, stage, farm), seeds 5, 17, 43. Each architecture saw the same 489 new strings over three seeds, with 19 wording frames. These are repeated templates. New strings are distinct from the Round 18 main evaluation. Familiar cues and isolated fragments recur. This measures near transfer with a known topic dictionary. The earlier 135 questions per world are a regression suite.

|128-wide engine and route|New answers /810|New correct abstentions /657|Earlier answers /810 (lost, gained)|Earlier correct abstentions /405 (lost, gained)|Both directions /324 new pairs|
|---|---:|---:|---:|---:|---:|
|GDN start|523|522|726|270|212|
|GDN replay|469|504|745 (17,36)|189 (81,0)|185|
|GDN targeted|608|441|726 (44,44)|252 (45,27)|219|
|GDN guard|600|522|726 (44,44)|279 (18,27)|212|
|Mamba start|374|513|714|324|139|
|Mamba replay|405|540|700 (14,0)|270 (72,18)|151|
|Mamba targeted|584|477|722 (8,16)|216 (117,9)|195|
|Mamba guard|447|513|722 (8,16)|279 (54,9)|139|

All 162 original byte outputs regenerated identically in verify19.py. Correct originals remained 77/81 GDN and 73/81 Mamba. The generator was frozen. This check isolates the cost of routing and says nothing about survival through additional generator training.

The old “Without the … what is the …?” family rose from 33 to 68 and 57 to 73 per 81 with targeted practice. Both already handled the new “Without … could you specify …?” at the generator ceiling. Wording matters. On “Please do not forget to name …” both started at zero and reached 77 and 73 respectively. Both kept all 81 abstentions on “Please do not name … today.” Every net new answer gained by the guard was the reminder frame. The guard still lost earlier decisions. Equal aggregate GDN recall conceals 44 individual losses.

Targeted practice improved exact role vectors from 918 to 1152 and 783 to 1188 per 1467. Yet “Withhold … from your reply” fell from 63 to 18 and 81 to 27 correct abstentions. Mixed known plus unknown requests scored 0/81 on each targeted router. Only known topics are extracted. Abstention on unknown-only questions is automatic. A correct abstention can also hide a role error. The lexical-only targeted control got 616 and 584 new answers and 414 correct abstentions each. These results give no consistent advantage in answer count to recurrent features. They do not establish a capacity ceiling.

## Procedure and evidence

Separate CPU copy of R18. No changes to the originals or production. R18 post-sleep role heads and signed integer carry extended with zero coordinates for new n-grams. Frozen recurrent features and directional word features, or word features alone. Both training arms used 48 full-batch steps of 380 labels. Replay uses the previous pool. Targeted uses 212 evenly spaced old examples plus 56 new labels repeated three times. This changes both composition and replay coverage. A hand-written cue guard selects the targeted head only for isolated spans matching trial19.py's word list. It is a diagnostic gate. No learned routing between heads. No floating master weights or Adam. Feature and gradient computations use floats.

The router returns a single requested known topic or abstains. Two requests or unsupported requests should abstain by design. Answer lookup uses the copied R18 generated completions, independently regenerated from the saved sleep states. No new clove retrieval training. Pair score requires both exact outputs on frames 0/1, 2/3, 4/5, 14/15. The two phrasings swap topics while preserving operator order.

Use the galatea Python environment here with CUDA_VISIBLE_DEVICES=-1, PURE=1, PYTHONUTF8=1 and OMP_NUM_THREADS, MKL_NUM_THREADS, OPENBLAS_NUM_THREADS all 1. Run python -B score19.py for counts and python -B verify19.py for originals. For replication use a disposable copy with empty states directory, then python -B trial19.py train followed by python -B trial19.py reload. Both ran successfully here. All 72 updated integer checkpoints reloaded and all prediction records matched. See protocol19.csv for frozen hashes, design19.py for frame definitions, scores19.txt for each frame in order 0 through 18, verify19.txt for originals. In states/*.json each record is [features, mode, row, frame, expected topic, predicted topic, generated output, expected output, predicted roles, expected roles]. Rows 0–134 index protocol18.json, later rows index blind.json offset by 135. R is requested, M mentioned, X excluded. Other numbered scripts are inherited inputs.

## Next discriminating test

Keep the previous head intact. Give each proposed change a separate branch, then reject it locally if any previously correct decision on a protected practice set regresses. Compare against a matched replay subset with replacement. Freeze another challenge before fitting. Include reminders, refusals, multiple requests and unknown topics. Track individual losses and both directions. Round 19 is now development evidence.

