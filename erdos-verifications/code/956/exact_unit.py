# High-precision count of unit-distance pairs in the #956 construction.
# D = conv{±p(s): 0<=s<=W}. Its boundary is arc p, segment [p(W), -p(0)], arc -p,
# segment [-p(W), p(0)] (the float hull run confirms every sampled curve point is a hull
# vertex). dist(z, D) for z outside D = min distance to these four pieces, computed with
# 60-digit arithmetic: on an arc the nearest point is an endpoint or a root of
# <z - q(s), (1, -s)> = 0 (q = ±p), since the tangent of p at s is parallel to (1, -s).
import sys, mpmath as mp
mp.mp.dps = 60

def setup(k, alpha):
    alpha = mp.mpf(alpha); W = alpha/k; a = W/k; b = a*a/2; eta = W**4
    p = lambda s: (s - s/mp.sqrt(1+s*s), 1+eta - s*s/2 - 1/mp.sqrt(1+s*s))
    return W, a, b, eta, p

def seg_dist(z, A, B):
    ex, ey = B[0]-A[0], B[1]-A[1]
    t = ((z[0]-A[0])*ex + (z[1]-A[1])*ey)/(ex*ex+ey*ey)
    t = min(max(t, 0), 1)
    return mp.sqrt((z[0]-A[0]-t*ex)**2 + (z[1]-A[1]-t*ey)**2)

def arc_dist(z, p, W, sign, grid=64):
    q = lambda s: (sign*p(s)[0], sign*p(s)[1])
    d = lambda s: mp.sqrt((z[0]-q(s)[0])**2 + (z[1]-q(s)[1])**2)
    g = lambda s: (z[0]-q(s)[0]) - s*(z[1]-q(s)[1])
    best = min(d(mp.mpf(0)), d(W))
    xs = [W*j/grid for j in range(grid+1)]
    gs = [g(x) for x in xs]
    for j in range(grid):
        if gs[j] == 0: best = min(best, d(xs[j]))
        elif gs[j]*gs[j+1] < 0:
            r = mp.findroot(g, (xs[j], xs[j+1]), solver='anderson')
            best = min(best, d(r))
    return best

def dist_D(z, W, p):
    P0, PW = p(mp.mpf(0)), p(W)
    m = min(arc_dist(z, p, W, 1), arc_dist(z, p, W, -1),
            seg_dist(z, PW, (-P0[0], -P0[1])), seg_dist(z, (-PW[0], -PW[1]), P0))
    return m

def run(k, alpha, window=mp.mpf('1e-4')):
    W, a, b, eta, p = setup(k, alpha)
    units = []; near = mp.mpf(1); nearkey = None
    # Only cross differences (dl = +1) can be near distance 1; dl = -1 is the same set of
    # unordered pairs, and same-layer differences are tiny (checked in numeric.py).
    for dm in range(-k, k+1):
        for ds in range(-k*k, k*k+1):
            z = (dm*a, 1+eta+ds*b)
            dz = dist_D(z, W, p)
            if abs(dz-1) < mp.mpf('1e-45'):
                units.append((dm, ds, (k+1-abs(dm))*(k*k+1-abs(ds))))
            else:
                if abs(dz-1) < near: near, nearkey = abs(dz-1), (dm, ds)
    pairs = sum(u[2] for u in units)
    Mk = sum((k+1-i)*(k*k+1-i*i) for i in range(1, k+1))
    expected = sorted((i, -i*i) for i in range(0, k+1))   # gamma(t_i), i = 0..k (i = 0 is extra to the note's count)
    got = sorted((u[0], u[1]) for u in units)
    return k, float(alpha), pairs, Mk, got == expected, got, mp.nstr(near, 5), mp.nstr(near/b, 5), nearkey

if __name__ == "__main__":
    for alpha in ('0.1', '0.05'):
        for k in range(2, int(sys.argv[1]) + 1):
            k_, al, pairs, Mk, same, got, near, nearb, nk = run(k, alpha)
            print(f"k={k_} alpha={al} unit_pairs={pairs} M_k={Mk} M_k+(k+1)(k^2+1)={Mk+(k+1)*(k*k+1)} unit_vectors_are_gamma(t_i)_i=0..k:{same} "
                  f"closest_nonunit_|d-1|={near} (={nearb} b) at (dm,ds)={nk}" + ("" if same else f" got={got}"), flush=True)
