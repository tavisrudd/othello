import TavisRudd.Papers.Sym5FanoFamily.Arithmetic.QuinticAction
import TavisRudd.Papers.Sym5FanoFamily.Arithmetic.PowerQuotient
import TavisRudd.Papers.Sym5FanoFamily.PaperFacing.TateLift
import Mathlib.FieldTheory.Finiteness

/-!
# Division degree from two residual matrices

The comparison of additive groups already fixes the residual
dimension. The pure product on the second coordinate axis must
be nonzero. The full Tate kernel is retained in every restriction.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.QuinticDegree

open Quintic
open MinusPower Overlattice
open groupCohomology GlobalClasses PlaneClasses BasisTransport FieldRestriction
open scoped Pointwise ModuleCat.Algebra

variable {p : ℕ} [Fact p.Prime] {Ω : Type} [Field Ω] [Algebra ℚ Ω]
  {T : Rep ℤ_[p] (Ω ≃ₐ[ℚ] Ω)} [TopologicalSpace T]
  {V : Rep ℚ_[p] (Ω ≃ₐ[ℚ] Ω)}

variable [IsGalois ℚ Ω] [Module.Free ℤ_[p] T] [Module.Finite ℤ_[p] T]
  [T2Space T] [ContinuousSMul ℤ_[p] T] [ContinuousAdd T]
  {A : Rep (ZMod p) (Ω ≃ₐ[ℚ] Ω)}

/-- Counting the residue classes recovers the residual dimension
without strengthening the additive comparison to a linear one. -/
theorem dimension {L W : Type*} [AddCommGroup L] [Module ℤ_[p] L]
    [Module.Free ℤ_[p] L] [Module.Finite ℤ_[p] L]
    [AddCommGroup W] [Module (ZMod p) W]
    {d : ℕ} (hr : Module.finrank ℤ_[p] L = d)
    (e : (L ⧸ (p : ℤ_[p]) • (⊤ : Submodule ℤ_[p] L)) ≃+ W) :
    Module.finrank (ZMod p) W = d := by
  have count : Nat.card W = p ^ d := by
    rw [← Nat.card_congr e.toEquiv]
    simpa only [pow_one] using PowerQuotient.card_power hr 1
  letI : Finite W := Nat.finite_of_card_ne_zero
    (by rw [count]; exact pow_ne_zero d (Fact.out : p.Prime).ne_zero)
  rw [Module.natCard_eq_pow_finrank (K := ZMod p), Nat.card_zmod] at count
  exact (pow_right_strictMono₀ (Fact.out : p.Prime).one_lt).injective count

/-- The transvection and Weyl element supply irreducibility, a
fixed line, generation and residual minus identity for division. -/
theorem of_quintic
    (hr : Module.finrank ℤ_[p] T = 6)
    (hp : 7 ≤ p) (q : (Ω ≃ₐ[ℚ] Ω) →* (Tate p)ˣ) (hq : Continuous q)
    (u w : Ω ≃ₐ[ℚ] Ω) (hu : reduce (q u).val = upper (ZMod p))
    (hw : reduce (q w).val = weyl (ZMod p))
    (aT : MultilinearMap ℤ_[p] (fun _ : Fin 5 => Fin 2 → ℤ_[p]) T)
    (genT : Submodule.span ℤ_[p] (Set.range aT) = ⊤)
    (actT : ∀ g, FifthAction.Compatible aT (q g).val (T.ρ g))
    (aA : MultilinearMap (ZMod p) (fun _ : Fin 5 => Fin 2 → ZMod p) A)
    (hv : aA (fun _ => ![0, 1]) ≠ 0)
    (actA : ∀ g, FifthAction.Compatible aA (reduce (q g).val) (A.ρ g))
    (s t : cocycles₁ A) (hi : LinearIndependent (ZMod p) ![H1π A s, H1π A t])
    (b c : cocycles₁ T) (hb : Continuous b) (hc : Continuous c)
    (e : (T ⧸ (p : ℤ_[p]) • (⊤ : Submodule ℤ_[p] T)) ≃+ A)
    (he : ∀ n ∈ q.ker, e (Submodule.Quotient.mk (b n)) = s n ∧
      e (Submodule.Quotient.mk (c n)) = t n)
    (j : T →+ V) (hj : ∀ g x, j (T.ρ g x) = V.ρ g (j x))
    (hinj : Function.Injective j)
    (hlin : ∀ (r : ℤ_[p]) (x : T), j (r • x) = (r : ℚ_[p]) • j x)
    (hspan : ∀ w : V, ∃ m : ℕ, ∃ x : T, (p : ℚ_[p]) ^ m • w = j x)
    (M : Submodule ℤ_[p] (H1 V)) (h : lattice j hj b c ≤ M)
    [Finite (M ⧸ (lattice j hj b c).submoduleOf M)] : Conclusion j hj b c M := by
  have hd := dimension hr e
  letI : FiniteDimensional (ZMod p) A := FiniteDimensional.of_finrank_eq_succ
    (show Module.finrank (ZMod p) A = 5 + 1 from hd)
  have hU := actA u
  have hW := actA w
  rw [hu] at hU
  rw [hw] at hW
  obtain ⟨hir, genA, y, hy, hfix, hline⟩ :=
    QuinticAction.criteria hp hd A.ρ u w aA hv hU hW
  have hminus : ∃ g, reduce (q g).val = -1 := by
    refine ⟨w * w, ?_⟩
    rw [map_mul, Units.val_mul]
    unfold reduce at *
    rw [map_mul, hw, square]
  exact TateLift.of_residual hr (by omega) q hq hminus aT genT actT aA genA actA
    u y hy hfix hline s t hi b c hb hc e he j hj hinj hlin hspan M h

end TavisRudd.Papers.Sym5FanoFamily.QuinticDegree
