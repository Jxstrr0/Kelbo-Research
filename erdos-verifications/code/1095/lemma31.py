"""Checks of Yang's construction for Erdos #1095 (Lemma 2.1, Lemma 3.1, end-to-end witness),
using Kummer's carry criterion, independent of the Lucas formulation used in the paper.
Toy epsilon (the paper's eps=1/1000 needs astronomically large k); the lemmas are exact
statements that only need y^2 > 2k and (1-eps)k > k/2, which hold for the k used here."""
import math, sys
from fractions import Fraction

def primes_upto(n):
    s = bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**0.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]

def kummer_divides(n,k,p):
    """True iff p | C(n,k): a carry occurs when adding k and n-k in base p."""
    a, b, c = k, n-k, 0
    while a or b or c:
        s = a%p + b%p + c
        if s >= p: return True
        c = 0; a//=p; b//=p
    return False

def lcm_upto(k):
    L=1
    for i in range(1,k+1): L = L*i//math.gcd(L,i)
    return L

def run(k, eps):
    y = eps*eps*k
    assert y*y > 2*k and (1-eps)*k > k/2
    P = primes_upto(k); L = lcm_upto(k)
    small = [p for p in P if p <= y]
    mid = [p for p in P if y < p <= (1-eps)*k]
    rem = [p for p in P if p > (1-eps)*k]
    M = L
    for p in rem: M //= p
    for p in small: M *= p
    # Lemma 2.1 valuations
    def v(p,n):
        e=0
        while n%p==0: n//=p; e+=1
        return e
    for p in P:
        a = int(math.log(k,p)+1e-12)
        while p**(a+1) <= k: a+=1
        while p**a > k: a-=1
        want = a+1 if p<=y else (1 if p in mid else 0)
        assert v(p,M)==want, (k,p)
    # Lemma 3.1 exact counts, all t mod p^2
    worst = 0
    for p in mid+rem:
        q = p*p; Mq = M % q
        bad = [t for t in range(q) if kummer_divides_low(((Mq*t-1) % q), k, p)]
        if p in mid:
            u = k//p
            assert len(bad) == p*u, ('mid',k,p,len(bad),p*u)
            badmod = {t%p for t in bad}
            assert all(((t%p) in badmod) == (t in set(bad)) for t in range(q)) if p<60 else True
            assert len(badmod) == u
        else:
            vv = k-p
            assert len(bad) == p*vv+p-vv, ('rem',k,p,len(bad))
    # small primes: never divide, test many t
    for t in list(range(1,400))+[10**6+7, 12345678901]:
        n = M*t-1
        for p in small:
            assert not kummer_divides(n,k,p), ('small',k,p,t)
    # end-to-end: smallest surviving t, full check of n over all primes <= k
    T = int(math.floor(math.exp(eps*k/2)))
    assert M*T < L and M > k+2
    t = 1
    while True:
        n = M*t-1
        if all(not kummer_divides(n,k,p) for p in mid+rem): break
        t += 1
    assert t <= T
    assert all(not kummer_divides(n,k,p) for p in P)
    dens = 1.0
    for p in mid: dens *= 1-(k//p)/p
    for p in rem:
        vv=k-p; dens *= 1-(p*vv+p-vv)/(p*p)
    print(f"k={k} eps={eps}: |small|={len(small)} |mid|={len(mid)} |rem|={len(rem)}  "
          f"log10(M/L)={math.log10(M)-math.log10(L):.1f}  log10 T={math.log10(T):.1f}  "
          f"first surviving t={t} (1/density={1/dens:.3g})  n=Mt-1 has {len(str(n))} digits, "
          f"log10(L/n)={math.log10(L)-math.log10(n):.1f}; Lemma 2.1, 3.1 exact counts OK, full Kummer check of n OK")

def kummer_divides_low(r, k, p):
    """Carry within the two lowest base-p digits when adding k and n-k, where r = n mod p^2.
    Since k < p^2, the first carry (if any) happens in these positions."""
    m = (r - k) % (p*p)
    k0,k1 = k%p, (k//p)%p; m0,m1 = m%p, (m//p)%p
    c0 = 1 if k0+m0 >= p else 0
    if c0: return True
    return k1+m1 >= p

if __name__ == "__main__":
    for k,eps in [(300,0.3),(500,0.3),(800,0.3),(1200,0.3)]:
        run(k,eps); sys.stdout.flush()
