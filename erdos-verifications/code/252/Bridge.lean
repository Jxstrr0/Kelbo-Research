import Erdos252.Solution

/-! Independent restatement (this audit, not the author's): for every `k ≥ 1`, the actual
limit of the series `∑_{n ≥ 1} (∑_{d ∣ n} d^k) / n!`, stated with `HasSum` so that no
`tsum` junk value is involved, is irrational. Also `k = 0`. -/

open scoped Nat

theorem bridge_erdos_252 (k : ℕ) (x : ℝ)
    (hx : HasSum (fun n : ℕ => ((∑ d ∈ (n + 1).divisors, d ^ k : ℕ) : ℝ) / ((n + 1)! : ℝ)) x) :
    Irrational x := by
  have hs : Summable (fun n : ℕ => (ArithmeticFunction.sigma k n : ℝ) / (n ! : ℝ)) :=
    Erdos252.summable_sigma_factorial k
  have h0 : (ArithmeticFunction.sigma k 0 : ℝ) / ((0 : ℕ)! : ℝ) = 0 := by simp
  have hfull : HasSum (fun n : ℕ => (ArithmeticFunction.sigma k n : ℝ) / (n ! : ℝ)) x := by
    rw [← hasSum_nat_add_iff' 1]
    simpa [Finset.sum_range_one, h0, ArithmeticFunction.sigma_apply] using hx
  rw [← hfull.tsum_eq]
  exact Erdos252.erdos_252 k

#print axioms bridge_erdos_252
