"""Numerical spot check (not a proof) for 42a: estimate R_n for small n.

R_n = inf over z in C^n with max|z_i| = 1 of max_{1<=k<=n} |sum_i z_i^k|.
By rotation we may take z_0 = 1 and |z_i| <= 1. Random starts plus a simple
coordinate-perturbation descent; reports the smallest value found, which is an
upper estimate of R_n. The Lean claim is R_n >= 0.50332 for all n >= 1.
"""
import numpy as np, sys
rng = np.random.default_rng(1)

def F(z):
    p = np.ones_like(z); best = 0.0
    for k in range(1, len(z) + 1):
        p = p * z
        best = max(best, abs(p.sum()))
    return best

def clamp(z):
    z = z.copy(); z[0] = 1.0
    m = np.abs(z) > 1
    z[m] /= np.abs(z[m])
    return z

for n in range(2, int(sys.argv[1]) + 1):
    best = 9e9
    for start in range(300):
        z = clamp(rng.uniform(-1, 1, n) + 1j * rng.uniform(-1, 1, n))
        f = F(z); step = 0.3
        while step > 1e-7:
            improved = False
            for _ in range(20 * n):
                w = clamp(z + step * (rng.normal(size=n) + 1j * rng.normal(size=n)))
                g = F(w)
                if g < f:
                    z, f, improved = w, g, True
            if not improved:
                step /= 2
        best = min(best, f)
    print(f"n={n:2d}  smallest max_k |p_k| found = {best:.6f}  (claim: >= 0.50332)", flush=True)
