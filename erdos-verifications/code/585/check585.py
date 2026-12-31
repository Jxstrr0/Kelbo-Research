"""Finite sanity checks for Wang-Yu, hexagon 2612.05410v1 (Erdos #585).

These test exact identities, combinatorial bookkeeping and exponent arithmetic
only. They do not test the asymptotic probabilistic estimates.
Run: python3 check585.py   (standard library + numpy)
"""
import itertools, math, random
from fractions import Fraction as Fr
import numpy as np

rnd = random.Random(585)


def bip(n, d):
    """Random simple d-regular bipartite graph on n+n vertices, as a 0/1 matrix."""
    while True:
        A = np.zeros((n, n), int)
        for _ in range(d):
            for _ in range(500):
                p = rnd.sample(range(n), n)
                if all(A[i, p[i]] == 0 for i in range(n)):
                    break
            else:
                break
            for i in range(n):
                A[i, p[i]] = 1
        else:
            return A


def circ(n, d):
    """d-regular bipartite graph: random shifts, rows and columns permuted, then random switchings."""
    sh = rnd.sample(range(n), d)
    r, c = rnd.sample(range(n), n), rnd.sample(range(n), n)
    A = np.zeros((n, n), int)
    for i in range(n):
        for t in sh:
            A[r[i], c[(i + t) % n]] = 1
    for _ in range(20 * n * d):
        i, k, j, l = rnd.randrange(n), rnd.randrange(n), rnd.randrange(n), rnd.randrange(n)
        if A[i, j] and A[k, l] and not A[i, l] and not A[k, j]:
            A[i, j] = A[k, l] = 0
            A[i, l] = A[k, j] = 1
    assert (A.sum(0) == d).all() and (A.sum(1) == d).all()
    return A


# ---------- exponent ledger, in powers of d, unit u (Sections 6-8) ----------
def ledger():
    K, l, t1 = 1, 100, 10**5
    t2, h = 100 * t1, 1000 * 100 * t1
    LI, LII = 8, 5 * t1
    p = -100 * t2
    rows = [
        ("(4.1) at l: -0.43l <= -43", -0.43 * l, -43),
        ("Lemma 6.2: L(i) <= d^t2", LI, t2),
        ("Lemma 6.2: L(ii) <= d^t2", LII, t2),
        ("6.2 record: 2L+40l+h(-0.95) <= p/2", 2 * t2 + 40 * l * 1.1 - 0.95 * h, p / 2),
        ("6.2 excluded weight (T^2 <= K^0.1): <= K^3 L^2", 0.1 + 2 * 1.1, 3),
        ("6.2(i) forced: K^3 L^2 K^-43", 3 + 2 * LI - 43, -7),
        ("6.2(i) forced tail: p/4", p / 4, -7),
        ("6.2(i) optional: 1/L", -LI, -7),
        ("6.2(ii) A1: d^(3t1)/L", 3 * t1 - LII, t1 / 4),
        ("6.2(ii) A2: K^3 L^2", 3 + 2 * LII, t2 / 4),
        ("6.2(ii) A2 tail: p/4 + 3t2", p / 4 + 3 * t2, t2 / 4),
        ("7.1: beta(X) = K^(1.1) K^-5", 1.1 - 5, -3),
        ("8.1: d^(t/4) d^(-0.9t) at t1", (0.25 - 0.9) * t1, -t1 / 2),
        ("8.1: one step alpha K^2000", -0.9 * t1 / 10 + 2000, -1),
        ("8.1: total alpha(3d)^2s K^2000 d^(-t1/2)",
         -0.9 * t1 / 10 + 2.2 * t1 / 10 + 2000 - t1 / 2, -1),
        ("8.2: relation degree <= K^2000", 2 * (6 * l * 1.1 + 9.1), 2000),
        ("(8.2): (C/d)^l <= K^-90", -0.95 * l, -90),
        ("9: beta(P0 u C) <= K^-5", -5.9, -5),
    ]
    bad = [r[0] for r in rows if not r[1] <= r[2] + 1e-9]
    print("exponent ledger: %d inequalities, failures: %s" % (len(rows), bad))
    print("bisection factor 0.999*2^(1/40) = %.5f > 1" % (0.999 * 2 ** (1 / 40)))


# ---------- (6.3) and chain identities, exact rationals ----------
def switch_test(trials=400):
    done = 0
    while done < trials:
        n = rnd.randint(4, 7)
        d = rnd.randint(3, n)
        A = bip(n, d)
        # doubly stochastic non-uniform weights: average of matchings
        p = [[Fr(0)] * n for _ in range(n)]
        perms = [q for q in itertools.permutations(range(n)) if all(A[i, q[i]] for i in range(n))]
        ch = [rnd.choice(perms) for _ in range(9)]
        for q in ch:
            for i in range(n):
                p[i][q[i]] += Fr(1, 9)
        sup = [q for q in perms if all(p[i][q[i]] > 0 for i in range(n)) and all(p[i][q[i]] < 1 for i in range(n))]
        if not sup:
            continue
        F = rnd.choice(sup)
        W = lambda F: math.prod((p[i][F[i]] * (1 - p[i][F[i]]) for i in range(n)), start=Fr(1))
        Q = lambda F, i, j: Fr(0) if i == j else p[i][F[j]] / (1 - p[i][F[i]])
        assert all(sum(Q(F, i, j) for j in range(n)) == 1 for i in range(n))
        for j in range(n):  # stationarity of 1-s_i
            assert sum((1 - p[i][F[i]]) * Q(F, i, j) for i in range(n)) == 1 - p[j][F[j]]
        k = rnd.randint(2, n)
        c = rnd.sample(range(n), k)
        pr = math.prod((Q(F, c[a], c[(a + 1) % k]) for a in range(k)), start=Fr(1))
        if pr == 0:
            continue
        G = list(F)
        for a in range(k):
            G[c[a]] = F[c[(a + 1) % k]]
        rc = [c[0]] + c[:0:-1]
        if any(p[i][G[i]] == 1 for i in range(n)):
            continue
        rp = math.prod((Q(G, rc[a], rc[(a + 1) % k]) for a in range(k)), start=Fr(1))
        assert W(F) * pr == W(G) * rp
        assert G.index(F[c[0]]) == rc[1]  # first reverse move goes to F'^{-1}(y)
        H = list(G)
        for a in range(k):
            H[rc[a]] = G[rc[(a + 1) % k]]
        assert H == list(F)
        done += 1
    print("(6.3), stationarity, inverse map, first reverse move: %d exact cases ok" % done)


# ---------- Lemma 6.1, exact edge marginals of the weighted matching law ----------
def marginals():
    out = []
    for n, d in [(12, 3), (12, 4), (12, 6), (12, 8), (12, 10)]:
        worst = 0
        for _ in range(4):
            A = circ(n, d)
            w = (1 / d) * (1 - 1 / d)
            up = [0.0] * (1 << n); up[0] = 1
            for S in range(1 << n):
                if up[S]:
                    i = bin(S).count("1")
                    if i < n:
                        for j in range(n):
                            if A[i, j] and not S >> j & 1:
                                up[S | 1 << j] += up[S] * w
            dn = [0.0] * (1 << n); full = (1 << n) - 1; dn[full] = 1
            for S in range(full, -1, -1):
                i = bin(S).count("1")
                if i < n:
                    dn[S] = sum(dn[S | 1 << j] * w for j in range(n) if A[i, j] and not S >> j & 1)
            marg = np.zeros((n, n))
            for S in range(full):
                i = bin(S).count("1")
                for j in range(n):
                    if A[i, j] and not S >> j & 1:
                        marg[i, j] += up[S] * w * dn[S | 1 << j]
            worst = max(worst, d * marg.max() / up[full])
        out.append("d=%d: %.2f" % (d, worst))
    print("illustration only, max d*Pr(e in F), n=12:", ", ".join(out))


# ---------- Lemma 7.2, exhaustive ----------
def lemma72():
    def build(s, lens):
        fixed, cyc, node = [], [], itertools.count(2 * s)
        ent = [i for i in range(s)]            # current loose end of each strand
        for i in range(s - 1):
            I1, O1, I2, O2 = (next(node) for _ in range(4))
            c = [I1, O1, I2, O2]
            while len(c) < lens[i]:
                z, w = next(node), next(node)  # l,x,r -> l,z,x,w,r at random place
                a = rnd.randrange(len(c))
                c = c[a:] + c[:a]
                c = [c[0], z, c[1], w] + c[2:]
                fixed.append((z, w))
            cyc.append(c)
            fixed.append((ent[i], I1)); ent[i] = O1
            fixed.append((ent[i + 1], I2)); ent[i + 1] = O2
        fixed += [(ent[i], s + i) for i in range(s)]
        return fixed, cyc, next(node)

    def pairings(v):
        if not v:
            yield []
            return
        for i in range(1, len(v)):
            for r in pairings(v[1:i] + v[i + 1:]):
                yield [(v[0], v[i])] + r
    cnt = 0
    for s in range(1, 5):
        for lens in itertools.product((4, 6, 8), repeat=s - 1):
            fixed, cyc, N = build(s, lens)
            cover = sorted(x for e in fixed for x in e)
            assert cover == list(range(N))
            for out in pairings(list(range(2 * s))):
                ok = False
                for ch in itertools.product((0, 1), repeat=s - 1):
                    E = fixed + out
                    for c, b in zip(cyc, ch):
                        E = E + [(c[(2 * a + b) % len(c)], c[(2 * a + b + 1) % len(c)]) for a in range(len(c) // 2)]
                    adj = [[] for _ in range(N)]
                    for idx, (a, b) in enumerate(E):
                        adj[a].append((b, idx)); adj[b].append((a, idx))
                    assert all(len(x) == 2 for x in adj)
                    v, e, k = 0, None, 0
                    while True:
                        v, e = next((y, i) for y, i in adj[v] if i != e)
                        k += 1
                        if v == 0:
                            break
                    if k == N:
                        ok = True
                        break
                assert ok
                cnt += 1
    print("Lemma 7.2: every outside pairing closes to one cycle, %d cases (s<=4, lengths 4,6,8)" % cnt)


# ---------- Lemma 8.1 rotation bookkeeping ----------
def rotations(trials=300):
    steps = joins = 0
    for _ in range(trials):
        n = rnd.randint(8, 16)
        A = bip(n, rnd.randint(4, 6))
        nb = [[n + j for j in range(n) if A[i, j]] for i in range(n)] + [[i for i in range(n) if A[i, j]] for j in range(n)]
        f = [set() for _ in range(2 * n)]
        def comp(a):
            seen, st = {a}, [a]
            while st:
                x = st.pop()
                for y in f[x]:
                    if y not in seen:
                        seen.add(y); st.append(y)
            return seen
        for a in range(2 * n):
            for b in nb[a]:
                if len(f[a]) < 2 and len(f[b]) < 2 and b not in comp(a) and rnd.random() < .5:
                    f[a].add(b); f[b].add(a)
        lab = {}                                  # label id -> vertex
        for v in range(2 * n):
            for _ in range(2 - len(f[v])):
                lab[len(lab)] = v
        for L in list(lab):
            if L not in lab:
                continue
            prev = None
            for _ in range(rnd.randint(1, 6)):
                w = lab[L]
                ch = [v for v in nb[w] if v not in f[w] and v != prev]
                if not ch:
                    break
                v = rnd.choice(ch)
                if not f[v]:
                    f[w].add(v); f[v].add(w)
                    del lab[L]
                    del lab[next(x for x in lab if lab[x] == v)]
                    joins += 1
                    done = True
                else:
                    done = False
                    if v in comp(w):              # neighbour of v on the side of w
                        for x in f[v]:
                            f[v].discard(x); f[x].discard(v)
                            good = w in comp(x)
                            f[v].add(x); f[x].add(v)
                            if good:
                                w2 = x
                                break
                    else:
                        w2 = min(f[v])
                    f[v].discard(w2); f[w2].discard(v)
                    f[w].add(v); f[v].add(w)
                    lab[L] = w2
                    assert w2 != w
                    prev = v
                    steps += 1
                cnt = [0] * (2 * n)
                for x in lab.values():
                    cnt[x] += 1
                assert all(cnt[x] + len(f[x]) == 2 for x in range(2 * n))
                e = sum(map(len, f)) // 2
                comps = len({min(comp(x)) for x in range(2 * n)})
                assert comps == 2 * n - e         # acyclic
                if done:
                    break
    print("Lemma 8.1: %d rotations and %d joins keep a linear forest with correct labels" % (steps, joins))


# ---------- Section 4 and 5 identities and pointwise inequalities ----------
def analytic():
    for _ in range(300):
        n = rnd.randint(5, 9)
        A = bip(n, rnd.randint(3, 5))
        N = 2 * n
        M = np.zeros((N, N)); M[:n, n:] = A; M[n:, :n] = A.T
        keep = np.array([rnd.random() < .95 for _ in range(N)], float)
        d = M.sum(1); P = M / d[:, None]
        r = np.random.default_rng(rnd.randrange(10**9))
        p = r.uniform(.3, 1, N); X = (r.random(N) < p) * 1.0
        g = r.normal(size=N); h = r.normal(size=N) * X; w = h / p
        gr = lambda f: f[:, None] - f[None, :]
        F = lambda a, b: (M * np.outer(X / p, X / p) * gr(a) * gr(b)).sum() / 2
        R = (M * (X / p - 1)[None, :] * gr(g)).sum(1) / d
        assert abs(F(g, h) - (d * w * (g - P @ g + R)).sum()) < 1e-8
        Nn = (d * h * h * X / p).sum()
        Fh = ((h * h / p) * (M @ (X / p))).sum() - (d * w * (P @ w)).sum()
        assert abs(F(h, h) - Fh) < 1e-8
        # (4.2), both parts, in the exact form derived, on the span of |lambda| >= nu
        S = np.sqrt(d); ev, U = np.linalg.eigh(M / np.outer(S, S))
        nu, i = .2, 3
        idx = abs(ev) >= nu
        G = (U[:, idx] @ r.normal(size=idx.sum())) / S
        B = r.random(N) < .3
        beta = lambda k: np.linalg.matrix_power(P, k)[:, B].sum(1).max()
        nn = (d * G * G).sum()
        assert (d * G * G)[B].sum() <= beta(i) * nu ** (-2 * i) * nn + 1e-9
        Ex = (M * gr(G) ** 2).sum(1)
        assert Ex[B].sum() <= 4 * beta(i) * nu ** (-2 * i) * nn + 1e-9
        # Lemma 5.3 identity with arbitrary S*, deleted set Z, excess set B2
        eps = np.r_[np.ones(n), -np.ones(n)]
        D, rho = d.mean(), .1
        q = (1 - rho) * d / D
        ret = (r.random(N) < .8) * 1.0
        B2 = ret * (r.random(N) < .2)
        f = (r.random(N) < .5) * 1.0
        z = eps * D * (ret - q) / d
        a = (M[:n] * np.outer(f[:n], 1 - f)).sum(); b = (M[n:] * np.outer(f[n:], 1 - f)).sum()
        jS = (eps * f * ret * (1 - B2)).sum()
        assert abs(D * jS - ((1 - rho) * (a - b) + (d * f * z).sum() - D * (eps * B2 * f).sum())) < 1e-8
    t = np.linspace(-3, 4, 1401)
    phi = lambda x: np.where(x < 0, 0, np.where(x > 1, 1, 3 * x**2 - 2 * x**3))
    for fx in (0., 1.):
        assert (abs(phi(t) - fx) <= 3 * (t - fx) ** 2 + 1e-12).all()
        a, b = np.meshgrid(t, t)
        assert (abs(phi(a) - phi(b)) <= 6 * abs(a - b) * (abs(a - fx) + abs(a - b)) + 1e-12).all()
    print("Sections 4-5: F(g,h), F(h), (4.2), Lemma 5.3 identity, phi inequalities ok (300 graphs)")


# ---------- Lemma 5.4 deterministic part: trails, blocks, degrees ----------
def trails(trials=40):
    worst = 0
    for _ in range(trials):
        n, d, L = 60, rnd.choice((24, 30, 40)), rnd.choice((3, 5, 8))
        A = circ(n, d)
        E = [(i, j) for i in range(n) for j in range(n) if A[i, j] and rnd.random() < .8]
        at = {}
        for k, (i, j) in enumerate(E):
            at.setdefault(("L", i), []).append(k); at.setdefault(("R", j), []).append(k)
        blocks, link, leftp = {}, {}, []
        def pair(a, b, side):
            link[(a, side)] = b; link[(b, side)] = a
        for (side, v), inc in at.items():
            rnd.shuffle(inc)
            if side == "R":
                bl = [inc[a:a + 5] for a in range(0, len(inc), 5)]
                blocks[v] = bl
                rest = []
                for b in bl:
                    for a in range(0, len(b) - 1, 2):
                        pair(b[a], b[a + 1], "R")
                    if len(b) % 2:
                        rest.append(b[-1])
                inc = rest
            for a in range(0, len(inc) - 1, 2):
                pair(inc[a], inc[a + 1], side)
        # walk trails, collecting left pairings in order
        def walk():
            seen, out = set(), []
            starts = [k for k in range(len(E)) if (k, "L") not in link or (k, "R") not in link] + list(range(len(E)))
            for k in starts:
                if k in seen:
                    continue
                side = "L" if (k, "R") not in link else "R"
                if (k, "L") not in link and (k, "R") in link:
                    side = "R"
                tr, lp, c, s = [k], [], k, side
                seen.add(k)
                closed = False
                while (c, s) in link:
                    c2 = link[(c, s)]
                    if s == "L":
                        lp.append((c, c2))
                    if c2 == k:
                        closed = True
                        break
                    c = c2; tr.append(c); seen.add(c)
                    s = "R" if s == "L" else "L"
                out.append((tr, lp, closed))
            return out
        groups = []
        for tr, lp, cl in walk():
            if len(lp) >= L:
                m = len(lp) // L
                g = [lp[a * L:(a + 1) * L] for a in range(m)]
                g[-1] += lp[m * L:]
                groups += g
        assert all(L <= len(g) < 2 * L for g in groups)
        # integral assignment by augmenting paths, capacity ceil(d_x/(2L))
        cap = {v: math.ceil(int(A[v].sum()) / (2 * L)) for v in range(n)}
        load, asg = {v: [] for v in range(n)}, {}
        def aug(g, vis):
            for (a, b) in groups[g]:
                v = E[a][0]
                if v in vis:
                    continue
                vis.add(v)
                if len(load[v]) < cap[v]:
                    load[v].append(g); asg[g] = (a, b); return True
                for o in list(load[v]):
                    load[v].remove(o)
                    if aug(o, vis):
                        load[v].append(g); asg[g] = (a, b); return True
                    load[v].append(o)
            return False
        assert all(aug(g, set()) for g in range(len(groups)))
        for a, b in asg.values():
            del link[(a, "L")], link[(b, "L")]
        sg = {}
        for tr, lp, cl in walk():
            assert len(tr) <= 10 * L and (not cl or len(tr) % 2 == 0)
            worst = max(worst, len(tr) / L)
            s0 = rnd.choice((-1, 1))
            for t, e in enumerate(tr):
                sg[e] = s0 * (-1) ** t
        for v, bl in blocks.items():
            assert all(abs(sum(sg[e] for e in b)) <= 1 for b in bl)
        for (side, v), inc in at.items():
            full = int(A[v].sum() if side == "L" else A[:, v].sum())
            assert abs(sum(sg[e] for e in inc)) <= 1 + 2 * math.ceil(full / (2 * L))
    print("Lemma 5.4: trail cutting, block and degree bounds ok (%d graphs, longest trail %.1f L)" % (trials, worst))


if __name__ == "__main__":
    import sys
    parts = dict(ledger=ledger, switch=switch_test, lemma72=lemma72, rotations=rotations,
                 analytic=analytic, trails=trails, marginals=marginals)
    for name in sys.argv[1:] or parts:
        parts[name]()
