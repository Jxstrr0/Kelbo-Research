#!/usr/bin/env bash
# Replays the #306 Lean audit. Needs `lake`/`lean` for leanprover/lean4:v4.29.0-rc6 on PATH
# (elan, or the release tarball lean-4.29.0-rc6-linux.tar.zst). Downloads the Mathlib cache (~5 GB).
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
WORK="${WORK:-/tmp/erdos306-audit}"
mkdir -p "$WORK" && cd "$WORK"
# 1. Author's current development, pinned commit.
[ -d erdos-306 ] || git clone https://github.com/daizisheng/erdos-306
cd erdos-306 && git checkout 1314c9a8bcedaaf986f61fb6cd7129a834116abb && cd lean
lake exe cache get
lake build 2>&1 | grep -v '^✔' | tee "$HERE/../../data/306/build_repo_1314c9a.log"
# 2. Our independent statement check (own wording + verbatim Formal Conjectures statement).
cp "$HERE/Check.lean" . && lake env lean Check.lean 2>&1 | tee "$HERE/../../data/306/check_statement.log"
# 3. External kernel replay of every module.
for m in Basic Primes Construction Counting Table Major Columns Minor Asymptotics Core Reduction Main FormalConjectures; do
  lake env leanchecker "Erdos306.$m" && echo "leanchecker Erdos306.$m OK"
done
# 4. (Optional) arXiv v1 ancillary files: download https://arxiv.org/src/2609.32140v1, then
#    `cd anc/lean && lake exe cache get && lake build` -> erdos_306_of_ramanujan standard axioms,
#    erdos_306 uses sorryAx (Ramanujan's inequality).
