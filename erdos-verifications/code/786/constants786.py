"""Check the explicit constants in Li, 'A negative answer to Erdos Problem #786' (commit 496a7cc)."""
from mpmath import mp, mpf, log, exp, e
mp.dps = 50
print("Thm 1: H_{4h-1} <= 1+log(4 log N/log 2) < loglog N + 3 needs 1+log(4/log 2) < 3:", 1+log(4/log(2)))
print("Thm 1: (l+3)(l+1)+1 == (l+2)^2 identity check at l=7.3:", (mpf('7.3')+3)*(mpf('7.3')+1)+1, (mpf('7.3')+2)**2)
# Lemma heavy: S <= 3 delta/(1/16-delta)^2 <= 3072 delta for delta <= 1/32
d = mpf(1)/32
print("Lemma heavy at delta=1/32:", 3*d/(mpf(1)/16-d)**2, "vs", 3072*d)
eta = exp(-5000); c0 = exp(-1400)
print("S+eta < c0/2:", 3072*eta+eta < c0/2)
# Lemma smooth
print("b/a >= 111/110 at u=56:", (56-mpf(1)/2)/(56-1), mpf(111)/110)
print("log(111/110) - 128/200^2 =", log(mpf(111)/110)-mpf(128)/200**2, "> 1/200 =", mpf(1)/200)
print("a*log y >= 25 (a>1/8, log y>=200); 2/25^2 =", mpf(2)/625, "= 128/200^2 =", mpf(128)/40000)
val = 3*mpf(89600)**112
print("log(3*89600^112) =", log(val), "< 1400:", log(val) < 1400)
print("200*448 =", 200*448)
# Lemma core failure probabilities
gamma = c0/2
print("4 delta/gamma at delta=eta:", 4*eta/gamma, "= 8e^-3600:", 8*exp(-3600))
print("total failure 1/10+1/8+1/8 =", mpf(1)/10+mpf(1)/8+mpf(1)/8)
# exponents
print("T/(2y^40) >= N/(4 p^(7/2)); p<=N^(1/32) => p^(7/2) <= N^(7/64); 1-7/64 =", 1-mpf(7)/64, "= 57/64")
# word length: 1+6 L^2 <= 16 L^2 for L = log p >= log 2
L = log(2); print("1+6L^2 <= 16L^2 at L=log2:", 1+6*L**2, 16*L**2)
# step 7: t <= 16 log P log a <= 16 (log N/32) log N = (1/2)(log N)^2 ; M >= 4(log N)^2 >= 2t
print("16/32 =", mpf(16)/32)
# step 4: floor(N/p)-2D >= N/(2p0) given delta<=e^-5000, p<=p0=e^3200
print("2*eta < 1/(2 p0):", 2*eta < 1/(2*exp(3200)))
# N >= e^200000: N/(4p0) >= M=ceil(4 log^2 N), and N^(57/64)/8 >= M
lN = mpf(200000)
print("log(N/(4p0)) - log(4 lN^2 + 1):", lN - log(4) - 3200 - log(4*lN**2+1))
print("log(N^(57/64)/8) - log(4 lN^2+1):", lN*57/64 - log(8) - log(4*lN**2+1))
# P >= p0: N^(1/32) >= e^3200 needs log N >= 102400
print("log N/32 >= 3200:", lN/32, ">= 3200")
# y = P >= e^200 in step 7
