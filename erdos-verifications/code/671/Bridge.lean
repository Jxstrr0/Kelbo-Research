import Erdos671

/-!
# Statement-fidelity bridge for Erdős Problem 671

Written for the audit, independently of the audited file `Erdos671.lean`.

`Statement` below restates Erdős Problem 671 (both questions) using only Mathlib's polynomial
API and *characterising properties*, not the audited file's definitions:

* a triangular array is a sequence of finite sets `a n ⊆ [-1, 1]` with `n + 1` points
  (row `n + 1` of the problem: the shift does not affect any `limsup` or limit);
* `p n i` is *any* polynomial of degree `< #(a n)` with `p n i (j) = δ_{ij}` on the nodes
  (the problem's `p_i^n`; it exists and is unique, see `fundamental_exists`);
* `L n` is *any* polynomial of degree `< #(a n)` agreeing with `f` on the nodes
  (the problem's `𝓛^n f`; see `interpolant_exists`);
* `limsup = ∞` is written `∀ A N, ∃ n ≥ N, A ≤ λ_n(x)`.

`statement_of_erdos_671` derives `Statement` from the audited theorem `Erdos671.erdos_671`.
The universal quantifiers over `p` and `L` are not vacuous because of `fundamental_exists`
and `interpolant_exists`.
-/

open Filter Topology Polynomial Finset

namespace Erdos671Audit

/-- `p` gives the fundamental Lagrange polynomials of the node set `s`. -/
def IsFundamental (s : Finset ℝ) (p : ℝ → ℝ[X]) : Prop :=
  ∀ i ∈ s, (p i).degree < s.card ∧ ∀ j ∈ s, (p i).eval j = if j = i then 1 else 0

/-- `P` is the Lagrange interpolant of `f` on the node set `s`. -/
def IsInterpolant (s : Finset ℝ) (f : ℝ → ℝ) (P : ℝ[X]) : Prop :=
  P.degree < s.card ∧ ∀ j ∈ s, P.eval j = f j

/-- Erdős Problem 671, second (stronger) question, restated independently. -/
def Statement : Prop :=
  ∃ a : ℕ → Finset ℝ,
    (∀ n, (a n).card = n + 1 ∧ ∀ t ∈ a n, t ∈ Set.Icc (-1 : ℝ) 1) ∧
    ∀ p : ℕ → ℝ → ℝ[X], (∀ n, IsFundamental (a n) (p n)) →
      (∀ x ∈ Set.Icc (-1 : ℝ) 1, ∀ A : ℝ, ∀ N : ℕ,
          ∃ n ≥ N, A ≤ ∑ i ∈ a n, |(p n i).eval x|) ∧
      ∀ f : ℝ → ℝ, ContinuousOn f (Set.Icc (-1) 1) →
        ∃ x ∈ Set.Icc (-1 : ℝ) 1,
          ∀ L : ℕ → ℝ[X], (∀ n, IsInterpolant (a n) f (L n)) →
            Tendsto (fun n ↦ (L n).eval x) atTop (𝓝 (f x))

/-- Erdős Problem 671, first question, restated independently. -/
def StatementOne : Prop :=
  ∃ a : ℕ → Finset ℝ,
    (∀ n, (a n).card = n + 1 ∧ ∀ t ∈ a n, t ∈ Set.Icc (-1 : ℝ) 1) ∧
    ∀ p : ℕ → ℝ → ℝ[X], (∀ n, IsFundamental (a n) (p n)) →
      ∀ f : ℝ → ℝ, ContinuousOn f (Set.Icc (-1) 1) →
        ∃ x ∈ Set.Icc (-1 : ℝ) 1,
          (∀ A : ℝ, ∀ N : ℕ, ∃ n ≥ N, A ≤ ∑ i ∈ a n, |(p n i).eval x|) ∧
          ∀ L : ℕ → ℝ[X], (∀ n, IsInterpolant (a n) f (L n)) →
            Tendsto (fun n ↦ (L n).eval x) atTop (𝓝 (f x))

/-! ### Non-vacuity of the characterising properties -/

theorem fundamental_exists (s : Finset ℝ) : ∃ p, IsFundamental s p := by
  refine ⟨fun i ↦ Lagrange.basis s id i, fun i hi ↦ ⟨?_, fun j hj ↦ ?_⟩⟩
  · have hinj : Set.InjOn (id : ℝ → ℝ) s := Set.injOn_id _
    rw [Lagrange.degree_basis hinj hi]
    have : 0 < s.card := Finset.card_pos.mpr ⟨i, hi⟩
    exact_mod_cast Nat.sub_lt this one_pos
  · split_ifs with h
    · subst h; exact Lagrange.eval_basis_self (v := id) (Set.injOn_id _) hi
    · exact Lagrange.eval_basis_of_ne (v := id) (Ne.symm h) hj

theorem interpolant_exists (s : Finset ℝ) (f : ℝ → ℝ) : ∃ P, IsInterpolant s f P :=
  ⟨Lagrange.interpolate s id f, Lagrange.degree_interpolate_lt _ (Set.injOn_id _),
    fun _ hj ↦ Lagrange.eval_interpolate_at_node (v := id) _ (Set.injOn_id _) hj⟩

/-! ### The bridge -/

section Bridge

variable {ι : Type} [Fintype ι] [DecidableEq ι]

/-- A polynomial of degree `< #univ` is determined by its values on injective nodes, and then
its value at `x` is the Lagrange sum. -/
private theorem eval_eq_lagrange_sum (v : ι ↪ ℝ) (P : ℝ[X]) (r : ι → ℝ)
    (hdeg : P.degree < (Finset.univ.map v).card) (hval : ∀ j, P.eval (v j) = r j) (x : ℝ) :
    P.eval x = ∑ j, r j * (Lagrange.basis Finset.univ (fun j ↦ v j) j).eval x := by
  have hinj : Set.InjOn (fun j ↦ v j) (Finset.univ : Finset ι) :=
    fun a _ b _ h ↦ v.injective h
  have hP : P = Lagrange.interpolate Finset.univ (fun j ↦ v j) r :=
    Lagrange.eq_interpolate_of_eval_eq r hinj (by simpa using hdeg) (fun j _ ↦ hval j)
  rw [hP, Lagrange.interpolate_apply, Polynomial.eval_finsetSum]
  simp [Polynomial.eval_mul, Polynomial.eval_C]

end Bridge

open Erdos671 in
/-- The audited theorem implies the independent restatement. -/
theorem statement_of_erdos_671 : Statement := by
  obtain ⟨X, -, hunb, hconv⟩ := Erdos671.erdos_671
  let e : ∀ n, (X n).ι ↪ ℝ := fun n ↦ (X n).node.trans (Function.Embedding.subtype _)
  have he : ∀ n i, e n i = ((X n).node i : ℝ) := fun _ _ ↦ rfl
  refine ⟨fun n ↦ Finset.univ.map (e n), fun n ↦ ⟨?_, ?_⟩, fun p hp ↦ ?_⟩
  · simp [(X n).card_ι]
  · intro t ht
    obtain ⟨i, -, rfl⟩ := Finset.mem_map.mp ht
    exact ((X n).node i).2
  -- every admissible `p` evaluates like the audited `fundamental`
  have hfund : ∀ n (i : (X n).ι) (x : ℝ), (p n (e n i)).eval x = fundamental (X n) i x := by
    intro n i x
    have hi : e n i ∈ Finset.univ.map (e n) := Finset.mem_map_of_mem _ (Finset.mem_univ i)
    obtain ⟨hdeg, hval⟩ := hp n (e n i) hi
    rw [eval_eq_lagrange_sum (e n) _ (fun j ↦ if j = i then 1 else 0) hdeg
      (fun j ↦ by
        rw [hval _ (Finset.mem_map_of_mem _ (Finset.mem_univ j))]
        simp [(e n).injective.eq_iff])]
    simp only [ite_mul, one_mul, zero_mul, Finset.sum_ite_eq', Finset.mem_univ, if_true]
    rfl
  have hleb : ∀ n (x : ℝ), ∑ i ∈ Finset.univ.map (e n), |(p n i).eval x| =
      lebesgue (X n) x := by
    intro n x
    rw [Finset.sum_map]
    simp only [hfund]
    rfl
  refine ⟨fun x hx A N ↦ ?_, fun f hf ↦ ?_⟩
  · obtain ⟨n, hn, h⟩ := hunb ⟨x, hx⟩ A N
    exact ⟨n, hn, by simpa [hleb] using h⟩
  · let g : C(Erdos671.Interval, ℝ) :=
      ⟨fun t ↦ f t, hf.comp_continuous continuous_subtype_val (fun t ↦ t.2)⟩
    obtain ⟨x, hx, -⟩ := hconv g
    refine ⟨x, x.2, fun L hL ↦ ?_⟩
    have hLx : ∀ n, (L n).eval (x : ℝ) = interpolant (X n) g x := by
      intro n
      obtain ⟨hdeg, hval⟩ := hL n
      rw [eval_eq_lagrange_sum (e n) _ (fun j ↦ f (e n j)) hdeg
        (fun j ↦ hval _ (Finset.mem_map_of_mem _ (Finset.mem_univ j)))]
      rfl
    simp only [hLx]
    exact hx

/-- The first question follows from the second, since the Lebesgue functions are unbounded
everywhere. -/
theorem statementOne_of_statement (h : Statement) : StatementOne := by
  obtain ⟨a, ha, hrest⟩ := h
  refine ⟨a, ha, fun p hp f hf ↦ ?_⟩
  obtain ⟨hunb, hconv⟩ := hrest p hp
  obtain ⟨x, hx, hL⟩ := hconv f hf
  exact ⟨x, hx, hunb x hx, hL⟩

theorem erdos_671_audit : Statement ∧ StatementOne :=
  ⟨statement_of_erdos_671, statementOne_of_statement statement_of_erdos_671⟩

#print axioms erdos_671_audit

end Erdos671Audit
