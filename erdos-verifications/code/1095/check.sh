#!/usr/bin/env bash
# Replays the #1095 audit (about 5 minutes on 4 cores).
# Needs: lean/lake v4.27.0 on PATH (we unpacked the official release tarball
# lean-4.27.0-linux.tar.zst, no install script), git, gcc, python3.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
work="${WORK:-/tmp/erdos1095-replay}"
mkdir -p "$work" && cd "$work"
[ -d erdos-1095-lean ] || git clone https://github.com/ethn-y/erdos-1095-lean
cd erdos-1095-lean && git checkout -q e06b3e658c486b4aa16d0dcf738370fcd84fcd5c
lake exe cache get && lake build
./verify.sh                                     # author's verifier
lake env lean "$here/lean/Bridge1095.lean"      # our independent statement bridge
cd "$here/numerics"
gcc -O2 -o /tmp/gk gk.c && /tmp/gk 40 3000000000   # g(k) for k <= 40 vs lcm(1..k)
python3 -I lemma31.py                                # Lemma 2.1 / 3.1 exact counts + witnesses
