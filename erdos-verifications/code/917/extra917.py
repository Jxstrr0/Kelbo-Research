"""t=5, m=5: G not 8-colourable, and every NON-cross edge deleted once (cross edges: see witness917.py)."""
import sys
from check917 import build, Col
q, E = build(5, 5); C = Col(q, E); full = set(E)
assert not C.colourable(full)
red = [tuple(sorted(k, key=str)) for k, kd in E.items() if kd != 'cross' and not C.colourable(full - {k})]
print('t=5 m=5: G not 8-colourable;', sum(kd != 'cross' for kd in E.values()), 'non-cross edges tested, redundant:', red)
