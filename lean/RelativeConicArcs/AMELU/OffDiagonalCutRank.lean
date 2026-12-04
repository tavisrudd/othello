import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.LinearAlgebra.Matrix.Block
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Data.Finset.Sum

/-!
# Rank of off-diagonal matrix restrictions

For a matrix on two finite blocks with zero diagonal blocks, a restriction
whose row and column sets are each split by those blocks is a block matrix.
Its rank is the sum of the ranks of the two nonzero rectangular blocks.
This applies in particular to the crossing matrix between a subset of the
indices and its complement.
-/

namespace RelativeConicArcs.AMELU

variable {ι κ μ ν K : Type*}
variable [Fintype ι] [Fintype κ] [Fintype μ] [Fintype ν] [Field K]

private def prodSubmoduleEquiv (P : Submodule K (ι → K)) (Q : Submodule K (κ → K)) :
    P.prod Q ≃ₗ[K] P × Q where
  toFun x := (⟨x.1.1, x.2.1⟩, ⟨x.1.2, x.2.2⟩)
  invFun x := ⟨(x.1.1, x.2.1), x.1.2, x.2.2⟩
  left_inv := by intro x; cases x; rfl
  right_inv := by intro x; cases x; rfl
  map_add' := by intro x y; rfl
  map_smul' := by intro c x; rfl

omit [Fintype ι] [Fintype κ] in
/-- A block diagonal matrix has rank equal to the sum of the ranks of its
two rectangular diagonal blocks. -/
theorem rank_fromBlocks_diagonal (A : Matrix ι μ K) (B : Matrix κ ν K) :
    (Matrix.fromBlocks A 0 0 B).rank = A.rank + B.rank := by
  classical
  let e := LinearEquiv.sumArrowLequivProdArrow ι κ K K
  let d := LinearEquiv.sumArrowLequivProdArrow μ ν K K
  have hcomp :
      e.toLinearMap.comp (Matrix.fromBlocks A 0 0 B).mulVecLin =
        (A.mulVecLin.prodMap B.mulVecLin).comp d.toLinearMap := by
    apply LinearMap.ext
    intro x
    apply Prod.ext
    · ext i
      simp [e, d, Matrix.fromBlocks_mulVec]
      rfl
    · ext i
      simp [e, d, Matrix.fromBlocks_mulVec]
      rfl
  have hrange :
      (LinearMap.range (Matrix.fromBlocks A 0 0 B).mulVecLin).map e.toLinearMap =
        A.mulVecLin.range.prod B.mulVecLin.range := by
    rw [← LinearMap.range_comp, hcomp, LinearMap.range_comp_of_range_eq_top]
    · exact LinearMap.range_prodMap _ _
    · exact LinearEquiv.range d
  rw [Matrix.rank, Matrix.rank, Matrix.rank]
  calc
    _ = Module.finrank K (A.mulVecLin.range.prod B.mulVecLin.range) := by
      rw [← hrange, LinearEquiv.finrank_map_eq]
    _ = Module.finrank K (A.mulVecLin.range × B.mulVecLin.range) :=
      (prodSubmoduleEquiv _ _).finrank_eq
    _ = _ := Module.finrank_prod

private def splitFinsetEquiv {α β : Type*} (T : Finset (α ⊕ β)) :
    T.toLeft ⊕ T.toRight ≃ T where
  toFun
    | .inl x => ⟨Sum.inl x.1, Finset.mem_toLeft.mp x.2⟩
    | .inr x => ⟨Sum.inr x.1, Finset.mem_toRight.mp x.2⟩
  invFun := by
    rintro ⟨x, hx⟩
    cases x with
    | inl i => exact .inl ⟨i, Finset.mem_toLeft.mpr hx⟩
    | inr i => exact .inr ⟨i, Finset.mem_toRight.mpr hx⟩
  left_inv := by intro x; cases x <;> rfl
  right_inv := by rintro ⟨x, hx⟩; cases x <;> rfl

omit [Fintype ι] in
/-- For two square blocks, the rank of the crossing matrix from a subset
`T` to a second subset `U` is the sum of the ranks of the rectangular
upper-right and lower-left restrictions. -/
theorem rank_offDiagonal_restriction
    (A B : Matrix ι ι K) (T U : Finset (ι ⊕ ι)) :
    ((Matrix.fromBlocks 0 A B 0).submatrix
      (Subtype.val : T → ι ⊕ ι) (Subtype.val : U → ι ⊕ ι)).rank =
      (A.submatrix (Subtype.val : T.toLeft → ι) (Subtype.val : U.toRight → ι)).rank +
      (B.submatrix (Subtype.val : T.toRight → ι) (Subtype.val : U.toLeft → ι)).rank := by
  classical
  let C := (Matrix.fromBlocks 0 A B 0).submatrix
    (Subtype.val : T → ι ⊕ ι) (Subtype.val : U → ι ⊕ ι)
  let er : T.toLeft ⊕ T.toRight ≃ T := splitFinsetEquiv T
  let ec : U.toRight ⊕ U.toLeft ≃ U := (Equiv.sumComm _ _).trans (splitFinsetEquiv U)
  have hblock :
      C.submatrix er ec = Matrix.fromBlocks
        (A.submatrix (Subtype.val : T.toLeft → ι) (Subtype.val : U.toRight → ι)) 0 0
        (B.submatrix (Subtype.val : T.toRight → ι) (Subtype.val : U.toLeft → ι)) := by
    ext i j
    cases i <;> cases j <;> rfl
  have h := Matrix.rank_submatrix C er ec
  rw [hblock, rank_fromBlocks_diagonal] at h
  exact h.symm

end RelativeConicArcs.AMELU
