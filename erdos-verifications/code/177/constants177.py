"""Explicit constants hidden in Korsky's proof (hexagon 2612.00414v1). None depends on N, d or g.
Needs R^-2 + C_R (16 delta + L^-6) <= 4/36^2, with C_R = 2 pi^2 max(1, sup_t e^{-1/(8R^2 t)}/t^2),
and   e^{2a} - 1 + C0 a <= delta, with C0 = M^6/(1 - 2^{-1/2}), M = e^a < 2."""
from math import pi, exp, expm1, sqrt
best = None
for k in range(1, 40000):
    R2 = 324 * (1 + k / 10000)
    c = 1 / (8 * R2)                               # sup_t e^{-c/t}/t^2 = 4 e^-2/c^2, at t = c/2
    CR = 2 * pi**2 * max(1, 4 * exp(-2) / c**2)
    room = (4 / 36**2 - 1 / R2) / CR               # 16 delta + L^-6 <= room
    delta = room / 32                              # split evenly
    if best is None or delta > best[0]: best = (delta, R2, CR, (room / 2) ** (-1 / 6))
delta, R2, CR, L = best
f = lambda a: expm1(2 * a) + exp(6 * a) / (1 - 1 / sqrt(2)) * a
lo, hi = 0.0, 0.5
for _ in range(200):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if f(mid) <= delta else (lo, mid)
C = 2 * sqrt(2 / lo) / (1 - 2 ** -0.25)
for n, v in (("R^2", R2), ("C_R", CR), ("L", L), ("delta", delta), ("alpha", lo), ("C in D_f(d) <= C V g(d)", C)):
    print(f"{n:28s}{v:.4g}")
assert R2 > 324 and L >= 1 and 0 < lo < 0.5
