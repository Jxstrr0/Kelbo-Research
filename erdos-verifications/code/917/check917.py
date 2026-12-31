"""Erdos #917, Davis's two-grid construction: own generator (from PROOF.md) and SAT tests.
usage: check917.py t m  ->  (1) G not q-colourable, (2) every single edge of G deleted in turn,
by kind, (3) minimal subgraph H extracted by greedy deletion of non-cross edges, every edge of H tested."""
import sys, time, random
from itertools import combinations
from collections import Counter
from pysat.solvers import Solver

def build(t, m):
    q = t + 3; R, B, Z = t, t+1, t+2
    E = {}                                   # frozenset -> kind
    def e(u, v, kind):
        k = frozenset((u, v)); assert u != v and k not in E; E[k] = kind
    P = [('P', c) for c in range(q)]
    for a, b in combinations(P, 2): e(a, b, 'palette-palette')
    def lst(v, L, name):
        for c in range(q):
            if c not in L: e(v, P[c], name + '-palette')
    S = [('S', 0), ('S', 1)]
    for s in S: lst(s, range(t), 'selector')
    e(*S, 'selector-selector')
    cells = {i: [('A', i, r, c) for r in range(m) for c in range(m)] for i in range(t)}
    for i in range(t):
        for x in cells[i]: lst(x, {i, R, B, Z}, 'cell')
    for i, j in combinations(range(t), 2):
        for x in cells[i]:
            for y in cells[j]: e(x, y, 'cross')
    for i in range(t):
        d, f = [j for j in range(t) if j != i][-2:]          # a different choice from Davis's script
        g, b = ('g', i), ('b', i)
        lst(g, {i, R}, 'gate'); lst(b, {R, B}, 'blocker')
        for s in S: e(g, s, 'gate-selector')
        for x in cells[i]: e(b, x, 'blocker-cell')
        for r in range(m):
            lst(('r', i, r), {i, d, f} | ({R} if r == 0 else set()), 'row')
            lst(('c', i, r), {R, B, d, f}, 'column')
            e(('r', i, r), ('r', i, (r+1) % m), 'row cycle'); e(('c', i, r), ('c', i, (r+1) % m), 'column cycle')
            e(('c', i, r), b, 'blocker-column')
            for k in range(m):
                e(('r', i, r), ('A', i, r, k), 'row-cell'); e(('c', i, r), ('A', i, k, r), 'column-cell')
        e(('r', i, 0), g, 'gate-row0')
    return q, E

class Col:
    """q-colourability of subgraphs; no palette symmetry breaking beyond a clique of surviving vertices"""
    def __init__(s, q, E):
        s.q = q; s.V = sorted({v for k in E for v in k}); s.id = {v: i for i, v in enumerate(s.V)}
        n = len(s.V); s.x = lambda v, c: 1 + q*s.id[v] + c
        s.on = {k: q*n + 1 + i for i, k in enumerate(E)}
        s.S = Solver(name='cd15' if len(sys.argv) > 3 else 'g4')
        for v in s.V: s.S.add_clause([s.x(v, c) for c in range(q)])      # at-least-one suffices
        for k, l in s.on.items():
            u, v = k
            for c in range(q): s.S.add_clause([-l, -s.x(u, c), -s.x(v, c)])
    def colourable(s, edges):
        edges = set(edges)
        P = [('P', c) for c in range(s.q)]                    # fix colours on palette, minus an end of a deleted palette edge
        bad = {min(k) for k in combinations(P, 2) if frozenset(k) not in edges}
        asm = [s.on[k] for k in edges] + [-l for k, l in s.on.items() if k not in edges]
        asm += [s.x(p, p[1]) for p in P if p not in bad]
        if not s.S.solve(assumptions=asm): return False
        M = set(l for l in s.S.get_model() if l > 0)
        col = {v: next(c for c in range(s.q) if s.x(v, c) in M) for v in s.V}
        assert all(col[u] != col[v] for u, v in map(tuple, edges))   # recheck directly
        return True

def main(t, m):
    T = time.time(); q, E = build(t, m); n = len({v for k in E for v in k})
    kinds = Counter(E.values())
    assert n == t*(m*m + 2*m + 3) + 5 and kinds['cross'] == t*(t-1)//2*m**4
    print(f't={t} m={m} k={q+1}: {n} vertices, {len(E)} edges, {kinds["cross"]} cross')
    C = Col(q, E); full = set(E)
    print('  G q-colourable:', C.colourable(full))
    if m % 2 == 0: return
    red = [k for k in E if not C.colourable(full - {k})]
    rk = Counter(E[k] for k in red)
    for kd in kinds: print(f'    {kd:20s} {kinds[kd]:6d} edges, {kinds[kd]-rk[kd]:6d} needed')
    print('  redundant:', [tuple(sorted(k, key=str)) for k in red])
    H = set(full); order = [k for k in E]; random.Random(1).shuffle(order)
    for k in order:
        if not C.colourable(H - {k}): H.discard(k)
    assert not C.colourable(H) and all(C.colourable(H - {k}) for k in H)
    kh = Counter(E[k] for k in H)
    print(f'  minimal H: {len({v for k in H for v in k})} vertices, {len(H)} edges, cross kept {kh["cross"]}/{kinds["cross"]}; every edge of H verified critical')
    print(f'  {time.time()-T:.0f}s', flush=True)
if __name__ == "__main__": main(int(sys.argv[1]), int(sys.argv[2]))
