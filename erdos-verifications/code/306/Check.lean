/- Independent statement check (CTG audit, 15 Dec 2026). Not part of the author's development. -/
import Erdos306
open ArithmeticFunction
open scoped ArithmeticFunction.omega ArithmeticFunction.Omega

/-- Our own wording of Erdős #306: a/b with b > 0 squarefree, a > 0, is a sum of reciprocals of a
strictly increasing finite list of products of two distinct primes. Stated with naturals a, b
(not via `q.den`) so it does not rely on reduced-denominator bookkeeping. -/
theorem ctg_erdos306 (a b : ℕ) (ha : 0 < a) (hb : 0 < b) (hsq : Squarefree b) :
    ∃ l : List ℕ, l.Pairwise (· < ·) ∧
      (∀ n ∈ l, ∃ p r : ℕ, p.Prime ∧ r.Prime ∧ p ≠ r ∧ n = p * r) ∧
      (l.map (fun n : ℕ => (1 : ℚ) / n)).sum = (a : ℚ) / b := by
  have hq : (0 : ℚ) < (a : ℚ) / b := by positivity
  have hden : Squarefree ((a : ℚ) / b).den := by
    apply Squarefree.squarefree_of_dvd _ hsq
    have h := Rat.den_dvd (a : ℤ) (b : ℤ)
    have e : ((a : ℚ) / b) = Rat.divInt a b := by rw [Rat.divInt_eq_div]; push_cast; rfl
    rw [e]; exact Int.natCast_dvd_natCast.mp h
  obtain ⟨F, hF, hsum⟩ := Erdos306.erdos_306 _ hq hden
  refine ⟨F.sort (· ≤ ·), ?_, fun n hn => hF n ((Finset.mem_sort _).1 hn), ?_⟩
  · exact (Finset.sortedLT_sort F).pairwise
  · rw [← hsum, Finset.sum, ← Finset.sort_eq F (· ≤ ·), Multiset.map_coe, Multiset.sum_coe]

/-- The current Formal Conjectures statement (FormalConjectures/ErdosProblems/306.lean on main,
fetched 15 Dec 2026), copied verbatim, closed by the author's theorem. -/
theorem ctg_fc306 : ∀ (q : ℚ), 0 < q → Squarefree q.den →
    ∃ k : ℕ, ∃ (n : Fin (k + 1) → ℕ), n 0 = 1 ∧ StrictMono n ∧
    (∀ i ∈ Finset.Icc 1 (Fin.last k), ω (n i) = 2 ∧ Ω (n i) = 2) ∧
    q = ∑ i ∈ Finset.Icc 1 (Fin.last k), (1 : ℚ) / (n i) :=
  Erdos306.erdos_306_formal_conjectures

#print axioms ctg_erdos306
#print axioms ctg_fc306
#print axioms Erdos306.erdos_306
