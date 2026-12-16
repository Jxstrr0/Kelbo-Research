"""Independent check of Lemma 1 of Ducz-Varga (arXiv:2606.28157v1): chi_gf(G29) > 4.
Written from scratch for this verification; does not import or run the authors' code or unpickle
their .npy files. Run: python3 -I check1070.py DATA_DIR (about 20 s), where DATA_DIR holds congruences.txt and
rational_dual.txt from github.com/danielvarga/udg-independence-ratio at commit 9a8ae2a, folder
snail_reproduction/ (plain text, parsed only; their SHA-256 is checked first). Other inputs:
vertex coordinates transcribed from the paper (p, q) and from the Lean file G29Vertices.lean
(the 27 Moser-lattice vertices, as text)."""
import os, sys, re, ast, itertools, time
from fractions import Fraction as F
import numpy as np
import mpmath
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # field.py sits beside this file
from field import K
mpmath.mp.dps = 60
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "data")
import hashlib
SHA256 = {"congruences.txt": "f6374e5f79cd4565c36c613656d3b75410c9258a010bf859a1c7cff526f87110",
          "rational_dual.txt": "c30e2b3d3e7b50c01fe3bcdc17df80cf7053f0e73a756ec9965088c8dd50c106"}
for fn, h in SHA256.items():
    got = hashlib.sha256(open(os.path.join(DATA, fn), "rb").read()).hexdigest()
    assert got == h, (fn, got)
print("input files match the SHA-256 of upstream commit 9a8ae2a")
t0 = time.time()
s3, s5, s11, s33, s15, s165 = K.sq(3), K.sq(5), K.sq(11), K.sq(33), K.sq(15), K.sq(165)
half = F(1, 2)
# complex numbers as (re, im) pairs over K
def c(re, im=None): return (re if isinstance(re, K) else K.q(re), (im if isinstance(im, K) else K.q(im or 0)))
def cadd(a, b): return (a[0] + b[0], a[1] + b[1])
def cmul(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def cscale(k, a): return (a[0] * k, a[1] * k)
w1 = (K.q(half), s3 * half)                      # omega_1 = 1/2 + i sqrt3/2
w3 = (K.q(F(5, 6)), s11 * F(1, 6))               # omega_3 = 5/6 + i sqrt11/6
w13 = cmul(w1, w3)
def lat(a, b, cc, d):  # a + b w1 + cc w3 + d w1 w3
    z = c(a)
    for coef, w in ((b, w1), (cc, w3), (d, w13)):
        z = cadd(z, cscale(K.q(coef), w))
    return z
# p from the paper (section 4)
p = cadd(lat(3, F(17, 8), F(-7, 8), 2), cmul((s5, K.q(0)), lat(F(-1, 4), F(1, 8), F(-1, 8), F(1, 4))))
# q from the paper: 11/4 + 13/8 w1 - 1/8 w3 + 2 w1w3 + (eta/8)(-w1 + w3 + w1w3), eta = i r
eta = (K.q(0), K.r())
q = cadd(lat(F(11, 4), F(13, 8), F(-1, 8), 2), cmul(cscale(K.q(F(1, 8)), eta), lat(0, -1, 1, 1)))
# Lean vtx 0 and vtx 1, transcribed (to compare with the paper)
r = K.r()
p_lean = (F(25, 6) + s5 * F(-3, 16) + s33 * F(-1, 6) + s165 * F(-1, 48), s15 * F(1, 6) + s11 * F(1, 48) + s3 * F(91, 48))
q_lean = (F(103, 24) + s33 * F(-1, 6) + r * s3 * F(1, 96) + r * s11 * F(-1, 32),
          r * F(3, 32) + r * s33 * F(-1, 96) + s11 * F(7, 48) + s3 * F(79, 48))
for name, a, b in (("p", p, p_lean), ("q", q, q_lean)):
    assert (a[0] - b[0]).is_zero() and (a[1] - b[1]).is_zero(), name
print("paper formulas for p, q equal the Lean vertices exactly")
base = [(F(14,3),0,2,F(1,3)),(F(9,2),0,2,F(1,2)),(F(47,12),F(-1,12),F(23,12),F(1,12)),(F(19,4),F(-1,12),F(23,12),F(1,4)),
 (F(55,12),F(-1,12),F(23,12),F(5,12)),(F(67,12),F(-1,12),F(23,12),F(5,12)),(F(61,12),F(-1,12),F(29,12),F(5,12)),
 (F(59,12),F(-1,12),F(17,12),F(7,12)),(F(65,12),F(-1,12),F(23,12),F(7,12)),(F(59,12),F(-1,12),F(29,12),F(7,12)),
 (F(16,3),F(-1,6),F(7,3),F(1,6)),(F(17,3),F(-1,6),F(11,6),F(1,3)),(F(25,6),F(-1,6),F(7,3),F(1,3)),(F(31,6),F(-1,6),F(7,3),F(1,3)),
 (F(11,2),F(-1,6),F(11,6),F(1,2)),(5,F(-1,6),F(7,3),F(1,2)),(F(13,3),F(-1,6),F(11,6),F(2,3)),(F(29,6),F(-1,6),F(7,3),F(2,3)),
 (F(31,6),F(-1,6),F(11,6),F(5,6)),(F(61,12),F(-1,4),F(5,4),F(5,12)),(F(55,12),F(-1,4),F(7,4),F(5,12)),(F(67,12),F(-1,4),F(7,4),F(5,12)),
 (F(53,12),F(-1,4),F(7,4),F(7,12)),(F(65,12),F(-1,4),F(7,4),F(7,12)),(F(59,12),F(-1,4),F(9,4),F(7,12)),(F(71,12),F(-1,4),F(9,4),F(7,12)),
 (F(31,6),F(-1,3),F(13,6),F(1,3))]
def baseVert(rr, r33, i3, i11): return (K.q(rr) + s33 * F(r33), s3 * F(i3) + s11 * F(i11))
V = [p, q] + [baseVert(*b) for b in base]
n = len(V); assert n == 29
# consistency: the 27 base vertices lie in the Moser lattice (integer a, b, c, d)
def to_lattice(z):
    # z = a + b w1 + c w3 + d w1w3; im: b sqrt3/2 + c sqrt11/6 + d (sqrt11 + 5 sqrt3)/12 ; re: a + b/2 + 5c/6 + d(5 - sqrt33)/12
    re, im = z[0].d, z[1].d
    d = -12 * re.get((0b101, 0), F(0))
    i3 = im.get((0b001, 0), F(0)); i11 = im.get((0b100, 0), F(0))
    b = 2 * (i3 - 5 * d / 12); cc = 6 * (i11 - d / 12)
    a = re.get((0, 0), F(0)) - b / 2 - 5 * cc / 6 - 5 * d / 12
    zz = lat(a, b, cc, d)
    assert (zz[0] - z[0]).is_zero() and (zz[1] - z[1]).is_zero()
    return (a, b, cc, d)
L = [to_lattice(z) for z in V[2:]]
print("base vertices in Moser lattice with integer coordinates:", all(all(x.denominator == 1 for x in t) for t in L))
# squared distances, exact
def d2(i, j):
    dx = V[i][0] - V[j][0]; dy = V[i][1] - V[j][1]
    return dx * dx + dy * dy
D2 = {}
for i in range(n):
    for j in range(i + 1, n):
        D2[(i, j)] = d2(i, j)
def D(i, j): return D2[(min(i, j), max(i, j))]
# adjacency: exact zero test for edges, numeric separation for non-edges
adj = [0] * n; edges = 0; min_gap = mpmath.mpf(10)
for (i, j), v in D2.items():
    diff = v - 1
    if diff.is_zero():
        adj[i] |= 1 << j; adj[j] |= 1 << i; edges += 1
    else:
        g = abs(diff.num(mpmath.mp))
        min_gap = min(min_gap, g)
        assert g > mpmath.mpf('1e-20'), (i, j, g)
print("edges (exact):", edges, " smallest |d^2-1| over non-edges:", mpmath.nstr(min_gap, 6))
assert all(not ((adj[i] >> i) & 1) for i in range(n))
print("degrees of p, q:", bin(adj[0]).count("1"), bin(adj[1]).count("1"), " neighbours:", [j for j in range(n) if (adj[0] >> j) & 1], [j for j in range(n) if (adj[1] >> j) & 1])
# all independent sets (including the empty set; it only adds the trivially satisfied row 0 <= 1)
atoms = []
def rec(i, cur, forb):
    if i == n:
        atoms.append(cur); return
    rec(i + 1, cur, forb)
    if not (forb >> i) & 1:
        rec(i + 1, cur | (1 << i), forb | adj[i])
sys.setrecursionlimit(10000)
rec(0, 0, 0)
nonempty = [a for a in atoms if a]
print("independent sets (nonempty):", len(nonempty))
# congruences
pat = re.compile(r"^\S+\s+(\[.*?\])\s*=\s*(\[.*?\])$")
congs = []
for line in open(os.path.join(DATA, "congruences.txt")):
    m = pat.match(line.strip())
    if m:
        congs.append((ast.literal_eval(m.group(1)), ast.literal_eval(m.group(2))))
print("congruences:", len(congs))
def mask(S): return sum(1 << i for i in S)
keycache = {}
def dkey(i, j):
    k = (min(i, j), max(i, j))
    if k not in keycache: keycache[k] = D(i, j).key()
    return keycache[k]
sizes = {}
for S, T in congs:
    assert len(S) == len(T) and len(set(S)) == len(S) and len(set(T)) == len(T)
    sizes[len(S)] = sizes.get(len(S), 0) + 1
    for a in range(len(S)):
        for b in range(a + 1, len(S)):
            assert dkey(S[a], S[b]) == dkey(T[a], T[b]), (S, T)   # exact equality of squared distances
    # both sides independent (else the row is 0 = 0 on every atom anyway)
print("all congruences verified exactly (bijection preserves every pairwise distance); sizes:", dict(sorted(sizes.items())))
# rational dual
nums = []; den = None
for line in open(os.path.join(DATA, "rational_dual.txt")):
    if line.startswith("#") or not line.split(): continue
    a, b = map(int, line.split()); nums.append((a, b))
assert len(nums) == len(congs)
den = 1000000018; t_num = 4000716307
assert all(b == den for a, b in nums)
y = [a for a, b in nums]
print("max |numerator|:", max(abs(v) for v in y))
# value(I) = den + sum_r y_r ([S_r in I] - [T_r in I]) - t_num [vertex 0 in I] must be >= 0 for every independent I.
# Then z = -y/den, d = t_num/den satisfy d e_I + z.C_I <= 1, and weak duality gives
# sum_I x_I >= d for every x >= 0 with x.e = 1 and Cx = 0, i.e. chi_gf(G29) >= d > 4.
W = {}
for (S, T), yr in zip(congs, y):
    ms, mt = mask(S), mask(T)
    W[ms] = W.get(ms, 0) + yr
    W[mt] = W.get(mt, 0) - yr
A = np.array(nonempty, dtype=np.int64)
acc = np.zeros(len(A), dtype=np.int64)
bound = 0
for mk, w in W.items():
    if w == 0: continue
    hit = (A & mk) == mk
    acc[hit] += w
    bound += abs(w)
assert bound < 2**62, bound
val = acc + den - t_num * ((A & 1) == 1).astype(np.int64)
print("min slack (in units of 1/den):", int(val.min()), " number of tight atoms:", int((val == 0).sum()))
assert (val >= 0).all()
print("CERTIFIED: chi_gf(G29) >= %d/%d = %.9f > 4" % (t_num, den, t_num / den))
print("time %.1f s" % (time.time() - t0))
