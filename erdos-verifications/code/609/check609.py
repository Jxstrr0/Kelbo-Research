"""Checks for Erdos #609 (Davis project), written for this verification.
1. constants of the written proof and of the Lean version, k = 1..5000 (logs, float with margin)
2. scalar identity q^d - q^e = beta s(d)s(e) q^{(d+e)/2}, exact over Q(p), p = 7/10
3. exact edge identity U_x^*(Gamma(u_x)+Gamma(u_y))U_y = (n_x+n_y)U_x^*U_y and A_x^*B_y = U_x^*U_y,
   on every graph with 4 vertices (all 64), with random weights
4. where the new bound beats the earlier explicit ones
"""
import math, itertools, random
from fractions import Fraction as Fr
from collections import deque
import numpy as np

def consts():
    worst = {}
    def rec(n, lhs, rhs):
        assert lhs <= rhs*(1+1e-12), (n, lhs, rhs)
        worst[n] = max(worst.get(n, 0), lhs/rhs)
    for k in range(1, 5001):
        lnN = k*math.log(2) + math.log1p(2.0**-k)
        rec('N<=3^k (logs)', lnN, k*math.log(3))
        rec('k/N^3<=1/9 (logs+20)', max(-30, math.log(k)-3*lnN)+20, -math.log(9)+20)
        lnf = lnN + k*math.log(3) - 3.2*k
        rec('N 3^k e^{-3.2k}<1/2 (logs+5)', max(-5, lnf)+5, math.log(.5)+5)
        rec('total failure<1', math.exp(math.log(k)-3*lnN)+math.exp(lnf), 1)
        rec('N^8 e^{-16k}<1/4 (logs+30)', max(-30, 8*lnN-16*k)+30, math.log(.25)+30)
        a = 1/(512*k); beta = 2*math.sinh(a/2)
        rec('cost beta*64k/2<=1/8', beta*32*k, 1/8)
        p = 1-1/(1024*k)
        rec('Lean beta<=1/(480k)', (1-p*p)/p, 1/(480*k))
        rec('Lean cost beta*60k<=1/8', (1-p*p)/p*60*k, 1/8)
        rec('Lean small_le (logs+40)', max(-40, 3*(k+1)*math.log(2)+16384*k*k*math.log(p))+40, math.log(.25)+40)
    rec('e^(1/8)<=8/7', math.exp(.125), 8/7); rec('e^(1/4)-1<=1/3', math.exp(.25)-1, 1/3)
    rec('2(e-1)-5<=-1 (+6)', 2*(math.e-1)+1, 5.0)
    for n, w in worst.items(): print(f'  {n}: worst ratio {w:.4f}')

def scalar():
    p = Fr(7, 10); s = lambda d: (-1)**(d//2); b = (1-p*p)/p
    for d in range(0, 60, 2):
        for e in (d-1, d+1):
            if e >= 0: assert p**(2*d)-p**(2*e) == b*s(d)*s(e)*p**d*p**e
    print('  exact for d<60')

def factor(n=4, p=.8, seed=1):
    rng = random.Random(seed)
    X_ = np.array([[0, 1], [1, 0]]); Z = np.diag([1, -1]); I = np.eye(2)
    G = []
    for j in range(n):
        m = np.eye(1)
        for t in range(n): m = np.kron(m, Z if t < j else X_ if t == j else I)
        G.append(m)
    pairs = list(itertools.combinations(range(n), 2)); worst = 0; ne = 0; non = 0; cost = 0
    b = (1-p*p)/p
    for mask in range(1 << len(pairs)):
        E = [e for i, e in enumerate(pairs) if mask >> i & 1]
        adj = [[] for _ in range(2*n)]
        for x, y in E:
            for u, v in ((x, y+n), (y, x+n)): adj[u].append(v); adj[v].append(u)
        w = [rng.random()**-2 for _ in range(n)]      # tail t^{-1/2}
        f = np.zeros((2, n, n))
        for z in range(n):
            D = {z: 0}; Q = deque([z])
            while Q:
                u = Q.popleft()
                for v in adj[u]:
                    if v not in D: D[v] = D[u]+1; Q.append(v)
            for v, d in D.items(): f[v//n, v % n, z] = math.sqrt(w[z])*(-1)**(d//2)*p**d
        u = f[0]**2-f[1]**2; nr = np.sqrt((u**2).sum(1))
        if nr.min() < 1e-9: continue
        P = [(np.eye(2**n)+sum(u[x, z]*G[z] for z in range(n))/nr[x])/2 for x in range(n)]
        for x in range(n):
            assert abs(np.trace(P[x])-2**(n-1)) < 1e-6
            for y in range(n):
                if x == y: continue
                AB = b/(nr[x]+nr[y])*sum((f[0, x, z]*f[1, y, z]+f[1, x, z]*f[0, y, z])*G[z] for z in range(n))
                err = np.abs(P[x]@(AB-np.eye(2**n))@P[y]).max()
                if (min(x, y), max(x, y)) in E: worst = max(worst, err); ne += 1
                else: non = max(non, err)
    print(f'  {ne} ordered edges, worst error {worst:.1e}; worst on non-edges {non:.2f} (identity not claimed there)')

def compare():
    new = lambda k: 16384*k*k
    print('  first k with 16384k^2 < 2^k+1:', next(k for k in range(1, 99) if new(k) < 2**k+1))
    print('  first k with 16384k^2 < 4k^1.5 2^(k/2):', next(k for k in range(1, 99) if new(k) < 4*k**1.5*2**(k/2)))

for n, g in (('constants', consts), ('scalar identity', scalar), ('edge factorization', factor), ('comparison', compare)):
    print(n); g()
