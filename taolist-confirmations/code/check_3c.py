"""Independent check of the [Bro2026] lower bound for C_3c (Tao's list, constant 3c).

Written from the paper's statement only (Theorem 2.2 and Section 1.2); it shares no
code with the author's verifiers. Ball arithmetic is python-flint (Arb), so every
logarithm and every sum is enclosed rigorously.

Claim checked: with the two integer-weighted laws Z0, Z1 on Z^2 and the multiplicities
n0, n1 in witness_z_73x75.json, the product law (packed base 256) has
    D / M  >=  1.67489421130711623021689080542677732350600341673185,
where D = H(X - Y) and M = max(H(X), H(Y), H(X + Y), H(X + 2Y)).

Usage: python3 -I check_3c.py path/to/witness_z_73x75.json
"""
import hashlib
import json
import sys
from fractions import Fraction

import flint
from flint import arb

flint.ctx.prec = 600  # bits; about 180 decimal digits

CLAIM = "1.67489421130711623021689080542677732350600341673185"
EXPECTED_SHA = "8099f6cc5766ec1075aee0525767f709d59ddfecbe499c6353ed7d9513b4ee08"

FORMS = {
    "X": lambda x, y: x,
    "Y": lambda x, y: y,
    "X+Y": lambda x, y: x + y,
    "X+2Y": lambda x, y: x + 2 * y,
    "X-Y": lambda x, y: x - y,
}


def entropy(weights_by_value, total):
    """Natural-log entropy of the law value -> weight/total, as an arb ball."""
    h = arb(0)
    t = arb(total)
    for w in weights_by_value.values():
        if w == 0:
            continue
        p = arb(w) / t
        h -= p * p.log()
    return h


def main(path):
    raw = open(path, "rb").read()
    sha = hashlib.sha256(raw).hexdigest()
    print("witness sha256", sha, "OK" if sha == EXPECTED_SHA else "MISMATCH")
    d = json.loads(raw)
    laws = d["points"]
    mult = d["multiplicities"]
    assert len(laws) == 2 and len(mult) == 2
    ent = []
    for i, law in enumerate(laws):
        pts = [(int(a), int(b)) for a, b, w in law]
        ws = [int(w) for a, b, w in law]
        assert all(w > 0 for w in ws), "non-positive weight"
        assert len(set(pts)) == len(pts), "repeated atom"
        total = sum(ws)
        # central symmetry (the paper says the laws are centrally symmetric)
        wmap = dict(zip(pts, ws))
        sym = all(wmap.get((-a, -b)) == w for (a, b), w in wmap.items())
        # every form small enough for base-256 packing to be injective
        bound = max(abs(f(a, b)) for (a, b) in pts for f in FORMS.values())
        diffs = [a - b for a, b in pts]
        inj = len(set(diffs)) == len(diffs)
        print(f"law {i}: atoms={len(pts)} total weight={total} (= 10^{len(str(total))-1}? {total == 10**(len(str(total))-1)})"
              f" centrally symmetric={sym} max|form|={bound} (<128: {bound < 128}) X-Y injective={inj}")
        assert bound < 128
        h = {}
        for name, f in FORMS.items():
            push = {}
            for (a, b), w in zip(pts, ws):
                v = f(a, b)
                push[v] = push.get(v, 0) + w
            h[name] = entropy(push, total)
        ent.append(h)
        for name in FORMS:
            print(f"   H({name}) = {h[name].str(60, radius=False)}  (radius {h[name].rad()})")
    n0, n1 = int(mult[0]), int(mult[1])
    print("n0 =", n0)
    print("n1 =", n1)
    tot = {name: arb(n0) * ent[0][name] + arb(n1) * ent[1][name] for name in FORMS}
    D = tot["X-Y"]
    dens = {k: tot[k] for k in ("X", "Y", "X+Y", "X+2Y")}
    # rigorous upper ball for the max: compare upper endpoints
    order = sorted(dens, key=lambda k: float(dens[k].mid()), reverse=True)
    print("largest denominator entropy:", order[0])
    for k in order:
        print(f"   per-unit {k}: {(dens[k] / arb(n0 + n1)).str(55, radius=False)}")
    ratios = {k: D / dens[k] for k in dens}
    # D/max(dens) = min over k of D/dens[k]
    lo = min(r.lower() for r in ratios.values())
    hi = min(r.upper() for r in ratios.values())
    print("ratio D/M in [", arb(lo).str(60, radius=False), ",", arb(hi).str(60, radius=False), "]")
    claim = Fraction(CLAIM)
    c = arb(claim.numerator) / arb(claim.denominator)
    ok = bool(lo >= c.upper())
    print("claimed lower endpoint", CLAIM)
    print("lower enclosure of D/M >= claim:", ok)
    print("margin (D/M - claim), lower bound:", (arb(lo) - c).str(10))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
