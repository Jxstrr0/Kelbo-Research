"""Numerical and exact checks for Tokengrinder's proof of Erdos #252.
Sections A to E: dilation grid, exact cancellation, tail error, whole chain for k = 1,
progression means (volume 2, section 3). Usage: python3 -I checks252.py [OUTPUT_FILE]"""
import math, random, sys, itertools, time
from fractions import Fraction
from math import gcd, comb
import mpmath as mp
from sympy import divisor_sigma, factorint, nextprime
from sympy.functions.combinatorial.numbers import stirling

random.seed(252)
out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s); sys.stdout.flush()

def S2(i, j):  # Stirling numbers of the second kind {i over j}
    return int(stirling(i, j, kind=2))

# ---------- A. the dilation grid (Section 8 of PROOF.pdf) ----------
def grid(k):
    b = k + 2; F = b**k - 1; D = math.factorial(F); B = 1 + k*D*F
    verts = list(itertools.product(range(k+2), repeat=k))
    I = {e: sum(e[a]*b**a for a in range(k)) for e in verts}
    J = {e: sum((a+1)*e[a]*b**a for a in range(k)) for e in verts}
    p = {e: B + D*I[e] for e in verts}
    t = {e: D*J[e] for e in verts}
    s = {(e, j): (j+1)*p[e] - t[e] for e in verts for j in range(k+1)}
    w = {e: math.prod((-1)**(k+1-e[a]) * comb(k+1, e[a]) for a in range(k)) for e in verts}
    return dict(k=k, b=b, F=F, D=D, B=B, verts=verts, I=I, J=J, p=p, t=t, s=s, w=w)

say("== A. grid properties ==")
G = {}
for k in (1, 2, 3):
    g = grid(k); G[k] = g; V = g['verts']
    ok_cop = all(gcd(g['p'][e], g['p'][f]) == 1 for e, f in itertools.combinations(V, 2))
    ok_D = all(gcd(g['p'][e], g['D']) == 1 for e in V)
    ok_t = all(g['t'][e] < g['B'] for e in V)
    ok_s = all(v > 0 for v in g['s'].values())
    star = (k+1)*g['B']
    hits = [key for key, v in g['s'].items() if v == star]
    ok_j = all(g['D'] % (j+1) == 0 for j in range(k+1))
    ok_I = len(set(g['I'].values())) == len(V) and max(g['I'].values()) <= g['F']
    say(f"k={k}: |V|={len(V)}, F={g['F']}, digits(D)={len(str(g['D']))}, pairwise coprime p_e: {ok_cop}, "
        f"gcd(p_e,D)=1: {ok_D}, t_e<B: {ok_t}, shifts>0: {ok_s}, (j+1)|D for j<=k: {ok_j}, radix injective: {ok_I}, "
        f"shift (k+1)B hit by {hits if len(str(hits))<60 else len(hits)} (want [(zero,k)])")
    if k == 1:
        say("   k=1 grid: p =", [g['p'][e] for e in V], " t =", [g['t'][e] for e in V], " w =", [g['w'][e] for e in V],
            " shifts j=0:", [g['s'][(e,0)] for e in V], " j=1:", [g['s'][(e,1)] for e in V])

# ---------- B. exact cancellation (Lemmas 9.3, 9.4) with arbitrary g ----------
say("\n== B. exact cancellation identity with random functions g_i(s) ==")
for k in (1, 2, 3):
    g = G[k]; V = g['verts']
    for trial in range(3):
        rnd = {}
        def gi(i, s):
            if (i, s) not in rnd: rnd[(i, s)] = Fraction(random.randint(-10**6, 10**6), random.randint(1, 10**6))
            return rnd[(i, s)]
        lhs = sum(g['w'][e] * S2(i, j) * g['p'][e]**(i+1) * gi(i, g['s'][(e, j)])
                  for e in V for j in range(k+1) for i in range(k+1))
        rhs = sum(g['w'][e] * g['p'][e]**(k+1) * S2(k, j) * gi(k, g['s'][(e, j)])
                  for e in V for j in range(k+1))
        # also each lower row separately
        rows0 = all(sum(g['w'][e] * S2(i, j) * g['p'][e]**(i+1) * gi(i, g['s'][(e, j)])
                        for e in V for j in range(k+1)) == 0 for i in range(k))
        say(f"k={k} trial {trial}: full sum == survivor row: {lhs == rhs}; every row i<k vanishes: {rows0}")
    c_star = g['w'][tuple([0]*k)] * g['p'][tuple([0]*k)]**(k+1) * S2(k, k)
    say(f"   k={k}: coefficient of isolated shift c_(0,k) = w_0 * B^(k+1) * 1, sign {('+' if c_star>0 else '-')}, nonzero: {c_star != 0}")

# ---------- C. Stirling expansion and tail error R_k(n) = O(n^-3/2) ----------
say("\n== C. tail error R_k(n) = T_k(n+1) - M_k(n), scaled by n^(3/2) ==")
mp.mp.dps = 60
def sigma(k, n): return int(divisor_sigma(n, k))
def T(k, n):  # T_k(n) = sum_j sigma_k(n+j) / (n (n+1) ... (n+j)), n>0
    tot = mp.mpf(0); den = mp.mpf(1); j = 0
    while True:
        den *= (n + j); term = sigma(k, n + j) / den; tot += term; j += 1
        if term < mp.mpf(10)**(-45) and j > k + 3: return tot
def M(k, n):
    return sum(mp.mpf(S2(i, j)) * sigma(k, n+j+1) / mp.mpf(n+j+1)**(i+1) for j in range(k+1) for i in range(k+1))
for k in (0, 1, 2, 3, 4):
    row = []
    for n in (10**2, 10**3, 10**4, 10**5, 10**6):
        R = T(k, n+1) - M(k, n)
        row.append(f"n=1e{int(math.log10(n))}: {mp.nstr(R*mp.mpf(n)**1.5, 4)}")
    say(f"k={k}: n^1.5*R_k(n): " + "; ".join(row))
# worst case over a range (max of |R| n^1.5 for k=2, n in 1000..3000)
for k in (1, 2):
    worst = max(abs(T(k, n+1) - M(k, n)) * mp.mpf(n)**1.5 for n in range(1000, 3001))
    say(f"k={k}: max over n in [1000,3000] of n^1.5|R_k(n)| = {mp.nstr(worst, 5)} (bound in Lemma 5.9 proof: 64(k+1)^(k+1)*(2+k+1)/... finite)")

# ---------- D. full chain for k=1 on the CRT progression ----------
say("\n== D. full chain for k=1: integer combination W_T(N) of real tails vs survivor ==")
g = G[1]; V = g['verts']; k = 1
mods = [g['p'][e]**2 for e in V]; Q = math.prod(mods)
# CRT
A = 0; m = 1
for e in V:
    pe2 = g['p'][e]**2
    while A % pe2 != g['t'][e] % pe2: A += m
    m *= pe2
say(f"Q_1 = {Q}, CRT base A = {A}")
def rho(k, n): return mp.mpf(sigma(k, n)) / mp.mpf(n)**k
def WT(N):
    return sum(g['w'][e] * sigma(k, g['p'][e]) * T(k, (N - g['t'][e])//g['p'][e] + 1) for e in V)
def Sk(N):
    return sum(g['w'][e] * g['p'][e]**(k+1) * S2(k, j) * rho(k, N + g['s'][(e, j)]) / (N + g['s'][(e, j)]) for e in V for j in range(k+1))
def Vk(N):
    return sum(g['w'][e] * g['p'][e]**(k+1) * S2(k, j) * rho(k, N + g['s'][(e, j)]) for e in V for j in range(k+1))
# multiplicativity check (Lemma 10.3) and chain
for tt in (1, 7, 40, 300, 2000, 20000):
    N = A + Q*tt
    mult_ok = all(sigma(k, g['p'][e]) * sigma(k, (N - g['t'][e])//g['p'][e] + j + 1) == sigma(k, N + g['s'][(e, j)])
                  for e in V for j in range(k+1))
    wt = WT(N); s = Sk(N); v = Vk(N)
    say(f"t={tt}: N={N}: sigma multiplicative split ok: {mult_ok}; W_T={mp.nstr(wt,8)}, S_1={mp.nstr(s,8)}, "
        f"N*(W_T - S_1)={mp.nstr(N*(wt - s),4)}, N*W_T={mp.nstr(N*wt,8)}, V_1={mp.nstr(v,8)}")

# ---------- E. progression means mu_k(Q,A) and the prime refinement ----------
say("\n== E. progression means: formula vs empirical average, and refinement factor ==")
def mu(k, Q, A, dmax=200000):
    return mp.fsum(mp.mpf(gcd(d, Q)) / mp.mpf(d)**(k+1) for d in range(1, dmax+1) if A % gcd(d, Q) == 0)
def sieve_sigma(k, X):
    s = [0]*(X+1)
    for d in range(1, X+1):
        dk = d**k
        for m in range(d, X+1, d): s[m] += dk
    return s
X = 3*10**6
for k in (1, 2):
    sg = sieve_sigma(k, X)
    for (Qm, Am) in ((1, 0), (6, 1), (6, 3), (12, 4), (30, 0), (35, 2)):
        Jmax = (X - Am)//Qm - 1
        emp = mp.fsum(mp.mpf(sg[Qm*j + Am]) / mp.mpf(Qm*j + Am)**k for j in range(1 if Am == 0 else 0, Jmax))
        emp /= (Jmax - (1 if Am == 0 else 0))
        say(f"k={k} Q={Qm} A={Am}: mu formula={mp.nstr(mu(k,Qm,Am),7)}, empirical mean (args<={X})={mp.nstr(emp,7)}")
    del sg
# refinement identity mu(QL,B) = mu(Q,A)(1 - L^-(k+1) + [L|B] L^-k); both sides truncated at d<=dmax,
# so they may differ by at most the truncation tails, each <= Q*L/(k*dmax^k)
for k in (1, 2, 3):
    dmax = 200000; worst = 0
    for (Qm, Am, L) in ((6, 1, 7), (6, 1, 11), (10, 3, 13), (12, 0, 5)):
        tol = 2*Qm*L/(k*dmax**k)
        for Bm in (Am + Qm*v for v in range(L)):
            lhs = mu(k, Qm*L, Bm, dmax); rhs = mu(k, Qm, Am, dmax)*(1 - mp.mpf(L)**(-(k+1)) + (mp.mpf(L)**(-k) if Bm % L == 0 else 0))
            worst = max(worst, abs(lhs - rhs)/tol)
    say(f"k={k}: refinement factor identity, (Q,A,L) in (6,1,7),(6,1,11),(10,3,13),(12,0,5), every residue B: "
        f"max |lhs-rhs| / truncation bound = {mp.nstr(worst,3)} (<1 means agreement)")

open(sys.argv[1] if len(sys.argv) > 1 else "checks252_out.txt", "w").write("\n".join(out) + "\n")
