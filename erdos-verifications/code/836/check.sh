#!/usr/bin/env bash
# Rebuild check for Erdős #836 (ii): linrock/math-proofs erdos-836 at 994b4c0, plus our bridge
# to the Formal Conjectures statement. Toolchain from the Lean release tarball (no elan):
#   curl -L -o lean.tar.zst https://github.com/leanprover/lean4/releases/download/v4.35.0-rc2/lean-4.35.0-rc2-linux.tar.zst
#   mkdir lean && tar --zstd -xf lean.tar.zst -C lean --strip-components=1   (needs apt zstd)
# Usage: LEAN_BIN=/path/to/lean/bin ./check.sh /path/to/math-proofs   (clone at 994b4c0)
set -euo pipefail
here="$(cd -- "$(dirname -- "$0")" && pwd)"
export PATH="$LEAN_BIN:$PATH"
cd "$1/erdos-836"
test "$(git rev-parse --short HEAD)" = 994b4c0
lake exe cache get                      # Mathlib 0653561 oleans (~3 min)
./verify.sh                             # package build, -E hasSorry, axiom audit
cp "$here/Bridge836.lean" .
grep -q 'name = "Bridge836"' lakefile.toml || \
  printf '\n[[lean_lib]]\nname = "Bridge836"\nroots = ["Bridge836"]\n' >> lakefile.toml
lake build Bridge836
lake env lean -E hasSorry Bridge836.lean           # prints axioms of the bridged statement
for m in Erdos836Unified435 FourUniformCodimensionOneAvoidingBounds836 \
  DegreeThreeVertexReplacementAndNineEdgeBound836 Solution Bridge836; do
  lake env leanchecker "$m"                        # kernel replay, one module at a time (memory)
done
# Optional, slow (over 30 min, ~7 GB): lake env leanchecker --fresh Bridge836  (re-checks all Mathlib too)
