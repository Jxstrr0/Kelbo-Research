#!/usr/bin/env bash
# Replays the #671 audit. Needs elan; downloads Lean 4.33.0-rc1 and the Mathlib cache (~5 GB).
set -euo pipefail
cd "$(dirname "$0")"
lake exe cache get
mkdir -p ../../data/671
echo "== QuietMethod file (verbatim) ==";              lake env lean Erdos671.lean              2>&1 | tee ../../data/671/build_quietmethod.log
echo "== Price file, unpatched (expected to fail) =="; cp Erdos671_price_livelean.lean /tmp/Erdos671PriceRaw.lean
lake env lean /tmp/Erdos671PriceRaw.lean 2>&1 | tee ../../data/671/build_price_unpatched.log || true
echo "== Price file, 2-line toolchain patch ==";       lake env lean Erdos671PricePatched.lean  2>&1 | tee ../../data/671/build_price_patched.log
echo "== Statement bridge ==";                          lake build Erdos671 >/dev/null && lake env lean Bridge.lean 2>&1 | tee ../../data/671/bridge.log
