"""Recompute Della Pietra's parameter margins (Table 1) for Erdos #327 to 30 digits."""
from mpmath import mp, log, mpf
mp.dps = 30
Ab, qb = mpf('1.000001'), mpf('2.48933')
Ao, qo, zo, c = mpf('1.16312'), mpf('1.34288'), mpf('1.34305'), mpf('3.3912')
print('Ab log 4 - 5/2            =', Ab*log(4) - mpf(5)/2, '(need < -1)')
print('Ao log zo - (zo - 1)      =', Ao*log(zo) - (zo - 1), '(need > 0)')
print('c log zo - 1              =', c*log(zo) - 1, '(need > 0)')
print('1 - c log qo              =', 1 - c*log(qo), '(need > 0)')
print('mixed exponent E          =', Ab*log(qb) + Ao*log(qo) + 1/qb + 1/qo + 2/(qb*qo) - 4, '(need < -1)')
print('zo < 2, 1 < Ab < 3/(2 log 4) =', zo < 2, 1 < Ab < 3/(2*log(4)))
