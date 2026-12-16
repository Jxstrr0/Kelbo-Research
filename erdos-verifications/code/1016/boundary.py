"""Prop 5.1 at the boundary values of k (where the extra chord could be needed)."""
import sys, math
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import construction as c
for k in range(3, 15):
    for n in (2**k + k + 1, 2**(k+1) + k, 2**(k+1) + k + 1):
        ch, ex = c.construct(n); L = c.cycle_lengths(n, ch)
        ok = all(l in L for l in range(3, n + 1))
        b = math.floor(math.log2(n)) + c.logstar(n) + 1
        print(f"n={n:6d} k={k:2d} pancyclic={ok} added_edges={len(ch)} bound={b} extra_chord={ex}", flush=True)
