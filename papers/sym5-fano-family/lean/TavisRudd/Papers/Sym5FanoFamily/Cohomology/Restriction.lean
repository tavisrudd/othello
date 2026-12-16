import Mathlib.RepresentationTheory.Homological.GroupCohomology.LowDegree

/-!
# Detecting a class on a monodromy kernel

For a cocycle vanishing on the kernel of a homomorphism, only the
image of the scalar lift needs to commute with the monodromy image.
Comparing the two products gives an explicit coboundary with the
inhomogeneous differential convention of Mathlib.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.Restriction

open groupCohomology

universe u v

variable {k G : Type u} [CommRing k] [Group G] {Q : Type v} [Group Q]
  {A : Rep k G}

/-- A cocycle vanishing on the chosen kernel is a coboundary when a
central scalar in the image differs from one by a unit. -/
theorem coboundary_of_vanishing (q : G →* Q) (z : G)
    (hz : ∀ g, Commute (q z) (q g)) (a : k)
    (hs : ∀ x : A, A.ρ z x = a • x) (ha : IsUnit (a - 1))
    (t : cocycles₁ A) (ht : ∀ n ∈ q.ker, t n = 0) :
    (⇑t : G → A) ∈ coboundaries₁ A := by
  have mul := (mem_cocycles₁_iff t).mp t.property
  obtain ⟨b, hb⟩ := isUnit_iff_exists_inv'.mp ha
  refine ⟨b • t z, ?_⟩
  funext g
  have hker : (z * g)⁻¹ * (g * z) ∈ q.ker := by
    rw [MonoidHom.mem_ker, map_mul, map_inv, map_mul, map_mul, (hz g).eq, inv_mul_cancel]
  have he := mul (z * g) ((z * g)⁻¹ * (g * z))
  rw [mul_inv_cancel_left, ht _ hker, map_zero, zero_add, mul g z, mul z g, hs] at he
  have h : A.ρ g (t z) - t z = (a - 1) • t g := by
    rw [sub_smul, one_smul]
    exact sub_eq_sub_iff_add_eq_add.mpr he
  change A.ρ g (b • t z) - b • t z = t g
  rw [map_smul, ← smul_sub, h, smul_smul, hb, one_smul]

/-- Every representative of a nonzero first cohomology class detects
some element of the specified kernel. -/
theorem exists_nonzero_on_kernel (q : G →* Q) (z : G)
    (hz : ∀ g, Commute (q z) (q g)) (a : k)
    (hs : ∀ x : A, A.ρ z x = a • x) (ha : IsUnit (a - 1))
    (t : cocycles₁ A) (ht : H1π A t ≠ 0) :
    ∃ n ∈ q.ker, t n ≠ 0 := by
  by_contra! h
  exact ht ((H1π_eq_zero_iff t).mpr (coboundary_of_vanishing q z hz a hs ha t h))

/-- When the kernel acts trivially, restriction to it is independent
of the representative and distinguishes first cohomology classes. -/
theorem class_eq_iff_agree (q : G →* Q)
    (hk : ∀ n ∈ q.ker, ∀ x : A, A.ρ n x = x)
    (z : G) (hz : ∀ g, Commute (q z) (q g)) (a : k)
    (hs : ∀ x : A, A.ρ z x = a • x) (ha : IsUnit (a - 1))
    (s t : cocycles₁ A) :
    H1π A s = H1π A t ↔ ∀ n ∈ q.ker, s n = t n := by
  rw [H1π_eq_iff]
  constructor
  · rintro ⟨x, hx⟩ n hn
    have he := congrFun hx n
    change A.ρ n x - x = s n - t n at he
    rw [hk n hn, sub_self] at he
    exact sub_eq_zero.mp he.symm
  · intro h
    exact coboundary_of_vanishing q z hz a hs ha (s - t)
      (fun n hn => sub_eq_zero.mpr (h n hn))

end TavisRudd.Papers.Sym5FanoFamily.Restriction
