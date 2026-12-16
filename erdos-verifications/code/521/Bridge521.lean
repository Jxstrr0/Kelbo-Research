import Research
/-! Statement bridge (our own file): the Formal Conjectures statement of Erdős #521
(copied verbatim from FormalConjectures/ErdosProblems/521.lean, main branch, 15 Dec 2026)
is equivalent to the `Erdos521.Claim` proved false in Star Fleet's development. -/
open MeasureTheory Filter Polynomial ProbabilityTheory
open scoped Topology unitInterval

namespace FC521

def sign (b : Bool) : ℝ := if b then 1 else -1

noncomputable def fairCoin : Measure Bool :=
  (2 : ENNReal)⁻¹ • (Measure.dirac true + Measure.dirac false)

noncomputable def rademacherMeasure : Measure (ℕ → Bool) :=
  Measure.infinitePi (fun _ : ℕ ↦ fairCoin)

noncomputable def littlewoodPolynomial (ω : ℕ → Bool) (n : ℕ) : ℝ[X] :=
  ∑ k ∈ Finset.range (n + 1), Polynomial.monomial k (sign (ω k))

noncomputable def realRootCount (ω : ℕ → Bool) (n : ℕ) : ℕ :=
  Set.ncard ((littlewoodPolynomial ω n).rootSet ℝ)

def Claim : Prop :=
  ∀ᵐ ω ∂rademacherMeasure,
    Tendsto (fun n : ℕ ↦ (realRootCount ω n : ℝ) / Real.log (n : ℝ))
      atTop (𝓝 ((2 : ℝ) / Real.pi))

theorem fairCoin_eq : fairCoin = Erdos521.fairCoin := by
  rw [Measure.ext_iff_singleton]
  intro b
  have h1 : ((unitInterval.toNNReal Erdos521.half : NNReal) : ENNReal) = 2⁻¹ := by
    have : (unitInterval.toNNReal Erdos521.half : NNReal) = 2⁻¹ := by
      ext; simp [unitInterval.toNNReal, Erdos521.half]; rfl
    rw [this]; simp
  have h2 : ((unitInterval.toNNReal (unitInterval.symm Erdos521.half) : NNReal) : ENNReal) = 2⁻¹ := by
    have : (unitInterval.toNNReal (unitInterval.symm Erdos521.half) : NNReal) = 2⁻¹ := by
      ext; simp [unitInterval.toNNReal, Erdos521.half, unitInterval.symm]; norm_num; rfl
    rw [this]; simp
  cases b <;> simp [fairCoin, Erdos521.fairCoin, bernoulliMeasure_def, h1, h2]

theorem rademacherMeasure_eq : rademacherMeasure = Erdos521.rademacherMeasure := by
  simp only [rademacherMeasure, Erdos521.rademacherMeasure, fairCoin_eq]

theorem claim_iff : Claim ↔ Erdos521.Claim := by
  unfold Claim Erdos521.Claim
  rw [rademacherMeasure_eq]
  rfl

/-- Erdős #521 (Formal Conjectures statement): the almost-sure limit 2/π fails. -/
theorem erdos_521 : ¬ Claim := fun h => Erdos521.erdos_521_negative (claim_iff.mp h)

end FC521

#print axioms FC521.erdos_521
