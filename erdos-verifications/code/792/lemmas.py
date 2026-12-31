"""#792: attempts to falsify the finite lemmas. Integer/rational phases p/q are exact.
Usage: python3 lemmas.py NAME"""
import sys, random
from fractions import Fraction as F
from math import lcm, gcd, sin, pi, ceil
import numpy as np
rng = np.random.default_rng(792); random.seed(792)

def l31():  # Croot-Sisask variant: E||sqrt(Pu)-sqrt(P)||^2 <= V/k by exact enumeration, k=1,2,3
    from itertools import product
    worst = 0; n = 0
    for _ in range(150):
        N = random.randint(3, 9); S = [x for x in range(1, N+1) if random.random() < .6] or [1]
        a = len(S); fs = set(S)
        xs = sorted({x+y for x in S for y in S}); P = {x: sum((x-u) in fs for u in S)/a for x in xs}
        for k in (1, 2, 3):
            if a**k > 600: continue
            tot = 0
            for u in product(S, repeat=k):
                tot += sum(((sum((x-t) in fs for t in u)/k)**.5 - P[x]**.5)**2 for x in xs)
            n += 1; worst = max(worst, tot/a**k/(len(xs)/k))
    print("3.1 sampling:", n, "cases; worst ratio to V/k", round(worst, 4))

def l32():  # exact: piecewise constant in s, breakpoints are multiples of 1/N
    fails = 0; n = 0; tight = 9
    for _ in range(1500):
        N = random.randint(6, 26); q = random.randint(1, N); t = random.randint(1, q)
        Fs = set()
        for x in random.sample(range(1, N+1), N):
            if random.random() < .8 and x-t not in Fs and x+t not in Fs: Fs.add(x)
        # On s in [i/N,(i+1)/N): n_r depends only on i; deficit >= t iff i-n>=t (integer deficits + frac)
        h = np.zeros((N+1, q), int)
        for i in range(N+1):
            for r in range(q):
                m = i-((i-r) % q); h[i, r] = (m in Fs) and (i-m >= t)
        if any(h[i, r] and h[i, (r+t) % q] for i in range(N+1) for r in range(q)): fails += 1
        d = F(int(h[:N].sum()), N*q)
        if d < F(len(Fs), N)-F(q, N)-F(t, q): fails += 1
        # cells (i,j): floor(N(u+w)) = i+j or i+j+1, each on area 1/(2N^2); need u+w<=1
        J = 0
        for i in range(N):
            for j in range(N-i):
                for e in (0, 1):
                    if i+j+e > N or (i+j+e == N): continue  # s=1 is null
                    c = 0
                    for r in np.nonzero(h[i])[0]:
                        for rr in np.nonzero(h[j])[0]: c += h[i+j+e, (r+rr) % q]
                    J += c
        J = F(int(J), 2*N*N*q*q)
        T = lambda k: sum((x+y+k) in Fs for x in Fs for y in Fs)
        if J > F(T(0)+T(q), N*N): fails += 1
        n += 1
    print("3.2 sampling mod q:", n, "cases; failures", fails)

def l42():  # hunt counterexamples with NONZERO cross count: v in every subgroup of index <= 2/sigma
    fails = 0; n = 0; best = 1e9
    for M in (149, 163, 181, 211, 227):          # prime: only G has small index, so v=1 never escapes
        for trial in range(8):
            U = random.randint(64, M//2 - 2)       # U>=64 makes E>=1 admissible
            tot = M+U; m = (M-1)//2
            sz = [tot//3, tot//3, tot-2*(tot//3)]
            if max(sz) > m: continue
            def indep(k):                          # random v=1 independent set of size k on the cycle
                gaps = np.ones(k, int)*2; 
                for z in rng.integers(0, k, M-2*k): gaps[z] += 1
                p = (np.cumsum(gaps)+rng.integers(M)) % M; a = np.zeros(M, int); a[p] = 1; return a
            # structured start: dilate so v=1 becomes d, sets = intervals in dilated order
            c = (M+1)//2                            # c*x: points {c*i} : i and i+2 -> consecutive; v=1 = c*2
            def interval(k, s):                    # {g*i} with g*(shift)=1, shift ~ M/2
                sh = M//2; g = pow(sh, -1, M); a = np.zeros(M, int); a[[(g*(s+i)) % M for i in range(k)]] = 1; return a
            for start in (0, 1):
                for _ in range(40):
                    X = [indep(k) for k in sz] if start == 0 else [interval(k, int(rng.integers(M))) for k in sz]
                    if any((x*np.roll(x, 1)).sum() for x in X): continue
                    f = [np.fft.fft(x) for x in X]
                    E = round((np.fft.ifft(f[0]*f[1]).real*X[2]).sum()); n += 1
                    best = min(best, E/(U*U))
                    if E <= U*U/4096: fails += 1
    print("4.2:", n, "triples in prime cyclic groups; min E/U^2 =", round(best, 4), "vs threshold", round(1/4096, 6), "; counterexamples", fails)

def l43():  # maximise ||g||/R by subgradient ascent on a grid
    m = 60; s = (np.arange(m)+.5)/m; I, Jx = np.meshgrid(np.arange(m), np.arange(m), indexing='ij')
    ok = I+Jx+1 < m; i, j = I[ok], Jx[ok]; k = i+j+1; w = 3*(s[i]+s[j])/m**2; best = 0
    A = np.zeros((len(i), m)); r = np.arange(len(i)); np.add.at(A, (r, i), 1); np.add.at(A, (r, j), 1); np.add.at(A, (r, k), 1)
    from scipy.optimize import linprog
    # for a sign vector sg: min w|Ag| s.t. sg.g/m = 1 (a lower bound for R at that sign pattern)
    for trial in range(14):
        if trial == 0: sg = np.ones(m)
        elif trial < 7: sg = np.where(s < rng.random(), 1, -1)
        else: x = np.sort(rng.random(3)); sg = np.where(((s > x[0]) & (s < x[1])) | (s > x[2]), 1, -1)
        for it in range(3):
            nR = len(i); c = np.r_[np.zeros(m), w]
            Aub = np.block([[A, -np.eye(nR)], [-A, -np.eye(nR)]])
            from scipy.sparse import csr_matrix
            res = linprog(c, A_ub=csr_matrix(Aub), b_ub=np.zeros(2*nR), A_eq=[np.r_[sg/m, np.zeros(nR)]], b_eq=[1], bounds=[(None, None)]*m+[(0, None)]*nR, method="highs")
            g = res.x[:m]; best = max(best, abs(g).mean()/res.fun)
            if (np.sign(g)*sg >= 0).all(): break
            sg = np.where(g == 0, sg, np.sign(g))
    print("4.3: largest ||g||/R found by LP search:", round(best, 3), "(allowed 4500)")

def e43():  # circle triple count formula, on Z/M with M divisible by 3 (error O(1/M))
    M = 3000; A = np.zeros(M); A[M//3:2*M//3] = 1; f = np.fft.fft(A); cv = np.fft.ifft(f*f).real/M; worst = 0; low = 9
    H = lambda t: t*t/2 if t <= 1/3 else 1/9-(2/3-t)**2/2
    for sh in range(0, M//2+1):
        d = sh/M; E = (cv*np.roll(A, sh)).mean(); worst = max(worst, abs(E-(H(d)-H(max(d-1/3, 0)))))
        if d > .01: low = min(low, E/d**2)
    print("(4.3): max formula error", f"{worst:.1e}", "; min E/d^2 =", round(low, 4), "vs 2/9 =", round(2/9, 4))

def l52():
    worst = 0; n = 0
    for _ in range(20000):
        H = random.randint(1, 6); Q = lcm(*range(1, H+1)); t = Q*random.randint(1, 4)
        # frequency near a rational with small denominator that does not divide t (dangerous case)
        den = random.randint(2, 40); w = random.randint(1, den-1)/den + random.choice([0, 1e-3, 1e-4])*random.random()
        b = abs(w*t-round(w*t))
        if b < 1e-6: continue
        M = random.randint(1, 600); ph = np.sort((w*np.arange(1, M+1)+random.random()) % 1)
        # extreme arcs: sup over arcs = max-min of empirical process (closed/open)
        i = np.arange(1, M+1); D = (i-M*ph).max()-(i-1-M*ph).min()
        worst = max(worst, D/(M/(H+1)+3*t/(2*b))); n += 1
    print("5.2 discrepancy:", n, "rotations, sup over all arcs; worst ratio", round(worst, 4))

def disc(ph, q):  # sup over arcs (any endpoints) of |count - M|V||, integer phases mod q
    M = len(ph); p = np.sort(ph); i = np.arange(1, M+1)
    return F(int((i*q-M*p).max()-((i-1)*q-M*p).min()), q) if M else F(0)

def l61():
    fails = 0; n = 0; used = 0; tight = None
    for _ in range(6000):
        q = random.randint(30, 400); p = random.randint(1, q-1); N = random.randint(5, 150)
        dl = F(1, random.choice([24, 24, 30, 50])); ph = (p*np.arange(1, N+1)) % q
        fr = [F(int(x), q) for x in ph]; a0, b0 = F(1, 3), F(2, 3); mode = random.random()
        Fi = []
        for f in fr:
            if a0+dl <= f <= b0-dl: Fi.append(1)
            elif a0-dl <= f <= a0+dl: Fi.append(int(random.random() < mode))
            elif b0-dl <= f <= b0+dl: Fi.append(int(random.random() < 1-mode if random.random() < .7 else random.random() < .5))
            else: Fi.append(0)
        A = np.array([0]+Fi)
        for z in range(1, N+1):
            f = fr[z-1]; M = z-1
            for side, c0 in (("R", b0), ("L", a0)):
                x = f-c0
                if abs(x) > 2*dl: continue
                r = int((A[1:z]*A[1:z][::-1]).sum()); E = disc(ph[:M], q)
                S = 0; cc = a0 if side == "R" else b0
                for m in range(1, z):
                    if cc-dl <= fr[m-1] <= cc+dl: S += int(A[m])-int(a0 <= fr[m-1] < b0)
                bd = (M*x if side == "R" else -M*x)+2*S-3*E; n += 1; used += bd > 0
                if r < bd: fails += 1
    print("6.1 prefix bound:", n, "outputs, exact,", used, "with a positive bound; failures", fails)

def l53():  # F-bar step: no Schur triple with all phases in S uses the open core (exact)
    bad = 0; n = 0
    for q in range(60, 260, 7):
        for dl in (F(1, 100), F(1, 60), F(1, 30)):
            S = [x for x in range(q) if F(1, 3)-dl <= F(x, q) <= F(2, 3)+dl]; core = {x for x in range(q) if F(1, 3)+2*dl < F(x, q) < F(2, 3)-2*dl}; ss = set(S)
            for x in S:
                for y in S:
                    z = (x+y) % q
                    if z in ss: n += 1; bad += (x in core) or (y in core) or (z in core)
    print("5.3 filling step:", n, "phase triples; failures", bad)

def l62():  # try to beat |F|/N <= 1/3 + sqrt(I) + (small) by coordinate search over strip choices
    phi = (5**.5-1)/2; out = []
    for N in (600, 1500, 4000):
        for w in (phi, 2**.5-1, 0.3819+1/7):
            ph = (w*np.arange(1, N+1)) % 1; best = -9; dl = .01; n = np.arange(1, N+1)/N
            for _ in range(400):
                # F = phases in [1/3-l(s), 2/3+r(s)], l,r step functions / monotone / power laws, or random strips
                k = random.randint(1, 6); l = np.interp(n, np.linspace(0, 1, k+1), rng.uniform(-dl, dl, k+1)); r = np.interp(n, np.linspace(0, 1, k+1), rng.uniform(-dl, dl, k+1))
                if random.random() < .3: l = np.full(N, dl*random.random()); r = -l*random.random()
                Fi = ((ph >= 1/3-l) & (ph < 2/3+r)).astype(float)
                f = np.fft.rfft(np.r_[0, Fi, np.zeros(N+1)], 2*N+2); c = np.fft.irfft(f*f, 2*N+2)[1:N+1]
                best = max(best, Fi.mean()-1/3-max((c*Fi).sum(), 0)**.5/N)
            p = np.sort(ph); i = np.arange(1, N+1); D = ((i-N*p).max()-(i-1-N*p).min())
            out.append((N, round(best, 5), round(D/N, 5)))
    print("6.2: (N, best surplus minus sqrt(I), discrepancy/N):", out)

def uniq():  # 4.3 uniqueness: all interval preimages in Z/n for two characters not +-equal
    bF = sin(pi/4)/(2*pi); D1 = ceil(bF**-2+1); mn = 9; n = 0
    for G in (89, 97, 101, 120, 176, 180):
        chars = [j for j in range(1, G//2+1) if G//gcd(j, G) > D1]
        for a in random.sample(chars, min(8, len(chars))):
            for b in random.sample(chars, min(12, len(chars))):
                if a in (b, G-b): continue
                la, lb = G//gcd(a, G), G//gcd(b, G)
                for _ in range(12):
                    ka = random.randint(ceil(la/4), 3*la//4); kb = min(max(ceil(lb/4), round(ka*lb/la)), 3*lb//4)
                    g = np.arange(G); X = ((a*g % G)//(G//la) < ka).astype(float); Y = ((b*g % G)//(G//lb) < kb).astype(float)
                    # best translate of the second interval: maximise overlap over shifts of its residue window
                    r = (b*g % G)//(G//lb); wt = np.bincount(r, X, minlength=lb); cs = np.convolve(np.r_[wt, wt], np.ones(kb), 'valid')[:lb]
                    mn = min(mn, (X.sum()+Y.sum()-2*cs.max())/G); n += 1
    print("4.3 uniqueness:", n, "pairs; smallest m(P^Q) =", round(mn, 4), "vs b_F =", round(bF, 4), " D1 =", D1)
globals()[sys.argv[1]]()
