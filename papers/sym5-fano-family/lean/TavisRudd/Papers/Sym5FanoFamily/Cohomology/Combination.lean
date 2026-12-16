import TavisRudd.Papers.Sym5FanoFamily.Cohomology.ContinuousDivision
import TavisRudd.Papers.Sym5FanoFamily.Arithmetic.Multiplier

/-!
# Integral combinations on a subgroup

Coordinates are taken in the original integral basis. A class with
coordinates α,β is represented by the corresponding combination in
the rational module. An integral representative may differ from that
combination by an arbitrary rational coboundary.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.Combination

open groupCohomology Denominators

variable {p : ℕ} [Fact p.Prime] {G : Type} [Group G]
  {T : Rep ℤ_[p] G} {V : Rep ℚ_[p] G}

/-- The rational cocycle in the original basis after restriction. -/
noncomputable def rational (H : Subgroup G) (j : T →+ V)
    (hj : ∀ g x, j (T.ρ g x) = V.ρ g (j x))
    (b c : cocycles₁ T) (α β : ℚ_[p]) : cocycles₁ (Rep.res H.subtype V) :=
  α • includeValues H j hj (restrict H b) + β • includeValues H j hj (restrict H c)

/-- Integrality of a rational linear combination, tested in ordinary H¹. -/
def Integral (H : Subgroup G) (j : T →+ V)
    (hj : ∀ g x, j (T.ρ g x) = V.ρ g (j x))
    (b c : cocycles₁ T) (α β : ℚ_[p]) : Prop :=
  ∃ u : cocycles₁ (Rep.res H.subtype T),
    H1π (Rep.res H.subtype V) (rational H j hj b c α β) =
      H1π (Rep.res H.subtype V) (includeValues H j hj u)

/-- Coboundaries vanish on any element acting trivially on the lattice,
so the value of the rational combination there belongs to the lattice. -/
theorem value_mem {H : Subgroup G} {j : T →+ V}
    {hj : ∀ g x, j (T.ρ g x) = V.ρ g (j x)}
    (hspan : ∀ w : V, ∃ m : ℕ, ∃ x : T, (p : ℚ_[p]) ^ m • w = j x)
    {b c : cocycles₁ T} {α β : ℚ_[p]} (h : Integral H j hj b c α β)
    {g : G} (hg : g ∈ H) (hfix : ∀ x : T, T.ρ g x = x) :
    α • j (b g) + β • j (c g) ∈ j.range := by
  obtain ⟨u, hu⟩ := h
  obtain ⟨w, hw⟩ := (H1π_eq_iff _ _).mp hu
  have he := congrFun hw (⟨g, hg⟩ : H)
  change V.ρ g w - w = α • j (b g) + β • j (c g) - j (u ⟨g, hg⟩) at he
  rw [fixed_fraction j hj hspan hfix, sub_self] at he
  exact ⟨u ⟨g, hg⟩, (sub_eq_zero.mp he.symm).symm⟩

/-- The elementary-divisor lattice in coordinates of the original basis. -/
def InLattice (a d : ℕ) (α β : ℚ_[p]) : Prop :=
  ‖α * (p : ℚ_[p]) ^ a‖ ≤ 1 ∧ ‖β * (p : ℚ_[p]) ^ d‖ ≤ 1

/-- Test the two coordinates separately on the intersection of the
stabilizer and the full linear kernel. -/
theorem necessary [Module.Free ℤ_[p] T] [Module.Finite ℤ_[p] T]
    {n : ℕ} (hr : Module.finrank ℤ_[p] T = n + 1)
    (C : Subgroup G) (hC : ∀ g ∈ C, ∀ x : T, T.ρ g x = x)
    {j : T →+ V} {hj : ∀ g x, j (T.ρ g x) = V.ρ g (j x)}
    (hinj : Function.Injective j)
    (hlin : ∀ (r : ℤ_[p]) (x : T), j (r • x) = (r : ℚ_[p]) • j x)
    (hspan : ∀ w : V, ∃ m : ℕ, ∃ x : T, (p : ℚ_[p]) ^ m • w = j x)
    {b c : cocycles₁ T} (hall : ∀ x y : T, ∃ g ∈ C, b g = x ∧ c g = y)
    {a d : ℕ} {α β : ℚ_[p]} (h : Integral (Stabilizer.pair b c a d) j hj b c α β) :
    InLattice a d α β := by
  have test (x y : T) :
      (α * (p : ℚ_[p]) ^ a) • j x + (β * (p : ℚ_[p]) ^ d) • j y ∈ j.range := by
    obtain ⟨g, hg, hb, hc⟩ := hall ((p : ℤ_[p]) ^ a • x) ((p : ℤ_[p]) ^ d • y)
    have hmem : g ∈ Stabilizer.pair b c a d :=
      ⟨(Stabilizer.zero_iff a (b g)).mpr ⟨x, hb.symm⟩,
       (Stabilizer.zero_iff d (c g)).mpr ⟨y, hc.symm⟩⟩
    have hv := value_mem hspan h hmem (hC g hg)
    rw [hb, hc, hlin, hlin, PadicInt.coe_pow, PadicInt.coe_pow, PadicInt.coe_natCast,
      ← mul_smul, ← mul_smul] at hv
    exact hv
  constructor
  · apply Multiplier.norm_le_one hr j hinj hlin
    intro x
    simpa only [map_zero, smul_zero, add_zero] using test x 0
  · apply Multiplier.norm_le_one hr j hinj hlin
    intro y
    simpa only [map_zero, smul_zero, zero_add] using test 0 y

end TavisRudd.Papers.Sym5FanoFamily.Combination
