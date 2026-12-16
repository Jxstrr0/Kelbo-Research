"""Numerical sanity checks for Li, arXiv:2609.32140v1 (Erdős #306). Standard library + nothing else."""
import math, random, cmath, itertools
from fractions import Fraction

def sieve(n):
    s = bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**0.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(range(i*i,n+1,i)))
    return s

# 1. Ramanujan's inequality theta(x)-theta(x/2) > x/6 - 3 sqrt x for x>300 (cited in Lemma 2.1).
N = 10**7
s = sieve(N)
theta = [0.0]*(N+1); acc=0.0
for i in range(N+1):
    if s[i]: acc += math.log(i)
    theta[i]=acc
# theta(x)-theta(x/2) is a step function; the worst case on [n, n+1) is just before n+1, with x/2 floor fixed or moving.
worst = float('inf'); wx=None
for n in range(300, N):
    # on x in [n, n+1): theta(x)=theta[n]; theta(x/2)=theta[floor(x/2)] <= theta[(n+1)//2 if odd...]
    t2 = theta[(n)//2] if n%2==0 else theta[(n)//2]
    # x/2 ranges over [n/2,(n+1)/2): floor is n//2 throughout (if n even: [k,k+.5) ; if odd: [k+.5,k+1))
    x = n+1  # sup of RHS on the interval
    if n == 300: x = 301
    margin = (theta[n]-t2) - (x/6 - 3*math.sqrt(x))
    if margin < worst: worst, wx = margin, n
print(f"1. Ramanujan ineq on (300, 1e7]: min margin {worst:.3f} at x in [{wx},{wx+1})  -> {'OK' if worst>0 else 'FAIL'}")

# 1b. pi(x)-pi(x/2) >= x/(7 log x): first x after which it holds through 1e7
pi=[0]*(N+1); c=0
for i in range(N+1):
    c+=s[i]; pi[i]=c
bad=[x for x in range(2,N+1) if pi[x]-pi[x//2] < x/(7*math.log(x))]
print(f"1b. pi(x)-pi(x/2) >= x/(7 log x) for integer x in [2,1e7]: fails for {len(bad)} x, largest failure {max(bad) if bad else None}")

# 2. Corollary 2.2 constant
c = math.log(9/8)/(7*math.log(2))
print(f"2. log(9/8)/(7 log 2) = {c:.5f} (>0.024: {c>0.024}); Mertens limit of sum_(y^8,y^9] 1/p = log(9/8) = {math.log(9/8):.5f}")
# actual sum for y=6 (y^8=1679616, y^9=10077696 > N) -> use y with y^9<=1e7: y=5: (390625,1953125]
for y in (4,5):
    lo,hi=y**8,y**9
    if hi<=N:
        ssum=sum(1/p for p in range(lo+1,hi+1) if s[p])
        print(f"   y={y}: sum_(y^8,y^9] 1/p = {ssum:.5f} >= 1/50: {ssum>=0.02}")

# 3. Lemma 8.1 |cos(pi x)| <= exp(-2||x||^2)
worst=max(abs(math.cos(math.pi*t)) - math.exp(-2*t*t) for t in [i/10**5*0.5 for i in range(10**5+1)])
print(f"3. Lemma 8.1: max(|cos pi t| - exp(-2t^2)) on [0,1/2] = {worst:.3e} (<=0: {worst<=1e-15})")

# 4. Formula (2) exactly on a toy graph: N/2^|A| = (1/L) sum_h e(-h tau) phi(h)
V=[2,3]; U=[5,7,11]; L=2*3*5*7*11
A=[(v,u) for v in V for u in U]
for tau in [Fraction(1,6), Fraction(1,15), Fraction(2,21), Fraction(1,7)]:
    Ncnt=0
    for mask in range(1<<len(A)):
        sig=sum(Fraction(1,v*u) for i,(v,u) in enumerate(A) if mask>>i&1)
        if (sig-tau).denominator==1: Ncnt+=1
    rhs=0
    for h in range(-(L//2)+1, L//2+1):
        ph=1
        for v,u in A: ph*= (1+cmath.exp(2j*math.pi*h/(u*v)))/2
        rhs+=cmath.exp(-2j*math.pi*h*tau)*ph
    rhs/=L
    print(f"4. tau={tau}: N={Ncnt}, N/2^|A|={Ncnt/2**len(A):.6f}, Fourier side={rhs.real:.6f}{rhs.imag:+.1e}i")

# 5. Lemma 8.2 counting bound on random instances at moderate y (bound 5(4 delta y^2+2)).
random.seed(306)
def isprime(n):
    if n<2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%p==0: return n==p
    d=n-1; r=0
    while d%2==0: d//=2; r+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(r-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
for y in (40, 60):
    W=[w for w in range(y*y+1, 2*y*y+1) if isprime(w)]
    delta=1/(400*math.log(y))
    bound=5*(4*delta*y*y+2)
    worst=0
    for _ in range(200):
        u=random.randrange(y**8, y**9)
        while not isprime(u): u+=1
        sres=random.randrange(1,u)
        cnt=0
        for w in W:
            t=sres*pow(w,-1,u)%u
            if t>u//2: t-=u
            if abs(t)<=delta*u: cnt+=1
        worst=max(worst,cnt)
    print(f"5. Lemma 8.2, y={y}: |W|={len(W)}, bound 5(4dy^2+2)={bound:.1f}, |W|/2={len(W)/2}, max invisible count over 200 random (u,s) = {worst}")
