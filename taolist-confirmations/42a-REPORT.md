# 42a: independent build of G. Du's Lean proof that C_42 ≥ 12583/25000 = 0.50332

Checked 15 Dec 2026 by Kelbo, with assistance from Claude (Anthropic). Not refereed.

## 1. Claim

Constant 42a on Tao's list is Turán's pure power sum constant, C_42 = limsup_{n→∞} R_n, where

R_n = min over z_1, …, z_n ∈ ℂ with max_i |z_i| = 1 of max_{1≤k≤n} |z_1^k + … + z_n^k|.

The asterisked row [Du2026-42a] (page line 37, added by PR #726, merged 12 Dec 2026) claims

**R_n ≥ 12583/25000 = 0.50332 for every n ≥ 1, hence C_42 ≥ 0.50332.**

The claim rests on a self-contained Lean 4.36.0 + Mathlib formalization. The page marks it "pending Palomar registration". The row is the best lower bound in the README cell (">0.5 (0.50332*)").

## 2. Sources

All fetched 15 Dec 2026. We kept copies of each source for the blind check.

- Tao's list, `constants/42a.md` at commit `e9c4992`.
- PR https://github.com/teorth/optimizationproblems/pull/726. In the thread, @arhancanli replayed the finite certificate (the 78,523 cells and their cover) with two programs and reported "REPLAYED-PARTIAL". They wrote that they did not build or run the Lean, so the analytic reduction was not covered. No one else has commented.
- Lean repository `math-optimization-problems/c42a-turan-power-sum-constant` at commit `6162671fbdd3178e9c3673c52e4c19bc68d103d8`, folder `lower-bound-lean/`. It uses Lean `v4.36.0` and Mathlib `v4.36.0`, and has 214 files (about 41,900 lines of Lean).
- Palomar search on 15 Dec: no registration found.

## 3. Verdict

**Correct, as a Lean theorem.**

The formalization builds from a clean checkout with no errors. Its main theorem `C42a.c42a_turan_lower_bound` depends only on `propext`, `Classical.choice` and `Quot.sound`. Its statement is a faithful rendering of the 42a definition.

This is the part the earlier replay did not cover. Together with @arhancanli's certificate replay, the row now has an independent check of both the certificate and the Lean proof.

## 4. Checks

Full logs are in `data/build_record_42a.txt`.

| Check | Result |
|---|---|
| `SHA256SUMS.txt` in the repository | 214 of 214 files match |
| Scan for `axiom` declarations, `sorry`, `native_decide`, `implemented_by`, `extern`, `ofReduceBool`, `unsafe` | Only the `sorry` placeholder in `Challenge.lean`, which is expected. The proof modules have none. |
| `lake build` (targets `Solution`, `Challenge`, `AxiomAudit`) | succeeded, 4,322 jobs, no errors |
| `sorry` warnings | only `Challenge.lean:46`, the statement file, as intended |
| `AxiomAudit.lean` (`#guard_msgs` on `#print axioms`) | passed during the build |
| Our own `#print axioms C42a.c42a_turan_lower_bound` | `[propext, Classical.choice, Quot.sound]` |
| `lake env leanchecker -v Solution` | replayed, exit 0 |
| `powerSum`, `maxPowerSum`, `turanR`, `turanC42`, `TargetStatement` in the proof versus `Challenge.lean` | textually identical (both in namespace `C42a`) |
| Numerical sanity check: smallest max_k \|p_k\| found by random search, n = 2 to 7 (`code/spot_check_42a.py`, output in `data/spot_check_42a_out.txt`) | 0.87, 0.82, 0.80, 0.78, 0.78, 0.79. All above 0.50332, so there is no conflict with the claim. This is not a proof. |

**Statement audit.** The Lean statement is checked against Tao's definition.

- `turanR n hn` is `sInf` of the values `maxPowerSum hn z` over all `z : Fin n → ℂ` with `sup' ‖z i‖ = 1`, which is max_i |z_i| = 1.
- `maxPowerSum` is the maximum over k ∈ [1, n] of ‖∑_i z_i^k‖. This is the page's R_n, with min replaced by inf.
- The proof uses `le_csInf` with an explicit witness for non-emptiness (`unit_witness_props`). It then shows that every admissible z has maxPowerSum > 12583/25000 (`maxPowerSum_gt_qVal`). So the lower bound is genuine, not an artefact of `sInf` on an empty set.
- `turanC42` is `Filter.limsup` of n ↦ R_n (0 at n = 0), which is the page's C_42. The bound on it follows from the uniform bound for every n ≥ 1, via `Filter.le_limsup_of_frequently_le`. The boundedness side goal is discharged by a proved bound, R_n ≤ 1 (`turanR_le_one`), so the limsup is not a junk value.
- The uniform statement, R_n ≥ 0.50332 for all n ≥ 1, is stronger than the row needs.

**Build notes.** Each of the 186 `Slab*Part*` certificate modules takes about 5.4 GB of memory to elaborate. A first parallel build on our 4-core, 15 GB machine was killed for lack of memory on some slab modules. We rebuilt the remaining 137 slab modules two at a time (`lake build TuranPowerSum.SlabXXPartY`, about 42 s each), and then ran a plain `lake build`. That run finished in 85 s.

## 5. Errata

None found in the formal statement or the proof.

- A reader should know that the memory needs are high: roughly 5.4 GB per certificate module. The repository README does not mention this.
- The row says the formalization is "pending Palomar registration". We found no registration on 15 Dec.

## 6. Blind check

Done 15 Dec 2026 as a second, separate check (also AI-assisted) that saw only the original sources, not this report or our checker. **Verdict: correct by reading, conditional on a build.** It confirmed the same points we did:

- the statement matches the page;
- the `sInf` is over a nonempty set and R_n ≤ 1;
- `comparator.json` allows only the three standard axioms and enables nanoda;
- `AxiomAudit.lean` pins the axiom list;
- the copied files match `SHA256SUMS.txt`.

Both of its open caveats are closed by our work. Our build (§4) is the missing build. We compared the four definitions (`powerSum`, `maxPowerSum`, `turanR`, `turanC42`) in `TuranPowerSum/NewtonBiro.lean`, which the blind checker could not see, with those in `Challenge.lean`. They are identical apart from doc comments, in the same namespace `C42a`.

## 7. What we did not do

- We did not read the analytic reduction (Biró's summed Newton identities, first-escape extraction, disk containment and box rules) line by line. The Lean kernel checked it. Our audit covers the statement, the axioms and the build.
- We did not run `leanchecker --fresh`, a full re-replay of the import graph including Mathlib, and we did not run Palomar's comparator. We compared the definitions by text instead.
- We did not re-run @arhancanli's certificate replay.
