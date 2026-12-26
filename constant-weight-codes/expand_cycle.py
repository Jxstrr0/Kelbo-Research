#!/usr/bin/env python3
"""Rebuild a constant-weight code from its base words in the "$EXEC cycle" format.

The first line is "$EXEC cycle L1 L2 ...", the lengths of cycles of consecutive
positions (a length of 1 is a fixed position), such as "33 1" or "11 11 1 1".
Each following line is a base word B. The code is the set of all words obtained
from B by rotating every cycle by the same number of steps, 0, 1, 2, ..., until
all the cycles are back where they started.

Usage:
  python3 -I expand_cycle.py BASEFILE              print the words, sorted
  python3 -I expand_cycle.py BASEFILE CODEFILE     also compare with CODEFILE

The comparison treats both as sets of words (the order of lines is ignored) and
exits with status 0 only if they are equal and no two images coincide.
Python standard library only.
"""

import math
import sys


def rotate(word, cycles, j):
    """Rotate each cycle of consecutive positions of word by j steps."""
    out, start = [], 0
    for c in cycles:
        part, k = word[start:start + c], j % c
        out.append(part[k:] + part[:k])
        start += c
    return "".join(out)


def expand(path):
    with open(path) as f:
        lines = [line.strip() for line in f if line.strip()]
    head = lines[0].split()
    if head[:2] != ["$EXEC", "cycle"]:
        raise SystemExit("first line must start with $EXEC cycle")
    cycles = [int(x) for x in head[2:]]
    if not cycles or min(cycles) < 1:
        raise SystemExit("the cycle lengths must be positive")
    steps, n = math.lcm(*cycles), sum(cycles)
    words, images = set(), 0
    for b in lines[1:]:
        if len(b) != n or b.strip("01"):
            raise SystemExit("bad base word: " + b)
        orbit = {rotate(b, cycles, j) for j in range(steps)}
        images += len(orbit)
        words |= orbit
    return sorted(words), images, len(lines) - 1, cycles


def main(argv):
    if len(argv) not in (1, 2):
        print(__doc__)
        return 2
    words, images, k, cycles = expand(argv[0])
    if len(argv) == 1:
        print("\n".join(words))
        return 0
    with open(argv[1]) as f:
        code = [line.strip() for line in f if line.strip()]
    same = set(code) == set(words) and len(code) == len(words) == images
    print("%d base words, cycles %s: %d words from the base words, %d in %s: %s"
          % (k, " ".join(map(str, cycles)), len(words), len(code), argv[1], "SAME" if same else "DIFFERENT"))
    return 0 if same else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
