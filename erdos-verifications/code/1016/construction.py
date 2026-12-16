"""Check Proposition 5.1 of the KNT #1016 paper numerically.

Builds the paper's construction for each n, finds the extra chord when one
length is missing (searching chords from v0), and checks pancyclicity by
enumerating the cycle space of the compressed graph. Also checks the edge
count against floor(log2 n) + log* n + 1.
"""
import sys, math
import numpy as np

def logstar(n):
    j, t = 0, 1
    while n > t:
        j += 1; t = 2 ** t
    return j

def compress(n, chords):
    """Main cycle 0..n-1 plus chords. Returns (edges as (a,b,w), vertex list)."""
    br = sorted({x for c in chords for x in c})
    edges = []
    for i, a in enumerate(br):
        b = br[(i + 1) % len(br)]
        w = (b - a) % n or n
        edges.append((a, b, w))
    for a, b in chords:
        edges.append((a, b, 1))
    return edges, br

def cycle_lengths(n, chords):
    if not chords:
        return {n}
    edges, br = compress(n, chords)
    E = len(edges); assert E <= 63
    idx = {v: i for i, v in enumerate(br)}
    inc = [0] * len(br)
    for e, (a, b, w) in enumerate(edges):
        inc[idx[a]] |= 1 << e; inc[idx[b]] |= 1 << e
    nb = len(br)
    arcs = (1 << nb) - 1
    basis = [arcs]
    for k, (a, b) in enumerate(chords):
        # chord + arc from a forward to b
        m = 1 << (nb + k)
        i = idx[a]
        while br[i] != b:
            m |= 1 << i; i = (i + 1) % nb
        basis.append(m)
    S = np.zeros(1, dtype=np.uint64)
    for b in basis:
        S = np.concatenate([S, S ^ np.uint64(b)])
    ok = np.ones(len(S), dtype=bool)
    for m in inc:
        d = np.bitwise_count(S & np.uint64(m))
        ok &= (d == 0) | (d == 2)
    ok[0] = False
    S = S[ok]
    L = np.zeros(len(S), dtype=np.int64)
    for e, (a, b, w) in enumerate(edges):
        L += ((S >> np.uint64(e)) & np.uint64(1)).astype(np.int64) * w
    ends = [(idx[a], idx[b]) for a, b, w in edges]
    def connected(m):
        m = int(m); vs = set(); es = [e for e in range(E) if m >> e & 1]
        adj = {}
        for e in es:
            a, b = ends[e]; adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
        start = next(iter(adj)); seen = {start}; st = [start]
        while st:
            x = st.pop()
            for y in adj[x]:
                if y not in seen: seen.add(y); st.append(y)
        return len(seen) == len(adj)
    found = set()
    order = np.argsort(L, kind='stable')
    Ls = L[order]; Ss = S[order]
    starts = np.searchsorted(Ls, np.arange(0, n + 2))
    for ell in range(3, n + 1):
        for j in range(starts[ell], starts[ell + 1]):
            if connected(Ss[j]):
                found.add(ell); break
    return found

def construct(n):
    if n <= 6:
        ch = []
        if n >= 4: ch.append((0, 2))
        if n == 6: ch.append((0, 3))
        return ch, None
    k = 0
    while 2 ** (k + 1) + (k + 1) + 1 <= n: k += 1
    v = [2 ** i - 1 + i for i in range(k + 1)]
    ch = [(v[i], v[i + 1]) for i in range(k)] + [(v[0], v[k])]
    t = k
    while t > 2:
        j = math.ceil(math.log2(t)); assert j < t
        ch.append((v[0], v[j])); t = j
    extra = None
    lens = cycle_lengths(n, ch)
    missing = [l for l in range(3, n + 1) if l not in lens]
    if missing:
        assert len(missing) == 1, (n, missing)
        for p in range(2, n - 1):
            if p in (v[1],) or (0, p) in ch: continue
            if all(l in cycle_lengths(n, ch + [(0, p)]) for l in missing):
                extra = (0, p); ch.append(extra); break
        assert extra, n
    return ch, extra

if __name__ == '__main__':
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    extra_list = []
    worst = None
    for n in range(lo, hi + 1):
        ch, extra = construct(n)
        lens = cycle_lengths(n, ch)
        assert all(l in lens for l in range(3, n + 1)), n
        excess = len(ch)
        bound = int(math.floor(math.log2(n))) + logstar(n) + 1
        assert excess <= bound, (n, excess, bound)
        if extra: extra_list.append((n, extra))
        slack = bound - excess
        if worst is None or slack < worst[0]: worst = (slack, n, excess, bound)
    print(f"n in [{lo},{hi}]: all pancyclic, excess <= floor(log2 n)+log*n+1; min slack {worst}")
    print("extra chord needed at:", extra_list)
