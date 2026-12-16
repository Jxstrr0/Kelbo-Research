import Erdos1016

/-!
Our own spelling of Erdős #1016 (written for this check, independent of the repository's
`Problem1016.MainTheorem`), proved from the repository's `Erdos1016.mainTheorem`.

h(n) = least k such that some simple graph on n labelled vertices with n + k edges contains a
cycle of every length 3, 4, ..., n. Cycles are Mathlib's `SimpleGraph.Walk.IsCycle`.
log* n = least j with n ≤ 2^2^…^2 (j twos; the empty tower is 1).
Claim: h(n) = log₂ n + log* n + O(1), two-sided, for n ≥ 3.
-/

namespace Bridge1016

/-- Tower of twos with bottom 1. -/
def tower : ℕ → ℕ
  | 0 => 1
  | j + 1 => 2 ^ tower j

theorem exists_tower_ge (n : ℕ) : ∃ j, n ≤ tower j := by
  refine ⟨n, ?_⟩
  induction n with
  | zero => simp [tower]
  | succ n ih =>
      show n + 1 ≤ 2 ^ tower n
      exact (Nat.succ_le_succ ih).trans (Nat.lt_two_pow_self).succ_le

noncomputable def logStar (n : ℕ) : ℕ := Nat.find (exists_tower_ge n)

/-- The graph has a cycle of each length from 3 to n. -/
def Pancyclic {n : ℕ} (G : SimpleGraph (Fin n)) : Prop :=
  ∀ ℓ : ℕ, 3 ≤ ℓ → ℓ ≤ n → ∃ v : Fin n, ∃ p : G.Walk v v, p.IsCycle ∧ p.length = ℓ

/-- Minimal excess of a pancyclic graph on n vertices over n edges. -/
noncomputable def hh (n : ℕ) : ℕ :=
  sInf {k : ℕ | ∃ G : SimpleGraph (Fin n), Pancyclic G ∧ Nat.card G.edgeSet - n = k}

theorem tower_eq : tower = Erdos1016.Extremal.expTower := by
  funext j; induction j with
  | zero => rfl
  | succ j ih => simp [tower, Erdos1016.Extremal.expTower, ih]

theorem logStar_eq (n : ℕ) : logStar n = Erdos1016.Extremal.logStar n := by
  unfold logStar Erdos1016.Extremal.logStar
  have : (fun j => n ≤ tower j) = (fun j => n ≤ Erdos1016.Extremal.expTower j) := by
    rw [tower_eq]
  congr 1

theorem excess_eq {n : ℕ} (G : SimpleGraph (Fin n)) :
    Erdos1016.Problem1016.excess n G = Nat.card G.edgeSet - n := by
  unfold Erdos1016.Problem1016.excess
  rw [@Nat.card_eq_fintype_card _ (Fintype.ofFinite _)]

theorem hh_eq (n : ℕ) : hh n = Erdos1016.Problem1016.h n := by
  unfold hh Erdos1016.Problem1016.h Erdos1016.Problem1016.candidateExcesses
  congr 1
  ext k
  simp only [Set.mem_setOf_eq, Pancyclic, Erdos1016.Problem1016.IsPancyclic,
    Erdos1016.Problem1016.HasCycleLength, Fintype.card_fin, excess_eq]

theorem erdos_1016 :
    ∃ A B : ℝ, ∀ n : ℕ, 3 ≤ n →
      Real.logb 2 n + logStar n - A ≤ hh n ∧ (hh n : ℝ) ≤ Real.logb 2 n + logStar n + B := by
  obtain ⟨A, B, h⟩ := Erdos1016.mainTheorem
  exact ⟨A, B, fun n hn => by simpa [hh_eq, logStar_eq] using h n hn⟩

end Bridge1016

#print axioms Bridge1016.erdos_1016
