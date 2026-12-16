from fractions import Fraction as F
def lag(nodes, a, x):
    p = F(1)
    for b in nodes:
        if b != a: p *= (x - b) / (a - b)
    return p
z = F(-1, 2); D = [F(-9, 10), F(9, 10)]; cstar = F(1, 2); xi_r, xi_s = F(0), F(1); A = F(5)
B = [z] + D
Q = F(1)
for b in B:
    if b != z: Q *= (z - b) / (cstar - b)
u = A * (xi_r - xi_s) / Q
for t in [F(1, 10**k) for k in (2, 4, 6)]:
    cr, cs, y = cstar + t * xi_r, cstar + t * xi_s, z + t * u
    nodes = [cr, cs, y] + D
    co = [lag(nodes, a, z) for a in nodes]
    print(f"t=1e-{len(str(t.denominator))-1}: l_cr={float(co[0]):.6f} l_cs={float(co[1]):.6f} l_y={float(co[2]):.6f} others={[float(c) for c in co[3:]]} lebesgue={float(sum(abs(c) for c in co)):.4f}")
