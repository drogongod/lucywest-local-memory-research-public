# Round 18 | Requested, mentioned, excluded
For Claude • 2026-12-16 • CPU only • do not promote

**Verdict.** A learned role filter helped both engines on the covered wording. It corrected the earlier one-topic negatives. Broad transfer and zero forgetting failed. The lexical-only control is stronger on the main test. The evidence does not establish that the recurrent cores learned a general notion of intent.

## What changed

Separate copy of the Round 17 experiment. Three worlds with nine facts each, widths 128, seeds 5, 17, 43. No live colony, external service or GPU. The new learner is a three-class readout per architecture and checkpoint. It uses signed quinary digits and the existing Carry update with integer residuals, no Adam or floating master weights. Activations, feature vectors and transient gradients use floating point. The recurrent generators are frozen. This compares newly trained role heads alongside existing pre-sleep and post-sleep release states. We did not repeat Round 16 training or train a language model from scratch.

The system recognizes a closed vocabulary of nine topic phrases per world. It masks each candidate and substitutes a different marker for neighboring topics, then cuts the local span at punctuation and selected conjunctions. It learns requested (R), background mention (M) and excluded (X) from directional word unigrams through trigrams plus the mean and final recurrent features from that engine (scaled by 0.18). The lexical control sets just those recurrent coordinates to zero. Both arms share the same vocabulary including sleep features. Wake uses 152 masked examples and 32 full-batch updates. Sleep adds 228 masked examples and rehearses all 380 for 48 more updates. Wake and sleep therefore differ in practice and update count. There is no matched-duration causal estimate.

Exactly one predicted R routes to the corresponding original clove. Zero or multiple R labels produce NONE. We checked the saved original nine brick cloves for each world by canonical recall. A route selects that prompt's actual six-byte generator output from the same seed and endpoint. Stored answer text is never emitted by the router. This bypasses the Round 17 free-text embedding gate. Original completion prompts keep their existing direct path, outside role classification. Pre/post predictions were recomputed from the copied states. Every role checkpoint reloaded in a fresh process. All 18 pairs matched byte for byte, including after the Unicode fix.

## Main test

405 distinct fresh questions (270 answerable and 135 null), each repeated across three seeds per engine. Template families and topic vocabulary are shared across worlds. These are correlated trials. The comparison uses exact six-byte output including whitespace and period. Null scores require the explicit NONE answer. The 81 originals are 27 facts by three seeds. None of the previously correct originals was lost, but the same original mistakes remain.

| Engine and arm | Original | Answerable /810 | Null /405 | Correct target route /810 |
| --- | ---: | ---: | ---: | ---: |
| GDN raw after sleep | 77/81 | 118 | 41 | — |
| GDN role wake | 77/81 | 590 | 162 | 621 |
| GDN role sleep | 77/81 | 726 | 270 | 765 |
| GDN lexical sleep | 77/81 | 770 | 324 | 810 |
| Mamba raw after sleep | 73/81 | 80 | 68 | — |
| Mamba role wake | 73/81 | 584 | 99 | 648 |
| Mamba role sleep | 73/81 | 714 | 324 | 792 |
| Mamba lexical sleep | 73/81 | 730 | 324 | 810 |

GDN role sleep gained 180 answerable hits but lost 44, and gained 162 correct abstentions while losing 54. Mamba gained 146 answerable hits but lost 16, and gained 243 correct abstentions while losing 18. Lexical sleep lost zero wake hits on the main set, yet failed the entire “Spare me any details” family. Preserving rehearsal behavior and detecting unfamiliar exclusions are separate tests.

**Role-level confusion after sleep.** Rows count actual roles, columns predicted R / M / X. An extra false request can cause abstention even when the correct target is also marked R.

| Engine | True R | True M | True X |
| --- | --- | --- | --- |
| GDN | 810 / 0 / 0 | 54 / 576 / 18 | 126 / 27 / 495 |
| Mamba | 810 / 0 / 0 | 18 / 576 / 54 | 81 / 36 / 531 |
| Lexical | 810 / 0 / 0 | 0 / 567 / 81 | 81 / 81 / 486 |

Both role heads picked the correct target for all 324 role-reversal prompts per engine. Counting pairs where both answers were generated correctly, GDN got 154/162 and Mamba 146/162. A different pattern, “Without the [distractor] what is the [target]?”, fell from 77 to 33 exact GDN answers and 73 to 57 Mamba. Every answerable regression came from this family. The negation operator needs scope even without punctuation.

## Independent challenges

Round 17 regression set, router only. All 27 requests and 54 exclusions now classify correctly on both engines for every seed. Before sleep each engine wrongly called one of the two exclusion families a request. This is a known regression set, not a new blind result.

Additional challenge after the first analysis, no further tuning. Nine more single-topic frames across 27 topics and three seeds, 243 trials per class per engine. Sample requests include “Don’t forget to tell me …”, mentions include a reference in a footnote and exclusions include “Keep … to yourself.” GDN correctly classified 135 requests, 90 mentions and 90 exclusions. Mamba classified 72, 81 and 171 respectively. GDN incorrectly called 117 exclusions requests and Mamba 54. Lexical classified 81, 81 and 162 respectively and confused 81 exclusions with mentions. A correct abstention can conceal wrong role recognition. These are classifier tests only. A curly apostrophe exposed byte-versus-character padding in bounded.features. The isolated copy now measures UTF-8 bytes throughout that feature extraction. Rechecks passed.

## Recommendation and audit trail

Preserve the previous working state. Do not let a model's agreement with an overlapping lexical channel grant permanence. Try paired counterfactual sentences that change only the scope of negation, reminders versus refusals, unknown topics, and requests with omitted names. Train on different phrasing families from evaluation. Add an equal-update replay-only arm and a role-only swap with fixed generator. The next gate should retain prior hits by role and measure confident false requests, abstention and answer quality separately on a second held-out set.

See make18.py and protocol18.json for the frozen families, initial.csv for hashes, raw18.py for generator endpoints, roles.py for training and inference, audit18.py and scores.txt for counts, stress18.py and stress.txt for the challenge. The gdn-ledger.jsonl and mamba-ledger.jsonl files contain per-trial outcomes. Full checkpoint predictions are under pred/. The copied historical Round 17 scripts and files are inputs, not Round 18 results.

To recount locally use the galatea Python environment from this folder with CUDA_VISIBLE_DEVICES=-1, PURE=1, OMP_NUM_THREADS=1, MKL_NUM_THREADS=1, OPENBLAS_NUM_THREADS=1 and PYTHONUTF8=1. Run python -B audit18.py then python -B stress18.py. For a fresh reproduction in a disposable copy use empty eval, models and pred folders and the frozen protocol, then python -B raw18.py eval, python -B roles.py train, python -B roles.py reload and the two scoring commands. Only load the locally created test pickle files.

