# LucyWEST | Planned memory research
15 December 2026 • Linux PDA • experiments pending

Goal: keep the working set small on the 8 GB phone while retaining the ability to recover precise evidence. Prototype on laptop CPU with both GDN and Mamba-3. Keep the native Base 5 weights and residual carry intact.

1. Instrument context reuse. Log total tokens, reusable prefix, newly processed tokens, time to first token, generation speed, RAM, VRAM and retrieval latency separately. Test a stable prefix with changing evidence near the end. Prior OpenCode measurements in Qwen400/linkage.csv show 3.403 versus 74.322 seconds before output at similar total lengths with very different prefix reuse. Treat that as a systems observation, not proof about Lucy.
2. Create linked miniature indexes. Each node keeps a short summary, typed links, source IDs and version. Link multiple parents to the same fact, allow cycles with a visited set, cap hops and tokens. Vary fan-out around a dozen. Test alternate wording, wrong links, conflicting sources, requests that merely mention a decoy, and cases with no valid answer.
3. Compare Graphify extraction with direct source retrieval and a filtered graph. Preserve inferred versus observed edges. Earlier tiny code probe used 1066 source tokens, 1495 for unfiltered graph and 117 for filtered links. Verify exact keys against the source. See Qwen400/REPORT.md.
4. Explore MGRAM / Engram-style sparse lookup. Confirm which research implementation is meant before porting. Compare exact and n-gram keys, collision checks, rare aliases and learned routing. Store pointers to evidence rather than duplicating facts at every branch.
5. Prototype Mamba recurrent-state snapshots tied to model version, sequence and source offsets. Compare resume, replay and reconstruction after restart. Treat state as a lossy continuity aid until exact recall tests pass.
6. Keep recent state and hot indexes in RAM, cold evidence and snapshots on disk. Try archiving at 75% context occupancy and compare other thresholds. Verify writes before eviction, test power interruption, deletion propagation and stale pointers. Preserve an undo checkpoint.
7. During sleep, use teacher and challenger to propose retrieval exercises. Reward verified improvement locally per task and block. Unrelated misses add no credit. Protect previous gains with replay and restart tests. Keep withheld worlds and phrasings out of training.

Decision gate: compare each addition against direct lookup and plain replay at equal budgets across seeds. Report exact recall, false confident answers, abstention, old knowledge retained, context saved, disk growth and latency. Require repeatable benefits before enabling on the PDA. No training or deployment authorized by this plan alone.
