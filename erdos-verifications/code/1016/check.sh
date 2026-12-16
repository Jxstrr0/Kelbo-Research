#!/usr/bin/env bash
# Rebuild check for Erdős #1016: github.com/JWKNT/erdos1016 at a38913e, plus our own restatement.
# Toolchain from the Lean release tarball (no elan):
#   curl -L -o lean.tar.zst https://github.com/leanprover/lean4/releases/download/v4.19.0/lean-4.19.0-linux.tar.zst
#   mkdir lean && tar --zstd -xf lean.tar.zst -C lean --strip-components=1   (needs apt zstd)
# Lean 4.19.0 ships no leanchecker binary: build github.com/leanprover/lean4checker at tag v4.19.0
# with `lake build` and pass its binary as LEAN4CHECKER.
# Usage: LEAN_BIN=/path/to/lean/bin LEAN4CHECKER=/path/to/lean4checker ./check.sh /path/to/erdos1016
# The repository's scripts/verify.py refuses to run without elan, so its steps are done by hand:
set -euo pipefail
here="$(cd -- "$(dirname -- "$0")" && pwd)"
export PATH="$LEAN_BIN:$PATH"
cd "$1"
test "$(git rev-parse --short HEAD)" = a38913e
lake exe cache get                              # Mathlib c44e0c8 oleans
lake build Erdos1016                            # all 247 local modules from source (~6 min, 4 cores)
lake env lean audits/TheoremAudit.lean          # statement types + #print axioms (repo's audit)
cp "$here/Bridge1016.lean" .
lake env lean -o .lake/build/lib/lean/Bridge1016.olean Bridge1016.lean   # our restatement
lake env "$LEAN4CHECKER" Erdos1016              # kernel replay of all 247 project modules (~3 min)
lake env "$LEAN4CHECKER" Bridge1016             # and of the restatement
# Optional, slow (well over 15 min): lake env "$LEAN4CHECKER" --fresh Bridge1016  (re-checks Mathlib too)
