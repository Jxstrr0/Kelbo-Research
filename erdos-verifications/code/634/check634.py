#!/usr/bin/env python3
"""Independent checks for Harries, 'No triangle can be cut into nineteen congruent
triangles' (version 2, 25 Oct 2026). Written from the paper's statements only; does not
import or run the author's scripts. Exact integer arithmetic plus 50-digit mpmath for
the trigonometric side/count formulas."""
from math import gcd, isqrt
from itertools import product
import mpmath as mp
mp.mp.dps = 50
fails = []
def check(cond, msg):
    if not cond:
        fails.append(msg); print("FAIL", msg)

def is_sq(n): return n >= 0 and isqrt(n)**2 == n
def isprime(n):
    if n < 2: return False
    if n % 2 == 0: return n == 2
    i = 3
    while i*i <= n:
        if n % i == 0: return False
        i += 2
    return True

def ang_from_sides(a, b, c):
    a, b, c = mp.mpf(a), mp.mpf(b), mp.mpf(c)
    A = mp.acos((b*b+c*c-a*a)/(2*b*c)); B = mp.acos((a*a+c*c-b*b)/(2*a*c))
    return A, B, mp.pi - A - B
def area_sides(x, y, z):
    x, y, z = mp.mpf(x), mp.mpf(y), mp.mpf(z)
    s = (x+y+z)/2
    return mp.sqrt(s*(s-x)*(s-y)*(s-z))
def sides_from_angles(A, B, C, first):
    K = mp.mpf(first)/mp.sin(A)
    return K*mp.sin(A), K*mp.sin(B), K*mp.sin(C)
def close(u, v, tol=mp.mpf(10)**-30): return abs(u-v) <= tol*max(1, abs(v))

# ---------------- Group 2: tiles with gamma = 2pi/3 ----------------
trip = []
for a in range(1, 301):
    for b in range(1, 301):
        c2 = a*a+a*b+b*b
        if is_sq(c2):
            c = isqrt(c2)
            if gcd(gcd(a, b), c) == 1: trip.append((a, b, c))
print("primitive 2pi/3 triples with a,b<=300:", len(trip))
for (a, b, c) in trip:
    check(gcd(a, b) == gcd(a, c) == gcd(b, c) == 1, f"pairwise coprime {a,b,c}")
    check(c % 3 != 0, f"3 !| c {a,b,c}")
    check(a >= 2 and b >= 2, f"a,b>=2 {a,b,c}")
    al, be, ga = ang_from_sides(a, b, c)
    check(close(ga, 2*mp.pi/3), "gamma")
    Rarea = area_sides(a, b, c)
    cases = {
        'A': ((al, 2*al, 3*be), (c*c, c*(a+2*b), 3*b*(a+b)), 3*(a+2*b)*(a+b), None),
        'B': ((al, 2*be, 2*al+be), (a*c, b*(2*a+b), c*(a+b)), (2*a+b)*(a+b), None),
        'C': ((al, al+be, al+2*be), (a, c, a+b), mp.mpf(a+b)/b, None),
        'D': ((2*al, 2*be, al+be), (a*(a+2*b), b*(2*a+b), c*c), (a+2*b)*(2*a+b), None),
        'I': ((al, al, mp.pi-2*al), (c, c, a+2*b), mp.mpf(a+2*b)/b, None),   # sides k(c,c,U), N=k^2 U/b
    }
    for name, (angs, v, Nformula, _) in cases.items():
        check(close(sum(angs), mp.pi), f"angle sum {name} {a,b,c}")
        s = sides_from_angles(*angs, v[0])
        for si, vi in zip(s, v): check(close(si, vi), f"side vector {name} {a,b,c}: {si} vs {vi}")
        N = area_sides(*v)/Rarea
        check(close(N, mp.mpf(Nformula)), f"count {name} {a,b,c}: {N} vs {Nformula}")
        g = gcd(gcd(v[0], v[1]), v[2])
        check(g == 1, f"primitive {name} {a,b,c} gcd={g}")
    # equilateral (b): N = L^2/(ab)
    check(close(area_sides(1, 1, 1)/Rarea, mp.mpf(1)/(a*b)), f"equilateral count {a,b,c}")
    # Lemma rowI epsilon evaluation mod 3ab
    M = 3*a*b; d = a-b; U = a+2*b
    cp = pow(c, -1, M); dp = pow(d % M, -1, M)
    w = (-d*cp) % M; winv = pow(w, -1, M)
    check(winv == (-c*dp) % M, "w inverse")
    check((d + c*w) % M == 0 and (d + c*winv) % M == 0, f"eps kills ideal {a,b,c}")
    for k in range(1, 3*a*b+1):
        val = (k*(U - c*winv - c*w)) % M
        check((val == 0) == (k % b == 0), f"rowI criterion {a,b,c} k={k}")
    check(d*U + c*c + d*d == 3*a*a, "identity 3a^2")

# Character tile values for gamma=2pi/3: offsets of edge directions from the a-edge, in units (j pi/3 + n alpha)
for (a, b, c) in trip[:50]:
    al, be, ga = ang_from_sides(a, b, c)
    # direct tile A,B',C' ccw; a-edge B'C' direction phi=0
    th_CA = mp.pi - ga; th_AB = th_CA + mp.pi - al
    check(close(th_CA, mp.pi/3) and close(th_AB, 4*mp.pi/3 - al), "direct offsets")
    th_BA = mp.pi - be; th_AC = th_BA + mp.pi - al
    check(close(th_BA, 2*mp.pi/3 + al) and close(th_AC, 5*mp.pi/3), "reflected offsets")

# Case C prime exclusion, brute force: no primitive triple with a+b = p prime (p = 3 mod 4, 7 <= p < 20000)
cnt = 0
for p in range(7, 20000):
    if isprime(p) and p % 4 == 3:
        cnt += 1
        for a in range(1, p):
            b = p-a
            if is_sq(a*a+a*b+b*b): check(False, f"case C survivor p={p} a={a}")
print("case C brute force primes checked:", cnt)

# ---------------- Group 1: tiles with 3alpha + 2beta = pi ----------------
g1 = [(m, k) for k in range(2, 61) for m in range(1, k) if gcd(m, k) == 1]
for (m, k) in g1:
    a, b, c = m*k, k*k-m*m, k*k
    h, g = 2*k*k-m*m, 3*k*k-m*m
    al, be, ga = ang_from_sides(a, b, c)
    check(close(3*al+2*be, mp.pi), f"3a+2b=pi {m,k}")
    check(close(mp.sin(al/2), mp.mpf(m)/(2*k)), "sin(a/2)")
    check(close(mp.cos(al), mp.mpf(h)/(2*k*k)) and close(mp.cos(be), mp.mpf(m*g)/(2*k**3)), "cosines")
    check(gcd(gcd(a, b), c) == 1, "tile primitive")
    Rarea = area_sides(a, b, c)
    shapes = {
        'tri (2a,b,a+b)': ((2*al, be, al+be), (m*h, k*b, k**3), h),
        'isoB (b,b,3a)': ((be, be, 3*al), (k**3, k**3, m*g), g),
        '(a,2a,2b)': ((al, 2*al, 2*be), (k**4, k*k*h, b*g), h*g),
        'shape4 (a+b,a+b,a)': ((al+be, al+be, al), (k, k, m), mp.mpf(1)/b),
        'shape5 (a,a,a+2b)': ((al, al, al+2*be), (k*k, k*k, h), mp.mpf(h)/b),
    }
    for name, (angs, v, Nf) in shapes.items():
        check(close(sum(angs), mp.pi), f"sum {name}")
        s = sides_from_angles(*angs, v[0])
        for si, vi in zip(s, v): check(close(si, vi), f"G1 side {name} {m,k}")
        check(close(area_sides(*v)/Rarea, mp.mpf(Nf)), f"G1 count {name} {m,k}")
        check(gcd(gcd(v[0], v[1]), v[2]) == 1, f"G1 primitive {name} {m,k}")
    check(gcd(h, b) == 1, "gcd(h,b)")
    # residues
    if h % 2: check(h % 8 in (1, 7), "h mod 8")
    check(g % 3 != 1, "g mod 3")
# known tilings for tile (2,3,4) (m,k)=(1,2): j=2 -> 28, 44; j=3 -> 63, 99
m, k = 1, 2
check([j*j*(2*k*k-m*m) for j in (2, 3)] == [28, 63] and [j*j*(3*k*k-m*m) for j in (2, 3)] == [44, 99], "known tilings 28/44/63/99")
# tile (3,5,7): case B and D counts at m=1 are Zhang's 88 and 143
check((2*3+5)*(3+5) == 88 and (3+2*5)*(2*3+5) == 143, "known 88/143")

# shape 4 prime case: base decompositions (k <= 60)
n4 = 0
for (m, k) in g1:
    b = k*k-m*m
    for s in range(1, isqrt(b)+1):
        if b % (s*s) == 0 and isprime(b//(s*s)):
            N = b//(s*s); L = N*s*m; n4 += 1
            for C in range(0, L//(k*k)+1):
                for A in range(0, (L-C*k*k)//(m*k)+1):
                    r = L - C*k*k - A*m*k
                    if r % b == 0 and (A or C): check(False, f"shape4 decomposition with a/c edge {m,k,s}")
print("shape4 prime instances checked:", n4)
# shape 5: prime N forces t^2=b, N=h=k^2+t^2
for (m, k) in g1:
    b, h = k*k-m*m, 2*k*k-m*m
    for t in range(1, 400):
        if (t*t*h) % b == 0:
            N = t*t*h//b
            if isprime(N): check(t*t == b and N == h and N % 4 == 1, f"shape5 {m,k,t}")

# residues for primes: representability by 2k^2-m^2 and 3k^2-m^2 (coprime 0<m<k), primes p = 3 mod 4 < 20000
P = [p for p in range(5, 20000) if isprime(p) and p % 4 == 3]
rep_h, rep_g = set(), set()
for k in range(2, 200):
    for m in range(1, k):
        if gcd(m, k) == 1:
            rep_h.add(2*k*k-m*m); rep_g.add(3*k*k-m*m)
for p in P:
    if p in rep_h: check(p % 8 == 7, f"h-rep {p}")
    if p in rep_g: check(p % 12 == 11, f"g-rep {p}")
    if p % 24 == 19: check(p not in rep_h and p not in rep_g, f"19 mod 24 rep {p}")
print("19 in rep_h/rep_g:", 19 in rep_h, 19 in rep_g)

# Appendix lattice facts (L1)-(L3), brute force for k <= 25
for (m, k) in [(m, k) for (m, k) in g1 if k <= 25]:
    a, b, c = m*k, k*k-m*m, k*k
    def decomps(L):
        out = []
        for r in range(L//c+1):
            for p_ in range((L-r*c)//a+1):
                q, rem = divmod(L-r*c-p_*a, b)
                if rem == 0: out.append((p_, q, r))
        return out
    for n in range(1, k):
        check(decomps(n*a) == [(n, 0, 0)], f"L2A {m,k,n}")
        check(decomps(n*b) == [(0, n, 0)], f"L2B {m,k,n}")
        check(all(q == 0 for (_, q, _) in decomps(n*c)), f"L2C {m,k,n}")
    check(all(r < k for (p_, q, r) in decomps(m*(b+2*c)) if p_ >= 1), f"L3i {m,k}")
    check(sorted(decomps(m*(b+c))) == sorted([(0, m, m), (k, m, 0)]), f"L3ii {m,k}")
    # lattice generators: brute small relations
    for x1 in range(-3*k, 3*k+1):
        for x2 in range(-3*k, 3*k+1):
            num = -(x1*a+x2*b)
            if num % c == 0:
                x3 = num//c
                # solve eta = x2/k, xi from x1 = xi k + eta m
                check(x2 % k == 0 and (x1 - (x2//k)*m) % k == 0, f"lattice {m,k}")

print("\n" + ("ALL CHECKS PASSED" if not fails else f"{len(fails)} FAILURES"))

# Sharpness remark (not used by the proof): every prime p = 7 mod 8 (resp. 11 mod 12) below 20000
# is 2k^2-m^2 (resp. 3k^2-m^2) with coprime 0<m<k, so the congruences alone cannot replace thm:BR.
miss_h = [p for p in P if p % 8 == 7 and p not in rep_h]
miss_g = [p for p in P if p % 12 == 11 and p not in rep_g]
print("sharpness: primes 7 mod 8 not of form 2k^2-m^2:", miss_h[:5], "; primes 11 mod 12 not of form 3k^2-m^2:", miss_g[:5])
check(not miss_h and not miss_g, "sharpness remark")
print("FINAL:", "ALL CHECKS PASSED" if not fails else f"{len(fails)} FAILURES")
