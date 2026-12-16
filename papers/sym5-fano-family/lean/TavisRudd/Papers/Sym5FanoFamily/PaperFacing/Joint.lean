import TavisRudd.Papers.Sym5FanoFamily.LinearAlgebra.Separation
import TavisRudd.Papers.Sym5FanoFamily.PaperFacing.Translations
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas

/-!
# Two residual classes on the full monodromy kernel

The same kernel element must give both requested translations. Use the
second class to cover one copy. If its kernel has zero image under the
first class, the first is a scalar multiple of the second on the
kernel and therefore in cohomology. This proves the residual step only.
The full Tate representation, the hypotheses on its image, and lifting
the joint residual image to the integral lattice are separate inputs.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.Joint

open groupCohomology Translations

variable {p : ℕ} [Fact p.Prime] {G : Type} [Group G] {Q : Type*} [Group Q]
  {A : Rep (ZMod p) G}

/-- Conjugation gives a single witness for every cocycle at once. -/
theorem paired_conjugation (q : G →* Q) (hk : ∀ n ∈ q.ker, ∀ x : A, A.ρ n x = x)
    (g : G) (n : Additive q.ker) :
    ∃ m : Additive q.ker, ∀ t : cocycles₁ A,
      kernelHom q hk t m = A.ρ g (kernelHom q hk t n) := by
  have hc : g * n.toMul.val * g⁻¹ ∈ q.ker := by
    rw [MonoidHom.mem_ker, map_mul, map_mul, map_inv,
      MonoidHom.mem_ker.mp n.toMul.property, mul_one, mul_inv_cancel]
  refine ⟨Additive.ofMul ⟨_, hc⟩, fun t => ?_⟩
  have mul := (mem_cocycles₁_iff t).mp t.property
  have h := mul (g * n.toMul.val * g⁻¹) g
  rw [inv_mul_cancel_right, mul g n.toMul.val, hk _ hc, add_comm (t g)] at h
  exact (add_right_cancel h).symm

/-- Independent residual classes attain all ordered pairs on the
specified kernel. Simplicity and the scalar commutant refer only to
the original coefficient representation. -/
theorem full_image_of_independent [Representation.IsIrreducible A.ρ]
    (hp : 2 < p) (q : G →* Q) (hk : ∀ n ∈ q.ker, ∀ x : A, A.ρ n x = x)
    (z : G) (hz : ∀ g, Commute (q z) (q g)) (hs : ∀ x : A, A.ρ z x = -x)
    (hscalar : ∀ L : A →ₗ[ZMod p] A, (∀ g x, L (A.ρ g x) = A.ρ g (L x)) →
      ∃ a : ZMod p, ∀ x, L x = a • x)
    (s t : cocycles₁ A) (hi : LinearIndependent (ZMod p) ![H1π A s, H1π A t]) :
    ∀ x y : A, ∃ n ∈ q.ker, s n = x ∧ t n = y := by
  letI : Fact (2 < p) := ⟨hp⟩
  have ht : H1π A t ≠ 0 := (linearIndependent_fin2.mp hi).1
  have hsur : Function.Surjective (kernelHom q hk t) := by
    intro y
    obtain ⟨n, hn, he⟩ := full_image_of_neg_one hp q hk z hz hs t ht y
    exact ⟨Additive.ofMul ⟨n, hn⟩, he⟩
  have hne (a : ZMod p) : ¬ ∀ n, kernelHom q hk s n = a • kernelHom q hk t n := by
    intro h
    have e : H1π A (a • t) = H1π A s := by
      apply (Restriction.class_eq_iff_agree q hk z hz (-1)
        (fun x => by rw [hs, neg_one_smul]) (sub_ne_zero.mpr ZMod.neg_one_ne_one).isUnit
        (a • t) s).mpr
      exact fun n hn => (h (Additive.ofMul ⟨n, hn⟩)).symm
    rw [map_smul] at e
    exact (linearIndependent_fin2.mp hi).2 a e
  intro x y
  obtain ⟨n, hn, hn'⟩ := Separation.joint_surjective A.ρ hscalar
    (kernelHom q hk t) (kernelHom q hk s) hsur (fun g m => by
      obtain ⟨w, hw⟩ := paired_conjugation q hk g m
      exact ⟨w, hw t, hw s⟩) hne y x
  exact ⟨n.toMul.val, n.toMul.property, hn', hn⟩

/-- One fixed line can replace the scalar commutant hypothesis.
In the symmetric fifth application it comes from a transvection. -/
theorem full_image_of_fixed_line [Representation.IsIrreducible A.ρ]
    (hp : 2 < p) (q : G →* Q) (hk : ∀ n ∈ q.ker, ∀ x : A, A.ρ n x = x)
    (z : G) (hz : ∀ g, Commute (q z) (q g)) (hs : ∀ x : A, A.ρ z x = -x)
    (u : G) (v : A) (hv : v ≠ 0) (hu : A.ρ u v = v)
    (hline : ∀ x, A.ρ u x = x → ∃ a : ZMod p, x = a • v)
    (s t : cocycles₁ A) (hi : LinearIndependent (ZMod p) ![H1π A s, H1π A t]) :
    ∀ x y : A, ∃ n ∈ q.ker, s n = x ∧ t n = y :=
  full_image_of_independent hp q hk z hz hs
    (Separation.scalar_of_fixed_line A.ρ u v hv hu hline) s t hi

end TavisRudd.Papers.Sym5FanoFamily.Joint
