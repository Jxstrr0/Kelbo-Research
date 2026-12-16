import Erdos1095.Main

/-!
Independent statement bridge for Erdős #1095 (written by the verifier, not the author).
Restates the eventual lcm conjecture with our own definitions, without the author's
`g`, `lcmUpto`, `PrimeFree` or `Witness`, and derives it from `erdos1095_target`.
-/

namespace Bridge1095

/-- lcm(1, ..., k), written over `range k` with shift, unlike the author's `Icc 1 k`. -/
def myL (k : ℕ) : ℕ := (Finset.range k).lcm (fun i => i + 1)

/-- No prime at most k divides C(n, k). -/
def Ok (k n : ℕ) : Prop := ∀ p : ℕ, Nat.Prime p → p ≤ k → ¬ p ∣ Nat.choose n k

/-- Our own g: least n > k + 1 with `Ok k n` (stated with divisibility, not `minFac`). -/
noncomputable def myg (k : ℕ) : ℕ := sInf {n | k + 1 < n ∧ Ok k n}

theorem myL_eq (k : ℕ) : myL k = Chebyshev.lcmUpto k := by
  unfold myL Chebyshev.lcmUpto
  apply Nat.dvd_antisymm
  · apply Finset.lcm_dvd
    intro i hi
    have hi' : i + 1 ∈ Finset.Icc 1 k := by
      simp only [Finset.mem_range] at hi; simp only [Finset.mem_Icc]; omega
    exact Finset.dvd_lcm (f := id) hi'
  · apply Finset.lcm_dvd
    intro i hi
    simp only [Finset.mem_Icc] at hi
    have hm : i - 1 ∈ Finset.range k := by simp only [Finset.mem_range]; omega
    have h := Finset.dvd_lcm (f := fun j => j + 1) hm
    simpa [Nat.sub_add_cancel hi.1] using h

/-- Explicit-witness form, in our own words. -/
theorem witness_form :
    ∃ K : ℕ, ∀ k : ℕ, K ≤ k → ∃ n : ℕ, k + 1 < n ∧ n < myL k ∧ Ok k n := by
  obtain ⟨K, -, hK⟩ := Erdos1095.erdos1095_target
  refine ⟨K, fun k hk => ?_⟩
  obtain ⟨n, h1, h2, h3⟩ := hK k hk
  exact ⟨n, h1, by rw [myL_eq]; exact h2, h3⟩

/-- g(k) < lcm(1..k) eventually, with the defining set nonempty (so the inequality is
not the vacuous `sInf ∅ = 0`). -/
theorem g_lt_lcm :
    ∃ K : ℕ, ∀ k : ℕ, K ≤ k → {n | k + 1 < n ∧ Ok k n}.Nonempty ∧ myg k < myL k := by
  obtain ⟨K, hK⟩ := witness_form
  refine ⟨K, fun k hk => ?_⟩
  obtain ⟨n, h1, h2, h3⟩ := hK k hk
  have hmem : n ∈ {n | k + 1 < n ∧ Ok k n} := ⟨h1, h3⟩
  exact ⟨⟨n, hmem⟩, lt_of_le_of_lt (Nat.sInf_le hmem) h2⟩

/-- Our `myg` agrees with the Formal Conjectures `g` (minFac form) for k ≥ 2. -/
theorem myg_eq_g (k : ℕ) (hk : 2 ≤ k) : myg k = Erdos1095.g k := by
  unfold myg Erdos1095.g
  congr 1
  ext n
  simp only [Set.mem_setOf_eq]
  constructor
  · rintro ⟨h1, h2⟩
    exact ⟨h1, (Erdos1095.primeFree_iff_minFac hk h1).mp h2⟩
  · rintro ⟨h1, h2⟩
    exact ⟨h1, (Erdos1095.primeFree_iff_minFac hk h1).mpr h2⟩

end Bridge1095

#print axioms Bridge1095.witness_form
#print axioms Bridge1095.g_lt_lcm
#print axioms Bridge1095.myg_eq_g
#print axioms Erdos1095.erdos1095_main
#print axioms Erdos1095.erdos1095_target
