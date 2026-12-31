#!/usr/bin/env python3
"""Small independent checks for Kang-Wang-Zhao, arXiv:2612.24129v1. Exact arithmetic where stated.
Usage: python3 check713.py"""
from fractions import Fraction as F
from itertools import combinations
import math, random
import networkx as nx
import numpy as np

def H(l):
    g = nx.Graph(); T = []
    for r, c in (("x", "f"), ("y", "t")):
        T += [((r, i-1), (r, i), ("b", i)) for i in range(1, l)] + [((r, l-1), (r, 0), (c, 0))]
    for k, t in enumerate(T):
        for w in range(2):
            for p in t: g.add_edge(("w", k, w), p)
    return g

def graph_properties():
    for l in (4, 6, 8, 58, 60):
        g = H(l)
        assert g.number_of_nodes() == 7*l+1 and g.number_of_edges() == 12*l
        assert nx.is_bipartite(g) and nx.is_biconnected(g) and max(nx.core_number(g).values()) == 2
    print("H_l: 7l+1 vertices, 12l edges, bipartite, 2-connected, 2-degenerate for l=4,6,8,58,60")

def field(j):
    """F_{3^j}, elements 0..3^j-1 as base-3 digit vectors."""
    mod = {1: [0, 1], 2: [1, 0, 1], 3: [1, 2, 0, 1]}[j]  # x, x^2+1, x^3+2x+1
    q = 3**j; dig = [[(a//3**i) % 3 for i in range(j)] for a in range(q)]
    enc = lambda v: sum(c*3**i for i, c in enumerate(v))
    add = [[enc([(s+t) % 3 for s, t in zip(dig[a], dig[b])]) for b in range(q)] for a in range(q)]
    def mul(a, b):
        r = [0]*(2*j-1)
        for i, s in enumerate(dig[a]):
            for k, t in enumerate(dig[b]): r[i+k] = (r[i+k]+s*t) % 3
        for i in range(2*j-2, j-1, -1):
            c = r[i]
            for k in range(j+1): r[i-j+k] = (r[i-j+k]-c*mod[k]) % 3
        return enc(r[:j])
    M = [[mul(a, b) for b in range(q)] for a in range(q)]
    assert all(sorted(M[a]) == list(range(q)) for a in range(1, q))
    return q, add, M

def construction():
    for j in (1, 2, 3):
        q, add, M = field(j)
        co = [min(a, add[a][1], add[a][2]) for a in range(q)]        # coset of F_3 = {0,1,2}
        reps = sorted(set(co)); V = [(x, Y) for x in range(q) for Y in reps]; ix = {v: i for i, v in enumerate(V)}
        N = len(V); assert N == q*q//3
        A = np.array([[co[add[Y][B]] == co[M[a][x]] for (a, B) in V] for (x, Y) in V], dtype=np.int64)
        assert (A == A.T).all() and int(np.trace(A)) == q and (A.sum(1) == q).all()
        G = A - np.diag(np.diag(A)); assert G.sum()//2 == q*(N-1)//2
        neg = [M[2][a] for a in range(q)]
        third = lambda P, Q: ix[(neg[add[P[0]][Q[0]]], co[neg[add[P[1]][Q[1]]]])]
        nb = [set(np.nonzero(A[i])[0]) for i in range(N)]
        for i, k in combinations(range(N), 2):
            c = nb[i] & nb[k]
            assert len(c) == (0 if V[i][0] == V[k][0] else 3)
            if c:
                z = third(V[i], V[k]); assert z not in (i, k) and all(z in nb[w] for w in c)
                assert all((nb[u] & nb[v]) == {i, k, z} for u, v in combinations(c, 2))
        print(f"construction q={q}, N={N}: edges q(N-1)/2, codegree 0 or 3, doubly witnessed triples sum to 0")

def exponents():
    a, L = F(1, 7), None
    # a term n^e L^p is the pair (e, p)
    T = (a/2, F(-4)); D = (F(1, 2), F(1)); A = (a, F(0)); B = (2-F(3, 2)*a, F(-3, 2)); n = (F(1), F(0))
    m = lambda *ts: (sum(t[0]*k for t, k in ts), sum(t[1]*k for t, k in ts))
    assert B == m((n, F(3, 2)), (D, F(1, 2)), (T, F(1, 2)))
    S1 = m((n, 1), (D, 3), (A, -4)); S2 = m((T, 1), (n, 1), (D, 2), (A, -1)); S3 = m((B, 1), (A, 1))
    assert S1 == (2-a/2, 3) and S2 == (2-a/2, -2) and S3 == (2-a/2, F(-3, 2))
    assert [m((T, 1), (s, 1)) for s in (S1, S2, S3)] == [(2, -1), (2, -6), (2, F(-11, 2))]
    assert m((B, 1), (A, F(3, 2))) == (2, F(-3, 2))
    ok = [l for l in range(4, 100, 2) if F(4, l) < T[0]]
    assert ok[0] == 58 and F(4, 56) == T[0] and F(4, 58)-T[0] == F(-1, 406)
    # optimum of the method over a: t <= a/2 and t <= 1/2-3a
    assert max(min(F(i, 7000)/2, F(1, 2)-3*F(i, 7000)) for i in range(7001)) == F(1, 14)
    print("Section 3 exponents and log powers exact; first even l with 4/l < 1/14 is 58")

def walk_lemma(trials=300):
    """Trace inequalities of Lemma 3.3 on random weighted multigraphs with labels."""
    rng = np.random.default_rng(713); worst = 0
    for _ in range(trials):
        N = int(rng.integers(5, 11)); nl = 5; s = 2; k = int(rng.choice([4, 6, 8]))
        vl = [set(rng.choice(nl, s, replace=False)) for _ in range(N)]
        E = []
        for _ in range(60):
            u, v = rng.choice(N, 2, replace=False)
            if not vl[u] & vl[v]: E.append((u, v, float(rng.random()+.05), set(rng.choice(nl, s, replace=False))))
        if not E: continue
        W = np.zeros((N, N)); Wa = np.zeros((nl, N, N))
        for u, v, w, lab in E:
            W[u, v] += w; W[v, u] += w
            for a in lab: Wa[a, u, v] += w; Wa[a, v, u] += w
        keep = W.sum(1) > 0; W = W[keep][:, keep]; Wa = Wa[:, keep][:, :, keep]; vl = [vl[i] for i in range(N) if keep[i]]
        d = W.sum(1); sc = 1/np.sqrt(np.outer(d, d)); M = W*sc
        ind = np.array([[a in vl[i] for i in range(len(d))] for a in range(nl)], float)
        delta = max((Wa.sum(2)/d).max(), ((W @ ind.T)/d[:, None]).max())
        mp = np.linalg.matrix_power; bound = s*delta*np.trace(mp(M, k-2))
        for j in range(0, k-1):
            worst = max(worst, sum(np.trace(Wa[a]*sc @ mp(M, j) @ (Wa[a]*sc) @ mp(M, k-2-j)) for a in range(nl))/bound)
        for j in range(2, k-1):
            worst = max(worst, sum(np.trace(np.diag(ind[a]) @ mp(M, j) @ np.diag(ind[a]) @ mp(M, k-j)) for a in range(nl))/bound)
        assert np.trace(mp(M, k)) >= 1-1e-9
    assert worst <= 1+1e-9
    print(f"Lemma 3.3 trace bounds: {trials} random labelled multigraphs, largest ratio to the bound {worst:.3f}")

def final_ratio():
    # 3^(2i)/N_j is an odd power of three, so |ratio-1| >= 2/3 > 1/2
    assert min(abs(F(3)**(2*i-2*j+1)-1) for i in range(1, 12) for j in range(1, 12)) == F(2, 3)
    # powers of two stay away from 3
    assert min(abs(F(2)**e-3) for e in range(-10, 11)) == 1
    print("orders 3^(2i) keep |n/N_j - 1| >= 2/3; no power of two is within 1 of 3")

if __name__ == "__main__":
    graph_properties(); construction(); exponents(); walk_lemma(); final_ratio()
