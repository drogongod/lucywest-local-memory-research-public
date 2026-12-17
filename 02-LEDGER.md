# 2. Evidence ledger | Rounds 1–21

Use each round's denominator. The worlds, number of active bricks, answer representation, prompt families and training objectives change. These numbers do not form a single accuracy curve. Older results below come from the included reports. The separate restore receipt describes what was rechecked during packaging. A correct restart can reproduce errors perfectly.

## Roots and early experiments

**R1. Local acquisition and destructive consolidation.** WampYr supplied the small recurrent brick, trigram routing and consolidation approach. Native LucyWEST supplied balanced quinary learning and residual accounting. In the six-capital CPU stream, two passes and 1,800 updates yielded successful immediate checks but only 2/6 correct at the end and 1/6 after merge. Preserving router statistics alone did not transfer the absorbed behavior. Isolating a prompt per brick protected recall at a memory cost. See review/HANDOFF.md, review/RESCORE.txt and early/WampYr-Mamba3-Native5-CPU/results.

**R2. BitLab.** Packing groups of quinary digits and checking integer products preserved the tested state. Direct scalar spill into adjacent coordinates failed. Fixed single and scalar spill variants retained 1/6, growth to six isolated owners reached 6/6. Packed storage, arithmetic exactness and continued learning are different tests. Inspect early/WampYr-Mamba3-Native5-CPU-Repair-BitLab and review/math.

**R3. Related knowledge and IDF.** A single 64-wide Mamba brick reached 9/9 related trained completions at step 2,040 and 0/9 direct questions. A later tenth fact did not fit cleanly. R11 showed the peak can collapse even without adding a tenth. In the independent six-capital IDF test, IDF_MIN_DOCS 20 yielded Berlin and Madrid with two bricks. At 2 it yielded Paris and Madrid with three. Both collapsed to Madrid alone after unprotected consolidation. Threshold choice changed routing without solving forgetting. See review/Related-review.zip and early/WampYr-Mamba3-Native5-CPU-Repair-Related.

**R4. Tier semantics.** Both cores handled all eight controlled values per tier using forced orthogonal keys. Positions rotated across policies. This established the event behavior in 01-DESIGN.md. The keys, encoding and write mask were supplied. There was no learned addressing in this trial.

**R5. Learned tiers and neighbors.** Four competing two-fact bricks per architecture. Editing with alternating replay protected neighbors in 4/4 compared with 0/4 for edit only. Some deleted queries still emitted unrelated text and a protected query could falsely abstain. A deletion test must include new phrasings, cold data and every route back to the record. See early/Lucy-Learned-Tiers-CPU.

**R6. Rehearsal.** Statements alone gave 0/24 unfamiliar questions. Mixed practice plus protected selection kept 8/8 originals and gave Mamba 7/24 and GDN 2/24. Forcing the right brick yielded 9 and 2. Generation remained limiting even with an oracle owner.

**R7. Expanded rehearsal.** More forms preserved 8/8 originals, with Mamba 6/24 and GDN 3/24 on fresh questions. Unregistered deleted forms could bypass abstention. The sensitivity test protected known routes. Permanent memory needs different tests from a blacklist of surface forms.

**R8. Crossing.** On the 40-question benchmark, pruning reduced candidate IDs from 83 to 50 while preserving the observed outputs. Both chose the correct brick on 24/40, with answers correct on 10 Mamba and 4 GDN. Grid crossing and the misleading cue tests favor a conditional fallback under those rules. No demonstrated general speedup. See early/Lucy-Intersection-R8 and the crossing reply.

**R9. Words versus roles.** On clean forms raw Mamba scored 8/24, raw GDN 0/24. Cue matching reached 11/24 for each and fell to 3/24 with embedded distractors. Removing adjacent context failed when negation or competition occurred inside the request.

**R10. Contrast and corroboration.** The export has 96 rows across eight facts, 32 same-brick pairs in direct practice. Direct training reduced original recall from 8 to 3 per eight on both. Both-direction reversals reached 1/16 Mamba and 0/16 GDN. Decoy hits rose from 8 to 13 and 8 to 9 per 32. The GDN agreement rule fell from 48/64 under exclusion alone to 32/64. Shared vocabulary and punctuation logic make two correlated probes weak corroboration. See early/Lucy-Corroboration-R10/START_HERE.md, review/lucy-practice-v1.jsonl and review/Lucy-Text-Review.

## Discriminating tests

**R11. Nine-fact replication.** Three worlds, three seeds, two architectures and widths 64/128. Of 36 runs, 9 touched 9/9, 6 reached it from 8/8 and 4 ended perfect. The original Mamba peak fell to 2/9 after another 90 updates on the same facts. Selected checkpoints gave 267/324 trained completions, 212/324 near completions and 1/324 direct questions. None of the perfect checkpoints got a direct question right. Width helped selected storage outcomes, particularly GDN. There is no universal nine-fact ceiling. See early/Lucy-Capacity-R11/R11_HANDOFF.md.

**R12. Teacher and challenger.** Eighteen originals, two training arms and four assessed snapshots per run. All 144 updated snapshots lost a prior success. The guard chose step zero throughout. Challenger final scores were 48/162 new frames with familiar labels and 4/162 free wording. The detached-head penalty could not by itself establish general binding. See review/Lucy-R12-START.txt for the matched core check and objective.

**R13. Branch on stall.** Across 18 starts, random 48 and seeking 48 kept 150/150 known originals. Seeking improved practice 165 to 302 per 648 and direct questions 17 to 43 per 162. Swap singles rose 74 to 99 per 1,296 but there were 104 decoys under seeking. No full reversal quartet succeeded at 48. The alternative frozen-core, answer-masked margin comparison retained 130/150. R20 reproduced the seek graph construction.

**R14. Local credit.** A shared trace did not embody Jonathan's rule. The keep policy plus separate paths held 150/150, reached 800/1,296 practice and 269/2,592 swaps with 24/1,296 paired reversals and 1/648 both-order quartets. A positive possibility, weak generality. Preserve stage order in review/Lucy-R14-START.txt and the original credit traces.

**R15. Release tests.** All 18 starts found an apparently redundant candidate and 17 retained all held successes. None of the 363 previously essential candidates became safe by the exact criterion in that test. Targeted replacement installed in 12/18. All 12 protected the registered answer, only eight protected all earlier held answers. Six rejected installations were left alone.

**R16. Repeated release after sleep.** Sleep accepted 36 withdrawals with 15 blind losses and seven gains. Direct accepted 44, lost 20 and gained seven. On common transitions before divergence both had the same losses. Smaller total loss under fewer releases does not establish superiority. Original generators remained GDN 77/81 and Mamba 73/81. See review/Lucy-R16-START.txt.

## Current workspace experiments

**R17. Claude's clove mechanism on a separate copy.** Before sleep GDN answered 30/324 new prompts and Mamba 23/324. Brick rehearsal ended at 33 and 24 with one and four losses respectively. Quinary rehearsal ended at 30 and 20. The crossing probe selected all 27 polite requests, also 41/54 single-topic negatives. A host audit of an original question cannot cover paraphrased access. See Lucy-R17/FOR_CLAUDE_R17.md.

**R18. Requested, mentioned or excluded.** A trained role readout over masked local spans and recurrent features routed to a known generator answer. Rehearsal moved GDN 590 to 726 and Mamba 584 to 714 per 810 while losing 44 and 16 wake successes. Lexical-only reached 770 and 730. A larger practice set and more updates changed together. Known topic names, span extraction and common punctuation limit any claim about intent. See Lucy-R18/FOR_CLAUDE_R18.md.

**R19. Scope language.** On the new questions targeted practice moved GDN 523 to 608 and Mamba 374 to 584 per 810. Correct new abstentions fell by 81 and 36. The cue guard kept new abstentions, with 600 and 447 answers. The additional guarded successes came from the reminder form. GDN's unchanged earlier aggregate hid 44 losses and 44 gains. Unchanged generator outputs across all 162 comparisons isolated a routing failure. See Lucy-R19/FOR_CLAUDE_R19.md.

**R20. Pressure, spillover and activity.** Of 18 saved R13 graphs, 13 reached 48 and 11 grew beyond it when allowed 96. Other questions rose only 78 to 79 for GDN and 72 to 75 for Mamba per 810. On the separate 20-record breakfast stream at full feature width one head sufficed for all six runs. At 16 active coordinates a single head gave 32 and 34 per 60, while adaptive allocation gave 60/60 each using two or three heads. At four coordinates 2 and 4 per 60 became 60/60 with five to six heads. These are restricted inputs to a head, not reduced encoder widths. On fresh wording activity improved frequent recall but cost one and two neighbors. In the R19 regression replay, protecting all practice successes still allowed damage on other prompts. See Lucy-R20/FOR_CLAUDE_R20.md.

**R21. Combined storage and specialization.** Physical storage, per-branch access, endpoint scores and the second challenge are detailed in 03-IMPLEMENTATION.md and Lucy-R21/FOR_CLAUDE_R21.md. The most important negative finding is that the unconfirmed nearest-key control did not reproduce the benefit of confirmed links. The most useful positive result is zero observed neighbor losses under the conservative scope check during every accepted activation on both suites. It remains possible for an untested question to fail.
