module

/-
Bridge from the Palomar package for Erdős #836 to the Formal Conjectures statement.

The definitions in `FCCopy` are copied verbatim from google-deepmind/formal-conjectures,
`FormalConjecturesForMathlib/Combinatorics/Hypergraph/Finite.lean` at commit 3bc39c3
(15 Dec 2026), keeping its `[DecidableEq V]` section variable. The theorem
`FCCopy.Erdos836.erdos_836.parts.ii` is the statement of `FormalConjectures/ErdosProblems/836.lean`
at the same commit, copied verbatim (only the `sorry` is replaced).
-/

public import Mathlib
public import Solution

@[expose] public section

namespace FCCopy

namespace Finset

variable {V : Type*} [DecidableEq V]

/-- Every edge has exactly `r` vertices. -/
def IsUniform (H : Finset (Finset V)) (r : ℕ) : Prop := ∀ e ∈ H, e.card = r

/-- A weak proper coloring has no monochromatic edge. -/
def IsProperHypergraphColoring (H : Finset (Finset V)) {C : Type*} (c : V → C) : Prop :=
  ∀ e ∈ H, ∃ x ∈ e, ∃ y ∈ e, c x ≠ c y

/-- The edge family admits a weak proper coloring with `k` colors. -/
def HypergraphColorable (H : Finset (Finset V)) (k : ℕ) : Prop :=
  ∃ c : V → Fin k, IsProperHypergraphColoring H c

/-- The weak chromatic number is exactly `k`. -/
def HasHypergraphChromaticNumber (H : Finset (Finset V)) (k : ℕ) : Prop :=
  HypergraphColorable H k ∧ ∀ j < k, ¬ HypergraphColorable H j

end Finset

namespace Erdos836

open FCCopy.Finset

/-- Formal Conjectures `erdos_836.parts.ii`, verbatim apart from writing the dot-notation
predicates `H.IsUniform r`, `H.HasHypergraphChromaticNumber 3` as applications of the copies
above (dot notation would resolve to the package's own `Finset.*` copies otherwise). -/
theorem erdos_836.parts.ii :
    ∃ c : ℝ, 0 < c ∧ ∀ r : ℕ, 2 ≤ r →
    ∀ (n : ℕ) (H : _root_.Finset (_root_.Finset (Fin n))),
      IsUniform H r → HasHypergraphChromaticNumber H 3 → (H : Set (_root_.Finset (Fin n))).Intersecting →
        ∃ e ∈ H, ∃ f ∈ H, e ≠ f ∧ c * r ≤ ((e ∩ f).card : ℝ) :=
  Erdos836.Palomar.erdos_836.parts.ii.mp trivial

end Erdos836

end FCCopy

#print axioms FCCopy.Erdos836.erdos_836.parts.ii
