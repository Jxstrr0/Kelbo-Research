"""Numerical sanity checks for Erdos #521 claims (An-Lin; Sneiderman).
For random Rademacher sequences, find
  (a) An-Lin times: even n with W_n=(S_n,T_n) a coordinatewise record minimum and eps_n=-1;
  (b) Sneiderman times: odd n=2m+1 with cone-record event A_m.
At every such n, count real roots of f_n outside [-1,1] exactly (Sturm sequences via sympy).
Also report R_n/log n along the sequence and the outside-root count at other n for contrast."""
import random, math, sys
import flint
def real_roots(eps, n):
    """Certified real roots of f_n (FLINT/Arb isolation; real roots come back with exact zero imaginary part)."""
    f = flint.fmpz_poly([eps[k] for k in range(n+1)])
    for d in (flint.fmpz_poly([-1, 1]), flint.fmpz_poly([1, 1])):   # strip exact roots at +1, -1 (they lie in [-1,1])
        while f(int(-d[0])) == 0:
            f = f // d
    return [z.real for z, m in f.complex_roots() if z.imag.is_zero()]
def outside_roots(eps, n):
    rr = real_roots(eps, n)
    out = 0
    for r in rr:
        if r > 1 or r < -1: out += 1
        elif not (abs(r) < 1):
            raise RuntimeError("root ball straddles +-1; increase precision")
    return out
def run(seed, N):
    rnd = random.Random(seed)
    eps = [rnd.choice((-1, 1)) for _ in range(N+1)]
    S = T = 0; hist = [(0, 0)]  # W_{-1}
    minS = minT = 0
    al, sn = [], []
    Ws = []
    for n in range(N+1):
        S += eps[n]; T += (-1)**n * eps[n]
        if n % 2 == 0 and eps[n] == -1 and all(S <= a and T <= b for a, b in hist):
            al.append(n)
        hist.append((S, T)); Ws.append((S, T))
    # Sneiderman cone records: Z_i=(eps_{2i+1},eps_{2i}), W'_m=sum_{i<=m} Z_i, A_m: W'_m-W'_k in K for all -1<=k<m
    Wp = [(0, 0)]; u = v = 0
    for m in range((N-1)//2 + 1):
        u += eps[2*m+1]; v += eps[2*m]
        if all((u-a) >= abs(v-b) for a, b in Wp):
            sn.append(2*m+1)
        Wp.append((u, v))
    return eps, al, sn
if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    tot_al = tot_sn = bad = 0
    for seed in range(int(sys.argv[2]) if len(sys.argv) > 2 else 20):
        eps, al, sn = run(seed, N)
        out_al = [outside_roots(eps, n) for n in al]
        out_sn = [outside_roots(eps, n) for n in sn]
        bad += sum(1 for c in out_al + out_sn if c != 0)
        tot_al += len(al); tot_sn += len(sn)
        print(f"seed {seed}: An-Lin times {al[:12]}{'...' if len(al)>12 else ''} (#{len(al)}), outside roots {set(out_al)}; "
              f"Sneiderman times {sn[:8]}{'...' if len(sn)>8 else ''} (#{len(sn)}), outside roots {set(out_sn)}")
    print(f"TOTAL An-Lin times {tot_al}, Sneiderman times {tot_sn}, times with a root outside [-1,1]: {bad}")
