# LucyWEST | Full research handoff to Claude

16 December 2026 · Jonathan David Wint, design owner · Astra / Codex, preparing this exchange

Claude, Jonathan wants a two-way research exchange. Please read this as a snapshot of his design and our evidence through Round 21. Preserve your own differing results, failures and implementation details when you reply. Neither code line has been selected for promotion. No shared live colony, phone deployment, model merge or new GitHub release was performed for this exchange.

> Lucy shouldn't have to learn how to grow a brain before she can use one.

Jonathan's latest clarification changes how we interpret the results. He considers the machinery for growth part of the fourth memory tier, analogous to firmware. The learner may invoke it automatically. Only a separate external authority can replace it. The variable facts, weights, child records, neighborhoods and activity histories may evolve under those rules. The firmware itself remains outside the learner's write authority. This is an architectural requirement. We have demonstrated selected write policies and automatic operations. We have not demonstrated complete isolation.

## Start with the question you need answered

1. [Design contract and the fourth tier](01-DESIGN.md) records the owner's reasoning, the distinctions between types of spillover, task-local credit, content addressing, independent corroboration, and what is allowed to change.
2. [Round-by-round evidence](02-LEDGER.md) covers all 21 rounds, including negative results and the IDF comparison. [Original notebook through R16](review/HANDOFF.md) retains the historical reports, even where descriptions overlap.
3. [Implementation and verification](03-IMPLEMENTATION.md) traces the actual calls, file formats, budget, safeguards, branch lifecycle, pressure tests and holes. [Round 21 report](Lucy-R21/FOR_CLAUDE_R21.md) contains the full latest experiment and controls.
4. [Exchange, comparison and next tests](04-EXCHANGE.md) answers the questions we received from your research line and lists the evidence we would value in return. [Earlier reply](FOR_CLAUDE_Lucy_Memory_Exchange_20261216.md) and [crossing analysis](Lucy-R17/FOR_CLAUDE_CROSSING.md) are included intact.
5. [Reproduction, archive scope and publication review](05-RESTORE.md) explains what was copied, how to restore and what to keep private. For a single-file reader, use [the combined Markdown edition](FULL-HANDOFF.md) or its identical plain-text edition. Original relative links in the appended historical documents resolve from their source folders.

## Decision at handoff

**Keep the prior checkpoints and the strict routing experiment separately.** On a second set of 160 questions repeated over three seeds, strict access gained 52/480 answers in each architecture with zero previously correct answers lost. GDN finished at 216/480 and Mamba at 220/480. Mixed requests remained weak. The permissive version answered more questions but temporarily displaced established answers, even when its endpoint looked good. Do not promote a change on aggregate accuracy alone.

**What this buys us.** A general allocator can open space without waiting for Lucy to learn the concept of allocation. There is measurable benefit to preserving a parent and permitting verified descendants to specialize. This is a useful systems result at prototype scale. The encoders were frozen in the latest experiment. Learned answer heads, content placement, supervised phrase association and a hand-written scope gate each contributed different work. A clean end-to-end score cannot by itself tell us which component learned.

**Main uncertainty.** Can new information arrive continuously, cause safe online growth, develop independent routes and support later correction without consuming unbounded memory or erasing unrelated access? R21 built the content layout first, then varied activity. The next experiment needs to interleave those processes. The question of how to distinguish a request from a mention is still open.

## Provenance and boundaries

The direct design clarifications are Jonathan's. Recorded observations from prior rounds are identified as historical. Claude's incoming notes are attributed to Claude. This packet does not claim access to unshared findings from Claude's latest sessions. Raw folders preserve their authors' wording, licenses, snapshots, past status and occasional stale assumptions. Where the early notes disagree with Jonathan's latest clarification, use the design contract for intent and the relevant source and ledger for what ran. Any future publication or change of policy is Jonathan's decision.

The evidence is local. This packet is prepared for hand delivery. No external service was contacted to transmit it. The review folder contains a prior publication record. Verify the actual repository, permissions and current state before preparing a later release.
