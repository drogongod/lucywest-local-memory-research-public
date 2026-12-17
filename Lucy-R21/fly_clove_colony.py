#!/usr/bin/env python3
r"""fly_clove_colony.py -- the Parasite's REAL rung-1 learning substrate (2026-10-02).

Replaces mamba3_own_memory.json's flat JSON cache (honestly a lookup table, not a learner -- see
galatea_lucywest_parasite_poc.md's "the vampire is a lie" correction) with the already-proven,
already-tested local-learning toolkit sitting in bricks_relay.py/bricks_stream.py (Jonathan,
2026-08-07): one tiny brick-clove per learned fact, trained via LOCAL target-propagation
(multiply-free base-5, no backprop, no GPU), then LOCKED -- zero forgetting by construction,
because old cloves are never retrained by new learning.

What this module adds on top of the raw bricks_relay primitives (the improvements from this
session's design discussion, applied for real, not just talked about):
  - TEXT in/out: a fact is (query_text, answer_text), not raw vectors. Encoded via Ollama's
    nomic-embed-text (already used elsewhere in this project for mem0), reshaped into the (4,D)
    convention bricks_relay/bricks_stream expect.
  - TWO-GATE recall, not one: route by content-key cosine similarity (bricks_relay's own method),
    THEN verify by the clove's own forward-pass reconstruction error against ITS OWN stored
    target vector. A close key match with a bad reconstruction is a weak/uncertain match, not a
    clean hit -- this is a real confidence signal, not just nearest-neighbor guessing.
  - EXPIRING lock, not permanent (the PackNet-lock correction from this session): a clove is
    PROTECTED from being overwritten while PROBATION_CYCLES is unexpired, same cycle-count value
    already A/B-tested and validated in sovereign_core.py (850). After probation lapses, a clove
    that hasn't been RETRIEVED in DECAY_STALE_CYCLES becomes graft-eligible -- Wolfpack-style:
    the NEXT new fact whose key collides with it (cosine sim > WOLFPACK_MATCH_RADIUS) retrains
    that slot instead of spawning a new one, rather than growing forever.
  - Retrieval is logged with a cycle counter so "has this been revisited" (the real reconsolidation
    trigger, not time) is a real, checkable fact, not a guess.

NOT yet built here, left as the clearly-named next increment: the IOB judge (query the host,
LucyWest, for an Identify/Objectify/Banish verdict on a retrieved memory) -- this module exposes
`recall()`'s confidence score specifically so that hook has something real to gate on later.

Repro: python fly_clove_colony.py  (runs a real self-test: teach two unrelated facts, confirm
both recall correctly and neither corrupts the other -- the actual zero-forgetting claim, tested,
not assumed.)
"""
import sys, os, json, pickle, urllib.request, hashlib
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bricks_stream import forward, rms, unit, quant, dW_local  # noqa: E402
from bricks_relay import learn_clove, keyvec  # noqa: E402

# Alternate clove backend, wired in 2026-12-16: the bq_learn.c-derived quinary learner
# (Egyptian multiply-free base-5 arithmetic, vectorized, verified bit-exact against
# bq_learn.c's own selftest values). Swappable per-clove via learn(..., backend="quinary"),
# tagged so existing "bricks" cloves are completely unaffected. Same (4,D) embedding shape
# this file already uses, so no new scale-tuning needed -- the quinary code was only ever
# slow at 4096-dim (a different, abandoned plan); at D=32 it's fast.
sys.path.insert(0, r"H:\Amelia_Weld_Byteify_Copy_20261109\attnres")
from quinary_reptile_mind import train_clove_quinary, forward_clove_quinary  # noqa: E402

COLONY_PATH = "H:/models/Vampire_mamba-3/mamba3_clove_colony.pkl"
OLLAMA_EMBED_URL = "http://localhost:11434/api/embeddings"
EMBED_MODEL = "nomic-embed-text"

D = 32             # per-row dim -- MUST match bricks_relay.py's own proven-stable scale (its tests
# ran D=32). Tried D=192 (naive 768/4 reshape of the full nomic-embed-text vector) first: training
# either plateaued at error-ratio ~0.7-0.8 (unusable) or, with more steps/higher lr to push past
# that, DIVERGED to NaN (real, measured, not assumed -- bricks_stream's fixed-lr local update rule
# is only verified stable in the regime its own tests used). D=32 (first 128 of the 768-dim
# embedding, truncated not pooled) converges to error-ratio ~0.01 by 100 steps, AND a real check
# confirmed it still discriminates: paraphrase similarity 0.94, unrelated-query similarity <=0.53 --
# clean separation around the SIM_THRESHOLD below. Losing most of the embedding's 768 dims is the
# real cost of staying in the proven-stable regime; a smarter projection (PCA, or a higher-D kernel
# with a stabilized update rule) is a real future improvement, not attempted here.
DEPTH = 6          # brick-stack depth per clove, same default bricks_relay.run() uses
LR = 0.02
LV = 5             # base-5 quantization, same as everywhere else in this project
STEPS = 100        # local target-prop iterations to lock in a new fact (measured: ratio 0.012 here)

SIM_THRESHOLD = 0.80     # keyvec cosine similarity to even consider a clove a candidate match --
# measured gap: paraphrase sim 0.94 vs unrelated-query sim <=0.53, so 0.80 sits cleanly between them
ERR_RATIO_THRESHOLD = 0.5  # reconstruction error must be < this fraction of the target's own scale

PROBATION_CYCLES = 850    # same validated value as sovereign_core.py -- expiring, not permanent, lock
DECAY_STALE_CYCLES = 5000  # unretrieved-for-this-long + past probation = graft-eligible
WOLFPACK_MATCH_RADIUS = 0.92  # cosine sim above which a NEW fact is treated as colliding with an OLD
                               # graft-eligible clove (retrain that slot) instead of spawning a new one
ASSOC_THRESHOLD = 0.85  # cosine sim above which a NEW fact forces an OLD clove (ANY clove, not just
# graft-eligible ones) to be revisited by the judge -- trigger 2 of the canonical design
# (galatea_lucywest_parasite_poc.md): "a new fact colliding with an old one, even a locked one, forces
# the old one to be revisited." Deliberately LOWER than WOLFPACK_MATCH_RADIUS -- this is about
# meaningful relatedness forcing a revisit, not near-duplicate detection for mechanical slot reuse.

# 🔀 CROSS-COMPATIBLE FEATURES, PORTED 2026-10-03 FROM A REAL THREE-WAY COMPARISON
# (sovereign_core.py / tinymind_memory_mesh_2.py (Luna) / this file) -- each one ported because the
# OTHER substrate had already solved a problem this one actually has, not just surface similarity.
MARGIN_THRESHOLD = 0.05  # from Luna's tinymind_memory_mesh_2.py: a candidate must beat the SECOND-
# best candidate by at least this much, not just clear SIM_THRESHOLD in isolation -- guards the case
# where two stored facts are both plausibly similar to an ambiguous query; refuse rather than guess.
# Starting value matching the same ballpark as her margin_threshold=0.04, not independently derived.
EDGE_GROW_THRESHOLD = 0.60  # cosine sim between two cloves' keys above which a routing edge grows
# between them -- same convergent shape independently used by sovereign_core.py's relay sister-match,
# tinymind_mesh.py's grow_synapses, and Luna's grow_edges_for: three separately-built systems landed
# on the identical "threshold-triggered edge growth" pattern, real signal this shape is sound. Edges
# here are PURE ROUTING/ASSOCIATION METADATA, never the knowledge itself -- learning/forgetting an
# edge must never touch a clove's payload (same invariant Luna's README states for her design).
EDGE_PRUNE_MIN_AGE = 25      # cycles an edge must exist before it's eligible for pruning
EDGE_PRUNE_MIN_STRENGTH = 0.20  # below this strength, an aged edge is prunable
# A starting value, not derived; a real sweep is still owed (same honest caveat as every other
# threshold in this file).


def log(*a):
    print(*a); sys.stdout.flush()


def _embed_raw(text: str) -> np.ndarray:
    """Real embedding via Ollama's nomic-embed-text -- same model already used for mem0 elsewhere
    in this project. No fallback-to-random: if Ollama isn't reachable, this raises, loudly, rather
    than silently degrading to a meaningless vector."""
    req = urllib.request.Request(
        OLLAMA_EMBED_URL,
        data=json.dumps({"model": EMBED_MODEL, "prompt": text}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    vec = np.array(data["embedding"], dtype=np.float64)
    return vec


def embed_text(text: str, target_rms: float) -> np.ndarray:
    """text -> (4, D) matrix, the shape bricks_relay/bricks_stream expect (4 source rows), RESCALED
    to target_rms. Real, measured reason this rescale exists: nomic-embed-text's raw magnitude
    doesn't match the scale bricks_relay's local update rule was proven stable at (its own tests
    used rng.standard_normal()*0.5 for inputs, *0.3 for targets) -- feeding it raw caused training
    to plateau or diverge (see D= comment above). INPUT_RMS/TARGET_RMS below are those same two
    proven scales, kept separate because inputs and targets played different roles in the original
    test harness."""
    vec = _embed_raw(text)
    need = 4 * D
    if vec.shape[0] >= need:
        vec = vec[:need]
    else:
        vec = np.pad(vec, (0, need - vec.shape[0]))
    m = vec.reshape(4, D)
    return m * (target_rms / rms(m))


INPUT_RMS = 0.5    # matches bricks_relay.run()'s H[k] generation scale
TARGET_RMS = 0.3   # matches bricks_relay.run()'s Y[k] generation scale


def _digest(query_text: str, answer_text: str) -> str:
    """Payload integrity digest -- ported from Luna's tinymind_memory_mesh_2.py. Cheap insurance
    against silent corruption (a partially-written pickle, a future bug that mutates answer_text in
    place) -- checked before a recall is ever returned, not just stored and forgotten."""
    h = hashlib.sha256()
    h.update(query_text.encode("utf-8", errors="replace"))
    h.update(b"\0")
    h.update(answer_text.encode("utf-8", errors="replace"))
    return h.hexdigest()


class ColonyMemory:
    """The Parasite's real rung-1 substrate: a growing population of locked, local-learned
    brick-cloves, one per learned fact, routed by content similarity at recall."""

    def __init__(self, path: str = COLONY_PATH, seed: int = 1):
        self.path = path
        self.rng = np.random.default_rng(seed)
        self.cycle = 0
        self.cloves: list[dict] = []
        self.engram_store: list[dict] = []  # CONSOLIDATE-INTO-ENGRAM lands here: gist only, no W,
        # no routing -- a SIMPLIFIED stand-in for the full base-5 computable-compressed engram concept
        # in project_galatea_architecture.md, not a rebuild of that tech. Honest scope limit, not an
        # oversight: real recall-by-computation compression is a separate, larger piece of work.
        self.edges: dict[tuple[int, int], dict] = {}  # PORTED 2026-10-03 from the three-way
        # sovereign_core/tinymind_memory_mesh/here comparison -- pure routing/association metadata
        # between cloves, NEVER the knowledge itself (same invariant Luna's Memory Mesh states).
        # The missing piece for a future persisted free-association graph (trigger 3 of the canonical
        # judge design) -- previously there was no association structure between facts at all.
        self._load()

    def _load(self):
        if os.path.exists(self.path):
            with open(self.path, "rb") as f:
                state = pickle.load(f)
            self.cloves = state["cloves"]
            self.engram_store = state.get("engram_store", [])
            self.edges = state.get("edges", {})
            self.cycle = state.get("cycle", 0)
            log(f"  [colony] loaded {len(self.cloves)} existing clove(s) "
                f"+ {len(self.engram_store)} engram(s) + {len(self.edges)} edge(s) from {self.path}")
        else:
            log(f"  [colony] no existing colony at {self.path} -- starting fresh")

    def save(self):
        with open(self.path, "wb") as f:
            pickle.dump({"cloves": self.cloves, "engram_store": self.engram_store,
                         "edges": self.edges, "cycle": self.cycle}, f)

    def _graft_eligible(self, c: dict) -> bool:
        probation_over = (self.cycle - c["created_cycle"]) > PROBATION_CYCLES
        stale = (self.cycle - c["last_accessed_cycle"]) > DECAY_STALE_CYCLES
        return probation_over and stale

    def recall(self, query_text: str):
        """Returns (answer_text, confidence, clove_index, extra) on a real hit, or
        (None, 0.0, None, None) on a miss. confidence is 1 - (reconstruction_error / target_scale),
        clipped to [0,1] -- real signal for a future IOB-judge hook to gate on, not a placeholder.
        TWO CHECKS ADDED 2026-10-03, ported from Luna's tinymind_memory_mesh_2.py after a real
        three-way comparison found she'd already solved problems this function actually has:
        (1) MARGIN check -- the best candidate must beat the SECOND-best by MARGIN_THRESHOLD, not
        just clear SIM_THRESHOLD alone. Guards an ambiguous query that's moderately similar to TWO
        different stored facts -- refuse rather than arbitrarily pick one.
        (2) INTEGRITY check -- verifies the clove's (query_text, answer_text) still hashes to its
        stored digest before ever returning it. Cheap insurance against silent corruption."""
        self.cycle += 1
        if not self.cloves:
            return None, 0.0, None, None
        h0 = embed_text(query_text, INPUT_RMS)
        qk = keyvec(h0)
        sims = np.array([float(qk @ c["key"]) for c in self.cloves])
        order = np.argsort(sims)[::-1]
        best = int(order[0])
        if sims[best] < SIM_THRESHOLD:
            return None, 0.0, None, None
        if len(order) > 1:
            margin = float(sims[best] - sims[int(order[1])])
            if margin < MARGIN_THRESHOLD:
                return None, 0.0, None, None  # ambiguous -- too close to a second candidate, refuse
        c = self.cloves[best]
        if _digest(c["query_text"], c["answer_text"]) != c.get("integrity"):
            return None, 0.0, None, None  # integrity failure -- never return a corrupted payload
        if c.get("backend") == "quinary":
            recon = forward_clove_quinary(c["W"], h0, c["target"].shape)
        else:
            recon = forward(c["W"], h0, DEPTH)[DEPTH]
        err = rms(recon - c["target"])
        err_ratio = err / c["target_scale"]
        if err_ratio > ERR_RATIO_THRESHOLD:
            return None, 0.0, None, None  # key matched but content didn't verify -- not a clean hit
        c["last_accessed_cycle"] = self.cycle
        c["revisit_count"] = c.get("revisit_count", 0) + 1
        confidence = float(np.clip(1.0 - err_ratio, 0.0, 1.0))
        return c["answer_text"], confidence, best, c.get("extra")

    def forget(self, idx: int) -> None:
        """BANISH, per the IOB judge (mamba3_parasite_loop.iob_judge) -- a deliberate, judged act,
        not automatic decay/Wolfpack. Deletes the clove outright. Real, measured consequence of the
        deletion paradox discussed this session: once removed, nothing in the colony records WHAT
        was banished or that a banishing happened at all -- "you don't remember doing it" holds by
        construction, same as Wolfpack's existing reset already did, not something added on purpose
        here either."""
        if 0 <= idx < len(self.cloves):
            self._delete_idx(idx)
            self.save()

    def _delete_idx(self, idx: int) -> None:
        """Shared by forget() (DELETE) and CONSOLIDATE -- removes clove `idx` and reindexes every
        edge accordingly (drop anything touching idx, shift later indices down by one), so edges
        never silently point at the wrong clove after a deletion. Does NOT call save() -- callers
        decide when to persist."""
        del self.cloves[idx]
        new_edges = {}
        for (a, b), e in self.edges.items():
            if a == idx or b == idx:
                continue
            na = a - 1 if a > idx else a
            nb = b - 1 if b > idx else b
            new_edges[(na, nb)] = e
        self.edges = new_edges

    def _retrain(self, idx: int, new_answer_text: str) -> None:
        """Retrains a clove's W in place for a NEW answer_text (UPDATE / COMPRESS fates) -- same
        local target-prop as learn(), reusing the clove's EXISTING query embedding (h0 regenerated
        from query_text, since h0 itself was never stored, only its keyvec)."""
        c = self.cloves[idx]
        h0 = embed_text(c["query_text"], INPUT_RMS)
        y = embed_text(new_answer_text, TARGET_RMS)
        if c.get("backend") == "quinary":
            W, err = train_clove_quinary(h0, y, steps=STEPS)
        else:
            W = [self.rng.standard_normal((D, D)) * 0.03 for _ in range(DEPTH)]
            err = learn_clove(W, h0, y, DEPTH, LR, LV, STEPS)
        c["W"] = W
        c["target"] = y
        c["target_scale"] = float(rms(y))
        c["answer_text"] = new_answer_text
        c["train_rms_err"] = float(err)
        c["integrity"] = _digest(c["query_text"], new_answer_text)

    def apply_fate(self, idx: int, fate: str, revised_text: str | None = None) -> None:
        """Applies one of the SIX fates from the canonical design (galatea_lucywest_parasite_poc.md)
        to an existing clove. Called by the judge's caller (mamba3_parasite_loop.py), never by the
        judge itself -- the judge stays a pure scorer, this is where the verdict actually acts."""
        if not (0 <= idx < len(self.cloves)):
            return
        c = self.cloves[idx]
        if fate == "REINFORCE":
            c["weight"] = min(10.0, c.get("weight", 1.0) + 0.5)
        elif fate == "WEAKEN":
            c["weight"] = max(0.1, c.get("weight", 1.0) * 0.5)
        elif fate == "DELETE":
            self.forget(idx)
            return
        elif fate == "UPDATE" and revised_text:
            self._retrain(idx, revised_text)
        elif fate == "CONSOLIDATE":
            self.engram_store.append({
                "query_text": c["query_text"], "gist": revised_text or c["answer_text"],
                "source": c.get("source"), "folded_cycle": self.cycle,
            })
            self._delete_idx(idx)
        elif fate == "COMPRESS":
            # weight is explicitly UNCHANGED -- this fate's whole point is detail drops, weight
            # doesn't (see the bar-trauma worked example: full rule strength, reduced replay detail)
            if revised_text:
                self._retrain(idx, revised_text)
            c["detail"] = "compressed"
        self.save()

    def audit(self, requery_fn, judge_fn, max_items: int | None = None) -> int:
        """THE SLEEP/CAPACITY-PRESSURE AUDIT (trigger 4 of the canonical design) -- ALSO the real
        mechanism for "the vampire gets a new host: check what it thinks it knows against the new
        host's knowledge" (Jonathan, 2026-10-03): re-ask the CURRENT host (whichever one is plugged
        in right now -- host-agnostic by design, `requery_fn` is just `query_text -> fresh_answer`)
        every existing clove's OWN question, and feed (old_answer, fresh_answer) to the SAME judge
        used by the associative trigger. Not every clove gets audited -- oldest, highest-weight,
        longest-unrevisited first, same priority the canonical design specifies (the profile
        permanence otherwise protects from ever naturally resurfacing). Returns how many cloves were
        actually judged this pass. Escalating a large unresolved contradiction to an open-web search
        is NOT built here -- flagged as the next real increment, not attempted in this pass."""
        if not self.cloves:
            return 0

        def priority(c):
            age = self.cycle - c["created_cycle"]
            staleness = self.cycle - c["last_accessed_cycle"]
            return c.get("weight", 1.0) * (age + 1) * (staleness + 1)

        order = sorted(range(len(self.cloves)), key=lambda i: priority(self.cloves[i]), reverse=True)
        if max_items is not None:
            order = order[:max_items]

        judged = 0
        for i in sorted(order, reverse=True):  # high-to-low index, same DELETE/CONSOLIDATE safety
            c = self.cloves[i]
            fresh = requery_fn(c["query_text"])
            if fresh is None:
                continue
            log(f"  [colony] AUDIT: re-checking clove #{i} ({c['query_text']!r}) against current host")
            fate, revised = judge_fn(c["query_text"], c["answer_text"], (c["query_text"], fresh),
                                      c.get("revisit_count", 0))
            log(f"  [colony] audit verdict for clove #{i}: {fate}")
            self.apply_fate(i, fate, revised)
            judged += 1
        return judged

    def learn(self, query_text: str, answer_text: str, source: str = "unknown", extra=None,
              judge_fn=None, backend: str = "bricks") -> int:
        """Trains a new fact into its own locked clove (or grafts onto a stale, probation-expired,
        colliding clove instead of growing forever). `extra` is optional metadata (e.g. rung 2's
        {"content","reasoning"} dict) stored alongside but NOT trained into the vector -- the vector
        only ever encodes answer_text. Returns the clove index used.
        ASSOCIATIVE TRIGGER (trigger 2 of the canonical design): if `judge_fn` is given (signature
        `judge_fn(old_query, old_answer, new_evidence, revisit_count) -> (fate, revised_text)` --
        matches mamba3_parasite_loop.trs_judge's own positional order exactly, no adapter needed),
        every clove whose
        key collides with this NEW fact at ASSOC_THRESHOLD or above -- including ones NOT graft-
        eligible, including ones still in probation -- gets revisited and judged, independent of
        whether anyone ever asks about either fact directly. This is separate from, and runs BEFORE,
        the mechanical graft-reuse check below."""
        self.cycle += 1
        h0 = embed_text(query_text, INPUT_RMS)
        y = embed_text(answer_text, TARGET_RMS)
        target_scale = float(rms(y))
        qk = keyvec(h0)

        if judge_fn is not None and self.cloves:
            sims = np.array([float(qk @ c["key"]) for c in self.cloves])
            # process HIGHEST index first -- apply_fate's DELETE/CONSOLIDATE paths do `del
            # self.cloves[idx]`, which shifts every LATER index; processing high-to-low means any
            # index we haven't gotten to yet is never the one that moves.
            hits = [i for i, s in enumerate(sims) if s >= ASSOC_THRESHOLD]
            for i in sorted(hits, reverse=True):
                old = self.cloves[i]
                log(f"  [colony] ASSOCIATIVE TRIGGER: new fact collides with clove #{i} "
                    f"(sim={float(sims[i]):.2f}) -- revisiting it, independent of direct query")
                fate, revised = judge_fn(old["query_text"], old["answer_text"],
                                          (query_text, answer_text), old.get("revisit_count", 0))
                log(f"  [colony] associative judge verdict for clove #{i}: {fate}")
                self.apply_fate(i, fate, revised)

        graft_idx = None
        if self.cloves:
            sims = np.array([float(qk @ c["key"]) for c in self.cloves])
            best = int(np.argmax(sims))
            if sims[best] > WOLFPACK_MATCH_RADIUS and self._graft_eligible(self.cloves[best]):
                graft_idx = best

        if backend == "quinary":
            W, err = train_clove_quinary(h0, y, steps=STEPS)
        else:
            W = [self.rng.standard_normal((D, D)) * 0.03 for _ in range(DEPTH)]
            err = learn_clove(W, h0, y, DEPTH, LR, LV, STEPS)
        clove = {
            "W": W, "key": qk, "target": y, "target_scale": target_scale,
            "query_text": query_text, "answer_text": answer_text, "source": source,
            "created_cycle": self.cycle, "last_accessed_cycle": self.cycle,
            "train_rms_err": float(err), "extra": extra, "backend": backend,
            "integrity": _digest(query_text, answer_text),
        }
        if graft_idx is not None:
            log(f"  [colony] GRAFT: fact collides with stale clove #{graft_idx}"
                f" (sim>{WOLFPACK_MATCH_RADIUS}, probation+decay expired) -- replacing it")
            self.cloves[graft_idx] = clove
            idx = graft_idx
            self._remove_edges_for(idx)  # a grafted slot's old associations no longer apply
        else:
            self.cloves.append(clove)
            idx = len(self.cloves) - 1
        self.grow_edges_for(idx)
        self.save()
        return idx

    # ------------------------------------------------------------------
    # Association edges -- routing/relatedness metadata only, ported 2026-10-03
    # ------------------------------------------------------------------

    def grow_edges_for(self, idx: int, max_new: int = 3) -> list:
        """Grows routing edges from clove `idx` to its most similar existing cloves, above
        EDGE_GROW_THRESHOLD. Pure association metadata -- never touches any clove's payload. This is
        the missing piece for a future persisted free-association graph (trigger 3 of the canonical
        judge design); not consumed by anything yet, built and tested on its own first."""
        if not (0 <= idx < len(self.cloves)):
            return []
        target = self.cloves[idx]
        scored = []
        for j, other in enumerate(self.cloves):
            if j == idx or (idx, j) in self.edges or (j, idx) in self.edges:
                continue
            sim = float(target["key"] @ other["key"])
            if sim >= EDGE_GROW_THRESHOLD:
                scored.append((sim, j))
        scored.sort(reverse=True)
        grown = []
        for sim, j in scored[:max_new]:
            self.edges[(idx, j)] = {"strength": sim, "created_cycle": self.cycle, "hits": 0}
            grown.append((idx, j))
        return grown

    def prune_edges(self, max_remove: int = 10) -> list:
        """Removes weak, aged edges only -- never a clove payload. Same threshold-triggered
        grow/prune shape independently used by sovereign_core.py and Luna's tinymind_memory_mesh_2.py;
        three separately-built systems converging on this pattern is real signal it's sound."""
        removable = [
            (key, e) for key, e in self.edges.items()
            if (self.cycle - e["created_cycle"]) >= EDGE_PRUNE_MIN_AGE and e["strength"] < EDGE_PRUNE_MIN_STRENGTH
        ]
        removable.sort(key=lambda kv: kv[1]["strength"])
        removed = []
        for key, _ in removable[:max_remove]:
            del self.edges[key]
            removed.append(key)
        return removed

    def _remove_edges_for(self, idx: int) -> None:
        for key in [k for k in self.edges if idx in k]:
            del self.edges[key]


def main():
    log("== fly_clove_colony self-test: teach two unrelated facts, confirm zero forgetting ==")
    test_path = "H:/models/Vampire_mamba-3/_selftest_colony.pkl"
    if os.path.exists(test_path):
        os.remove(test_path)
    mem = ColonyMemory(path=test_path)

    mem.learn("What is the capital of France?", "The capital of France is Paris.", source="selftest")
    mem.learn("What is the tallest mountain on Earth?",
              "The tallest mountain on Earth is Mount Everest.", source="selftest")

    ans1, conf1, idx1, _ = mem.recall("What is the capital of France?")
    ans2, conf2, idx2, _ = mem.recall("What is the tallest mountain on Earth?")
    ans3, conf3, idx3, _ = mem.recall("What is the airspeed velocity of an unladen swallow?")

    log(f"  recall 1 (France)   -> {ans1!r} conf={conf1:.2f} clove#{idx1}")
    log(f"  recall 2 (Everest)  -> {ans2!r} conf={conf2:.2f} clove#{idx2}")
    log(f"  recall 3 (unrelated)-> {ans3!r} conf={conf3:.2f} (expect None -- real miss)")

    ok = (ans1 and "Paris" in ans1 and ans2 and "Everest" in ans2 and ans3 is None and idx1 != idx2)
    log(f"\n  {'PASS' if ok else 'FAIL'}: both facts recalled correctly, distinct cloves, no cross-"
        f"contamination, unrelated query correctly misses.")
    os.remove(test_path)


if __name__ == "__main__":
    main()
