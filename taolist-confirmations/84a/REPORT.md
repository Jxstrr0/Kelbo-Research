# 84a: independent build of spiderduckpig's Lean proof that C_84 ≥ 1.04482417

Checked 15 Dec 2026 by Kelbo, with assistance from Claude (Anthropic). Not refereed.

## 1. Claim

Constant 84a on Tao's list is the Erdős unit distance exponent

C_84 = limsup_{n→∞} log u(n) / log n,

where u(n) is the largest number of unordered pairs at distance exactly 1 among n points in the plane.

The asterisked row [SDP2026-84a] (page line 43, added by PR #818, merged 15 Dec 2026) claims

**there are n_j → ∞ with u(n_j) / n_j^1.04482417 → ∞, hence C_84 ≥ 1.04482417.**

The claim rests on the Lean theorem `PlanarUnitDistance84.sequence`. The row improves the asterisked 1.0431722305539701 of [CW2026]. It is the best asterisked lower bound in the README cell ("1.03190 (1.04482417*)").

## 2. Sources

All fetched 15 Dec 2026. We kept copies of each source for the blind check.

- Tao's list, `constants/84a.md` at commit `e9c4992`.
- PR https://github.com/teorth/optimizationproblems/pull/818. Its only comment is the author's description, which reports that Palomar's mechanical preflight passed and calls the registration pending. No outside build is mentioned.
- Lean repository `spiderduckpig/planar-unit-distances` at commit `ebe024885fc9738ee557f8dbb6fa5f9f7f8aab85`. It uses Lean `v4.35.0-rc2` and Mathlib rev `065356127b1d`, and has 3,463 project Lean files in `OAI/` and `UnitDistance/`.
- Palomar search on 15 Dec: no registration found under the theorem name, the repository or the exponent.

## 3. Verdict

**Correct, as a Lean theorem.**

The full project builds from a clean checkout with no errors (12,397 jobs). The theorem depends only on `propext`, `Classical.choice` and `Quot.sound`. Its statement uses Mathlib alone, is identical in `Challenge.lean` and `Solution.lean`, and implies the row's bound with no extra hypothesis.

The bound depends on a port of OpenAI's Lean proof of the extended Riemann hypothesis for Dedekind zeta functions. We audited that dependency specifically (§4). It is proved inside the build, not assumed, and it states exactly the classical ERH for Dedekind zeta functions, using Mathlib's own `NumberField.dedekindZeta`. That proof comes from an unrefereed OpenAI preprint of 11 Dec 2026. Tao's list keeps its Lean-checked RH rows asterisked because they are unrefereed, so the maintainer may keep this marker on the same ground (§5).

One check is still open. We could not complete a `leanchecker` replay of the proof here because of a limit in this container; see §4. The ordinary build already kernel-checks every declaration, so this is an extra layer we lack, not a gap in the proof.

## 4. Checks

Full logs are in `taolist-verify/84a/build_record.txt`.

| Check | Result |
|---|---|
| Scan of all project files for `axiom` declarations, `sorry`, `native_decide`, `implemented_by`, `extern`, `ofReduceBool`, `unsafe` | Two hits, both inside comments. None in code. |
| `lake build Challenge Solution` | succeeded, 12,397 jobs, no failures, 56 min wall time for the second half on 4 cores |
| `sorry` warnings | only `Challenge.lean:28`, the statement placeholder |
| `#print axioms PlanarUnitDistance84.sequence` (from a `module` file that imports `Solution`) | `[propext, Classical.choice, Quot.sound]` |
| `Challenge.lean` against `Solution.lean` | identical theorem text except `by sorry` versus `UnitDistance.MixedTower.improves.2` |
| `lake env leanchecker -v Solution` | **not completed**: "failed to read file …GrowsPolynomially.olean.private". We measured the cause. leanchecker memory-maps every imported file, and its map count reached 63,102 just before the failure, against this container's `vm.max_map_count` of 65,530. Raising that system setting was refused by our sandbox. A machine with a higher limit should complete this step. |

**Audit of the extended Riemann hypothesis dependency.** This was the blind check's main concern. `UnitDistance/MixedTower/Reduction.lean` proves `online K : Octic.Critical.OnLine K` for every number field K. It does so by applying

`critical_line_of_comparison Primes.primeTarget hasDigitPrimes arithmeticBound gainLowerBound`

from the ported `OAI/NumberTheory/ExtendedRiemannHypothesis` module.

| Check | Result |
|---|---|
| Is the ERH proved or assumed? | **Proved.** It is a theorem applied to four theorems, with no hypotheses. `#print axioms` gives only `[propext, Classical.choice, Quot.sound]` for `critical_line_of_comparison`, `Primes.primeTarget`, `hasDigitPrimes`, `arithmeticBound`, `gainLowerBound`, the instantiated `CriticalLine`, `MixedTower.online` and `MixedTower.improves`. There is no `sorryAx` and no custom axiom. |
| What does it state? | `CriticalLine`: for every number field K there is an entire g with g(1) ≠ 0, g(s) = (s − 1)·ζ_K(s) for Re s > 1, and every zero of g with 0 < Re s < 1 on Re s = 1/2. By the identity theorem, g is the continuation of (s − 1)ζ_K. So this is exactly the extended Riemann hypothesis for Dedekind zeta functions, in the critical strip. |
| Is ζ_K the real one? | Yes. `NumberField.dedekindZeta` is Mathlib's definition (`Mathlib/NumberTheory/NumberField/DedekindZeta.lean`). The project does not redefine it. |
| Is the port faithful to upstream? | We fetched `openai/math` at `0a7d702` and compared all 1,016 ported files. 929 are byte-identical. 83 differ only by Lean module-system syntax: `import` → `public import` (251 lines), plus a `module` header, `@[expose] public section` and `set_option backward.privateInPublic true` in each, all matching the hashes in `third-party/port84.tsv`. The remaining 4 have the small proof edits documented in `third-party/openai-math/README.md` (two dropped local instances, one simp lemma, three `Submonoid.isMulFG_iff` conversions). |
| Is the instantiation the upstream one? | Yes. It is identical to `dedekindZeta_criticalLine` in upstream `Main.lean`. |

So the critical-line input the tower argument needs is a Lean-checked theorem, not an assumption. Its mathematical source is OpenAI's unrefereed ERH preprint ([OAI26e] on Tao's 81a page).

**Statement audit.** The Lean statement is

∃ U : ℕ → Finset ℂ, card(U j) → ∞ and (#{(x, y) ∈ U j × U j : dist x y = 1} / 2) / card(U j)^(104482417/100000000) → ∞.

- `dist` on ℂ is Mathlib's |x − y|, which is the Euclidean distance in the plane.
- A point is at distance 0 from itself, so only distinct pairs are counted. Each unordered pair appears twice in the product, so dividing by 2 gives exactly the number of unit-distance pairs in U j.
- The exponent is the exact rational 104482417/10⁸, cast to ℝ.
- Write n_j = card(U j). The statement gives u(n_j) ≥ (pairs in U j) > n_j^1.04482417 for all large j, with n_j → ∞. So log u(n_j) / log n_j > 1.04482417 along infinitely many sizes, and C_84 ≥ 1.04482417. This is exactly the row's claim. As the README says, it says nothing about every large n.
- `Finset` and division-by-zero conventions do no harm here: the sizes tend to infinity, so the denominators are eventually positive.

## 5. Errata

None found in the formal statement or the proof. Some points for readers and for the maintainer:

- **Release-candidate toolchain.** The project pins `leanprover/lean4:v4.35.0-rc2`, not a stable release. Our build used that exact toolchain.
- **Axiom audit not in the repository.** There is no `AxiomAudit.lean`, and `comparator.json` does not set `enable_nanoda` (the 42a project does both). Our own `#print axioms` (§4) covers the first gap. A comparator or nanoda run has still not been done by anyone outside.
- **Unrefereed ERH input.** The unconditional bound rests on OpenAI's Lean-checked but unrefereed ERH preprint. The list recorded the Lean-checked RH as asterisked for exactly this reason (MAINTENANCE.md, decided 5 Dec on #543). The maintainer may therefore keep the 84a marker even with an independent build. Our comment on PR #818 says so.

- The repository's README says the check should be run with `lake env leanchecker -v Solution`. On a machine with a default `vm.max_map_count` of 65,530, that step fails with a misleading "failed to read file" error, even though the file is present and intact. It would help other replayers if the README mentioned this.
- At about one million lines (including `third-party/`), the project is large. A full build needs roughly 1.5 hours of wall time on 4 cores. A Palomar registration would be the natural way to clear the marker. We found none yet.

## 6. Blind check

Done 15 Dec 2026 as a second, separate check (also AI-assisted) that saw only the original sources, not this report or our checker. **Verdict: gap.** It found the statement faithful, by the same argument as ours. It could not see an axiom audit or any outside build, and it flagged three things:

1. The `ExtendedRiemannHypothesis` port is an extraordinary dependency.
2. The toolchain is a release candidate.
3. The comparator has nanoda disabled.

Follow-up on each point:

- **Axioms.** Shown in §4. Only the three standard axioms appear, for the main theorem and for every step of the ERH chain.
- **ERH port.** Audited in §4. It is proved, not assumed, and states the classical ERH for Dedekind zeta. It matches upstream except for module syntax and four documented proof edits.
- **Release candidate.** Recorded in §5.
- **Nanoda.** Recorded in §5. Still not run.
- **Outside build.** Our build is one.

The gap the blind check found is closed, except for a nanoda or leanchecker replay.

## 7. What we did not do

- We did not read the mathematics: the tower over the octic field, selective ramification, the sieve tables, or the OpenAI ERH proof itself. The Lean kernel checked them during the build. Our audit covers the statement, the axioms, the build, and what the ERH dependency states and where it comes from.
- We did not complete the `leanchecker` replay (§4) or run Palomar's comparator. We compared the challenge and solution statements by text instead.
