# Symbolic checks of the algebra in the #956 note (Lemmas 1, 2, 4).
import sympy as sp
s,t,u,eta,k,i = sp.symbols('s t u eta k i', nonnegative=True)
rs, rt = sp.sqrt(1+s**2), sp.sqrt(1+t**2)
gam = lambda x: sp.Matrix([x, 1+eta-x**2/2])
nu  = lambda x: sp.Matrix([x, 1])/sp.sqrt(1+x**2)
p   = lambda x: gam(x)-nu(x)
ok = lambda e: sp.simplify(e)==0
# nu is the unit normal of the parabola: orthogonal to gamma'(t), unit length
print("nu unit:", ok((nu(t).T*nu(t))[0]-1))
print("nu normal to gamma':", ok((nu(t).T*sp.diff(gam(t),t))[0]))
# Lemma 1: p_x formula and 1-1/sqrt(1+u) identity
print("p_x = t(1-1/r):", ok(p(t)[0]-t*(1-1/rt)))
print("1-1/sqrt(1+u) identity:", ok((1-1/sp.sqrt(1+u)) - u/(sp.sqrt(1+u)*(sp.sqrt(1+u)+1))))
F = 1-u/2+u**2/2-(1+u)**sp.Rational(-1,2)
print("F(0), F'(0):", F.subs(u,0), sp.diff(F,u).subs(u,0))
print("F'' =", sp.simplify(sp.diff(F,u,2)), " (claimed 1 - 3/4 (1+u)^(-5/2))", ok(sp.diff(F,u,2)-(1-sp.Rational(3,4)*(1+u)**sp.Rational(-5,2))))
# Lemma 2: the support-gap identity
gap = (p(t).T*nu(t))[0]-(p(s).T*nu(t))[0]
claim = (s-t)**2/(2*rt) - (1-(1+s*t)/(rs*rt))
print("Lemma 2 gap identity:", ok(gap-claim))
print("1-(1+st)/(rs rt) identity:", ok((1-(1+s*t)/(rs*rt)) - (s-t)**2/(rs*rt*(rs*rt+1+s*t))))
# Lemma 4: closed form of M_k
j=sp.symbols('j', integer=True, positive=True)
kk=sp.symbols('k', integer=True, positive=True)
M = sp.summation((kk+1-j)*(kk**2+1-j**2),(j,1,kk))
print("M_k =", sp.expand(M), " claimed:", sp.Rational(5,12)*kk**4+kk**3/6+kk**2/12+kk/3, ok(M-(sp.Rational(5,12)*kk**4+kk**3/6+kk**2/12+kk/3)))
# Lemma 3 / parameter identities with W=alpha/k, a=W/k, b=a^2/2, eta=W^4
al=sp.symbols('alpha', positive=True)
W=al/kk; a=W/kk; b=a**2/2; et=W**4
print("k^2 b = W^2/2:", ok(kk**2*b-W**2/2))
print("gamma(ia) = (ia, 1+eta-i^2 b):", ok((1+et-(j*a)**2/2)-(1+et-j**2*b)))
print("W^3/2 < a  <=>  alpha^2 < 2k:", sp.simplify(a/(W**3/2)))
print("eta < b    <=>  alpha^2 < 1/2:", sp.simplify(b/et))
