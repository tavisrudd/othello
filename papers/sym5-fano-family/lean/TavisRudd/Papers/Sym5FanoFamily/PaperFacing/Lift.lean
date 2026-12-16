import TavisRudd.Papers.Sym5FanoFamily.Arithmetic.IntegralImage
import TavisRudd.Papers.Sym5FanoFamily.PaperFacing.Joint
import Mathlib.Algebra.Module.Submodule.Pointwise
import Mathlib.RingTheory.Finiteness.Prod
import Mathlib.Topology.Constructions

/-!
# The integral pair on the full Tate kernel

Compare both integral cocycles with their residual representatives
on the same kernel. Compactness makes their joint image closed.
The two-copy residual theorem and Nakayama give every integral pair.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.Lift

open groupCohomology
open scoped Pointwise

variable {p : ℕ} [Fact p.Prime]

/-- Equality after the supplied identification of the residue quotient
is exactly divisibility of the difference by p. -/
theorem same_reduction_iff {M V : Type*} [AddCommGroup M] [Module ℤ_[p] M]
    [AddCommGroup V] (e : (M ⧸ (p : ℤ_[p]) • (⊤ : Submodule ℤ_[p] M)) ≃+ V)
    (x y : M) :
    e (Submodule.Quotient.mk x) = e (Submodule.Quotient.mk y) ↔
      ∃ z : M, x - y = (p : ℤ_[p]) • z := by
  rw [e.injective.eq_iff, Submodule.Quotient.eq, Submodule.mem_smul_pointwise_iff_exists]
  simp only [Submodule.mem_top, true_and, eq_comm]

variable {G : Type} [Group G] [TopologicalSpace G] [CompactSpace G]
  {Q : Type*} [Group Q] [TopologicalSpace Q] [T1Space Q]
  {T : Rep ℤ_[p] G} [Module.Finite ℤ_[p] T] [TopologicalSpace T]
  [T2Space T] [ContinuousSMul ℤ_[p] T] {A : Rep (ZMod p) G}

/-- If the two continuous integral cocycles reduce on the full kernel
to the given independent residual classes, they attain every ordered
integral pair there. The one-dimensional fixed space is supplied by
the transvection argument in the application. -/
theorem integral_image [Representation.IsIrreducible A.ρ]
    (hp : 2 < p) (q : G →* Q) (hq : Continuous q)
    (hT : ∀ n ∈ q.ker, ∀ x : T, T.ρ n x = x)
    (hk : ∀ n ∈ q.ker, ∀ x : A, A.ρ n x = x)
    (z : G) (hz : ∀ g, Commute (q z) (q g)) (hs : ∀ x : A, A.ρ z x = -x)
    (u : G) (v : A) (hv : v ≠ 0) (hu : A.ρ u v = v)
    (hline : ∀ x, A.ρ u x = x → ∃ a : ZMod p, x = a • v)
    (s t : cocycles₁ A) (hi : LinearIndependent (ZMod p) ![H1π A s, H1π A t])
    (b c : cocycles₁ T) (hb : Continuous b) (hc : Continuous c)
    (e : (T ⧸ (p : ℤ_[p]) • (⊤ : Submodule ℤ_[p] T)) ≃+ A)
    (he : ∀ n ∈ q.ker, e (Submodule.Quotient.mk (b n)) = s n ∧
      e (Submodule.Quotient.mk (c n)) = t n) :
    ∀ x y : T, ∃ n ∈ q.ker, b n = x ∧ c n = y := by
  have hclosed : IsClosed (q.ker : Set G) := by
    rw [MonoidHom.coe_ker]
    exact isClosed_singleton.preimage hq
  letI : CompactSpace q.ker := isCompact_iff_compactSpace.mp hclosed.isCompact
  let f : Additive q.ker →+ T × T :=
    { toFun := fun n => (b n.toMul.val, c n.toMul.val)
      map_zero' := Prod.ext (cocycles₁_map_one b) (cocycles₁_map_one c)
      map_add' := by
        intro n m
        have add (d : cocycles₁ T) :
            d (n.toMul.val * m.toMul.val) = d n.toMul.val + d m.toMul.val := by
          rw [(mem_cocycles₁_iff d).mp d.property, hT _ n.toMul.property, add_comm]
        exact Prod.ext (add b) (add c) }
  have hf : Continuous f := by
    have hval : Continuous (fun n : Additive q.ker => n.toMul.val) :=
      continuous_subtype_val (p := fun g => g ∈ q.ker)
    exact (hb.prodMk hc).comp hval
  have hall := Joint.full_image_of_independent hp q hk z hz hs
    (Separation.scalar_of_fixed_line A.ρ u v hv hu hline) s t hi
  have hmod (w : T × T) : ∃ n, ∃ r : T × T, w - f n = (p : ℤ_[p]) • r := by
    obtain ⟨n, hn, h₁, h₂⟩ := hall (e (Submodule.Quotient.mk w.1)) (e (Submodule.Quotient.mk w.2))
    obtain ⟨r, hr⟩ := (same_reduction_iff e w.1 (b n)).mp (((he n hn).1.trans h₁).symm)
    obtain ⟨r', hr'⟩ := (same_reduction_iff e w.2 (c n)).mp (((he n hn).2.trans h₂).symm)
    exact ⟨Additive.ofMul ⟨n, hn⟩, (r, r'), Prod.ext hr hr'⟩
  intro x y
  obtain ⟨n, hn⟩ := IntegralImage.full_of_compact f hf hmod (x, y)
  exact ⟨n.toMul.val, n.toMul.property, congrArg Prod.fst hn, congrArg Prod.snd hn⟩

end TavisRudd.Papers.Sym5FanoFamily.Lift
