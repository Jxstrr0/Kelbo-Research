"""Check (3.5): for vertex-disjoint cycles C, C' through cubic vertices,
P(C and C' are both components of xi) = 2^(l(C,C')-1) P(C comp) P(C' comp)."""
import random, sys
from fractions import Fraction
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from cutcorr import even_sets, links, connected

def simple_cycles(nv, edges):
    adj = {v: [] for v in range(nv)}
    for e, (a, b) in enumerate(edges):
        adj[a].append((b, e)); adj[b].append((a, e))
    cyc = set()
    def dfs(start, v, used_v, used_e):
        for w, e in adj[v]:
            if e in used_e: continue
            if w == start and len(used_e) >= 2:
                cyc.add((frozenset(used_v), frozenset(used_e | {e})))
            elif w > start and w not in used_v:
                dfs(start, w, used_v | {w}, used_e | {e})
    for s in range(nv): dfs(s, s, {s}, frozenset())
    return list(cyc)

rng = random.Random(7); checked = bad = 0
for _ in range(300):
    nv = rng.choice([6, 8, 10])
    # random simple cubic-ish graph
    for _ in range(100):
        stubs = [v for v in range(nv) for _ in range(3)]; rng.shuffle(stubs)
        edges = [(stubs[2*i], stubs[2*i+1]) for i in range(len(stubs)//2)]
        if all(a != b for a, b in edges) and len(set(tuple(sorted(e)) for e in edges)) == len(edges) and connected(nv, edges): break
    else: continue
    Z = even_sets(nv, edges); N = len(Z)
    cyc = simple_cycles(nv, edges)
    def ind(c): return lambda z: (z & sum(1 << e for e in c[1])) == sum(1 << e for e in c[1])
    for C in cyc:
        for C2 in cyc:
            if C[0] & C2[0]: continue
            m1 = sum(1 << e for e in C[1]); m2 = sum(1 << e for e in C2[1])
            p1 = Fraction(sum(1 for z in Z if z & m1 == m1), N)
            p2 = Fraction(sum(1 for z in Z if z & m2 == m2), N)
            p12 = Fraction(sum(1 for z in Z if z & (m1 | m2) == m1 | m2), N)
            l = links(nv, edges, set(C[0]), set(C2[0]))
            checked += 1; bad += p12 != Fraction(2) ** (l - 1) * p1 * p2
print("(3.5) checked disjoint cycle pairs:", checked, "failures:", bad)
