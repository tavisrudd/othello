import TavisRudd.Papers.Sym5FanoFamily.Cohomology.Restriction
import Mathlib.Algebra.Field.ZMod
import Mathlib.Algebra.Module.ZMod
import Mathlib.RepresentationTheory.Irreducible

/-!
# Translations from a single residual class

The kernel is taken on the chosen monodromy map. Its action on the
coefficient module must be trivial, but the quotient need not act
faithfully. Over a prime field the additive image is already a subspace.
Irreducibility then turns a nonzero translation into every translation.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.Translations

open groupCohomology

variable {p : ℕ} [Fact p.Prime] {G : Type} [Group G] {Q : Type*} [Group Q]
  {A : Rep (ZMod p) G}

/-- Restriction to the kernel is a homomorphism to the additive group.
The source has additive notation and need not be commutative. -/
def kernelHom (q : G →* Q) (hk : ∀ n ∈ q.ker, ∀ x : A, A.ρ n x = x)
    (t : cocycles₁ A) : Additive q.ker →+ A where
  toFun n := t n.toMul.val
  map_zero' := cocycles₁_map_one t
  map_add' n m := by
    change t (n.toMul.val * m.toMul.val) = t n.toMul.val + t m.toMul.val
    rw [(mem_cocycles₁_iff t).mp t.property, hk _ n.toMul.property, add_comm]

/-- The additive image of the cocycle on the specified kernel. -/
def kernelImage (q : G →* Q) (hk : ∀ n ∈ q.ker, ∀ x : A, A.ρ n x = x)
    (t : cocycles₁ A) : AddSubgroup A :=
  (kernelHom q hk t).range

/-- Membership is actual attainment on the kernel, without taking a span. -/
theorem mem_kernelImage (q : G →* Q) (hk : ∀ n ∈ q.ker, ∀ x : A, A.ρ n x = x)
    (t : cocycles₁ A) (x : A) :
    x ∈ kernelImage q hk t ↔ ∃ n ∈ q.ker, t n = x :=
  ⟨fun ⟨n, hn⟩ => ⟨n.toMul.val, n.toMul.property, hn⟩,
   fun ⟨n, hn, he⟩ => ⟨Additive.ofMul ⟨n, hn⟩, he⟩⟩

/-- Conjugating a kernel element acts on its translation by the
given linear representation. -/
theorem stable (q : G →* Q) (hk : ∀ n ∈ q.ker, ∀ x : A, A.ρ n x = x)
    (t : cocycles₁ A) (g : G) {x : A} (hx : x ∈ kernelImage q hk t) :
    A.ρ g x ∈ kernelImage q hk t := by
  obtain ⟨n, hn, rfl⟩ := (mem_kernelImage q hk t x).mp hx
  apply (mem_kernelImage q hk t _).mpr
  have hc : g * n * g⁻¹ ∈ q.ker := by
    rw [MonoidHom.mem_ker, map_mul, map_mul, map_inv, MonoidHom.mem_ker.mp hn,
      mul_one, mul_inv_cancel]
  refine ⟨_, hc, ?_⟩
  have mul := (mem_cocycles₁_iff t).mp t.property
  have h := mul (g * n * g⁻¹) g
  rw [inv_mul_cancel_right, mul g n, hk _ hc, add_comm (t g)] at h
  exact (add_right_cancel h).symm

/-- Every vector occurs as a translation. The prime field assumption
lets us use the additive image itself rather than its linear span. -/
theorem full_image [Representation.IsIrreducible A.ρ]
    (q : G →* Q) (hk : ∀ n ∈ q.ker, ∀ x : A, A.ρ n x = x)
    (z : G) (hz : ∀ g, Commute (q z) (q g)) (a : ZMod p)
    (hs : ∀ x : A, A.ρ z x = a • x) (ha : IsUnit (a - 1))
    (t : cocycles₁ A) (ht : H1π A t ≠ 0) :
    ∀ x : A, ∃ n ∈ q.ker, t n = x := by
  let W : Subrepresentation A.ρ :=
    ⟨AddSubgroup.toZModSubmodule p (kernelImage q hk t), fun g _ => stable q hk t g⟩
  rcases eq_bot_or_eq_top W with h | h
  · obtain ⟨n, hn, hne⟩ := Restriction.exists_nonzero_on_kernel q z hz a hs ha t ht
    have hm : t n ∈ W.toSubmodule :=
      (mem_kernelImage q hk t _).mpr ⟨n, hn, rfl⟩
    rw [h] at hm
    exact (hne hm).elim
  · intro x
    apply (mem_kernelImage q hk t x).mp
    change x ∈ W.toSubmodule
    rw [h]
    exact Submodule.mem_top

/-- The case of a central image acting by minus one at an odd prime. -/
theorem full_image_of_neg_one [Representation.IsIrreducible A.ρ]
    (hp : 2 < p) (q : G →* Q) (hk : ∀ n ∈ q.ker, ∀ x : A, A.ρ n x = x)
    (z : G) (hz : ∀ g, Commute (q z) (q g))
    (hs : ∀ x : A, A.ρ z x = -x)
    (t : cocycles₁ A) (ht : H1π A t ≠ 0) :
    ∀ x : A, ∃ n ∈ q.ker, t n = x := by
  letI : Fact (2 < p) := ⟨hp⟩
  exact full_image q hk z hz (-1) (fun x => by rw [hs, neg_one_smul])
    (sub_ne_zero.mpr ZMod.neg_one_ne_one).isUnit t ht

end TavisRudd.Papers.Sym5FanoFamily.Translations
