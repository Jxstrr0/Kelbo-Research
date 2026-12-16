#!/usr/bin/env bash
# Replays the #260 Lean audit. Needs Lean 4.32.0 on PATH (we used the release tarball
# lean-4.32.0-linux.tar.zst from github.com/leanprover/lean4/releases, no installer script).
# Downloads the author's repository and the Mathlib v4.32.0 cache (~5 GB).
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
WORK="${1:-/tmp/erdos260-audit}"
mkdir -p "$WORK" && cd "$WORK"
[ -d erdos260 ] || git clone https://github.com/Hanziwww/erdos260
cd erdos260 && git checkout -q e708b584c9a3b54857f050d6b7efbecb8a5ea27a
lake exe cache get
lake build --wfail                                   # whole library, warnings are errors
lake env lean "$HERE/Bridge.lean"                    # our statement bridge + axiom prints
lake env lean "$HERE/Deps.lean"                      # route independence check
for f in $(find Erdos260 -name '*.lean' | grep -v Audit | LC_ALL=C sort); do
  m=${f%.lean}; m=${m//\//.}; echo "== $m"; lake env leanchecker "$m"
done                                                 # kernel replay, module by module
