import Mathlib.RepresentationTheory.Homological.GroupCohomology.LowDegree
import Mathlib.RepresentationTheory.Rep.Res
import Mathlib.NumberTheory.Padics.PadicIntegers
import Mathlib.RingTheory.QuotSMulTop

/-!
# Dividing a class over a subgroup

Integrality means equality in rational first cohomology with the
image of an integral class. The coboundary witness lies in the entire
rational module. No bound on its denominator is required.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.Denominators

open groupCohomology
open scoped Pointwise

variable {p : ℕ} [Fact p.Prime] {G : Type} [Group G]
  {T : Rep ℤ_[p] G} {V : Rep ℚ_[p] G}

/-- Restrict an integral cocycle to the field subgroup. -/
noncomputable def restrict (H : Subgroup G) (b : cocycles₁ T) : cocycles₁ (Rep.res H.subtype T) :=
  ⟨fun h => b h.val, (mem_cocycles₁_iff _).mpr fun g h =>
    (mem_cocycles₁_iff b).mp b.property g.val h.val⟩

/-- Apply the equivariant lattice inclusion on the subgroup. -/
noncomputable def includeValues (H : Subgroup G) (i : T →+ V)
    (hi : ∀ g x, i (T.ρ g x) = V.ρ g (i x))
    (b : cocycles₁ (Rep.res H.subtype T)) : cocycles₁ (Rep.res H.subtype V) :=
  ⟨fun h => i (b h), (mem_cocycles₁_iff _).mpr fun g h => by
    change i (b (g * h)) = V.ρ g.val (i (b h)) + i (b g)
    rw [(mem_cocycles₁_iff b).mp b.property, map_add]
    exact congrArg (· + i (b g)) (hi g.val (b h))⟩

/-- The restriction divided by p^a lies in the image of integral
cohomology. Representatives may differ by a rational coboundary. -/
def IntegralOver (H : Subgroup G) (i : T →+ V)
    (hi : ∀ g x, i (T.ρ g x) = V.ρ g (i x)) (a : ℕ) (b : cocycles₁ T) : Prop :=
  ∃ d : cocycles₁ (Rep.res H.subtype T),
    H1π (Rep.res H.subtype V)
      (((p : ℚ_[p]) ^ a)⁻¹ • includeValues H i hi (restrict H b)) =
    H1π (Rep.res H.subtype V) (includeValues H i hi d)

/-- Reducing the rational coboundary modulo the lattice kills the
integral representative. The witness is unrestricted in V. -/
theorem mod_lattice {H : Subgroup G} {i : T →+ V}
    {hi : ∀ g x, i (T.ρ g x) = V.ρ g (i x)} {a : ℕ} {b : cocycles₁ T}
    (hb : IntegralOver H i hi a b) :
    ∃ w : V, ∀ g ∈ H,
      QuotientAddGroup.mk' i.range (((p : ℚ_[p]) ^ a)⁻¹ • i (b g)) =
      QuotientAddGroup.mk' i.range (V.ρ g w - w) := by
  obtain ⟨d, hd⟩ := hb
  obtain ⟨w, hw⟩ := (H1π_eq_iff _ _).mp hd
  refine ⟨w, fun g hg => ?_⟩
  have he := congrFun hw (⟨g, hg⟩ : H)
  change V.ρ g w - w = ((p : ℚ_[p]) ^ a)⁻¹ • i (b g) - i (d ⟨g, hg⟩) at he
  apply QuotientAddGroup.eq_iff_sub_mem.mpr
  exact ⟨d ⟨g, hg⟩, by rw [he, sub_sub_cancel]⟩

/-- Triviality on a lattice extends to every rational vector when
each vector can be brought into the lattice by a power of p. -/
theorem fixed_fraction (i : T →+ V) (hi : ∀ g x, i (T.ρ g x) = V.ρ g (i x))
    (hspan : ∀ w : V, ∃ m : ℕ, ∃ x : T, (p : ℚ_[p]) ^ m • w = i x)
    {g : G} (hg : ∀ x : T, T.ρ g x = x) (w : V) : V.ρ g w = w := by
  obtain ⟨m, x, hx⟩ := hspan w
  have hp : (p : ℚ_[p]) ≠ 0 := Nat.cast_ne_zero.mpr (Fact.out : p.Prime).ne_zero
  have h : (p : ℚ_[p]) ^ m • V.ρ g w = (p : ℚ_[p]) ^ m • w := by
    rw [← map_smul, hx, ← hi, hg]
  simpa only [inv_smul_smul₀ (pow_ne_zero m hp)] using
    congrArg (fun y : V => ((p : ℚ_[p]) ^ m)⁻¹ • y) h

/-- On the intersection with the full linear kernel the divided
class has zero value modulo the lattice, even if the rational
coboundary witness has denominator larger than p^a. -/
theorem zero_on_intersection {H : Subgroup G} {i : T →+ V}
    {hi : ∀ g x, i (T.ρ g x) = V.ρ g (i x)} {a : ℕ} {b : cocycles₁ T}
    (hinj : Function.Injective i)
    (hspan : ∀ w : V, ∃ m : ℕ, ∃ x : T, (p : ℚ_[p]) ^ m • w = i x)
    (hb : IntegralOver H i hi a b) {g : G} (hg : g ∈ H)
    (hfix : ∀ x : T, T.ρ g x = x) :
    (Submodule.Quotient.mk (b g) : QuotSMulTop ((p : ℤ_[p]) ^ a) T) = 0 := by
  obtain ⟨w, hw⟩ := mod_lattice hb
  have he := hw g hg
  rw [fixed_fraction i hi hspan hfix, sub_self, map_zero] at he
  have hm : ((p : ℚ_[p]) ^ a)⁻¹ • i (b g) ∈ i.range :=
    (QuotientAddGroup.eq_zero_iff _).mp he
  obtain ⟨x, hx⟩ := hm
  have hp : (p : ℚ_[p]) ≠ 0 := Nat.cast_ne_zero.mpr (Fact.out : p.Prime).ne_zero
  rw [Submodule.Quotient.mk_eq_zero]
  refine (Submodule.mem_smul_pointwise_iff_exists _ _ _).mpr ⟨x, Submodule.mem_top, hinj ?_⟩
  rw [← Nat.cast_pow, map_natCast_smul i ℤ_[p] ℚ_[p], Nat.cast_pow, hx,
    smul_inv_smul₀ (pow_ne_zero a hp)]

end TavisRudd.Papers.Sym5FanoFamily.Denominators
