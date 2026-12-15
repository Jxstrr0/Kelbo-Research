#!/usr/bin/env python3
"""Rebuild a constant-weight code from its base words in the "$EXEC cycle" format.

The first line is "$EXEC cycle L 1 1 ..." (one cycle of length L on positions
0..L-1, then fixed positions). Each following line is a base word B. The code
is the set of all words obtained from B by rotating its first L characters
cyclically and leaving the rest in place.

Usage:
  python3 -I expand_cycle.py BASEFILE              print the words, sorted
  python3 -I expand_cycle.py BASEFILE CODEFILE     also compare with CODEFILE

The comparison treats both as sets of words (the order of lines is ignored) and
exits with status 0 only if they are equal and no two images coincide.
Python standard library only.
"""

import sys


def expand(path):
    with open(path) as f:
        lines = [line.strip() for line in f if line.strip()]
    head = lines[0].split()
    if head[:2] != ["$EXEC", "cycle"]:
        raise SystemExit("first line must start with $EXEC cycle")
    cycles = [int(x) for x in head[2:]]
    if any(c != 1 for c in cycles[1:]):
        raise SystemExit("only one cycle followed by fixed points is supported")
    L, n = cycles[0], sum(cycles)
    words, images = set(), 0
    for b in lines[1:]:
        if len(b) != n or b.strip("01"):
            raise SystemExit("bad base word: " + b)
        orbit = {b[j:L] + b[:j] + b[L:] for j in range(L)}
        images += len(orbit)
        words |= orbit
    return sorted(words), images, len(lines) - 1, L


def main(argv):
    if len(argv) not in (1, 2):
        print(__doc__)
        return 2
    words, images, k, L = expand(argv[0])
    if len(argv) == 1:
        print("\n".join(words))
        return 0
    with open(argv[1]) as f:
        code = [line.strip() for line in f if line.strip()]
    same = set(code) == set(words) and len(code) == len(words) == images
    print("%d base words, cycle length %d: %d words from the base words, %d in %s: %s"
          % (k, L, len(words), len(code), argv[1], "SAME" if same else "DIFFERENT"))
    return 0 if same else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
