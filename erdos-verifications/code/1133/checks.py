"""Numerical checks for Erdős #1133 verification (Yang 2026, Chojecki 2026 draft).

Run: python3 checks.py   (needs numpy, scipy; about a minute on 4 cores)
Each block prints what it checks and the worst residual or the compared numbers.
"""
import math
import numpy as np
from scipy.optimize import linprog

rng = np.random.default_rng(1133)
PI = math.pi


def hdr(s):
    print("\n== " + s)


# ---------------------------------------------------------------------------
hdr("A. Yang Lemma 6.1: cyclic functional, cardinal kernel, W_k and ||w||_inf")
def Lk_sum(t, k):
    s = 1 + 2 * sum(np.cos(l * PI * t / k) for l in range(1, k)) + np.cos(PI * t)
    return s / (2 * k)

def Lk_closed(t, k):
    return np.sin(PI * t) / np.tan(PI * t / (2 * k)) / (2 * k)

worst_kernel = worst_id = 0.0
for k in [2, 4, 6, 8, 16, 32, 64, 128]:
    t = rng.uniform(0.01, 2 * k - 0.01, 2000)
    worst_kernel = max(worst_kernel, np.max(np.abs(Lk_sum(t, k) - Lk_closed(t, k))))
    j = np.arange(2 * k)
    # cardinal property at integers
    vals = Lk_sum(j.astype(float), k)
    assert np.allclose(vals, (j == 0).astype(float), atol=1e-12)
    w = (-1.0) ** j / (2 * k * np.sin(PI * (0.5 - j) / k))
    for _ in range(20):
        a = rng.normal(size=k + 1)
        b = rng.normal(size=k + 1)
        F = lambda x: a[0] + sum(a[l] * np.cos(l * PI * x / k) + b[l] * np.sin(l * PI * x / k)
                                 for l in range(1, k + 1))
        lhs = np.dot(w, F(j.astype(float)))
        rhs = (F(0.5) - F(k + 0.5)) / 2
        worst_id = max(worst_id, abs(lhs - rhs) / (1 + abs(rhs)))
    Wk = np.sum(np.abs(w))
    print(f"k={k:4d}  W_k={Wk:8.4f}  (2/pi)log(k+1)={2/PI*math.log(k+1):8.4f}  "
          f"max|w|={np.max(np.abs(w)):.4f} (<=0.5)  W_k-(2/pi)log(k)={Wk-2/PI*math.log(k):.4f}")
    assert Wk >= 2 / PI * math.log(k + 1) and np.max(np.abs(w)) <= 0.5 + 1e-15
print(f"kernel closed form vs sum, worst abs diff: {worst_kernel:.2e}")
print(f"identity sum w_j F(j) = (F(1/2)-F(k+1/2))/2, worst rel residual: {worst_id:.2e}")

# ---------------------------------------------------------------------------
hdr("B. Yang Prop 5.1 / Appendix A: localized cardinal kernel on Chebyshev-Lobatto grid")
def Hm(t, m):
    return (1 + 2 * sum(np.cos(a * t) for a in range(1, m)) + np.cos(m * t)) / (2 * m)

def Wr(t, r):
    # Fejer-type kernel |(1/(r+1)) sum_{a=0}^r e^{iat}|^2 ; stable form
    z = np.exp(1j * np.outer(t, np.arange(r + 1))).sum(axis=1) / (r + 1)
    return np.abs(z) ** 2

for m, r in [(20, 0), (20, 5), (50, 0), (50, 10), (100, 3), (100, 30), (200, 0), (200, 50), (400, 10)]:
    th = PI * np.arange(2 * m) / m
    # cardinal property K(theta_j) = delta_j0
    K0 = Hm(th, m) * Wr(th, r)
    assert np.allclose(K0, (np.arange(2 * m) == 0).astype(float), atol=1e-10)
    t = np.linspace(0, PI, 4001)  # even kernel+even data: [0,pi] suffices
    leb = np.zeros_like(t)
    for tj in th:
        leb += np.abs(Hm(t - tj, m) * Wr(t - tj, r))
    bound = 3 + 2 / PI * math.log(m / (r + 1))
    print(f"m={m:4d} r={r:3d}  Lebesgue const ~ {leb.max():6.3f}  bound 3+(2/pi)log(m/(r+1)) = {bound:6.3f}")
    assert leb.max() <= bound

# ---------------------------------------------------------------------------
hdr("C. Chebyshev grid, Yang's periodic signs: min sup-norm of an EXACT interpolant (LP)")
# Lower bound predicted by Prop 6.2 at zero errors: norm >= about W_k (as n -> inf, eps*k < 1).
def cheb_V(x, D):
    return np.cos(np.outer(np.arccos(np.clip(x, -1, 1)), np.arange(D + 1)))

def min_norm_interp(n, k, eps, grid=6000):
    x = np.cos(PI * np.arange(n) / (n - 1))
    j = np.arange(2 * k)
    w = (-1.0) ** j / (2 * k * np.sin(PI * (0.5 - j) / k))
    s = np.sign(w)
    y = s[np.arange(n) % (2 * k)]
    D = int(math.floor((1 + eps) * n))
    g = np.cos(PI * (np.arange(grid) + 0.5) / grid)
    G = cheb_V(g, D)
    A = cheb_V(x, D)
    nv = D + 2  # coefficients + t
    c = np.zeros(nv); c[-1] = 1
    A_ub = np.vstack([np.hstack([G, -np.ones((grid, 1))]), np.hstack([-G, -np.ones((grid, 1))])])
    b_ub = np.zeros(2 * grid)
    A_eq = np.hstack([A, np.zeros((n, 1))])
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=y, bounds=[(None, None)] * nv,
                  method="highs")
    return res.fun if res.status == 0 else float("nan"), np.sum(np.abs(w))

for k in [2, 4, 8, 16]:
    for n in [129, 257]:
        eps = 0.5 / k  # eps*k < 1 as in Prop 6.2
        val, Wk = min_norm_interp(n, k, eps)
        print(f"k={k:3d} n={n:4d} eps={eps:.4f} deg<= {int((1+eps)*n)}  min ||P|| = {val:7.4f}   W_k = {Wk:6.4f}")

# ---------------------------------------------------------------------------
hdr("D. Arithmetic in the arbitrary-node proofs")
# Yang Thm 2.1: eps=1/(8k^2), n0=4k^2, q >= n/k - D/(k+1) - 1 with D=(1+eps)n ; need q > eps n
worst = math.inf
for k in range(2, 2001, 2):
    eps = 1 / (8 * k * k)
    for n in [4 * k * k, 4 * k * k + 1, 10 * k * k, 1000 * k * k]:
        D = (1 + eps) * n
        N = math.ceil(D / (k + 1))
        qmin = (n - (k - 1) * N) / k          # from k q >= n - (k-1) N
        worst = min(worst, qmin - eps * n)
print(f"Yang Thm 2.1: min over k<=2000, n>=4k^2 of (q_lower - eps n) = {worst:.4f} (must be > 0)")
# Chojecki (6)->(7): eps < min(1/2, eta/(2(1+(1+eta)L))) implies (eta-eps)/((1+eta)L) > eps
bad = 0
for _ in range(200000):
    eta = 10 ** rng.uniform(-6, 1); L = int(10 ** rng.uniform(0, 6))
    epsmax = min(0.5, eta / (2 * (1 + (1 + eta) * L)))
    eps = epsmax * rng.uniform(1e-6, 1 - 1e-9)
    if not (eta - eps) / ((1 + eta) * L) > eps:
        bad += 1
print(f"Chojecki (7) from (6): violations in 200000 random (eta, L, eps): {bad}")
# Yang Prop 7.2 Chernoff constant, Appendix B sinc bound
s = math.log(2)
print(f"Prop 7.2: s/2 + e^-s - 1 at s=log2 = {s/2 + math.exp(-s) - 1:.4f} (needs <= -1/8)")
u = PI / 12
print(f"App. B: sinc(pi/12)^2 = {(math.sin(u)/u)**2:.4f} (needs >= 1/2)")
# Yang Thm 2.4 completion: k smallest even >= exp(pi(H+1)/2), eps = 1/(2k(H+1))
for H in [0.1, 1, 3, 5, 8]:
    k = math.ceil(math.exp(PI * (H + 1) / 2)); k += k % 2
    Wk = sum(abs(1 / (2 * k * math.sin(PI * (0.5 - j) / k))) for j in range(2 * k))
    eps = 1 / (2 * k * (H + 1))
    print(f"H={H:4}: k={k:6d} eps={eps:.3e} eps*k={eps*k:.3f} W_k={Wk:.3f} > H+1={H+1}; "
          f"W_k - k eps (H+1) = {Wk - k*eps*(H+1):.3f} > H ; eps >= claimed {math.exp(-PI/2-PI*H/2)/(4*(H+1)):.3e}")
print("\nall assertions passed")
