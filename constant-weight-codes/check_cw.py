#!/usr/bin/env python3
"""Independent checker for binary constant-weight codes.

Written from the definition of A(n,d,w) only; it shares no code with any search
tool. Python standard library only.

A file passes for parameters (n, d, w, M) when:
  * it has exactly M non-empty lines, each exactly n characters from {0,1}
    (a single trailing newline at the end of the file is allowed, nothing else);
  * every word has exactly w ones;
  * no word appears twice;
  * every pair of distinct words is at Hamming distance at least d.

The pair test has two independent methods: "pairs" computes popcount(a XOR b) for
every pair (and reports the minimum distance); "subsets" looks for two words that
share t = w - d/2 + 1 ones, which is linear in the code size for small d. "auto"
uses pairs up to 6000 words and subsets above; "both" runs both and requires them
to agree.

Usage:
  python3 -I check_cw.py [--method auto|pairs|subsets|both] FILE [FILE ...]
                                                  parameters from the file name n_d_w_M.txt
  python3 -I check_cw.py --params n,d,w,M FILE    explicit parameters

Exit status 0 only if every file passes. One line of output per file.
"""

import os
import re
import sys

NAME_RE = re.compile(r"^(\d+)_(\d+)_(\d+)_(\d+)\.txt$")


def params_from_name(path):
    m = NAME_RE.match(os.path.basename(path))
    if not m:
        raise ValueError("file name is not n_d_w_M.txt")
    return tuple(int(x) for x in m.groups())


def read_words(path, n):
    with open(path, "rb") as f:
        data = f.read()
    try:
        text = data.decode("ascii")
    except UnicodeDecodeError:
        raise ValueError("file is not ASCII")
    if text.endswith("\n"):
        text = text[:-1]
    lines = text.split("\n")
    words = []
    for i, line in enumerate(lines, 1):
        if len(line) != n:
            raise ValueError("line %d has length %d, expected %d" % (i, len(line), n))
        if line.strip("01"):
            raise ValueError("line %d has a character other than 0 or 1" % i)
        words.append(line)
    return words


PAIRS_MAX = 6000


def check_subsets(words, n, d, w, M):
    """Second method, for large codes. Words already have weight w and are distinct.
    Two distinct weight-w words are at distance < d exactly when they share at
    least t = w - d/2 + 1 ones (distance = 2w - 2*shared, and d is even here).
    So the code is valid iff no t-subset of support positions occurs in two words.
    Returns (ok, message, None): this method does not compute the minimum distance."""
    if d % 2:
        return False, "subset method needs even d", None
    t = w - d // 2 + 1
    if t <= 0:
        # d > 2w: two distinct weight-w words are at distance at most 2w < d.
        return (M == 1), ("ok" if M == 1 else "d > 2w with more than one word"), None
    from itertools import combinations
    seen = {}
    for idx, s in enumerate(words):
        supp = [i for i, c in enumerate(s) if c == "1"]
        for sub in combinations(supp, t):
            j = seen.setdefault(sub, idx)
            if j != idx:
                return False, "words %d and %d share %d ones (distance < %d)" % (j + 1, idx + 1, t, d), None
    return True, "ok", None


def check(path, n, d, w, M, method="auto"):
    """Return (ok, message, min_distance). method: auto, pairs or subsets."""
    if not (n >= 1 and d >= 1 and 0 <= w <= n and M >= 1):
        return False, "bad parameters", None
    words = read_words(path, n)
    if len(words) != M:
        return False, "has %d words, expected %d" % (len(words), M), None
    ints = []
    for i, s in enumerate(words, 1):
        if s.count("1") != w:
            return False, "word %d has weight %d, expected %d" % (i, s.count("1"), w), None
        ints.append(int(s, 2))
    if len(set(ints)) != M:
        return False, "duplicate words", None
    if method == "auto":
        method = "pairs" if M <= PAIRS_MAX else "subsets"
    if method == "subsets":
        return check_subsets(words, n, d, w, M)
    # Two weight-w words a, b: dist(a, b) = 2w - 2|a AND b|. Checked directly
    # as popcount(a XOR b) so the test does not rely on that identity.
    min_dist = n + 1
    for i in range(M):
        a = ints[i]
        for j in range(i + 1, M):
            dist = (a ^ ints[j]).bit_count()
            if dist < min_dist:
                min_dist = dist
                if dist < d:
                    return False, "words %d and %d are at distance %d < %d" % (i + 1, j + 1, dist, d), dist
    if M == 1:
        min_dist = None
    return True, "ok", min_dist


def main(argv):
    params = None
    method = "auto"
    files = []
    k = 0
    while k < len(argv):
        if argv[k] == "--method":
            method = argv[k + 1]
            k += 2
        elif argv[k] == "--params":
            params = tuple(int(x) for x in argv[k + 1].split(","))
            if len(params) != 4:
                print("--params needs n,d,w,M")
                return 2
            k += 2
        else:
            files.append(argv[k])
            k += 1
    if not files:
        print(__doc__)
        return 2
    all_ok = True
    for path in files:
        try:
            n, d, w, M = params if params else params_from_name(path)
            if method == "both":
                ok1, msg1, md = check(path, n, d, w, M, "pairs")
                ok2, msg2, _ = check(path, n, d, w, M, "subsets")
                ok = ok1 and ok2
                msg = msg1 if ok1 == ok2 else "METHODS DISAGREE: pairs=%s subsets=%s" % (msg1, msg2)
            else:
                ok, msg, md = check(path, n, d, w, M, method)
        except (ValueError, OSError) as e:
            ok, msg, md, n, d, w, M = False, str(e), None, "?", "?", "?", "?"
        status = "PASS" if ok else "FAIL"
        print("%s %s n=%s d=%s w=%s M=%s min_dist=%s %s" % (status, os.path.basename(path), n, d, w, M, md, msg))
        all_ok = all_ok and ok
    print("ALL PASS" if all_ok else "SOME FAILED")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
