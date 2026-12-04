import FiniteGeom.Code
import Mathlib.Algebra.Group.AddChar
import Mathlib.Data.Complex.Basic

/-!
# Additive-character sums over linear codes

For a linear code in a finite coordinate space over a field, pairing with a
test vector gives an additive character on the code. A nonzero functional on
a field-linear subspace takes every value in the field, so composition with
a nontrivial additive character detects membership in the Euclidean dual.
Summing that character gives the cardinality of the code on the dual and
zero elsewhere.
-/

namespace RelativeConicArcs.AMELU

open Matrix Finset

variable {K ι : Type*} [Field K] [Fintype ι]

private def pairedCodeCharacter (C : Submodule K (ι → K))
    (ψ : AddChar K ℂ) (y : ι → K) : AddChar C ℂ where
  toFun x := ψ (x.val ⬝ᵥ y)
  map_zero_eq_one' := by simp
  map_add_eq_mul' x z := by
    change ψ ((x.val + z.val) ⬝ᵥ y) = ψ (x.val ⬝ᵥ y) * ψ (z.val ⬝ᵥ y)
    rw [add_dotProduct, AddChar.map_add_eq_mul]

private theorem pairedCodeCharacter_eq_zero_iff (C : Submodule K (ι → K))
    (ψ : AddChar K ℂ) (hψ : ψ ≠ 1) (y : ι → K) :
    pairedCodeCharacter C ψ y = 0 ↔ y ∈ FiniteGeom.dualCode C := by
  constructor
  · intro hc
    apply FiniteGeom.mem_dualCode.mpr
    intro x hx
    by_contra hdot
    obtain ⟨t, ht⟩ := AddChar.ne_one_iff.mp hψ
    let r := t / (x ⬝ᵥ y)
    let z : C := ⟨r • x, C.smul_mem r hx⟩
    have hz : pairedCodeCharacter C ψ y z = 1 := by rw [hc, AddChar.zero_apply]
    change ψ ((r • x) ⬝ᵥ y) = 1 at hz
    rw [smul_dotProduct, smul_eq_mul, div_mul_cancel₀ _ hdot] at hz
    exact ht hz
  · intro hy
    refine AddChar.eq_zero_iff.mpr fun x => ?_
    change ψ (x.val ⬝ᵥ y) = 1
    rw [FiniteGeom.mem_dualCode.mp hy x.val x.property, AddChar.map_zero_eq_one]

/-- The Fourier character sum at a dual codeword equals the cardinality of
the finite linear code. The character may be trivial. -/
theorem codeFourierCharacterSum_of_mem_dualCode
    (C : Submodule K (ι → K)) [Fintype C] (ψ : AddChar K ℂ) {y : ι → K}
    (hy : y ∈ FiniteGeom.dualCode C) :
    (∑ x : C, ψ (x.val ⬝ᵥ y)) = (Fintype.card C : ℂ) := by
  simp [fun x : C => FiniteGeom.mem_dualCode.mp hy x.val x.property]

/-- The Fourier character sum at a vector outside the Euclidean dual of a
finite linear code vanishes for every nontrivial additive character of the
ground field. -/
theorem codeFourierCharacterSum_of_not_mem_dualCode
    (C : Submodule K (ι → K)) [Fintype C] (ψ : AddChar K ℂ) (hψ : ψ ≠ 1)
    {y : ι → K} (hy : y ∉ FiniteGeom.dualCode C) :
    (∑ x : C, ψ (x.val ⬝ᵥ y)) = 0 := by
  change (∑ x, pairedCodeCharacter C ψ y x) = 0
  exact AddChar.sum_eq_zero_iff_ne_zero.mpr
    (mt (pairedCodeCharacter_eq_zero_iff C ψ hψ y).mp hy)

/-- Over a finite linear code, the Fourier character sum for a nontrivial
additive character is the indicator of the Euclidean dual multiplied by the
cardinality of the code. -/
theorem codeFourierCharacterSum_eq_indicator
    (C : Submodule K (ι → K)) [Fintype C] (ψ : AddChar K ℂ) (hψ : ψ ≠ 1)
    (y : ι → K) [Decidable (y ∈ FiniteGeom.dualCode C)] :
    (∑ x : C, ψ (x.val ⬝ᵥ y)) = if y ∈ FiniteGeom.dualCode C then (Fintype.card C : ℂ) else 0 := by
  split_ifs with hy
  · exact codeFourierCharacterSum_of_mem_dualCode C ψ hy
  · exact codeFourierCharacterSum_of_not_mem_dualCode C ψ hψ hy

end RelativeConicArcs.AMELU
