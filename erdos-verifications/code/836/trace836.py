"""Erdos #836(ii): run Price's argument step by step on concrete hypergraphs and
check every intermediate claim. Exhaustive over 2-colourings, so only small n."""
import itertools, sys

def mono(e, blue):              # blue: frozenset of blue vertices
    k = len(e & blue)
    return k == 0 or k == len(e)

def two_colourable(H, V):
    for m in range(1 << len(V)):
        blue = frozenset(v for i, v in enumerate(V) if m >> i & 1)
        if not any(mono(e, blue) for e in H):
            return True
    return False

def intersecting(H):
    return all(e & f for e in H for f in H)

def edge_minimal(H, V):
    H = list(H)
    changed = True
    while changed:
        changed = False
        for e in H:
            K = [f for f in H if f != e]
            if not two_colourable(K, V):
                H = K; changed = True; break
    return H

def trace(name, H, V):
    H = [frozenset(e) for e in H]
    r = len(H[0]); assert all(len(e) == r for e in H)
    assert intersecting(H), "not intersecting"
    assert not two_colourable(H, V), "2-colourable"
    H = edge_minimal(H, V)
    t = max(len(e & f) for e, f in itertools.combinations(H, 2))
    worst = None
    for A in H:                            # run the argument for every choice of A
        rest = [f for f in H if f != A]
        best = None
        for m in range(1 << len(V)):
            blue = frozenset(v for i, v in enumerate(V) if m >> i & 1)
            if blue & A: continue           # A all red
            if any(mono(f, blue) for f in rest): continue
            if best is None or len(blue) < len(best): best = blue
        B = best; assert B is not None
        # every proper colouring of H-A makes A monochromatic (checked implicitly: H not 2-col)
        F = {}
        for x in A:
            nb = B | {x}
            cands = [f for f in rest if mono(f, nb) and f <= nb]
            assert cands, "no F_x"
            Fx = cands[0]
            assert Fx & A == {x} and (Fx - {x}) <= B and len(Fx - {x}) == r - 1
            F[x] = Fx
        assert len(set(F.values())) == r       # F_x distinct
        P = {x: F[x] - {x} for x in A}
        U = set().union(*P.values())
        for b in U:
            nb = B - {b}
            cands = [g for g in rest if not (g & nb)]
            assert cands, "no G_b"
            Gb = cands[0]; assert Gb & B == {b}
            d = sum(1 for x in A if b in P[x])
            miss = {y for y in A if b not in P[y]}
            assert miss <= Gb, "y not in G_b"
            assert d >= r - t, "d(b) < r-t"
        for x in A:
            lhs = sum(len(F[x] & F[y]) for y in A if y != x)
            mid = sum(len(P[x] & P[y]) for y in A if y != x)
            rhs = sum(sum(1 for y in A if b in P[y]) - 1 for b in P[x])
            assert lhs == mid == rhs
            assert (r - 1) * t >= lhs >= (r - 1) * (r - t - 1)
        worst = (len(B),)
    print(f"{name}: n={len(V)} r={r} |H|={len(H)} (edge-minimal) t={t} floor(r/2)={r//2} "
          f"-> all steps hold for every choice of A; t>=floor(r/2): {t >= r//2}")

fano = [{0,1,2},{0,3,4},{0,5,6},{1,3,5},{1,4,6},{2,3,6},{2,4,5}]
trace("Fano plane", fano, list(range(7)))
trace("complete K^(3)_5", [set(c) for c in itertools.combinations(range(5),3)], list(range(5)))
trace("complete K^(4)_7", [set(c) for c in itertools.combinations(range(7),4)], list(range(7)))
trace("complete K^(5)_9", [set(c) for c in itertools.combinations(range(9),5)], list(range(9)))

def alon(r):
    X = list(range(2*r-2)); edges = [set(c) for c in itertools.combinations(X, r)]
    ys = {}; nxt = 2*r-2
    for S in itertools.combinations(X, r-1):
        key = frozenset(S) if 0 in S else frozenset(set(X)-set(S))
        if key not in ys: ys[key] = nxt; nxt += 1
        edges.append(set(S) | {ys[key]})
    return edges, list(range(nxt))
for r in (3, 4):
    E, V = alon(r); trace(f"Alon r={r}", E, V)
