"""Numerical checks for Wang, arXiv:2606.24972v4 (Erdos #260).
Exact rational arithmetic only (fractions.Fraction).
Checks on rational examples (S = eventually periodic):
  (A) Lemma 2.1: R_N integral, recurrence R_{N+1} = b R_N - Q w(N+1) d_{N+1}, 1 <= R_N <= C (N+1)^d.
  (B) eq (5) + Lemma 2.4: terminal points of a repeated gap word lie on ONE polynomial graph of degree <= d.
  (C) eq (7): appending a gap g maps the normalized top Newton coefficient mu -> b^g mu - 1.
  (D) Lemma 2.5: from an interior state at most one gap stays interior; exterior regions forward invariant.
"""
from fractions import Fraction as Fr
from math import comb, gcd
import itertools, random, sys

def binom_coeffs(vals):
    """Newton (binomial-basis) coefficients of the poly through (0,vals[0]),(1,vals[1]),..."""
    c=[]; v=list(vals)
    while v:
        c.append(v[0]); v=[v[i+1]-v[i] for i in range(len(v)-1)]
    return c

def peval(p,x):  # p: list of Fraction monomial coefficients
    return sum(Fr(a)*x**i for i,a in enumerate(p))

def series_AP(p,b,q,r,k0):
    """exact sum_{k>=k0} p(qk+r) b^{-(qk+r)}"""
    d=len(p)-1
    x=Fr(1,b**q)
    # p(q(k0+j)+r) as poly in j, in binomial basis
    c=binom_coeffs([peval(p,q*(k0+j)+r) for j in range(d+1)])
    tot=sum(cj*x**j/(1-x)**(j+1) for j,cj in enumerate(c))  # sum_j C(j,i) x^j = x^i/(1-x)^{i+1}
    return tot*x**k0*Fr(1,b**r)

def make_example(b,p,classes,q,k0,extra):
    """S = union of residue classes mod q (from q*k0 on) plus finite set 'extra' (below q*k0)."""
    eta=sum(series_AP(p,b,q,r,k0) for r in classes)
    eta+=sum(peval(p,n)*Fr(1,b**n) for n in extra)
    inS=lambda n: (n in extra) if n<q*k0 else (n%q in classes)
    return eta,inS

def check(b,p,classes,q,k0,extra,Nmax=400,verbose=False):
    d=len(p)-1
    eta,inS=make_example(b,p,classes,q,k0,extra)
    # normalisation: A_p p integer-valued with positive leading coefficient; here p has integer coeffs, lead>0
    P,Qf=eta.numerator,eta.denominator
    Qpar=1; Q=Qf
    for l in [2,3,5,7]:
        if b%l==0:
            while Q%l==0: Q//=l; Qpar*=l
    assert gcd(Q,b)==1
    w=lambda n: peval(p,n)
    # R_N = Q * sum_{j>=1} w(N+j) d_{N+j} b^{-j}, computed exactly from eta
    pref=Fr(0); R={}
    Nstar=next(N for N in range(1,200) if (b**N)%Qpar==0)
    for N in range(0,Nmax+1):
        if N>=1 and inS(N): pref+=w(N)*Fr(1,b**N)
        if N>=max(Nstar, q*k0):
            RN=Q*(eta-pref)*b**N
            assert RN.denominator==1, ("non-integral carry",N,RN)
            R[N]=int(RN)
    Ns=sorted(R)
    worst=0
    for N in Ns[:-1]:
        lhs=R[N+1]; rhs=b*R[N]-Q*int(w(N+1))*(1 if inS(N+1) else 0)
        assert lhs==rhs, ("recurrence fails",N)
        assert R[N]>=1
        worst=max(worst,Fr(R[N],(N+1)**d))
    # (B),(C): repeated gap words, locking + top map
    supp=[n for n in Ns if inS(n)]
    gaps=[supp[i+1]-supp[i] for i in range(len(supp)-1)]
    nlock=0; nmu=0
    for length in (1,2,3):
        occ={}
        for i in range(len(gaps)-length):
            word=tuple(gaps[i:i+length])
            y=supp[i+length]
            occ.setdefault(word,[]).append(y)
        for word,ys in occ.items():
            if len(ys)<d+2: continue
            ys=ys[:d+6]
            # interpolate through first d+1 points (Lagrange, exact), test the rest
            base=ys[:d+1]
            def L(x):
                s=Fr(0)
                for i,yi in enumerate(base):
                    t=Fr(R[yi])
                    for j,yj in enumerate(base):
                        if j!=i: t*=Fr(x-yj,yi-yj)
                    s+=t
                return s
            for y in ys[d+1:]:
                assert L(y)==R[y], ("locking fails",word,y)
            nlock+=1
            # top Newton coefficient of the graph and of the graph after the next common gap
            vals=[L(base[0]+t) for t in range(d+1)]
            # newton coeff in basis C(x,j): use values at x=0..d
            vals0=[L(t) for t in range(d+1)]
            theta_d=binom_coeffs(vals0)[d]
            A=Q*binom_coeffs([w(t) for t in range(d+1)])[d]
            mu=theta_d/A
            # find occurrences whose next gap is common
            nxt={}
            for y in ys:
                k=supp.index(y)
                if k+1<len(supp): nxt.setdefault(supp[k+1]-y,[]).append(supp[k+1])
            for g,ys2 in nxt.items():
                if len(ys2)>=d+1:
                    b2=ys2[:d+1]
                    def L2(x):
                        s=Fr(0)
                        for i,yi in enumerate(b2):
                            t=Fr(R[yi])
                            for j,yj in enumerate(b2):
                                if j!=i: t*=Fr(x-yj,yi-yj)
                            s+=t
                        return s
                    mu2=binom_coeffs([L2(t) for t in range(d+1)])[d]/A
                    assert mu2==b**g*mu-1, ("top map fails",word,g,mu,mu2)
                    nmu+=1
    return dict(b=b,d=d,classes=classes,q=q,eta=str(eta)[:40],Q=Q,Qpar=Qpar,maxR_over_Nd=float(worst),locked_words=nlock,top_map_checks=nmu)

def check_dichotomy(b,trials=20000):
    rnd=random.Random(1)
    for _ in range(trials):
        den=rnd.randint(2,500); num=rnd.randint(-den,2*den)
        mu=Fr(num,den)
        interior=lambda m: 0<(b-1)*m<1
        if interior(mu):
            ok=[g for g in range(1,40) if interior(b**g*mu-1)]
            assert len(ok)<=1
        if mu<0:
            assert all(b**g*mu-1<0 for g in range(1,10))
        if (b-1)*mu>1:
            E=(b-1)*mu-1
            for g in range(1,10):
                E2=(b-1)*(b**g*mu-1)-1
                assert E2>=b**g*E and E2==b**g*E+b**g-b
    return "dichotomy ok"

if __name__=="__main__":
    random.seed(0)
    ex=[ (2,[0,1],(0,),3,2,[1,2,4]),         # Erdos case: p(x)=x, b=2, S = 3N plus junk
         (2,[0,1],(1,4),5,3,[2,3,7,11]),
         (2,[0,1],(0,2,3),7,2,[1,5]),
         (3,[0,1],(0,1),4,2,[1,3]),
         (2,[1,0,1],(0,3),5,2,[1,2]),        # p = x^2+1
         (3,[2,-1,0,1],(1,),3,4,[2,5]),      # p = x^3-x+2
         (5,[0,0,1],(0,1,4),6,2,[1]),
         (2,[0,3,0,0,1],(2,5),7,3,[1,4,9]) ] # degree 4
    for e in ex:
        print(check(*e))
    for b in (2,3,5,10): print(b,check_dichotomy(b))
