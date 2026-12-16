"""Explicit thresholds for every 'sufficiently large' step in Wang's #486 proof,
plus exact checks of the numerical constants. Pure Python, exact where possible."""
from fractions import Fraction as F
from math import comb, log, exp, sqrt, isqrt, floor
import mpmath as mp
mp.mp.dps = 50

print("== constants ==")
H = lambda r: -r*mp.log(r)-(1-r)*mp.log(1-r)
print("(3/5)H(1/6) =", mp.nstr(F(3,5)*0+mp.mpf(3)/5*H(mp.mpf(1)/6),12), "< 0.28 ?", mp.mpf(3)/5*H(mp.mpf(1)/6) < mp.mpf('0.28'))
print("log 6 < 9/5:", mp.log(6) < mp.mpf(9)/5, "  sum_{n<7} (9/5)^n/n! =", float(sum(F(9,5)**n/__import__('math').factorial(n) for n in range(7))))
print("log(6/5) < 1/5:", mp.log(mp.mpf(6)/5) < mp.mpf(1)/5)
s = 2*(F(1,3)+F(1,81)); print("2(1/3+1/81) =", s, "= 56/81:", s == F(56,81), "; log2 =", mp.nstr(mp.log(2),10), "> 56/81 =", float(F(56,81)))
print("0.49*56/81 =", float(F(49,100)*F(56,81)), "> 0.33:", F(49,100)*F(56,81) > F(33,100))
e34 = sum(F(3,4)**n/__import__('math').factorial(n) for n in range(4)); print("1+3/4+(3/4)^2/2+(3/4)^3/6 =", float(e34), "> 2:", e34 > 2)
print("15/(152 log2) =", mp.nstr(15/(152*mp.log(2)),10), "> 1/8; 15/114 = 5/38:", F(15,114) == F(5,38), F(5,38) > F(1,8))
print("1 + 1/100 - 1/8 =", F(1)+F(1,100)-F(1,8), "== 177/200:", F(1)+F(1,100)-F(1,8) == F(177,200))
print("15/76 == (3/8)/(19/10):", F(3,8)/F(19,10) == F(15,76), "; 5/14 == (3/8)/(21/20):", F(3,8)/F(21,20) == F(5,14))
print("log2 P bound: sum_{i=1}^k (2(k+i)+1) = 3k^2+2k for k=1..50:", all(sum(2*(k+i)+1 for i in range(1,k+1)) == 3*k*k+2*k for k in range(1,51)))
print("21/20*2^j < 19/20*2^(j+1):", F(21,20) < F(38,20), "; 19/10*2^j < 11/10*2^(j+1):", F(19,10) < F(22,10))
print("Chebyshev: Var/k = (k/4)/k = 1/4 ; McDiarmid exponent 2*(1/4)^2 = 1/8 ->", F(2)*F(1,4)**2)

print("\n== thresholds in k (block lemma) ==")
# candidate count <= e^{0.29k}, needs sqrt(k) <= k/100 too (k >= 10^4)
def cand_ok(k):
    N = (3*k)//5; M = floor(k/10 + sqrt(k))
    return sum(comb(N, l) for l in range(M+1)) <= mp.e**(mp.mpf('0.29')*k), N, M
for k in [100,1000,2000,5000,10000,20000]:
    ok,N,M = cand_ok(k)
    print(f"k={k}: N_k={N} M_k={M} rho={M/N:.4f} count<=e^0.29k: {ok}")
k=2
while not cand_ok(k)[0]: k+=2
print("smallest even k with exact candidate count <= e^{0.29k}:", k, "(the proof also needs sqrt(k) <= k/100, i.e. k >= 10000)")
k=10000
print("k=10000: k/2^(k+2)+e^(-k/50)+e^(-0.04k) <= 3e^(-k/50):", mp.mpf(k)/2**(k+2)+mp.e**(-k/50.)+mp.e**(-0.04*k) <= 3*mp.e**(-k/50.))
print("k=10000: exp(-4^k/8k)+3e^(-k/100) < 1:", mp.e**(-(mp.mpf(4)**k)/(8*k)) + 3*mp.e**(-k/100.) < 1)
# smallest j with k_j >= 10000 : k_j = 2 floor(sqrt j / 8)
r = 5000; j_k = 64*r*r
print("k_j >= 10000 first at j =", j_k, "(k_j = 2*floor(sqrt(j)/8))")
# skeleton: need P^2/2 <= Q/20 using P < 2^(3k^2+2k): 6k^2+4k <= j - log2(10)
k=10000; print("skeleton at k=10000 needs j >=", 6*k*k+4*k+4, "; holds at j=64r^2=", j_k, ":", 6*k*k+4*k+4 <= j_k)

print("\n== j_0: smallest scale with sum_{j>=j0} eta_j < 1/100 (eta_j = e^{-k_j/100}) ==")
# group j by r = floor(sqrt(j)/8): j in [64 r^2, 64 (r+1)^2), k_j = 2r, count 64(2r+1)
def tail_from_r(R):
    return mp.nsum(lambda r: 64*(2*r+1)*mp.e**(-r/50), [R, mp.inf])
lo, hi = 1, 100000
while lo < hi:
    mid = (lo+hi)//2
    if tail_from_r(mid) < mp.mpf(1)/100: hi = mid
    else: lo = mid+1
R = lo
print("r0 =", R, " j0 = 64 r0^2 =", 64*R*R, " (k at j0 =", 2*R, "), tail =", mp.nstr(tail_from_r(R),6))
print("Q = 2^j0 has about", int(64*R*R*0.30103), "decimal digits: the construction is not computable; only its estimates can be checked.")
