/-
Statement bridge for Erdős #260 (independent of the author's own endpoint file).
Checks, against the author's compiled library at commit e708b58:
 (1) the Formal Conjectures statement, copied verbatim, follows from `Erdos260.erdos_260`;
 (2) a plain textbook restatement (natural-number sequence, `tsum`) follows;
 (3) the same textbook restatement follows a SECOND way, from the polynomial-window
     route (arXiv v4, `Erdos260.PolynomialWindow`), specialised to b = 2, p = X.
-/
import Erdos260

open Filter

namespace Bridge260

/-- (1) Formal Conjectures `ErdosProblems/260.lean`, right-hand side copied verbatim. -/
theorem fc_erdos_260 :
    ∀ a : ℕ → ℤ, ∀ s : ℝ,
      StrictMono a →
      Tendsto (fun n => (a n : ℝ) / n) atTop atTop →
      HasSum (fun n => (a n : ℝ) / 2 ^ a n) s → Irrational s :=
  Erdos260.erdos_260

/-- Summability of `a n / 2^(a n)` for any strictly increasing `a : ℕ → ℕ`. -/
theorem summable_sub (a : ℕ → ℕ) (ha : StrictMono a) :
    Summable (fun n => (a n : ℝ) / 2 ^ (a n)) :=
  (Erdos260.summable_nat_weight.comp_injective ha.injective : _)

/-- (2) Textbook form: `a₀ < a₁ < ⋯` natural numbers with `aₙ / n → ∞`;
then `∑ aₙ / 2^{aₙ}` is irrational.  Derived from the Formal Conjectures form. -/
theorem erdos260_textbook (a : ℕ → ℕ) (ha : StrictMono a)
    (hgrowth : Tendsto (fun n => (a n : ℝ) / n) atTop atTop) :
    Irrational (∑' n, (a n : ℝ) / 2 ^ (a n)) := by
  have hmono : StrictMono (fun n => (a n : ℤ)) := fun i j h => by
    show (a i : ℤ) < a j
    exact_mod_cast ha h
  have hsum : HasSum (fun n => ((a n : ℤ) : ℝ) / 2 ^ ((a n : ℤ))) (∑' n, (a n : ℝ) / 2 ^ (a n)) := by
    have := (summable_sub a ha).hasSum
    simpa [zpow_natCast] using this
  exact fc_erdos_260 (fun n => (a n : ℤ)) _ hmono (by simpa using hgrowth) hsum

/-- (3) The same textbook form, but routed through the polynomial-window theorem
(`irrational_of_enumerationRatioUnbounded`, arXiv v4) with b = 2 and p = X. -/
theorem erdos260_via_polynomial_route (a : ℕ → ℕ) (ha : StrictMono a)
    (hpos : ∀ n, 0 < a n)
    (hgrowth : Tendsto (fun n => (a n : ℝ) / n) atTop atTop) :
    Irrational (∑' n, (a n : ℝ) / 2 ^ (a n)) := by
  classical
  let S : Set ℕ := Set.range a
  have hS : S.Infinite := Set.infinite_range_of_injective ha.injective
  have hposS : Erdos260.positiveSupport S = S := by
    ext n; constructor
    · exact fun h => h.1
    · rintro ⟨k, rfl⟩; exact ⟨⟨k, rfl⟩, hpos k⟩
  let e : Erdos260.SupportEnumeration (Erdos260.positiveSupport S) :=
    { a := a, strictMono := ha, positive := hpos, range_eq := hposS.symm }
  have hterm : Erdos260.PolynomialWindow.polyWeightedTerm 2 Polynomial.X S =
      Erdos260.weightedSupportTerm S := by
    funext n
    simp [Erdos260.PolynomialWindow.polyWeightedTerm, Erdos260.weightedSupportTerm,
      Erdos260.PolynomialWindow.polyEvalReal]
  have hsum : HasSum (Erdos260.PolynomialWindow.polyWeightedTerm 2 Polynomial.X S)
      (∑' n, (a n : ℝ) / 2 ^ (a n)) := by
    rw [hterm]
    simpa [Erdos260.natSequenceTerm] using Erdos260.hasSum_range_weightedSupport a ha
  have hunb : Erdos260.PolynomialWindow.EnumerationRatioUnbounded e := by
    intro C
    have hev := hgrowth.eventually_gt_atTop ((2 * C : ℕ) : ℝ)
    obtain ⟨j, hj⟩ := (hev.and (eventually_gt_atTop 0)).exists
    refine ⟨j, ?_⟩
    have hjpos : (0 : ℝ) < j := by exact_mod_cast hj.2
    have h1 : ((2 * C : ℕ) : ℝ) * j < a j := by
      have := hj.1; rw [lt_div_iff₀ hjpos] at this; exact this
    have h2 : (C : ℝ) * (j + 1) ≤ ((2 * C : ℕ) : ℝ) * j := by
      push_cast
      have : (1 : ℝ) ≤ j := by exact_mod_cast hj.2
      nlinarith [Nat.cast_nonneg (α := ℝ) C]
    have : (C : ℝ) * (j + 1) < a j := lt_of_le_of_lt h2 h1
    exact_mod_cast this
  exact Erdos260.PolynomialWindow.irrational_of_enumerationRatioUnbounded 2 le_rfl
    Polynomial.X Polynomial.X_ne_zero S hS _ hsum e hunb

end Bridge260

#print axioms Bridge260.fc_erdos_260
#print axioms Bridge260.erdos260_textbook
#print axioms Bridge260.erdos260_via_polynomial_route
#print axioms Erdos260.PolynomialWindow.thm_main
#print axioms Erdos260.PolynomialWindow.cor_erdos
#print axioms Erdos260.thm_main_density
