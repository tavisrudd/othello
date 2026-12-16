import TavisRudd.Papers.Sym5FanoFamily.Arithmetic.PowerQuotient
import Mathlib.LinearAlgebra.FreeModule.Finite.Quotient
import Mathlib.LinearAlgebra.Basis.SMul
import Mathlib.RingTheory.Noetherian.Basic

/-!
# Adapted bases for a finite-index extension

For a rank-two lattice N inside a torsion-free module M with finite
quotient, the order of the quotient embeds M into N by multiplication.
Smith normal form then supplies the same diagonal factors for both
the adapted bases and the index calculation.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.ElementaryDivisors

open Module

variable {p : ℕ} [Fact p.Prime] {M : Type*} [AddCommGroup M] [Module ℤ_[p] M]

/-- Multiplication by the order of the quotient embeds the larger
module into the smaller one. -/
theorem finite_rank [Module.IsTorsionFree ℤ_[p] M]
    (N : Submodule ℤ_[p] M) [_root_.Finite (M ⧸ N)] (e : Basis (Fin 2) ℤ_[p] N) :
    Module.Finite ℤ_[p] M ∧ Module.finrank ℤ_[p] N = Module.finrank ℤ_[p] M ∧
      Module.finrank ℤ_[p] M = 2 := by
  letI : Module.Finite ℤ_[p] N := Module.Finite.of_basis e
  let s := Nat.card (M ⧸ N)
  have hs : (s : ℤ_[p]) ≠ 0 := Nat.cast_ne_zero.mpr
    (Nat.card_ne_zero.mpr ⟨inferInstance, inferInstance⟩)
  let F := (LinearMap.lsmul ℤ_[p] M (s : ℤ_[p])).codRestrict N (fun x => by
    change (s : ℤ_[p]) • x ∈ N
    rw [Nat.cast_smul_eq_nsmul]
    exact AddSubgroup.nsmul_index_mem N.toAddSubgroup x)
  have hf : Function.Injective F := (LinearMap.lsmul_injective hs).codRestrict _
  letI : Module.Finite ℤ_[p] M := Module.Finite.of_injective F hf
  have h := le_antisymm N.finrank_le (F.finrank_le_finrank_of_injective hf)
  exact ⟨inferInstance, h, h.symm.trans ((finrank_eq_card_basis e).trans (Fintype.card_fin 2))⟩

/-- The order of the quotient by a nonzero scalar depends only on
its p-adic valuation, including the unit case. -/
theorem scalar_card (z : ℤ_[p]) (hz : z ≠ 0) :
    Nat.card (ℤ_[p] ⧸ Ideal.span ({z} : Set ℤ_[p])) = p ^ z.valuation := by
  have he : Ideal.span ({z} : Set ℤ_[p]) =
      Ideal.span ({(p : ℤ_[p]) ^ z.valuation} : Set ℤ_[p]) := by
    nth_rw 1 [PadicInt.unitCoeff_spec hz]
    exact Ideal.span_singleton_mul_left_unit (PadicInt.unitCoeff hz).isUnit _
  rw [he]
  let e := (Ideal.quotEquivOfEq (PadicInt.ker_toZModPow (p := p) z.valuation).symm).trans
    (RingHom.quotientKerEquivOfSurjective
      (ZMod.ringHom_surjective (PadicInt.toZModPow (p := p) z.valuation)))
  exact (Nat.card_congr e.toEquiv).trans (Nat.card_zmod _)

/-- The same two elementary divisors give the adapted bases and the
actual index of the smaller lattice. -/
theorem adapted [Module.IsTorsionFree ℤ_[p] M]
    (N : Submodule ℤ_[p] M) [_root_.Finite (M ⧸ N)] (e : Basis (Fin 2) ℤ_[p] N) :
    ∃ (y : Basis (Fin 2) ℤ_[p] N) (z : Basis (Fin 2) ℤ_[p] M) (a : Fin 2 → ℕ),
      (∀ i, (y i : M) = (p : ℤ_[p]) ^ a i • z i) ∧
      Nat.card (M ⧸ N) = p ^ (a 0 + a 1) := by
  obtain ⟨hfin, h, hr⟩ := finite_rank N e
  let b := Module.finBasisOfFinrankEq ℤ_[p] M hr
  let c := Submodule.smithNormalFormCoeffs b h
  have hn (i : Fin 2) : c i ≠ 0 := Submodule.smithNormalFormCoeffs_ne_zero b h i
  let u := fun i => PadicInt.unitCoeff (hn i)
  let z := Submodule.smithNormalFormTopBasis b h
  refine ⟨Submodule.smithNormalFormBotBasis b h, z.unitsSMul u, fun i => (c i).valuation, ?_, ?_⟩
  · intro i
    rw [Submodule.smithNormalFormBotBasis_def, Basis.unitsSMul_apply]
    change c i • z i = (p : ℤ_[p]) ^ (c i).valuation • ((u i : ℤ_[p]) • z i)
    rw [← mul_smul, mul_comm]
    exact congrArg (fun r : ℤ_[p] => r • z i) (PadicInt.unitCoeff_spec (hn i))
  · rw [Nat.card_congr (N.quotientEquivPiSpan b h).toEquiv, Nat.card_pi,
      Fin.prod_univ_two, pow_add]
    exact congrArg₂ (· * ·) (scalar_card (c 0) (hn 0)) (scalar_card (c 1) (hn 1))

end TavisRudd.Papers.Sym5FanoFamily.ElementaryDivisors
