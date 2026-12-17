## Round 4 — Jonathan's tiered memory idea, 14 December 2026

Recovered leads include the November 2 LucyWEST architecture note, D:\flybrain\flybrain_memory_decay_test.py and the LucyWEST vote floor. These earlier designs distinguish storage from persistence. This isolated test implements the four event policies in Astra_handoff.md. It does not validate the entire earlier architecture.

H:\Sol LAB\PDA\Lucy-Tiers-CPU contains tiers.py, the copied Mamba-3 CPU step, Qwen3.5 NumPy oracle from D:\flybrain and test states. Run python -B tiers.py start, python -B tiers.py delete, then python -B tiers.py verify in three processes in a disposable copy. See start.jsonl, delete.jsonl and verify.jsonl. The last two processes reload saved state before checking it. No live model or device changed.

Per engine, eight distinct six-byte values rotated through four tiers, giving eight cases per tier. Twelve attempted replacements preceded 60 quiet ticks. Every initial write and first reload passed. The table applies separately to each engine.

| Tier | Replacement | Quiet at tick 60 | Explicit delete and second reload |
|---|---|---|---|
| 0 ordinary | 8/8 changed | 8/8 replacements intact | 8/8 cleared |
| 1 fading | 8/8 changed | 8/8 replacements at 80% | 8/8 cleared |
| 2 protected | 8/8 resisted | 8/8 originals intact | 8/8 cleared |
| 3 write-once | 8/8 resisted | 8/8 originals intact | 8/8 resisted deletion |

One dedicated head per value, fixed unit keys, signed bit vectors, forced gates and direct reads. GDN uses the copied oracle loop after normalization. Mamba uses the real recurrent_step with controlled trap, gain and write inputs. A controller masks writes and clears all state components on authorized test deletes. Tier 1 uses the 10 to 9 to 8 schedule at ticks 15 and 30. Unlike LucyWEST's read-time vote adjustment this scales state magnitude. Decoding by sign stays exact. No measured semantic forgetting, weight training, shared-head competition, learned addressing or language generation. Tier 3 is a policy lock only. Python and checkpoint files remain writable. Clearing current state leaves prior snapshots intact. Next test learned queries and interference on shared heads before integrating.
