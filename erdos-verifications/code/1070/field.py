"""Exact arithmetic in K = Q(sqrt3, sqrt5, sqrt11)(r), r^2 = (415 + 79 sqrt33)/8.
An element is a dict {(mask, e): Fraction}; mask is a 3-bit subset of the primes (3, 5, 11),
meaning the product of their square roots; e in {0, 1} is the power of r.
[K : Q] = 16: Q(sqrt3,sqrt5,sqrt11) has degree 8 with the 8 square-root monomials as a basis, and
r is not in it, because the norm from Q(sqrt33) to Q of (415+79 sqrt33)/8 is negative
(415^2 - 33*79^2 < 0), so no k*(415+79 sqrt33)/8 with k a product of 3, 5, 11 is a square there.
So the 16 monomials sqrt(mask) * r^e form a Q-basis and a zero dict means exactly zero.
(Soundness of 'zero dict => value zero' does not even need the basis claim.)"""
from fractions import Fraction as F
PR = (3, 5, 11)

def mono_mul(m1, m2):
    c = 1
    for k, p in enumerate(PR):
        if (m1 >> k) & 1 and (m2 >> k) & 1:
            c *= p
    return m1 ^ m2, c

M33 = 0b101  # sqrt3*sqrt11

class K:
    __slots__ = ("d",)
    def __init__(self, d=None):
        self.d = {k: v for k, v in (d or {}).items() if v != 0}
    @staticmethod
    def q(x):
        return K({(0, 0): F(x)})
    @staticmethod
    def sq(n):  # sqrt(n) for n a product of distinct primes in PR
        m = 0
        for k, p in enumerate(PR):
            if n % p == 0:
                m |= 1 << k; n //= p
        assert n == 1
        return K({(m, 0): F(1)})
    @staticmethod
    def r():
        return K({(0, 1): F(1)})
    def __add__(s, o):
        o = o if isinstance(o, K) else K.q(o)
        d = dict(s.d)
        for k, v in o.d.items():
            d[k] = d.get(k, 0) + v
        return K(d)
    __radd__ = __add__
    def __neg__(s):
        return K({k: -v for k, v in s.d.items()})
    def __sub__(s, o):
        return s + (-(o if isinstance(o, K) else K.q(o)))
    def __rsub__(s, o):
        return K.q(o) - s
    def __mul__(s, o):
        o = o if isinstance(o, K) else K.q(o)
        d = {}
        for (m1, e1), v1 in s.d.items():
            for (m2, e2), v2 in o.d.items():
                m, c = mono_mul(m1, m2)
                v = v1 * v2 * c
                if e1 + e2 < 2:
                    d[(m, e1 + e2)] = d.get((m, e1 + e2), 0) + v
                else:  # r^2 = 415/8 + 79/8 sqrt33
                    d[(m, 0)] = d.get((m, 0), 0) + v * F(415, 8)
                    mm, cc = mono_mul(m, M33)
                    d[(mm, 0)] = d.get((mm, 0), 0) + v * F(79, 8) * cc
        return K(d)
    __rmul__ = __mul__
    def is_zero(s):
        return not s.d
    def key(s):
        return tuple(sorted(s.d.items()))
    def num(s, mp):
        tot = mp.mpf(0)
        r = mp.sqrt((415 + 79 * mp.sqrt(33)) / 8)
        for (m, e), v in s.d.items():
            x = mp.mpf(v.numerator) / v.denominator
            for k, p in enumerate(PR):
                if (m >> k) & 1:
                    x *= mp.sqrt(p)
            if e:
                x *= r
            tot += x
        return tot
