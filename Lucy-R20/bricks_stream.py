#!/usr/bin/env python3
r"""bricks_stream.py -- PART 3c: the CONTINUOUS (never-freezing) brick learner (2026-08-07).
North star ([[galatea_north_star_continuous_cpu]]): a tiny CPU mind that stays uncrystallized. This takes Jonathan's
VERIFIED local-target-prop recipe from local_deep_residual.py -- residual brick stack, PURE-IDENTITY carry of the
correction (branch_frac=0), each brick updates from ONLY its local error + its own input, multiply-free base-5, no
global backprop, no GPU -- and makes it STREAM: associations arrive one at a time forever (no fixed set, no epochs).
Anti-forgetting = SLEEP-REPLAY (spaced consolidation): a rest phase replays a small memory buffer (biology's rule).
THE HONEST TEST: tasks arrive sequentially, not revisited while awake. Without consolidation a single stack forgets;
with sleep-replay it should RETAIN all seen tasks while still learning new = continuous learning that works.
Bricks, not layers. Repro: python bricks_stream.py"""
import sys, numpy as np
def log(*a): print(*a); sys.stdout.flush()
def act(z): return z/(1.0+np.exp(-z))                 # silu-ish (his)
def rms(a): return np.sqrt(np.mean(a*a))+1e-12
def unit(M): return M/rms(M)
def quant(z, lv=5, frac=0.5):                          # base-5 {-2..2}
    L=(lv-1)//2; s=frac*(np.mean(np.abs(z))+1e-12); return np.clip(np.round(z/s),-L,L)
def dW_local(err, inp, lv):                            # local update dir: outer(out-err, in), quantized = NO MULTIPLY
    return quant(err,lv).T @ quant(inp,lv)

def forward(W, h0, depth):                             # RESIDUAL brick stack (identity path load-bearing)
    a=[h0]
    for i in range(depth): a.append(a[-1] + act(a[-1] @ W[i].T))
    return a
def learn_once(W, h0, y, depth, lr, lv):               # ONE local target-prop pass, PURE-IDENTITY carry (branch_frac=0)
    a=forward(W, h0, depth); c=a[depth]-y
    for i in range(depth-1,-1,-1):
        W[i] -= lr*rms(c)*unit(dW_local(c, a[i], lv))  # brick i: only its local error c + its own input a[i]
        # c stays UNCHANGED down the identity (no branch nudge) -- the recipe that broke the depth wall
    return rms(c)
def assoc_err(W, h0, y, depth): return rms(forward(W, h0, depth)[depth]-y)

def run(consolidate, M=12, D=32, depth=6, wake=40, sleep=30, buf=6, lr=0.02, lv=5, seed=1):
    rng=np.random.default_rng(seed)
    W=[rng.standard_normal((D,D))*0.03 for _ in range(depth)]          # from-scratch bricks
    H=[rng.standard_normal((4,D))*0.5 for _ in range(M)]               # M distinct input patterns
    Y=[rng.standard_normal((4,D))*0.3 for _ in range(M)]               # M distinct targets (the "knowledge")
    scale=np.mean([rms(y) for y in Y]); mem=[]; seen=[]; retain=[]
    for k in range(M):                                                 # task k ARRIVES (streaming, sequential)
        seen.append(k)
        for _ in range(wake): learn_once(W, H[k], Y[k], depth, lr, lv) # WAKE: learn ONLY the new task
        if consolidate:
            mem.append(k); mem[:]=mem[-buf:]
            for _ in range(sleep): j=rng.choice(mem); learn_once(W, H[j], Y[j], depth, lr, lv)  # SLEEP: replay buffer
        retain.append(np.mean([assoc_err(W, H[s], Y[s], depth) for s in seen]))   # error over ALL seen tasks
    return retain, scale

def main():
    log("== bricks_stream: CONTINUOUS local-target-prop on a residual brick stack (base-5, multiply-free, no backprop) ==")
    log("   tasks arrive one at a time, never revisited while awake; measure RETENTION across all seen.\n")
    for label,cons in [("NO consolidation (pure online -> expect forgetting)",False),
                       ("SLEEP-REPLAY consolidation (spaced)",True)]:
        retain,scale=run(cons)
        pts="  ".join(f"{retain[j]:.3f}" for j in (0,2,5,8,11))
        log(f"-- {label} --")
        log(f"   retention error after tasks [1,3,6,9,12]: {pts}   (target scale {scale:.3f})")
        log(f"   final {retain[-1]:.3f} vs {scale:.3f} -> {'RETAINS' if retain[-1]<0.5*scale else 'FORGETS'}\n")

if __name__=="__main__": main()
