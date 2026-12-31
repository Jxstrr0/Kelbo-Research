import Conjectures.Erdos917Critical
import Mathlib.Analysis.Asymptotics.AsymptoticEquivalent

/-! Our own bridge: restate the claim in independent definitions, and in the definitions of
Formal Conjectures (copied from commit 2b49a08), and derive both from Davis's theorems. -/

open Filter Asymptotics

/-! ## A. Erdős 1969, p. 28: critical means that deleting any edge lowers the chromatic number -/
namespace Bridge

def EdgeCrit {V : Type} (G : SimpleGraph V) (k : ℕ) : Prop :=
  G.chromaticNumber = k ∧ ∀ e ∈ G.edgeSet, (G.deleteEdges {e}).chromaticNumber < k

noncomputable def F (k n : ℕ) : ℕ :=
  sSup {m : ℕ | ∃ G : SimpleGraph (Fin n), EdgeCrit G k ∧ G.edgeSet.ncard = m}

theorem edgeCrit_of {V : Type} {G : SimpleGraph V} {q : ℕ} (h : Erdos917.Critical G q) :
    EdgeCrit G (q+1) := by
  refine ⟨by rw [h.1]; norm_cast, fun e he => ?_⟩
  have hlt : G.deleteEdges {e} < G := by
    refine lt_of_le_of_ne (G.deleteEdges_le _) fun hh => ?_
    have : e ∈ (G.deleteEdges {e}).edgeSet := by rw [hh]; exact he
    simp [SimpleGraph.edgeSet_deleteEdges] at this
  have hc : (G.deleteEdges {e}).chromaticNumber ≤ (q : ℕ∞) :=
    SimpleGraph.chromaticNumber_le_iff_colorable.mpr (h.2 _ hlt)
  exact hc.trans_lt (by exact_mod_cast Nat.lt_succ_self q)

theorem le_F {k n : ℕ} {G : SimpleGraph (Fin n)} (h : EdgeCrit G k) : G.edgeSet.ncard ≤ F k n := by
  refine le_csSup ⟨Nat.card (Sym2 (Fin n)), ?_⟩ ⟨G, h, rfl⟩
  rintro m ⟨H, -, rfl⟩
  exact Set.ncard_le_card _

/-- The English theorem for every fixed `k ≥ 7`. -/
theorem lower (k : ℕ) (hk : 7 ≤ k) : ∃ C : ℝ, ∀ᶠ n : ℕ in atTop,
    ((k:ℝ)-5)/(2*((k:ℝ)-4)) * (n:ℝ)^2 - C * ((n:ℝ) * Real.sqrt n) ≤ (F k n : ℝ) := by
  obtain ⟨t, rfl⟩ : ∃ t, k = t+4 := ⟨k-4, by omega⟩
  have ht : 3 ≤ t := by omega
  refine ⟨Erdos917.errorConst t, ?_⟩
  filter_upwards [eventually_ge_atTop (Erdos917.order t 1)] with n hn
  obtain ⟨G, hG, he⟩ := Erdos917.exists_dense ht hn
  have h1 : (G.edgeSet.ncard : ℝ) ≤ F (t+4) n := by exact_mod_cast le_F (edgeCrit_of hG)
  have h2 : (((t+4:ℕ):ℝ)-5)/(2*(((t+4:ℕ):ℝ)-4)) = Erdos917.coefficient t := by
    unfold Erdos917.coefficient; push_cast; ring_nf
  rw [h2]
  calc _ = Erdos917.coefficient t * (n:ℝ)^2 - Erdos917.errorConst t * n * Real.sqrt n := by ring
    _ ≤ _ := he
    _ ≤ _ := h1

end Bridge

/-! ## B. Formal Conjectures: every proper subgraph has smaller chromatic number -/
namespace SimpleGraph
variable {V : Type*} (G : SimpleGraph V)
def IsCriticalEdges (edges : Set (Sym2 V)) : Prop :=
  (G.deleteEdges edges).chromaticNumber < G.chromaticNumber
def IsCriticalEdge (e : Sym2 V) : Prop := G.IsCriticalEdges ({e} : Set (Sym2 V))
variable {G} in
def Subgraph.IsCriticalVerts (verts : Set V) (G' : G.Subgraph) : Prop :=
  (G'.deleteVerts verts).coe.chromaticNumber < G'.coe.chromaticNumber
variable {G} in
def Subgraph.IsCriticalVertex (v : V) (G' : G.Subgraph) : Prop := G'.IsCriticalVerts {v}
def IsCritical (k : ℕ) : Prop := G.chromaticNumber = k ∧ ∀ v, (⊤ : G.Subgraph).IsCriticalVertex v
end SimpleGraph

namespace FC
def IsKCritical {V : Type*} (G : SimpleGraph V) (k : ℕ) : Prop :=
  G.IsCritical k ∧ ∀ e ∈ G.edgeSet, G.IsCriticalEdge e
noncomputable def f (k n : ℕ) : ℕ :=
  sSup {m : ℕ | ∃ G : SimpleGraph (Fin n), IsKCritical G k ∧ G.edgeSet.ncard = m}
noncomputable def conjecturedValue (k n : ℕ) : ℝ :=
  1 / 2 * (1 - 1 / ((k / 3 : ℕ) : ℝ)) * (n : ℝ) ^ 2

open SimpleGraph

theorem strong_iso {V W : Type} {G : SimpleGraph V} {H : SimpleGraph W} (φ : H ≃g G) {q : ℕ}
    (h : Erdos917.Strong G q) : Erdos917.Strong H q := by
  have hc := chromaticNumber_eq_iff_colorable_not_colorable.mp h.1
  refine ⟨chromaticNumber_eq_iff_colorable_not_colorable.mpr
    ⟨hc.1.of_hom φ.toHom, fun hq => hc.2 (hq.of_hom φ.symm.toHom)⟩, fun K hK => ?_⟩
  let L : G.Subgraph := K.map φ.toHom
  have hL : L < ⊤ := by
    refine lt_top_iff_ne_top.mpr fun he => hK.ne ?_
    have hv : ∀ x, x ∈ K.verts := fun x => by
      have : φ x ∈ L.verts := he ▸ Set.mem_univ _
      obtain ⟨y, hy, hxy⟩ := this
      exact φ.injective hxy ▸ hy
    refine Subgraph.ext (Set.eq_univ_of_forall hv) ?_
    ext x y
    refine ⟨fun h => K.adj_sub h, fun hxy => ?_⟩
    have ha : L.Adj (φ x) (φ y) := by
      rw [he]; exact φ.map_adj_iff.mpr hxy
    obtain ⟨a, b, hab, h1, h2⟩ := ha
    have h1' : a = x := φ.injective h1
    have h2' : b = y := φ.injective h2
    subst h1' h2'
    exact hab
  refine (h.2 L hL).of_hom ⟨fun x => ⟨φ x, ⟨x, x.2, rfl⟩⟩, ?_⟩
  intro x y hxy
  exact ⟨x, y, hxy, rfl, rfl⟩

theorem isKCritical_of_strong {V : Type} {G : SimpleGraph V} {q : ℕ}
    (h : Erdos917.Strong G q) : IsKCritical G (q+1) := by
  have hq : ((q+1 : ℕ) : ℕ∞) = (q : ℕ∞) + 1 := by norm_cast
  have key : ∀ {W : Type} {H : SimpleGraph W}, H.Colorable q → H.chromaticNumber < (q:ℕ∞)+1 :=
    fun hc => (chromaticNumber_le_iff_colorable.mpr hc).trans_lt
      (by exact_mod_cast Nat.lt_succ_self q)
  have htop : (⊤ : G.Subgraph).coe.chromaticNumber = (q:ℕ∞)+1 := by
    rw [← h.1]
    exact le_antisymm (chromaticNumber_mono_of_hom Subgraph.topIso.toHom)
      (chromaticNumber_mono_of_hom Subgraph.topIso.symm.toHom)
  refine ⟨⟨by rw [h.1, hq], fun v => ?_⟩, fun e he => ?_⟩
  · unfold Subgraph.IsCriticalVertex Subgraph.IsCriticalVerts
    rw [htop]
    refine key (h.2 _ (lt_top_iff_ne_top.mpr fun hh => ?_))
    have : v ∈ ((⊤ : G.Subgraph).deleteVerts {v}).verts := by rw [hh]; exact Set.mem_univ _
    simp at this
  · unfold IsCriticalEdge IsCriticalEdges
    rw [h.1]
    let K : G.Subgraph := (⊤ : G.Subgraph).deleteEdges {e}
    have hK : K < ⊤ := by
      refine lt_top_iff_ne_top.mpr fun hh => ?_
      have : e ∈ K.edgeSet := by rw [hh]; simpa using he
      revert this
      induction e with
      | _ a b => simp [K, Subgraph.mem_edgeSet, Subgraph.deleteEdges_adj]
    refine key ((h.2 K hK).of_hom ⟨fun x => ⟨x, Set.mem_univ _⟩, ?_⟩)
    intro x y hxy
    have hxy' := SimpleGraph.deleteEdges_adj.mp hxy
    simp only [Subgraph.coe_adj, K, Subgraph.deleteEdges_adj, Subgraph.top_adj]
    exact hxy'

theorem le_f {k n : ℕ} {G : SimpleGraph (Fin n)} (h : IsKCritical G k) :
    G.edgeSet.ncard ≤ f k n := by
  refine le_csSup ⟨Nat.card (Sym2 (Fin n)), ?_⟩ ⟨G, h, rfl⟩
  rintro m ⟨H, -, rfl⟩
  exact Set.ncard_le_card _

theorem le_f_of_realized {q n e : ℕ} (h : Erdos917.Realized q n e) : e ≤ f (q+1) n := by
  obtain ⟨β, _, G, hs, hn, he⟩ := h
  let g : Fin n ≃ β := (Finite.equivFinOfCardEq hn).symm
  let φ : G.comap g ≃g G := Iso.comap g G
  have h1 := le_f (isKCritical_of_strong (strong_iso φ hs))
  have h2 : (G.comap g).edgeSet.ncard = G.edgeSet.ncard := Set.ncard_congr' φ.mapEdgeSet
  omega

/-- Formal Conjectures' formula fails at nine colours. -/
theorem nine : ¬ (fun n : ℕ ↦ (f 9 n : ℝ)) ~[atTop] conjecturedValue 9 := by
  intro h
  obtain ⟨n, e, hr, hn, hl⟩ := Erdos917.critical_sequence (t := 5) (by decide)
  have hne : ∀ᶠ m : ℕ in atTop, conjecturedValue 9 m ≠ 0 := by
    filter_upwards [eventually_gt_atTop 0] with m hm
    have : (0:ℝ) < m := by exact_mod_cast hm
    unfold conjecturedValue; norm_num; positivity
  have h1 := ((isEquivalent_iff_tendsto_one hne).mp h).comp hn
  have h2 : Tendsto (fun m => (e m : ℝ)/(n m : ℝ)^2 * 3) atTop (nhds (2/5*3)) := by
    have := hl.mul_const 3
    rwa [show Erdos917.coefficient 5 = 2/5 by norm_num [Erdos917.coefficient]] at this
  have h3 : ∀ᶠ m in atTop, (e m : ℝ)/(n m : ℝ)^2 * 3 ≤
      ((fun n : ℕ ↦ (f 9 n : ℝ)) / conjecturedValue 9 ∘ fun m => m) (n m) := by
    filter_upwards [eventually_gt_atTop 0, hn.eventually (eventually_gt_atTop 0)] with m hm hp
    have hp' : (0:ℝ) < n m := by exact_mod_cast hp
    have hf : (e m : ℝ) ≤ f 9 (n m) := by exact_mod_cast le_f_of_realized (hr m hm)
    simp only [Function.comp, Pi.div_apply, conjecturedValue]
    rw [show (1:ℝ) / 2 * (1 - 1 / ((9 / 3 : ℕ) : ℝ)) * (n m : ℝ)^2 = (n m : ℝ)^2/3 by
      norm_num; ring]
    rw [div_div_eq_mul_div, div_mul_eq_mul_div]
    gcongr
  have := le_of_tendsto_of_tendsto h2 h1 h3
  norm_num at this

/-- Hence the statement `erdos_917.variants.three_dvd` is false. -/
theorem not_three_dvd :
    ¬ ∀ k : ℕ, 6 ≤ k → 3 ∣ k → (fun n : ℕ ↦ (f k n : ℝ)) ~[atTop] conjecturedValue k :=
  fun h => nine (h 9 (by decide) (by decide))
end FC

#print axioms Bridge.lower
#print axioms FC.nine
#print axioms FC.not_three_dvd
