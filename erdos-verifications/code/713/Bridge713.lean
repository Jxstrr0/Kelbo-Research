import KWZ.Theorem12
import KWZ.Exponent
/-! Bridge: the authors' result refutes the Formal Conjectures statement of Erdős 713 (i),
copied from google-deepmind/formal-conjectures, FormalConjectures/ErdosProblems/713.lean. -/
open Filter SimpleGraph
open scoped Classical in
def FC713i : Prop :=
    ∀ (q : ℕ) (G : SimpleGraph (Fin q)), G.IsBipartite → 2 ≤ G.edgeFinset.card →
      ∃ α c : ℝ, α ∈ Set.Ico 1 2 ∧ 0 < c ∧
        Asymptotics.IsEquivalent atTop
          (fun n : ℕ => (extremalNumber n G : ℝ))
          (fun n : ℕ => c * (n : ℝ) ^ α)

open scoped Classical in
/-- Transfer from any finite vertex type, so that nothing about the concrete graph is unfolded. -/
theorem refute {V : Type} [Fintype V] (H : SimpleGraph V) (hb : H.IsBipartite)
    (hc : 2 ≤ H.edgeFinset.card)
    (hn : ¬ ∃ a c : ℝ, 0 < c ∧ Tendsto (fun n : ℕ =>
      (extremalNumber n H : ℝ) / (n : ℝ) ^ a) atTop (nhds c)) : ¬ FC713i := by
  intro h
  obtain ⟨q, G, ⟨i⟩⟩ : ∃ (q : ℕ) (G : SimpleGraph (Fin q)), Nonempty (H ≃g G) :=
    ⟨_, _, ⟨SimpleGraph.Iso.map (Fintype.equivFin V) H⟩⟩
  have hb' : G.IsBipartite := hb.of_hom i.symm.toHom
  have hc' : 2 ≤ G.edgeFinset.card := by
    rw [← i.card_edgeFinset_eq]; convert hc
  obtain ⟨α, c, -, hc0, hq⟩ := h _ G hb' hc'
  refine hn ⟨α, c, hc0, ?_⟩
  have hex : ∀ n, extremalNumber n G = extremalNumber n H := fun n =>
    (extremalNumber_congr rfl i).symm
  simp only [hex] at hq
  have hne : ∀ᶠ n : ℕ in atTop, c * (n:ℝ)^α ≠ 0 := by
    filter_upwards [eventually_gt_atTop 0] with n hn
    have : (0:ℝ) < n := by exact_mod_cast hn
    positivity
  have ht := ((Asymptotics.isEquivalent_iff_tendsto_one hne).mp hq).const_mul c
  rw [mul_one] at ht
  refine ht.congr' ?_
  filter_upwards [eventually_gt_atTop 0] with n hn
  have : (0:ℝ) < (n:ℝ)^α := Real.rpow_pos_of_pos (by exact_mod_cast hn) _
  simp only [Pi.div_apply]
  field_simp

theorem not_FC713i_of (ℓ : ℕ) (he : Even ℓ) (hl : 58 ≤ ℓ) : ¬ FC713i := by
  obtain ⟨ε, -, h⟩ := KWZ.theorem_1_2
  obtain ⟨hb, -, -, hc, -⟩ := h ℓ he hl
  refine refute (KWZ.forbidden ℓ) hb ?_ (KWZ.no_leading_coefficient he hl)
  have h2 : 2 ≤ 12 * ℓ := by omega
  rw [← hc] at h2
  convert h2

theorem not_FC713i : ¬ FC713i := not_FC713i_of 58 (by decide) le_rfl

#print axioms not_FC713i
#print axioms KWZ.theorem_1_2
#print axioms KWZ.no_leading_coefficient
#check @KWZ.theorem_1_2
