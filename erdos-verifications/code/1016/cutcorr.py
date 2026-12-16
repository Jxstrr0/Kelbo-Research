"""Brute-force checks of the cut-correlation identity (2.2)/(3.5), Lemma 2.1
(single-vertex partners) and the Ihara-Bass eigenvector step of section 3.3,
on random small multigraphs. Exact arithmetic via enumeration of the cycle space."""
import random, itertools
import numpy as np
from fractions import Fraction

def even_sets(nv, edges):
    """All even edge sets (as int masks) of a multigraph; loops allowed."""
    E = len(edges)
    # basis of cycle space via Gaussian elimination on incidence constraints
    out = []
    for m in range(1 << E):
        deg = [0] * nv
        for e in range(E):
            if m >> e & 1:
                a, b = edges[e]
                if a != b: deg[a] ^= 1; deg[b] ^= 1
        if not any(deg): out.append(m)
    return out

def components(vs, edges):
    vs = set(vs); adj = {v: set() for v in vs}
    for a, b in edges:
        if a in vs and b in vs: adj[a].add(b); adj[b].add(a)
    comps, seen = [], set()
    for v in vs:
        if v in seen: continue
        st, c = [v], {v}; seen.add(v)
        while st:
            x = st.pop()
            for y in adj[x]:
                if y not in seen: seen.add(y); c.add(y); st.append(y)
        comps.append(c)
    return comps

def connected(nv, edges):
    return len(components(range(nv), edges)) == 1

def cutmask(edges, A):
    m = 0
    for e, (a, b) in enumerate(edges):
        if (a in A) != (b in A): m |= 1 << e
    return m

def links(nv, edges, A, B):
    direct = sum(1 for a, b in edges if (a in A and b in B) or (a in B and b in A))
    rest = set(range(nv)) - A - B
    k = 0
    for c in components(rest, edges):
        ta = any((a in c and b in A) or (b in c and a in A) for a, b in edges)
        tb = any((a in c and b in B) or (b in c and a in B) for a, b in edges)
        k += ta and tb
    return direct + k

def rand_graph(nv, ne, rng, loops=True):
    while True:
        edges = []
        for _ in range(ne):
            a = rng.randrange(nv); b = rng.randrange(nv)
            if a == b and not loops: continue
            edges.append((a, b))
        if connected(nv, edges): return edges

def connected_subsets(nv, edges, maxsize):
    out = []
    for s in range(1, maxsize + 1):
        for c in itertools.combinations(range(nv), s):
            c = set(c)
            if len(components(c, edges)) == 1: out.append(frozenset(c))
    return out

def check_22(trials, rng):
    bad = 0; n = 0
    for _ in range(trials):
        nv = rng.randint(4, 8); ne = rng.randint(nv, nv + 7)
        edges = rand_graph(nv, ne, rng)
        Z = even_sets(nv, edges); N = len(Z)
        regs = connected_subsets(nv, edges, 3)
        rng.shuffle(regs)
        for A in regs[:6]:
            for B in regs[:12]:
                if A & B: continue
                ca, cb = cutmask(edges, A), cutmask(edges, B)
                pa = Fraction(sum(1 for z in Z if not z & ca), N)
                pb = Fraction(sum(1 for z in Z if not z & cb), N)
                pab = Fraction(sum(1 for z in Z if not z & (ca | cb)), N)
                l = links(nv, edges, set(A), set(B))
                n += 1
                if pab != Fraction(2) ** (l - 1) * pa * pb: bad += 1
    return n, bad

def check_lemma21(trials, rng):
    """Single-vertex partners w of a connected region A: #{w : l(A,w) >= 3} <= d(A)."""
    worst = 0; n = 0
    for _ in range(trials):
        nv = rng.randint(5, 12); ne = rng.randint(nv + 2, 3 * nv)
        edges = rand_graph(nv, ne, rng, loops=False)
        for A in connected_subsets(nv, edges, 2)[:10]:
            d = bin(cutmask(edges, A)).count('1')
            exc = [w for w in range(nv) if w not in A and links(nv, edges, set(A), {w}) >= 3]
            # exceptional w's are pairwise disjoint singletons: Lemma 2.1 says <= d
            n += 1
            worst = max(worst, len(exc) - d)
    return n, worst

def check_ihara(trials, rng):
    """Section 3.3: null vector u of M(t)=t^2 I - tA + D - I gives a B-eigenvector f(i,j)=t u_j - u_i."""
    maxres = 0.0; n = 0
    for _ in range(trials):
        nv = rng.randint(6, 14)
        # random simple graph with max degree 3
        edges = set()
        deg = [0] * nv
        pairs = [(a, b) for a in range(nv) for b in range(a + 1, nv)]; rng.shuffle(pairs)
        for a, b in pairs:
            if deg[a] < 3 and deg[b] < 3: edges.add((a, b)); deg[a] += 1; deg[b] += 1
        A = np.zeros((nv, nv))
        for a, b in edges: A[a, b] = A[b, a] = 1
        D = np.diag(A.sum(1))
        dirs = [(a, b) for a, b in edges] + [(b, a) for a, b in edges]
        ix = {e: i for i, e in enumerate(dirs)}
        B = np.zeros((len(dirs), len(dirs)))
        for (i, j) in dirs:
            for (j2, k) in dirs:
                if j2 == j and k != i: B[ix[(i, j)], ix[(j2, k)]] = 1
        v = nv; dJ = (3 * np.ones(nv) - A.sum(1)).sum()
        t0 = 2 - dJ / v
        lam = lambda t: np.linalg.eigvalsh(t * t * np.eye(nv) - t * A + D - np.eye(nv))[0]
        if not (lam(t0) <= 1e-12 and lam(2.0) >= -1e-12): raise SystemExit("sign condition fails")
        lo, hi = t0, 2.0
        if lam(lo) >= -1e-12: t = lo
        else:
            for _ in range(200):
                mid = (lo + hi) / 2
                if lam(mid) < 0: lo = mid
                else: hi = mid
            t = hi
        w, U = np.linalg.eigh(t * t * np.eye(nv) - t * A + D - np.eye(nv))
        u = U[:, 0]
        f = np.array([t * u[j] - u[i] for (i, j) in dirs])
        res = np.linalg.norm(B @ f - t * f) / np.linalg.norm(f)
        # nonreal eigenvalues of B have modulus <= sqrt(2)
        ev = np.linalg.eigvals(B)
        nonreal = ev[np.abs(ev.imag) > 1e-8]
        if len(nonreal) and np.abs(nonreal).max() > np.sqrt(2) + 1e-6: raise SystemExit("nonreal > sqrt2")
        maxres = max(maxres, res); n += 1
    return n, maxres

if __name__ == '__main__':
    rng = random.Random(1016)
    print("(2.2) zero-cut ratio = 2^(l-1): checked pairs, failures =", check_22(60, rng))
    print("Lemma 2.1 (singleton partners): checked regions, max(#exceptional - d) =", check_lemma21(150, rng))
    print("Sec 3.3 Ihara-Bass eigenvector: graphs, max relative residual =", check_ihara(200, rng))
