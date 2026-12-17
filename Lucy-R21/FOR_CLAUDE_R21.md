# LucyWEST Round 21 | Automatic spillover with activity-driven branches

December 16, 2026. CPU only, isolated copy. The conservative override passed this finite retention test. Keep as an experimental candidate. No production promotion.

## What Jonathan asked and what was tested

A record should find a home by its content, support nearby associations and survive an identical copy. Activity should develop additional routes without taking unrelated knowledge away. We tested physical placement, learned storage, then access through new phrases on the same memory. No externally assigned topic number determines address. This is a batch layout followed by a stream of activity. It does not yet interleave arbitrary new records and activity or test indefinite learning.

Each of six runs used the copied width-128 ship encoder for GDN or Mamba, seeds 5, 17 and 43. Each used the same 20 fictional breakfast records, so 480 trials means 160 distinct questions evaluated over three seeds. The original encoders are frozen. Local four-letter answer heads train with native quinary digits and integer residual carry, with CPU floating features and gradients. The paths use explicit phrase rules. No encoder training or Adam.

## First result, including the failure

We froze protocol21.json and tree21.py before the first run. Four waves of five records per seed in shuffled order. Each record received four practice events confirming which content was retrieved. Common words from its two alias events yield a candidate path. Admission requires a gain with no loss on anchors and practice seen so far. The initial rule permits one matching alias if there is no competing canonical cue. It accepted 56/60 GDN and 55/60 Mamba paths. Every lookup follows the content address to a real learned answer. All 120 original decodes held after activity and reload.

On the first question suite GDN rose from 170 to 273/480, losing five old successes, and Mamba from 169 to 270, losing two. Comparing before and after each wave on the other 15 records exposed 25/695 GDN and 20/680 Mamba regressions. Endpoints alone hide temporary damage. Example failure was dairy taking over dairy spread. Another was an alias mentioned incidentally displacing the actual request. See report21.txt for individual failures. Naked nearest-vector matching over all practice keys ended at 96 and 134. Word overlap reached 275 each but lost 69 and 64 original successes. Attaching accepted alias paths via an unconfirmed nearest-vector guess ended at 168 and 167. That control reuses candidate selection from confirmed training. It is a diagnostic, not fully unsupervised learning.

## Second test with the same learned weights and same branch candidates

After inspecting those failures we froze challenge21.py. The strict variant permits an override only for a standalone phrase with allowed surrounding words and no detected competing clause or exclusion marker. Otherwise use the original decision. The word list is hand-written. No stored correct response from the probes is used for routing. On the first suite, now development data, it scored 224 GDN and 221 Mamba without losing an initial success. On the second suite, 160 additional prompts with new wording on the same topics, we obtained the following.

| Engine and policy | Start /480 | End /480 | Gained | Lost from start | Neighbor losses across waves | Neighbor losses after accepted branches |
|---|---:|---:|---:|---:|---:|---:|
| GDN first guard |164|268|107|3|25/686|32/4019|
| GDN strict |164|216|52|0|0/567|0/3374|
| Mamba first guard |168|268|103|3|24/690|31/3984|
| Mamba strict |168|220|52|0|0/576|0/3378|

Neighbor means any other record outside the current wave or individual activation. Each denominator counts previously correct responses immediately before that transition. The same question can contribute multiple times. Denominators vary with policy. These are correlated checks. The stricter policy sacrifices many possible gains. It made no net progress on the 240 mixed prompts per architecture (76 GDN and 78 Mamba correct). Its first alias frame fits the guard, the second typically does not. This is narrow transfer. Neither collision safety nor general understanding of exclusions follows from the retention result.

## Placement, refresh and links

The record is the canonical JSON string of query and value. SHA-256 indexes a bucket. Complete string equality resolves identity. The exact byte representation is the final discriminator. The sign pattern of three frozen query feature coordinates chooses a coarse neighborhood. This is a similarity heuristic, with no guarantee of semantic proximity. Within a neighborhood, deterministic sorting by digest then bytes and a nearest resident choose the placement order and parent. Reverse enumeration was checked for identical order. The digest does not measure similarity.

The storage test forced a constant bucket key for all 20 records plus a conflicting revision. They stayed separate, and identical copies increased only their own counts. Normal activity changed each record's count from one to five and preserved the learned snapshots. There is no deletion operation in the test. The downstream neural builder explicitly aborts if distinct full digests coincide. The artificial collision check exercised the bucket store, not a full neural build under a forced collision. This prototype uses full content as a pointer and retains replay data. It is not a compact disk format.

Only the first 16 feature coordinates feed the answer head, normalized and zero-padded. A group closes at five records or on a failed replay candidate. Each extension fits a new immutable snapshot with replay and keeps the prior version. The GDN runs created 16 root bricks and eight linked children, Mamba 19 roots and seven children. All children here were due to fullness. No conflict-triggered split was needed. Removing each of the 15 links in memory made its child's records unreachable and left the parent's records available. Decoding uses the reached weights. New activity paths are index entries into this graph, not extra neural heads. The explicit query-value pair supplies supervision. Neither the answer nor the record address is inferred from an unconfirmed phrase alone.

## Reproduction and next discriminating test

Use the galatea environment in this directory with CUDA_VISIBLE_DEVICES=-1, PURE=1, OMP_NUM_THREADS=1, MKL_NUM_THREADS=1, OPENBLAS_NUM_THREADS=1 and PYTHONUTF8=1. Run python -B tree21.py reload and python -B challenge21.py reload. Both passed in fresh processes. The latter checks the old guard against the full original prediction sequence. Recount with python -B score21.py and python -B summary21.py. For new runs in a disposable copy with an empty states directory use tree21.py train then challenge21.py check before both reloads. Keep the frozen protocol. The .tree files hold graph and version metadata, .npz the learned state, .branches confirmations and gates, .out and .extra predictions. matrix21.py is the storage prefix of tree21.py. lock21.csv and challengefreeze.csv record the two design stages. SHA256.csv records relative file hashes.

Next test should alternate new content and access, reverse insertion order without rebuilding, challenge the location of fresh near-duplicates and compare confirmed routes with truly unlabeled links. Require new gains on competing clauses while retaining the protected answers. Preserve both failed and successful outcomes.

