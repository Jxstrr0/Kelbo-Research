import Conjectures.Erdos609ShortOddCycles

/-! Bridge written for our check. It restates the claim twice, without `TopEdgeLabeling`:
1. with the definitions of Formal Conjectures `ErdosProblems/609.lean` at commit 2b49a08 (copied);
2. in bare terms: an injective closed sequence of vertices of odd length. -/

namespace Erdos609Bridge

/-- copied from Formal Conjectures -/
def monochromaticGraph {V : Type*} {n : ℕ} (c : Sym2 V → Fin n) (i : Fin n) : SimpleGraph V :=
  SimpleGraph.fromRel (fun u v ↦ c s(u, v) = i)

/-- copied from Formal Conjectures (`Circumference.lean`) -/
def cycleLengths {α : Type*} (G : SimpleGraph α) : Set ℕ :=
  {m | ∃ (a : α) (w : G.Walk a a), w.IsCycle ∧ w.length = m}

/-- copied from Formal Conjectures (`Circumference.lean`) -/
def oddCycleLengths {α : Type*} (G : SimpleGraph α) : Set ℕ :=
  {m ∈ cycleLengths G | Odd m}

def MonochromaticHasOddCycleLe (n : ℕ) (m : ℕ) (c : Sym2 (Fin (2 ^ n + 1)) → Fin n) : Prop :=
  ∃ (i : Fin n) (l : ℕ), l ∈ oddCycleLengths (monochromaticGraph c i) ∧ l ≤ m

noncomputable def f (n : ℕ) : ℕ :=
  sInf {m : ℕ | ∀ (c : Sym2 (Fin (2 ^ n + 1)) → Fin n), MonochromaticHasOddCycleLe n m c}

/-- `c` restricted to the edges of the complete graph, as a Mathlib edge labelling. -/
def lab {V : Type*} {n : ℕ} (c : Sym2 V → Fin n) : SimpleGraph.TopEdgeLabeling V (Fin n) :=
  fun e => c e.1

theorem forced (k : ℕ) (hk : 1 ≤ k) (c : Sym2 (Fin (2 ^ k + 1)) → Fin k) :
    MonochromaticHasOddCycleLe k (16384 * k ^ 2) c := by
  obtain ⟨i, v, w, hw, ho, hl⟩ := Erdos609ShortOddCycles.erdos609_short_odd_cycle
    (V := Fin (2 ^ k + 1)) k hk (by simp) (lab c)
  have hG : (lab c).labelGraph i = monochromaticGraph c i := by
    ext x y
    rw [SimpleGraph.EdgeLabeling.labelGraph_adj]
    simp only [monochromaticGraph, SimpleGraph.fromRel_adj, SimpleGraph.top_adj, lab]
    constructor
    · rintro ⟨h, h'⟩; exact ⟨h, Or.inl h'⟩
    · rintro ⟨h, h' | h'⟩
      · exact ⟨h, h'⟩
      · exact ⟨h, by rw [Sym2.eq_swap]; exact h'⟩
  exact ⟨i, w.length, hG ▸ ⟨⟨v, w, hw, rfl⟩, ho⟩, hl⟩

/-- Formal Conjectures' `f` satisfies the claimed bound. -/
theorem f_le (k : ℕ) (hk : 1 ≤ k) : f k ≤ 16384 * k ^ 2 :=
  Nat.sInf_le fun c => forced k hk c

/-- `f k` is attained (the infimum is over a nonempty set), so `f_le` is not a junk value. -/
theorem f_spec (k : ℕ) (hk : 1 ≤ k) (c : Sym2 (Fin (2 ^ k + 1)) → Fin k) :
    MonochromaticHasOddCycleLe k (f k) c :=
  Nat.sInf_mem (s := {m : ℕ | ∀ c : Sym2 (Fin (2 ^ k + 1)) → Fin k,
    MonochromaticHasOddCycleLe k m c}) ⟨_, fun c => forced k hk c⟩ c

/-- Bare statement: distinct vertices `x 0, …, x (l-1)`, `l ≥ 3` odd, consecutive pairs
(cyclically) all of colour `i`. -/
theorem bare (k : ℕ) (hk : 1 ≤ k) (c : Sym2 (Fin (2 ^ k + 1)) → Fin k) :
    ∃ (i : Fin k) (l : ℕ) (x : ℕ → Fin (2 ^ k + 1)),
      3 ≤ l ∧ Odd l ∧ l ≤ 16384 * k ^ 2 ∧ Set.InjOn x (Set.Iio l) ∧ x l = x 0 ∧
      ∀ j < l, x j ≠ x (j + 1) ∧ c s(x j, x (j + 1)) = i := by
  obtain ⟨i, l, ⟨⟨v, w, hw, rfl⟩, ho⟩, hl⟩ := forced k hk c
  refine ⟨i, w.length, w.getVert, hw.three_le_length, ho, hl, ?_, by simp, ?_⟩
  · intro a ha b hb hab
    have ha' : a ≤ w.length - 1 := by have := Set.mem_Iio.mp ha; omega
    have hb' : b ≤ w.length - 1 := by have := Set.mem_Iio.mp hb; omega
    exact hw.getVert_injOn' ha' hb' hab
  · intro j hj
    have := w.adj_getVert_succ hj
    simp only [monochromaticGraph, SimpleGraph.fromRel_adj] at this
    refine ⟨this.1, ?_⟩
    rcases this.2 with h | h
    · exact h
    · rw [Sym2.eq_swap]; exact h

end Erdos609Bridge

#print axioms Erdos609ShortOddCycles.erdos609_short_odd_cycle
#print axioms Erdos609ShortOddCycles.exists_short_odd_cycle_of_cover
#print axioms Erdos609Bridge.f_le
#print axioms Erdos609Bridge.f_spec
#print axioms Erdos609Bridge.bare
