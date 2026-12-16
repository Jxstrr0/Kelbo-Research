"""Numerical spot checks for Geng & Qiu, arXiv:2609.06461v1 (Erdős #1039).

Checks (random configurations, closed unit disc):
  Lemma 2.1   prod_{i,j} |1 - a u_i conj(u_j)| <= (1 - a^n)^n      (|u_j| = 1)
  Prop 2.3    prod_i |p(w_i)| <= ((1+t)^n - 1)^n                    (|w_i - z_i| <= t)
  Sec 7       n * H_n -> pi/2, H_n = (2 sin a_n)^(1/n) sin a_n, a_n = pi/(2(n+1))
"""
import numpy as np, math
rng = np.random.default_rng(1039)

def disc(n):
    r = np.sqrt(rng.random(n)); th = rng.random(n) * 2 * np.pi
    return r * np.exp(1j * th)

worst21 = 0.0
for _ in range(5000):
    n = int(rng.integers(1, 9)); a = rng.random() * 0.999
    u = np.exp(2j * np.pi * rng.random(n))
    lhs = np.sum(np.log(np.abs(1 - a * np.outer(u, u.conj()))))
    rhs = n * math.log(1 - a ** n)
    worst21 = max(worst21, lhs - rhs)
print(f"Lemma 2.1: max log(LHS/RHS) over 5000 trials = {worst21:.3e} (must be <= 0)")

worst23 = -np.inf
for _ in range(20000):
    n = int(rng.integers(1, 9)); t = rng.random() * 0.5
    z = disc(n)
    w = z + t * np.sqrt(rng.random(n)) * np.exp(2j * np.pi * rng.random(n))
    tt = np.max(np.abs(w - z))
    lhs = np.sum(np.log(np.abs([np.prod(wi - z) for wi in w])))
    rhs = n * math.log((1 + tt) ** n - 1) if tt > 0 else -np.inf
    worst23 = max(worst23, lhs - rhs)
print(f"Prop 2.3: max log(LHS/RHS) over 20000 trials = {worst23:.3e} (must be <= 0)")

for n in (5, 20, 100, 1000, 10**5):
    a = math.pi / (2 * (n + 1))
    H = (2 * math.sin(a)) ** (1 / n) * math.sin(a)
    print(f"n = {n:>6}: n*H_n = {n*H:.6f}   (pi/2 = {math.pi/2:.6f})")
