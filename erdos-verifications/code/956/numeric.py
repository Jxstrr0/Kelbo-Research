# Numerical check of the #956 construction (Chojecki/GPT-5.5 Pro note, 27 Apr 2026).
# For each k and alpha: build D_W (as an inner polygon P from N samples of the curve p(s),
# with an outer error bound eps), build X_k = L u U, and for every distinct difference
# vector z = y - x compute dist(z, D) in the bracket [dist(z,P) - eps, dist(z,P)].
# Reports disjointness: the smallest lower bound over all nonzero differences must be > 0.
# (Floats cannot separate exact unit distances from near misses of size ~1e-13, so the
# unit-pair count is done in 60-digit arithmetic by exact_unit.py instead.)
import sys, numpy as np, mpmath as mp
mp.mp.dps = 40

def curve(W, eta, ss):
    out = []
    for s in ss:
        s = mp.mpf(s); r = mp.sqrt(1+s*s)
        out.append((float(s - s/r), float(1+eta - s*s/2 - 1/r)))
    return np.array(out)

def hull(pts):
    pts = sorted(set(map(tuple, pts)))
    def cross(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lo=[];  up=[]
    for p in pts:
        while len(lo)>=2 and cross(lo[-2],lo[-1],p)<=0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up)>=2 and cross(up[-2],up[-1],p)<=0: up.pop()
        up.append(p)
    return np.array(lo[:-1]+up[:-1])

def dist_poly(Z, V):
    # Z: (m,2) query points, V: (n,2) convex polygon CCW. Returns distance (0 if inside).
    A = V; B = np.roll(V,-1,axis=0); E = B-A; L2 = (E**2).sum(1)
    out = np.empty(len(Z)); inside = np.ones(len(Z),bool)
    for c in range(0,len(Z),256):
        z = Z[c:c+256,None,:]
        t = np.clip(((z-A)*E).sum(2)/L2,0,1)
        q = A + t[...,None]*E
        out[c:c+256] = np.sqrt(((z-q)**2).sum(2)).min(1)
        cr = E[:,0]*(z[...,1]-A[:,1]) - E[:,1]*(z[...,0]-A[:,0])
        inside[c:c+256] = (cr>=0).all(1)
    out[inside] = 0.0
    return out

def run(k, alpha, N=3000):
    alpha = mp.mpf(alpha)
    W = alpha/k; a = W/k; b = a*a/2; eta = W**4
    ss = [W*j/N for j in range(N+1)]
    C = curve(W, eta, ss)
    P = hull(np.vstack([C, -C]))
    # eps: how far the true curve leaves the inner polygon (sampled 8x finer)
    fine = curve(W, eta, [W*(j+0.5)/(8*N) for j in range(8*N)])
    eps = max(dist_poly(fine, P).max(), 1e-300)
    eps_b = 10*eps + 1e-13                      # safety margin (float rounding at scale 1)
    af, bf, ef = float(a), float(b), float(eta)
    keys=[]; mult=[]
    for dl, cl in ((0,2),(1,1),(-1,1)):
        for dm in range(-k,k+1):
            for ds in range(-k*k,k*k+1):
                if dl==0 and dm==0 and ds==0: continue
                keys.append((dm, dl, ds)); mult.append(cl*(k+1-abs(dm))*(k*k+1-abs(ds)))
    keys=np.array(keys); mult=np.array(mult)
    Z = np.stack([keys[:,0]*af, keys[:,1]*(1+ef)+keys[:,2]*bf],1)
    d = dist_poly(Z, P)                          # true dist in [d - eps, d]
    min_lower = (d - eps).min()
    n = 2*(k+1)*(k*k+1)
    same = keys[:,1]==0
    return dict(k=k, alpha=float(alpha), n=n, distinct_differences=len(keys),
                hull_vertices=len(P), eps=eps, min_dist_lower_all=min_lower,
                min_dist_lower_same_grid=(d[same]-eps).min(),
                min_dist_lower_cross=(d[~same]-eps).min(), disjoint=bool(min_lower > 0))

def reduction_check(k=3, alpha=0.1, N=400, trials=200, seed=1):
    # Check identity (1) directly: set distance between polygons C+x, C+y with C=P/2
    # equals dist(y-x, P), where P = C - C.
    alpha=mp.mpf(alpha); W=alpha/k; eta=W**4
    C = curve(W, eta, [W*j/N for j in range(N+1)])
    P = hull(np.vstack([C,-C])); Ch = P/2
    rng = np.random.default_rng(seed); worst=0
    for _ in range(trials):
        z = rng.normal(size=2); z *= rng.uniform(0.5,2)/np.linalg.norm(z)
        X = Ch; Y = Ch + z
        dxy = min(dist_poly(X, Y[::1]).min(), dist_poly(Y, X).min())
        worst = max(worst, abs(dxy - dist_poly(z[None,:], P)[0]))
    return worst

if __name__ == "__main__":
    print("reduction identity (1): max |delta(C+x,C+y) - dist(y-x,C-C)| over 200 random z =", reduction_check())
    for alpha in (0.1, 0.05):
        for k in range(2, 9):
            r = run(k, alpha)
            print(" ".join(f"{a}={v:.3g}" if isinstance(v,float) else f"{a}={v}" for a,v in r.items()), flush=True)
