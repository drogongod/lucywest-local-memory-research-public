#!/usr/bin/env python3
r"""bricks_relay.py -- PART 3e: RELAY-ROUTED brick cloves = forgetting-free continual learning, no replay (2026-08-07).
bricks_rom.py showed you can't ROM-lock a SHARED stack (one anchor can't hold many task-optima). The brick design's fix
= RELAYS: route a task to its OWN bricks, learn there, LOCK them; new tasks get fresh bricks -> old ones untouched.
This is the colony/clove principle at the brick scale ([[galatea_reverse_moe_cloves]], [[galatea_north_star_continuous_cpu]]
frozen-clove floor): allocate a tiny brick-clove per task, learn it (verified local target-prop, multiply-free base-5),
LOCK it, and a content RELAY routes a query to the right clove at recall. Isolation => zero forgetting, NO replay, no
backprop. (Grows per task for now; fitness-reap to bound it is the next step.) Repro: python bricks_relay.py"""
import sys, numpy as np
from bricks_stream import rms, unit, quant, dW_local, forward   # verified primitives
def log(*a): print(*a); sys.stdout.flush()

def learn_clove(W, h0, y, depth, lr, lv, steps):
    for _ in range(steps):
        a=forward(W, h0, depth); c=a[depth]-y
        for i in range(depth-1,-1,-1): W[i]-=lr*rms(c)*unit(dW_local(c, a[i], lv))
    return rms(forward(W,h0,depth)[depth]-y)
def keyvec(h): v=h.mean(0); return v/(np.linalg.norm(v)+1e-9)   # content key for the relay

def run(M=12, D=32, depth=6, steps=60, lr=0.02, lv=5, seed=1):
    rng=np.random.default_rng(seed)
    H=[rng.standard_normal((4,D))*0.5 for _ in range(M)]
    Y=[rng.standard_normal((4,D))*0.3 for _ in range(M)]
    scale=np.mean([rms(y) for y in Y])
    cloves=[]                                            # each: {W (locked), key}
    for k in range(M):                                  # task k ARRIVES -> allocate + learn + lock its own clove
        W=[rng.standard_normal((D,D))*0.03 for _ in range(depth)]
        e=learn_clove(W, H[k], Y[k], depth, lr, lv, steps)
        cloves.append({"W":W, "key":keyvec(H[k])})      # LOCKED (never trained again)
    # RECALL after all M learned: route each seen task's input by content relay, measure error + routing accuracy
    def route(q): sims=[float(keyvec(q)@c["key"]) for c in cloves]; return int(np.argmax(sims))
    errs=[]; hits=0
    for k in range(M):
        r=route(H[k]); hits+= (r==k)
        errs.append(rms(forward(cloves[r]["W"], H[k], depth)[depth]-Y[k]))
    return np.mean(errs), hits/M, scale

def main():
    log("== bricks_relay: RELAY-routed brick cloves -- forgetting-free continual learning, NO replay ==")
    log("   each task -> its own tiny brick-clove (learned, locked); content relay routes queries at recall.\n")
    for M in (12, 24, 48):
        err,acc,sc=run(M=M)
        log(f"  M={M:2d} tasks:  recall error {err:.3f} vs scale {sc:.3f}  | relay routing accuracy {acc*100:.0f}%"
            f"  -> {'RETAINS ALL' if err<0.5*sc else 'lossy'}")
    log("\n  (zero forgetting by construction -- old cloves are locked, untouched by new tasks; no replay, no backprop)")

if __name__=="__main__": main()
