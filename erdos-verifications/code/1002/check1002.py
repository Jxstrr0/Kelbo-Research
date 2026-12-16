"""Checks for Erdős #1002 (Kwon; Wang): S_n(a) = sum_{k<=n} (1/2 - {k a}).

1. Symbolic: Kwon's reciprocity S_N(x) = -S_m(Tx) + u(1-u)/(2x) - u/2 (Prop 2.1), reduced to the
   polynomial identity left after the lattice-point count.
2. Exact: the iterated identity S_n = sum_j (-1)^j Phi(x_j, u_j) against the direct sum, with
   rational alpha (prime denominator > n, so no k*alpha is an integer).
3. Monte Carlo: S_n(alpha)/log n for uniform alpha at n = 10^40 (via the exact descent, 300-digit
   arithmetic) against the Cauchy(0, 1/(2 pi)) distribution function 1/2 + arctan(2 pi c)/pi.
"""
import math, random
from fractions import Fraction as Fr
import sympy as sp
import mpmath as mp

# 1. symbolic
N, x, u, a, Tx = sp.symbols('N x u a Tx', positive=True)
m = N * x - u
lhs_plus = (N/2 - x*N*(N+1)/2 + N*m - a*m*(m+1)/2) + (m/2 - Tx*m*(m+1)/2)  # S_N + S_m(Tx) minus the common floor sum
expr = sp.simplify(lhs_plus.subs(Tx, 1/x - a) - (u*(1-u)/(2*x) - u/2))
print("1. reciprocity polynomial identity residual:", sp.simplify(sp.expand(expr)))

# 2. exact check of the descent identity
def S_direct(n, al):
    return sum(Fr(1, 2) - (k*al - (k*al).numerator // (k*al).denominator) for k in range(1, n+1))

def S_descent(n, al):
    tot, sign, Nj, xj = Fr(0), 1, n, al
    while Nj > 0:
        y = Nj * xj
        mj = y.numerator // y.denominator
        uj = y - mj
        tot += sign * (uj*(1-uj)/(2*xj) - uj/2)
        Nj, xj, sign = mj, (1/xj) - ((1/xj).numerator // (1/xj).denominator), -sign
    return tot

random.seed(1002)
P = 1000003
bad = 0
for _ in range(300):
    n = random.randint(1, 3000)
    al = Fr(random.randint(1, P-1), P)
    if S_direct(n, al) != S_descent(n, al):
        bad += 1
print("2. exact descent identity: mismatches in 300 random (n, alpha):", bad)

# 3. Monte Carlo of the limit law
mp.mp.dps = 300
def S_descent_mp(n, al):
    tot, sign, Nj, xj = mp.mpf(0), 1, n, al
    while Nj > 0:
        y = Nj * xj
        mj = int(mp.floor(y)); uj = y - mj
        tot += sign * (uj*(1-uj)/(2*xj) - uj/2)
        inv = 1/xj
        Nj, xj, sign = mj, inv - mp.floor(inv), -sign
    return tot

n = 10**40; L = math.log(n); T = 20000
vals = []
rng = random.Random(7)
for _ in range(T):
    al = mp.mpf(rng.getrandbits(900)) / mp.mpf(2)**900
    vals.append(float(S_descent_mp(n, al)) / L)
vals.sort()
print(f"3. Monte Carlo, n = 1e40, {T} samples:  c, empirical P(S/L <= c), 1/2 + arctan(2 pi c)/pi")
for c in (-1.0, -0.5, -0.2, -0.1, -0.05, 0.0, 0.05, 0.1, 0.2, 0.5, 1.0):
    emp = sum(v <= c for v in vals) / T
    print(f"   {c:+.2f}  {emp:.4f}  {0.5 + math.atan(2*math.pi*c)/math.pi:.4f}")
q1, q3 = vals[T//4], vals[3*T//4]
print(f"   empirical quartiles {q1:+.4f}, {q3:+.4f}; Cauchy(0,1/(2pi)) quartiles -/+ {1/(2*math.pi):.4f}")
