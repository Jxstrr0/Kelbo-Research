"""SAT search: r-uniform, intersecting, NOT 2-colourable hypergraph on n vertices with all
pairwise intersections of distinct edges <= t. Price's theorem says none exists if r >= 2t+2."""
import itertools, sys, time
from pysat.solvers import Cadical153
def run(n, r, t):
    S = [frozenset(c) for c in itertools.combinations(range(n), r)]
    idx = {s: i+1 for i, s in enumerate(S)}
    sol = Cadical153()
    for a, b in itertools.combinations(S, 2):
        k = len(a & b)
        if k == 0 or k > t: sol.add_clause([-idx[a], -idx[b]])
    for m in range(1 << (n-1)):                    # colour of vertex n-1 fixed (swap symmetry)
        blue = {v for v in range(n) if m >> v & 1}
        cl = [idx[s] for s in S if s <= blue or not (s & blue)]
        sol.add_clause(cl)
    t0 = time.time(); res = sol.solve(); dt = time.time() - t0
    model = None
    if res:
        mm = set(l for l in sol.get_model() if l > 0)
        model = [sorted(s) for s in S if idx[s] in mm]
    sol.delete()
    return res, dt, model
cases = [(7,3,1),(9,3,1)] + [(n,4,1) for n in range(7,14)] + [(n,6,2) for n in range(11,15)] \
      + [(n,5,2) for n in range(9,13)] + [(n,4,2) for n in range(7,12)]
for n, r, t in cases:
    res, dt, model = run(n, r, t)
    tag = "forbidden by theorem" if r >= 2*t+2 else "allowed by theorem"
    print(f"n={n:2d} r={r} t={t} ({tag}): {'FOUND ' + str(len(model)) + ' edges' if res else 'none'}  [{dt:.1f}s]", flush=True)
    if res and r >= 2*t+2: print("  COUNTEREXAMPLE", model)
