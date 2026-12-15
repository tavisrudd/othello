import Sym5FanoSelmer.ResidualPair
import Sym5FanoSelmer.DetectorRows
import Sym5FanoSelmer.RationalSeparation
import Sym5FanoSelmer.UnitKernel
import Sym5FanoSelmer.SevenAdic
import Mathlib.LinearAlgebra.TensorProduct.Basis

/-!
# The integral basis criterion at seven

The two evaluations at 23 and 97 give the lower bound on the residue
tensor of a finite free seven-adic lattice. An embedding of that tensor
into the kernel of two linear forms gives the upper bound. The forms
restrict to the displayed rows on four negative projected unit classes.
The dimension of the quotient by those four directions is bounded by
the seven-adic valuation of the numerator in the index comparison.

All claims concern an abstract lattice and specified elements. The
identification of the lattice with an integral Selmer group, membership
of cycle classes, arithmetic meaning of the two detector evaluations,
unit and class-group comparisons, index data and analytic enclosures
are inputs. The computations of the detector rows use kernel reduction
on supplied logarithms. The enclosure comparison uses exact arithmetic.
-/

namespace Sym5FanoSelmer.SelmerBasis

open IsLocalRing TensorProduct
open Sym5FanoSelmer

local instance : Fact (Nat.Prime 7) := ⟨by decide⟩
local notation "F" => ZMod 7
attribute [local instance] SevenAdic.residueScalars

/-- The two pairs of transported detector values suffice for independence
of any ordered pair on which two linear forms take those values. -/
theorem independent_of_transport {W : Type*} [AddCommGroup W] [Module F W]
    (v : Fin 2 → W) (a b : W →ₗ[F] F)
    (ha : (a (v 0), a (v 1)) = DetectorRows.row23)
    (hb : (b (v 0), b (v 1)) = DetectorRows.row97) :
    LinearIndependent F v :=
  ResidualPair.independent_of_two_rows v a b
    (ha.trans DetectorRows.row23_eq) (hb.trans DetectorRows.row97_eq)

/-- Suppose the ratio of two positive real quantities is n/d and satisfies
the displayed enclosures. If d divides an index m prime to seven and is
at most 22,776,299, any natural number bounded by the seven-adic valuation
of n vanishes. The valuation bound is the input from the class group. -/
theorem defect_eq_zero (δ n d m : ℕ) (hd : 0 < d) (hb : d ≤ 22_776_299)
    (hdiv : d ∣ m) (hm : ¬ 7 ∣ m) (hδ : δ ≤ padicValNat 7 n)
    (H B : ℝ) (heq : H / B = (n : ℝ) / d)
    (hl : 859331516026000 / 10^15 < H) (hu : H < 859331530319000 / 10^15)
    (bl : 859331523172514 / 10^15 ≤ B) (bu : B ≤ 859331523172515 / 10^15) :
    δ = 0 := by
  have hnd : (n : ℤ) = (d : ℤ) :=
    RationalSeparation.index_eq_of_real_bounds n d (by exact_mod_cast hd)
      (by exact_mod_cast hb) H B (by simpa using heq) hl hu bl bu
  have hnd' : n = d := by exact_mod_cast hnd
  have hn : ¬ 7 ∣ n := fun h => hm (dvd_trans (hnd' ▸ h : 7 ∣ d) hdiv)
  exact Nat.eq_zero_of_le_zero (hδ.trans_eq (padicValNat.eq_zero_of_not_dvd hn))

variable {V : Type*} [AddCommGroup V] [Module F V] [FiniteDimensional F V]

/-- When the unit coordinates have codimension zero, the joint kernel
has dimension two and every space admitting a linear injection into it
has dimension at most two. -/
theorem residual_bound (u : UnitKernel.Coordinates →ₗ[F] V) (f : V →ₗ[F] (F × F))
    (hu : Function.Injective u) (hf : f.comp u = UnitKernel.rows)
    (hδ : Module.finrank F (V ⧸ LinearMap.range u) = 0)
    {W : Type*} [AddCommGroup W] [Module F W]
    (i : W →ₗ[F] LinearMap.ker f) (hi : Function.Injective i) :
    Module.finrank F (LinearMap.ker f) = 2 ∧ Module.finrank F W ≤ 2 :=
  ⟨UnitKernel.finrank_ker_eq_two_add u f hu hf 0 hδ,
   UnitKernel.finrank_le_two_add u f hu hf 0 hδ i hi⟩

variable {S : Type*} [AddCommGroup S] [Module ℤ_[7] S]
    [Module.Finite ℤ_[7] S] [Module.Free ℤ_[7] S]

/-- The ordered reductions of two integral elements, with coefficients
in the field of seven elements through the residue isomorphism. -/
noncomputable def reduced (v : Fin 2 → S) : Fin 2 → SevenAdic.Reduction S :=
  TensorProduct.mk ℤ_[7] (ResidueField ℤ_[7]) S 1 ∘ v

/-- An integral ordered basis of length two gives dimension two after
extension of scalars to the seven-adic numbers. -/
theorem rational_dimension (b : Module.Basis (Fin 2) ℤ_[7] S) :
    Module.finrank ℚ_[7] (ℚ_[7] ⊗[ℤ_[7]] S) = 2 := by
  simpa using Module.finrank_eq_card_basis (b.baseChange ℚ_[7])

/-- An ordered pair with the transported evaluations at 23 and 97 is an
integral basis under the unit, index and enclosure hypotheses below.
The same reduction embeds in the joint kernel. The index comparison
bounds the codimension of the four unit directions by the seven-adic
valuation of n. The conclusion also gives the dimension after tensoring
with the seven-adic numbers. -/
theorem basis_of_detector_and_index_data (v : Fin 2 → S)
    (a b : SevenAdic.Reduction S →ₗ[F] F)
    (ha : (a (reduced v 0), a (reduced v 1)) = DetectorRows.row23)
    (hb : (b (reduced v 0), b (reduced v 1)) = DetectorRows.row97)
    (u : UnitKernel.Coordinates →ₗ[F] V) (f : V →ₗ[F] (F × F))
    (hu : Function.Injective u) (hf : f.comp u = UnitKernel.rows)
    (i : SevenAdic.Reduction S →ₗ[F] LinearMap.ker f) (hi : Function.Injective i)
    (n d m : ℕ) (hd : 0 < d) (hbound : d ≤ 22_776_299)
    (hdiv : d ∣ m) (hm : ¬ 7 ∣ m)
    (hδ : Module.finrank F (V ⧸ LinearMap.range u) ≤ padicValNat 7 n)
    (H B : ℝ) (heq : H / B = (n : ℝ) / d)
    (hl : 859331516026000 / 10^15 < H) (hh : H < 859331530319000 / 10^15)
    (bl : 859331523172514 / 10^15 ≤ B) (bu : B ≤ 859331523172515 / 10^15) :
    (∃ basis : Module.Basis (Fin 2) ℤ_[7] S, ∀ j, basis j = v j) ∧
      Module.finrank ℚ_[7] (ℚ_[7] ⊗[ℤ_[7]] S) = 2 := by
  have hind := independent_of_transport (reduced v) a b ha hb
  have zero := defect_eq_zero _ n d m hd hbound hdiv hm hδ H B heq hl hh bl bu
  have bound := (residual_bound u f hu hf zero i hi).2
  obtain ⟨basis, h⟩ := SevenAdic.basis_of_reduction v hind bound
  exact ⟨⟨basis, h⟩, rational_dimension basis⟩

end Sym5FanoSelmer.SelmerBasis
