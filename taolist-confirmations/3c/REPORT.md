# 3c: independent check of Bronder's lower bound C_3c ≥ 1.67489421130711623021689080542677732350600341673185

Checked 15 Dec 2026 by Kelbo, with assistance from Claude (Anthropic). Not refereed.

## 1. Claim

Constant 3c on Tao's list is the 4-slope Kakeya-type sum-difference constant: the least exponent C with

|A −_G B| ≤ max(|A|, |B|, |A +_G B|, |A +_G 2B|)^C

for all finite A, B ⊂ ℝ and G ⊆ A × B.

The asterisked row [Bro2026] (page line 37, added by PR #745, merged 13 Dec 2026) claims

**C_3c ≥ 1.67489421130711623021689080542677732350600341673185**

from an entropy construction: two centrally symmetric integer laws Z0 (73 atoms) and Z1 (75 atoms) on ℤ², taken with multiplicities n0 and n1 and packed in base 256. The row is marked "pending independent third-party replay". It improves [Pin2026c] by about 7.4 × 10⁻⁴² and is the current best lower bound in the README cell.

## 2. Sources

All fetched 15 Dec 2026. We kept copies of each source for the blind check.

- Tao's list, `constants/3c.md` at commit `e9c4992`.
- PR https://github.com/teorth/optimizationproblems/pull/745. Its only comment is the author's own description. Nobody else has replayed the [Bro2026] row there.
- J. Bronder, *The Four-Slope Katz–Tao Sum–Difference Exponent* (12 Dec 2026), repository `Aargau/katz-tao-four-slope` at commit `42e73d4826fb28cbc3320ba473f5c083bfac0107`.
  - `katz_tao_four_slope.pdf`, SHA-256 `b656cc46…1da76e` (matches the page).
  - `witness_z_73x75.json`, SHA-256 `8099f6cc5766ec1075aee0525767f709d59ddfecbe499c6353ed7d9513b4ee08` (matches the page).
- Reduction from entropies to sets: Green and Ruzsa, Period. Math. Hungar. 78 (2019), §2, as quoted in the paper's equation (2). The page already relies on it for the unasterisked [J2026] row.

## 3. Verdict

**Correct.** The witness gives the ratio

D/M = 1.674894211307116230216890805426777323506003416731903160…

which is above the claimed endpoint by 5.3 × 10⁻⁵⁰. Here D = H(X − Y) and M = max(H(X), H(Y), H(X + Y), H(X + 2Y)) for the packed product law. Because the ratio itself is above the endpoint, the strict inequality C_3c > endpoint follows directly. It does not need the paper's Theorem 3.1.

## 4. Checks

Our checker is `taolist-verify/3c/check_3c.py`, with output in `check_3c_out.txt`. It was written from the paper's statement of Theorem 2.2 and §1.2 only. It shares no code with the author's verifiers, and we did not run or read those verifiers. All logarithms and sums use Arb ball arithmetic (python-flint) at 600 bits, so every number below is a rigorous enclosure.

| Check | Result |
|---|---|
| Witness SHA-256 matches the page | yes |
| Atom counts | 73 and 75 |
| All weights positive, no repeated atom | yes |
| Central symmetry, w(−z) = w(z) | yes, both laws |
| X − Y injective on each support (difference-injective) | yes, both laws |
| Largest absolute value of x, y, x + y, x + 2y, x − y | 36 and 38, both below 128, so base-256 packing is injective on all five forms |
| n0 + n1 | exactly 10¹²⁰ (the 78-digit counts on the page, times 10⁴²) |
| Per-unit H(X − Y) | 1.901440925560701450826637565231732983751041024937039979…, matches the page |
| Per-unit H(X), H(Y), H(X + Y), H(X + 2Y) | all 1.135260312397153890078359030316189569323464409715504249… (equal to 54 digits), matches the page |
| D/M enclosure | [1.674894211307116230216890805426777323506003416731903160…], radius about 10⁻⁶⁰ |
| D/M ≥ claimed endpoint | **yes**, margin 5.3 × 10⁻⁵⁰ |
| Paper's stated enclosure [ …185, …195 ] | ours (…19031…) lies inside it |

**Why the entropy ratio bounds C_3c.** Take the product law, which is difference-injective. Then take a type class G of length-N sequences from it, with N a multiple of the common denominator of its probabilities so that the exact type exists. The difference map is injective on G, so |A −_G B| = |G|, and |G| ≥ (N + 1)^(−k) e^(N·H(X,Y)) = poly · e^(N·D). Each of the four other projections maps G into a single type class, of size at most e^(N·H(form)). The base-256 packing turns these sequences into integers without merging any values of any of the five forms. Letting N → ∞ gives C_3c ≥ D/M. This is the standard argument the paper cites. We re-derived it rather than taking it on trust.

## 5. Errata

None affect the bound.

- The row and the paper say the atom weights sit "at integer scale 10¹²⁰". They do not sum to exactly 10¹²⁰: law 0 sums to 10¹²⁰ + 2.5 × 10⁴² and law 1 to 10¹²⁰ + 2.3 × 10⁴¹. The probabilities are the weights divided by their actual sum, which is how we computed them. The page's "≈ 10¹²⁰" is accurate. "Scale 10¹²⁰" in the paper is loose.
- The page's "n = 10⁷⁸ independent base-256 digits" and the file's multiplicities (which sum to 10¹²⁰) differ by the factor 10⁴². Only the ratio n0 : n1 enters the bound, so this is a presentation difference only.

## 6. Blind check

Done 15 Dec 2026 as a second, separate check (also AI-assisted) that saw only the original sources, not this report or our checker. **Verdict: correct** (for the bound as a ≥ statement). Its own 120-digit mpmath computation found:

- the same per-digit entropies, 1.13526031239715389007… for H(X), H(Y), H(X+Y), H(X+2Y) and 1.90144092556070145082… for H(X−Y);
- a margin over the printed 50-digit endpoint of about 5 × 10⁻⁵⁰ (ours: 5.3 × 10⁻⁵⁰);
- a gain over [Pin2026c] of about 7.40 × 10⁻⁴², matching the claimed 7.4002 × 10⁻⁴²;
- X − Y injective on each law, with every |form| at most 38, so the base-256 packing has no carries;
- multiplicities summing to 10¹²⁰ (n = 10⁷⁸ digits at scale 10⁴²).

**On its one caveat.** The blind check says the strict "C_3c > endpoint" relies on the paper's non-attainment theorem (Theorem 3.1). That is true for the statement *C_3c > D/M*, which we do not claim. It is not needed for the row's bound. The computed ratio D/M is itself above the printed endpoint, by 5.3 × 10⁻⁵⁰, so C_3c ≥ D/M > endpoint follows from the entropy reduction alone. Our comment on PR #745 states only this, and does not rely on Theorem 3.1.

## 7. What we did not do

- We did not check the paper's other results (Theorem 3.1 non-attainment, §4 reductions, §6 obstructions, the Lean formalization of Theorem 4.1). The row's bound does not depend on them.
- We did not run the author's verifiers.
