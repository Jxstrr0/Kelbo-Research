"""Explicit colouring of PROOF.md, own code: for every cross edge (both orders) the only conflict is that edge.
usage: witness917.py t m"""
import sys
from check917 import build
t, m = map(int, sys.argv[1:3]); q, E = build(t, m); R, B, Z = t, t+1, t+2
idx = {}; 
for k in E:
    for v in k: idx.setdefault(v, len(idx))
import numpy as np
ed = np.array([[idx[a], idx[b]] for a, b in map(tuple, E)]); eid = {k: n for n, k in enumerate(E)}
def colour(a, b):
    c = np.full(len(idx), -1); s = lambda v, x: c.__setitem__(idx[v], x)
    for p in range(q): s(('P', p), p)
    s(('S', 0), a[1]); s(('S', 1), b[1])
    sel = {a[1]: (a[2], a[3], R, B), b[1]: (b[2], b[3], B, R)}
    for h in range(t):
        d, f = [j for j in range(t) if j != h][-2:]
        r, cc, X, Y = sel.get(h, (0, 0, R, B)); on = h in sel
        s(('g', h), R if on else h); s(('b', h), Y)
        for i in range(m):
            for j in range(m): s(('A', h, i, j), h if not on or i != r else (Z if j == cc else X))
        s(('r', h, r), h if on else R); s(('c', h, cc), X)
        for i in range(1, m):
            s(('r', h, (r+i) % m), d if i % 2 else f); s(('c', h, (cc+i) % m), d if i % 2 else f)
    return c
n = 0
for k, kind in E.items():
    if kind != 'cross': continue
    a, b = tuple(k)
    for x, y in ((a, b), (b, a)):
        c = colour(x, y); assert c.min() >= 0
        bad = np.nonzero(c[ed[:, 0]] == c[ed[:, 1]])[0]
        assert list(bad) == [eid[k]]; n += 1
print(f't={t} m={m} k={q+1}: {n} explicit colourings, each with the deleted edge as sole conflict')
