import TavisRudd.Papers.Sym5FanoFamily.Cohomology.Combination

/-!
# Continuous witnesses for the elementary-divisor lattice

The stabilizer admits pointwise division of b and c. A combination in
the prescribed lattice is a p-adic integer combination of those two
continuous integral cocycles.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.Witness

open groupCohomology Denominators Combination

variable {p : ℕ} [Fact p.Prime] {G : Type} [Group G] [TopologicalSpace G]
  {T : Rep ℤ_[p] G} [TopologicalSpace T] {V : Rep ℚ_[p] G}

/-- The rational combination itself is the image of a continuous
integral cocycle, without any change of representative. -/
def Pointwise (H : Subgroup G) (j : T →+ V)
    (hj : ∀ g x, j (T.ρ g x) = V.ρ g (j x))
    (b c : cocycles₁ T) (α β : ℚ_[p]) : Prop :=
  ∃ u : cocycles₁ (Rep.res H.subtype T), Continuous (fun g : H => (u g : T)) ∧
    rational H j hj b c α β = includeValues H j hj u

/-- Forget continuity and pass from cocycles to rational cohomology. -/
theorem integral {H : Subgroup G} {j : T →+ V}
    {hj : ∀ g x, j (T.ρ g x) = V.ρ g (j x)}
    {b c : cocycles₁ T} {α β : ℚ_[p]} (h : Pointwise H j hj b c α β) :
    Integral H j hj b c α β := by
  obtain ⟨u, -, hu⟩ := h
  exact ⟨u, congrArg (H1π (Rep.res H.subtype V)) hu⟩

/-- Combine the two pointwise divisions with p-adic integer coefficients. -/
theorem sufficient [ContinuousSMul ℤ_[p] T] [ContinuousAdd T]
    (H : Subgroup G) (j : T →+ V) (hj : ∀ g x, j (T.ρ g x) = V.ρ g (j x))
    (hlin : ∀ (r : ℤ_[p]) (x : T), j (r • x) = (r : ℚ_[p]) • j x)
    (b c : cocycles₁ T) {a d : ℕ} (u v : cocycles₁ (Rep.res H.subtype T))
    (hu : Continuous (fun g : H => (u g : T))) (hv : Continuous (fun g : H => (v g : T)))
    (he : ∀ g : H, (p : ℤ_[p]) ^ a • (u g : T) = b g.val)
    (hf : ∀ g : H, (p : ℤ_[p]) ^ d • (v g : T) = c g.val)
    {α β : ℚ_[p]} (h : InLattice a d α β) : Pointwise H j hj b c α β := by
  let r : ℤ_[p] := ⟨α * (p : ℚ_[p]) ^ a, h.1⟩
  let s : ℤ_[p] := ⟨β * (p : ℚ_[p]) ^ d, h.2⟩
  refine ⟨r • u + s • v, ?_, ?_⟩
  · have hru : Continuous (fun g : H => r • (u g : T)) :=
      (continuous_const (y := r)).smul hu
    have hsv : Continuous (fun g : H => s • (v g : T)) :=
      (continuous_const (y := s)).smul hv
    exact hru.add hsv
  · apply Subtype.ext
    funext g
    change α • j (b g.val) + β • j (c g.val) = j (r • (u g : T) + s • (v g : T))
    rw [← he g, ← hf g, map_add, hlin, hlin, hlin, hlin,
      PadicInt.coe_pow, PadicInt.coe_pow, PadicInt.coe_natCast, ← mul_smul, ← mul_smul]

end TavisRudd.Papers.Sym5FanoFamily.Witness
