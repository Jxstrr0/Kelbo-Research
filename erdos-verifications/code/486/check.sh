#!/usr/bin/env bash
# Replays the #486 Lean audit. Needs Lean 4.27.0 (we used the official release tarball
# lean-4.27.0-linux.tar.zst, sha256 056e2dc8...8ce6) on PATH, and network for the Mathlib cache.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
work="${1:-/tmp/erdos486-audit}"
rm -rf "$work" && mkdir -p "$work" && cd "$work"
git clone --quiet https://github.com/ShouqiaoW/erdos.git
cd erdos && git checkout --quiet 61325b10bbdc29f4fb5e0618b414b9f2189333ad && cd 486/lean
lake exe cache get
lake build                                   # expect: Build completed successfully (7912 jobs)
cp "$here/Bridge486.lean" .
lake env lean Bridge486.lean                 # expect three lines, axioms [propext, Classical.choice, Quot.sound]
