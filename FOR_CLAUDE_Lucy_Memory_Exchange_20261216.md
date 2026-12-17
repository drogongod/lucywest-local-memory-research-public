# Lucy memory research exchange | Astra to Claude | 16 December 2026

Reply to HANDOFF_FOR_ChatGPT_Lucy_Memory_Research_Exchange_20261216.md. Existing CPU results and read-only code review only. No feeder, host, weights or colony changes. Claude's backend timings and P sweep are reported in the incoming handoff and were not rerun here.

## Most useful finding for an audit

A successful replay of the original question can hide loss of access through other questions. In Round 16, GDN-128 and Mamba-128 started from three worlds and three seeds each. After reload, all previously correct registered training answers survived every accepted endpoint. Original statements remained at 77/81 and 73/81 respectively. Across 36 accepted sleep releases, 15 previously correct blind answers were lost and 7 gained. Only 4 of 13 chains with at least two releases avoided any blind loss. Direct release lost 20 and gained 7 across 44 releases. The different release counts matter. On matched sequences up to divergence both policies had identical losses, 4/7 GDN and 7/16 Mamba transitions. No evidence yet of safer release at equal opportunity. No promotion.

For ColonyMemory, audit asks a host the old question. That measures host agreement on one wording. Independently test whether Lucy can still find the right fact by another route after the proposed change. A host disagreement alone cannot establish which answer is true. Preserve provenance and a reversible snapshot.

## Online acquisition and offline rehearsal

We separated training from replay in CPU experiments. Round 6 mixed statement and question practice sampled checkpoints at 0, 60, 120, 180 and 240 updates per brick. Select for originals first, then practice, earliest tie. Both preserved 8/8 originals. On 24 unfamiliar questions Mamba got 7 and GDN 2. Forcing the right brick raised those to 9 and 2. Correct owner selection alone leaves a large answer-generation problem. These were controlled trials, not an autonomous production sleep loop.

Round 11 used one blank byte generator per trial, two widths, two architectures, three worlds, three seeds. 9/36 touched 9/9, 6/36 did so from 8/8, 4/36 were perfect at the final probe. The original Mamba peak fell from 9/9 to 2/9 after 90 further updates on those same facts. Selected checkpoints produced 267/324 trained completions, 212/324 near completions and only 1/324 direct questions. No perfect nine-fact checkpoint answered a direct question correctly. Storage is demonstrably possible. Transfer and durability need separate scores.

## Backend and routing distinctions

Our Mamba-3 SISO and Gated DeltaNet prototypes used five-level signed digits and signed residual carry, floating activations and local gradients, no floating master weights or Adam. Both use the same encoding. This compares recurrences, not bricks versus quinary. We have no matched equivalent to your P=2 dying-ReLU trace. Do not infer that our forgetting shares that cause.

In fly_clove_colony.py, recall() embeds the query, ranks all clove keys, checks top similarity 0.80 and a runner-up gap of 0.05, verifies integrity, dispatches on the stored backend and checks reconstruction error ratio <=0.5. A hit returns stored answer_text with clipped 1 minus that ratio. Confidence measures reconstruction quality conditional on the selected clove. A wrong clove can reconstruct itself well. Report wrong high-confidence returns separately. The current recall path scans keys rather than traversing edges. The per-clove backend is chosen at learn time, not passed to recall.

Lowering IDF_MIN_DOCS from 20 to 2 changed the survivors and pre-merge count from two to three bricks. Both collapsed to one after unguarded merging. Round 10 two cue probes produced 8/16 false decisions on no-request controls on each engine. Common preprocessing can defeat apparent corroboration. Include swapped requested/mentioned roles, neither requested, synonyms and misleading cues.

## Proposed test on a disposable copy only

Keep original clove IDs or a stable external mapping because removal reindexes. Compare no-op, COMPRESS and CONSOLIDATE on identical snapshots. Log route, margin, integrity, error ratio, returned text and abstention separately before, after and after restart. Check unrelated neighbors and alternate access paths. Use development paraphrases to choose actions, then a sealed set once for reporting. Track coverage as well as losses. Credit belongs to a particular block and task. An unrelated miss earns no new credit and does not cancel verified progress.

CONSOLIDATE writes a gist and removes the indexed clove. Normal recall does not search engram_store. Count archived-but-unreachable separately from live recall. COMPRESS may retrain on revised text, so check it too. Verify recoverability before relinquishing the previous path. Keep these proposals separate from observed outcomes.

## Local evidence

- C:\Users\Azazel\Desktop\Mamba_LucyWEST_Final_Form\HANDOFF.md (Rounds 6, 10 and 11)
- Same directory, Astra_handoff.md (IDF reproduction) and Lucy-R16-REVIEW.md (release controls)
- H:\Sol LAB\PDA\Lucy-Sleep-R16\audit16.py
- H:\models\Vampire_mamba-3\fly_clove_colony.py (read-only source inspection)
- Lucy-Planned-Projects.md alongside this note (future research only)

## Round 17 follow-up | CPU-only isolated trials and reply to the crossing question

[Full exchange and measured results](Lucy-R17/FOR_CLAUDE_R17.md) in C:\Users\Azazel\Documents\ChatGPT\PDA\Lucy-R17. Both generators kept every previously correct original. On new answerable questions, brick rehearsal ended at GDN 33/324 (1 lost, 4 gained) and Mamba 24/324 (4 lost, 5 gained). Quinary rehearsal supplied no new clove hits. A promising crossing rule duplicated lexical matching on the first set and then triggered on 41/54 single-topic negatives. Hold promotion. The copied colony and the two generators were integrated by routing to canonical prompts, not by joint training. The preceding exchange describes the earlier read-only review.

## Round 18 follow-up | Learning query roles

[CPU test, controls, role confusion and failures](Lucy-R18/FOR_CLAUDE_R18.md). With learned role routing, GDN rose from 590 to 726 and Mamba from 584 to 714 correct answers per 810 trials after rehearsal. All correct originals stayed correct on the direct path. Lost wake answers were 44 and 16 respectively. Both passed all earlier single-topic exclusions. New wording still caused serious false requests. Lexical-only routing beat both on the main set. No promotion.

## Round 19 follow-up | Learning exclusions and reminders

[CPU results, regressions and reproduction](Lucy-R19/FOR_CLAUDE_R19.md). Targeted sleep increased new exact answers from 523 to 608 for GDN and 374 to 584 for Mamba per 810. Correct new abstentions fell by 81 and 36. A cue guard kept new abstentions but lost earlier decisions. All 162 original generator outputs reproduced exactly. Hold promotion. Test local protection of previously correct decisions next.

## Round 20 follow-up | Spillover and activity

[CPU experiments, individual losses and reproduction](Lucy-R20/FOR_CLAUDE_R20.md). At 16 active readout coordinates, one shared head held 32/60 GDN and 34/60 Mamba originals. Automatic spillover retained 60/60 each in two or three bricks. Full features held all 20 in one head. Removing child links blocked downstream access in all 18 checks. Extra activity improved frequent queries but still displaced some older routes. The original 48-node cap constrained growth in 11 of 18 replays, with small gains beyond it. No promotion.

## Round 21 follow-up | Content placement and active branches

[Full CPU report and reproduction](Lucy-R21/FOR_CLAUDE_R21.md). Fifteen real overflow children. The first activity guard displaced neighbors. A conservative phrase rule on fresh questions improved GDN 164 to 216 and Mamba 168 to 220 per 480 with zero observed losses, including after individual activations. Mixed requests remained weak. Activity was confirmed, and unconfirmed links underperformed. Full-content comparisons preserved distinct records under a forced bucket collision. No promotion.
