"""Brute-force checks of the elementary counting lemmas in arXiv:2606.24972v4.
 (E) eq (8): #{n in Z : |H(n)| <= Y} <= d + 2d (Y/|a_d|)^(1/d)
 (F) Lemma 3.3(2), eq (16): #{x in J : P(x) in Z} <= d + d H q0^(-1/s), s=d(d+1)/2
 (G) Lemma 2.3 word count: #{positive words, <= m entries, span <= S} <= m (e(S+1)/m)^m   (S = C1 L)
 (H) Lemma 3.2 block count: sum_{h,r} C(h-1,r-1) over 3l<=h<=4l, 1<=r<=16l/Z  vs (4l+1)^2 exp(16 l log(eZ/4)/Z)
"""
from fractions import Fraction as Fr
from math import comb, e, exp, log, floor
import random
rnd=random.Random(2)
def peval(c,x): return sum(a*x**i for i,a in enumerate(c))
# (E)
worst=0
for _ in range(3000):
    d=rnd.randint(1,4)
    roots=[rnd.uniform(-60,60) for _ in range(d)]
    ad=rnd.choice([-1,1])*rnd.uniform(0.01,3)
    Y=rnd.uniform(0.1,1e4)
    H=lambda x: ad*__import__('math').prod(x-r for r in roots)
    cnt=sum(1 for n in range(-400,401) if abs(H(n))<=Y)
    bound=d+2*d*(Y/abs(ad))**(1/d)
    assert cnt<=bound+1e-9,(d,roots,ad,Y,cnt,bound)
    worst=max(worst,cnt/bound)
print("(E) sublevel bound ok, max count/bound =",round(worst,3))
# (F)
worst=0
for _ in range(1500):
    d=rnd.randint(1,3); s=d*(d+1)//2
    den=rnd.randint(1,4000)
    c=[Fr(rnd.randint(-50,50),rnd.randint(1,6)) for _ in range(d)]+[Fr(rnd.choice([1,-1])*rnd.randint(1,30),den)]
    if c[-1]==0: continue
    q0=c[-1].denominator
    lo=rnd.randint(-500,0); H=rnd.randint(5,1500)
    cnt=sum(1 for x in range(lo,lo+H+1) if peval(c,Fr(x)).denominator==1)
    bound=d+d*H*q0**(-1/s)
    assert cnt<=bound+1e-9,(d,c,lo,H,cnt,bound)
    worst=max(worst,cnt/bound)
print("(F) integral-fibre bound ok, max count/bound =",round(worst,3))
# (G)
def words(S,m):
    # number of compositions with r<=m parts (r>=1) and total <= S : sum_r C(S,r)
    return sum(comb(S,r) for r in range(1,m+1))
for S in range(2,120,7):
    for m in range(1,S//2+1):
        assert words(S,m) <= m*(e*(S+1)/m)**m, (S,m)
print("(G) word-count bound ok")
# (H)
for l in range(2,60,3):
    for Z in range(1,40):
        rmax=16*l//Z
        if rmax<1: continue
        cnt=sum(comb(h-1,r-1) for h in range(3*l,4*l+1) for r in range(1,rmax+1) if r<=h)
        b=(4*l+1)**2*exp(min(rmax,4*l)*log(max(e*4*l/max(min(rmax,4*l),1),e)))
        assert cnt<=b
print("(H) block-word count bound ok (with (eh/r)^r form)")
