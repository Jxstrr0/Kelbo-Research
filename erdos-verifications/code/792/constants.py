"""#792 (Zhang, arXiv:2611.31828v1): exact check of the constants of sections 2, 4, 6, 7.
D, J*, L come from qualitative theorems, so they are free inputs here: every inequality must hold
for ANY D >= 1, 0 < J* <= 1, L >= 4. Exact rationals; square roots are compared by squaring."""
from fractions import Fraction as F
from math import ceil, comb, lcm
import random
random.seed(792)
bad = 0
def ok(c, name):
    global bad
    if not c: bad += 1; print("FAIL", name)
n = 0
d0_ = F(1, 1000); gam = d0_/100; eps0 = gam**2/4096; bs = F(1, 4); H0 = 32000
for _ in range(20000):
    D = random.choice([1, 2, 10**random.randint(1, 60)])
    J = F(1, random.choice([1, 2, 10**random.randint(1, 80)]))
    L = 4*6**random.randint(1, 200)
    K = min(F(1, 272*L), bs/(256*2000**2), F(1, 16))
    a = min(F(1, 256), d0_/128, gam**2/1024, J/12)
    eta0 = min(F(1, 12), F(H0, D), eps0, gam/1024)
    eta = eta0*random.choice([F(1), F(random.randint(1, 999), 1000), F(1, 10**random.randint(1, 30))])
    H = ceil(H0/eta); n += 1
    ok(H >= D, "H>=D"); ok(K*eta**2 <= eta/16, "kappa")
    # t/N = tau <= K eta^2, any value up to the maximum
    tau = K*eta**2*random.choice([F(1), F(1, 2), F(1, 10**6)])
    b = ceil(16/eta); ok(b <= 17/eta, "b"); ok(b*tau*L <= eta/16, "btL"); ok(b*tau*L <= 1, "btL<=N")
    ok(F(1, b) <= eta/16, "t/q")
    xi2 = min(F(1, 4), J/4); ok(3*a*eta**2 + xi2 <= J, "J(h)")
    tq = qN = eta/16
    ok(F(7, 8)*eta - tq - qN == F(3, 4)*eta, "density")
    ok(tq <= F(1, 10), "tq<=1/10"); ok(eps0/4 <= F(1, 20), "eps<=1/20")
    ok(eps0/(4*(1 - tq)) + qN <= eps0, "model error")
    ok(4*tq/(1 - tq) == 4*eta/(16 - eta) and F(5, 16) - 4*eta/(16 - eta) > bs, "shift phase")
    disc = F(1, H + 1) + 3*tau/(2*bs)
    ok(disc <= eta/H0 + 6*K*eta**2 <= F(3, 2)*eta <= gam/64, "block discrepancy")
    ok(1/tau >= 16, "N>=16"); ok(a*eta**2 <= gam**2/1024, "I_N in 5.3"); ok(3*d0_ <= F(1, 100), "strip width")
    # K0+2 <= 5t/(2b*) for t>=1
    ok(6 + 2 <= 10, "K0+2 at t=1")
    ok(a <= F(1, 256), "err1"); ok(F(2000, H + 1) <= eta/16, "err2")
    ok(2000**2*K/bs <= F(1, 256), "err3"); ok(1000**2*F(5, 2)*K/bs <= 2000**2*K/bs, "1000 sqrt(K0+2) step")
    ok(8*a*eta**2/d0_ <= eta/16, "err4")
print("section 7:", n, "parameter sets")
# weights: mass recursion and stopping rule
for _ in range(3000):
    eps = F(1, random.randint(12, 5000)); eta0 = F(1, random.randint(12, 10**6)); e = F(2, 3); eta = eta0; j = 0
    while eta > eta0*eps/4:
        e = F(3, 4)*e + eta/4; eta *= F(7, 8); j += 1
        ok(e <= eta/eta0, "e_j")
        if j > 200: break
    ok(e <= eps/4 and eta > 7*eta0*eps/32, "stop")
    ok((F(1, 3) + 5*eps/4)*(1 + 3*eps) <= F(1, 3) + 3*eps, "alpha(A)")
    ok((1 - eps/4)*(1 + eps) > 1 and (1 + eps/4)*(1 + 2*eps) <= 1 + 3*eps, "|B|")
# lcm step
for m in range(1, 400):
    q = lcm(*range(1, m + 1)); q2 = lcm(*range(1, 2*m + 1)); ok(comb(2*m, m) % (q2//q) == 0, "lcm")
# Lemma 4.4 / Prop 4.1 margins at the largest allowed values
e0 = F(1, 100); nu = e0/10; e2 = e0/10; e1 = F(1, 1000)
ok(nu + 2*e1 + e2 < F(1, 12), "4.4 case I"); ok(e1 + 2*e2 < e0, "4.4 error")
ok(2*(F(1, 3) - nu - e1) > F(1, 2), "4.4 case III"); ok((1 - 2*e2) > F(2, 100), "4.4 case II")
ok(F(1, 3) - nu - e0 >= F(1, 4) and F(1, 3) + nu + e0 <= F(3, 4), "lift densities")
ok(F(81, 100)/12 == F(27, 400) and F(27, 400) > F(1, 20), "5.1"); ok(F(1, 3) - F(5, 16) == F(1, 48), "1/48")
# Appendix A
Kk, Jj, B = F(5, 12), F(1, 12), F(1, 16)
ok(F(4, 3)*(2*B + Jj + Kk) == F(5, 6), "A1"); ok(F(5, 6)/(2*B)/Jj == 80, "A2")
c = (F(2, 3) + 3*Jj*80)/(3*Jj**2); ok(c == 992, "A3"); G = 80 + c*Kk; ok(G == F(1480, 3), "A4"); ok(18 + 9*G <= 4500, "A5")
# Lemma 6.2 constant
s = F(1, 1000); ok(F(32, 3)*s + 16*(2*s + s*s) <= 1000*s, "6.2"); ok(F(1, 100) + 2*s <= F(1, 24), "6.2 strip")
# Lemma 5.3 margins (N>=16, gamma=delta/100, worst case delta=1/100)
for dl in [F(1, 100), F(1, 1000), F(1, 10**6)]:
    g = dl/100
    ok(F(15, 32)*g/2 - g/32 >= g/8, "5.3 rep"); ok(F(7, 4096) < F(1, 128), "5.3 contr")
    fb = g*g/4096 + 2*g + g/32; ok(fb < dl/32, "5.3 FB0"); ok(F(15, 32)*dl - g/32 - 2*fb >= dl/4, "5.3 late")
    ok(F(1, 2)*dl - g/32 - 2*fb >= dl/4, "5.3 early")
print("failures:", bad)
