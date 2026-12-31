"""Lemma 3.1 tested as a statement, not through its proof: for finitely supported F with TV(F, F+6u_j) <= 1/6,
and for EVERY corner rule q_j(previous signs) in {-1/4, 1/4}, look at all 2^n sign words and ask whether some
mu + sum (q_j + e_j) u_j lies in conv supp F. Exact arithmetic. Then a control in which the TV hypothesis is dropped."""
import random
from multiprocessing import Pool
from fractions import Fraction as Q
from itertools import product
def tv(F, v):
    keys = set(F) | {(x + v[0], y + v[1]) for x, y in F}
    return sum(abs(F.get(k, 0) - F.get((k[0] - v[0], k[1] - v[1]), 0)) for k in keys) / 2
def hull(P):
    P = sorted(P)
    if len(P) == 1: return P
    cr = lambda o, a, b: (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    def half(P):
        H = []
        for p in P:
            while len(H) > 1 and cr(H[-2], H[-1], p) <= 0: H.pop()
            H.append(p)
        return H[:-1]
    return half(P) + half(P[::-1])
def inside(H, p):
    n = len(H)
    if n == 1: return tuple(p) == tuple(H[0])
    if n == 2:
        (a, b), (c, d) = H
        return (c-a)*(p[1]-b) == (d-b)*(p[0]-a) and min(a, c) <= p[0] <= max(a, c) and min(b, d) <= p[1] <= max(b, d)
    return all((H[(i+1) % n][0]-H[i][0])*(p[1]-H[i][1]) - (H[(i+1) % n][1]-H[i][1])*(p[0]-H[i][0]) >= 0 for i in range(n))
def make(wx, wy, skew):
    F = {}
    for x in range(-wx, wx + 1):
        for y in range(-wy, wy + 1):
            m = (wx + 1 - abs(x))**2 * (wy + 1 - abs(y))**2 * 1000
            m = int(m * (1 + skew * (random.random() - .5)))
            if random.random() < skew / 20: m = 0
            if m: F[x, y] = m
    s = sum(F.values()); return {k: Q(v, s) for k, v in F.items()}
def ok_all_rules(F, U):
    n = len(U); mu = [sum(k[i] * p for k, p in F.items()) for i in (0, 1)]; H = hull(list(F))
    prefixes = [w for j in range(n) for w in product((1, -1), repeat=j)]
    bad = tot = 0
    for c in product((Q(-1, 4), Q(1, 4)), repeat=len(prefixes)):
        q = dict(zip(prefixes, c)); tot += 1; good = False
        for e in product((1, -1), repeat=n):
            x, y = mu
            for j in range(n):
                t = q[e[:j]] + e[j]; x += t * U[j][0]; y += t * U[j][1]
            if inside(H, (x, y)): good = True; break
        bad += not good
    return bad, tot
def one(case):
    random.seed(1770000 + case); dim2 = case % 3 > 0
    U = [random.choice([(1, 0), (0, 1), (1, 1), (1, -1), (0, 0)] if dim2 else [(1, 0), (0, 0)]) for _ in range(3)]
    w0 = 20
    while True:                                   # smallest box tried that meets the hypothesis
        F = make(w0, w0 if dim2 else 0, random.choice([0, .3, .6]))
        T = max(tv(F, (6*a, 6*b)) for a, b in U)
        if T <= Q(1, 6): return (*ok_all_rules(F, U), T)
        w0 += 5
if __name__ == "__main__":
    # control: hull [-1/5, 1/5], but an odd number of unit steps with shifts of size 1/4 never lands within 1/5 of 0
    b, t = ok_all_rules({(Q(-1, 5), 0): Q(1, 2), (Q(1, 5), 0): Q(1, 2)}, [(1, 0)] * 3)
    print(f"control, F = two points at +-1/5 (TV = 1): {b} of {t} shift rules have no valid sign word")
    with Pool(4) as p: R = p.map(one, range(60), chunksize=1)
    print(f"hypothesis holds: {len(R)} distributions, {sum(r[1] for r in R)} shift rules, "
          f"failures {sum(r[0] for r in R)}, largest TV used {float(max(r[2] for r in R)):.4f} (limit 0.1667)")
    assert b == t and not any(r[0] for r in R)
