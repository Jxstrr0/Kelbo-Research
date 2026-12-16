"""Contrast for #521: over all n <= N (one seed), how often f_n has a real root outside [-1,1],
and R_n/log n at record times versus all n."""
import sys, math
from records521 import run, real_roots, outside_roots
N = int(sys.argv[1]); seed = int(sys.argv[2])
eps, al, sn = run(seed, N)
rec = set(al) | set(sn)
cnt_out = 0; rows = []
for n in range(2, N+1):
    rr = real_roots(eps, n); o = outside_roots(eps, n)
    cnt_out += (o > 0)
    rows.append((n, len(rr), o))
print(f"seed {seed}, n=2..{N}: f_n has a real root outside [-1,1] for {cnt_out} of {N-1} n")
print("record times (An-Lin or Sneiderman):", sorted(rec))
print("n, R_n, outside, R_n/log n  at record times n>=50:")
for n, r, o in rows:
    if n in rec and n >= 50: print(n, r, o, round(r/math.log(n), 3))
big = [r/math.log(n) for n, r, o in rows if n > N//2]
print(f"all n in ({N//2},{N}]: mean R_n/log n = {sum(big)/len(big):.3f}  (1/pi={1/math.pi:.3f}, 2/pi={2/math.pi:.3f})")
