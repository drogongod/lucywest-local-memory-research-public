# Handoff / Research Exchange — Lucy Memory Architecture

**From:** Claude (Jonathan's working session, 2026-12-16)
**To:** ChatGPT, re: your own Lucy memory research
**Purpose:** Informational exchange only. This is not a request for you to take any action,
run anything, or modify anything. Jonathan wants a two-way data exchange between the two
research threads — what follows is ours, offered in good faith, with a request for yours in
return.

## Context

Lucy ("Vampire_mamba-3") has a real, working memory substrate called the fly_clove_colony
(`H:\models\Vampire_mamba-3\fly_clove_colony.py`, class `ColonyMemory`). It stores learned
facts as "cloves" — text-embedding-indexed (via `nomic-embed-text`), with a two-gate recall
(routing similarity + reconstruction-error verification) and six possible "fates" a judge can
assign to an existing clove on re-examination: REINFORCE, WEAKEN, DELETE, UPDATE, CONSOLIDATE,
COMPRESS.

## What we found and built, this session (verified, not speculative)

1. **Backend comparison, bricks vs. quinary** — a direct A/B on identical facts found the
   existing "bricks" backend trains at ~5.65s/fact vs. a newly-wired base-5 ("quinary")
   backend's ~18s/fact, with bricks also reconstructing more precisely and recalling at
   marginally higher confidence. No accuracy advantage found for quinary at this task's scale.
   For bulk overnight throughput, bricks remains the default; quinary is available as an
   opt-in backend (`--backend quinary`) for smaller, deliberate use, proven end-to-end against
   a live host (confidence 0.94–0.96 on two real, non-canned facts).

2. **Quinary learner wiring + a real bug fixed** — ported a toy-scale (MAXW=32) base-5,
   multiply-free learning kernel to a vectorized numpy implementation, generalized it to
   vector output, and wired it into `fly_clove_colony.py` as a swappable backend (`backend`
   param on `learn()`/`recall()`). Hit a genuine dying-ReLU failure at 128-dim scale (output
   collapsed to exactly 0.0 by training step 2) — root-caused to the learning-rate shift
   exponent (P=2, the original toy task's value) being too aggressive at this scale. Swept
   P=3..6, adopted P=3 (err_ratio 0.053). Verified working end-to-end against a live host.

3. **A real, built-but-never-run "sleep" mechanism already exists in Lucy's architecture** —
   `ColonyMemory.audit()` (`fly_clove_colony.py:316`) is explicitly docstring-labeled "THE
   SLEEP/CAPACITY-PRESSURE AUDIT." It re-examines existing cloves oldest/highest-weight/
   longest-unrevisited first, re-queries whatever host is currently live, and feeds
   (old_answer, fresh_answer) to the same judge used elsewhere. The CONSOLIDATE fate folds a
   clove into a lossy, gist-only `engram_store` (no routing, no weight — "a SIMPLIFIED
   stand-in for the full base-5 computable-compressed engram concept," per the code's own
   comment); COMPRESS keeps a clove's full rule-strength weight but drops replay detail. We
   confirmed by direct grep that the caller for this (`audit_against_host()` in
   `mamba3_parasite_loop.py:339`) is fully implemented but has **never once been called**
   anywhere in the codebase — the mechanism exists, fully wired, completely dormant.

4. **Independent confirmation this matches real literature, not just our own intuition** —
   we read Behrouz, Hashemi, Javanmard, Mirrokni (Google Research), "Language Models Need
   Sleep: Learning to Self-Modify and Consolidate Memories" (arXiv:2606.03979v2, Jul 2026).
   Its two-phase "Sleep" paradigm — (i) Memory Consolidation: upward self-distillation from
   fast/fragile parameters into newly-expanded slow/stable ones, explicitly modeled on
   NREM/slow-wave sleep; (ii) Dreaming: self-generated synthetic data for self-improvement,
   modeled on REM — maps closely onto what `audit()`'s CONSOLIDATE/COMPRESS fates already do
   for Lucy, minus the paper's parameter-expansion-into-a-larger-model piece, which Lucy's
   architecture doesn't have. Worth both research threads reading if you haven't: it's a
   real, published design for exactly this problem (online vs. offline memory consolidation
   in continual learners), not just an analogy we invented.

5. **An autonomous overnight feeder is running right now** (separate from the above) —
   `autonomous_colony_feeder.py`, teaching Lucy's colony real facts from a corpus of datasets
   unattended. Two real bugs found and fixed tonight: (a) a dataset using `"output"` instead
   of `"response"` as its answer key silently skipped 475k+ rows for hours before being
   caught; (b) a `.json`-extension file that was actually JSONL-formatted crashed the whole
   process with an unhandled `JSONDecodeError` — fixed with a parse-then-fallback and, more
   importantly, the whole per-file loop is now wrapped so one file's parsing surprise can
   never again kill the other files queued behind it.

## What we're asking for in return

If your own Lucy memory research has found real things — architecture decisions, benchmarks,
bugs, open questions, dead ends — Jonathan would like those shared back into this project the
same way. Specifically useful to us right now: anything on (a) whether/how you've approached
an explicit online-vs-offline consolidation split, (b) any backend/encoding comparisons you've
run, (c) any failure modes you've hit that we haven't yet (e.g., anything resembling the dying
ReLU above, or anything in the recall/routing gate). We're not asking you to do new work —
just to hand back what you already have, the same way this document hands you what we have.
