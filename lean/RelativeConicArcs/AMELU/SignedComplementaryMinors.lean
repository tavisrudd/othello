import Mathlib.LinearAlgebra.Matrix.Determinant.Basic

/-!
# Signed products of complementary minors

Let the columns of a matrix be indexed by two copies of a finite type. A
permutation chooses and orders two complementary blocks of columns. Stack
two copies of the matrix, keeping the first selected block in the upper rows
and the complementary block in the lower rows, and replacing all other
entries by zero. Its determinant is the product of the determinants of the
selected blocks, multiplied by the sign of the ordering permutation.

The result is valid over every commutative ring, including characteristic two
and the zero-dimensional case.
-/

namespace RelativeConicArcs.AMELU

variable {ι R : Type*} [Fintype ι] [DecidableEq ι] [CommRing R]

/-- The two row blocks of this square matrix retain complementary column
blocks of `G`, selected and ordered by the permutation `σ`. -/
def splitColumnMatrix (G : Matrix ι (ι ⊕ ι) R) (σ : Equiv.Perm (ι ⊕ ι)) :
    Matrix (ι ⊕ ι) (ι ⊕ ι) R :=
  fun row col =>
    match row, σ.symm col with
    | .inl i, .inl _ => G i col
    | .inr i, .inr _ => G i col
    | _, _ => 0

/-- A determinant with disjoint upper and lower column supports factors as
the signed product of its two complementary minors. The permutation `σ`
lists the upper columns on `Sum.inl` and the lower columns on `Sum.inr`.
The sign is the ordinary sign of that full column permutation. -/
theorem det_splitColumnMatrix (G : Matrix ι (ι ⊕ ι) R)
    (σ : Equiv.Perm (ι ⊕ ι)) :
    (splitColumnMatrix G σ).det =
      (Equiv.Perm.sign σ : R) *
        (G.submatrix id (σ ∘ Sum.inl)).det *
        (G.submatrix id (σ ∘ Sum.inr)).det := by
  classical
  have hblocks :
      (splitColumnMatrix G σ).submatrix id σ =
        Matrix.fromBlocks (G.submatrix id (σ ∘ Sum.inl)) 0 0
          (G.submatrix id (σ ∘ Sum.inr)) := by
    ext row col
    cases row <;> cases col <;>
      simp [splitColumnMatrix, Matrix.submatrix, Matrix.fromBlocks]
  have hdet := congrArg Matrix.det hblocks
  rw [Matrix.det_permute', Matrix.det_fromBlocks_zero₂₁] at hdet
  have hsign : (Equiv.Perm.sign σ : R) * (Equiv.Perm.sign σ : R) = 1 := by
    simp [← Int.cast_mul]
  calc
    (splitColumnMatrix G σ).det =
        ((Equiv.Perm.sign σ : R) * (Equiv.Perm.sign σ : R)) *
          (splitColumnMatrix G σ).det := by rw [hsign, one_mul]
    _ = (Equiv.Perm.sign σ : R) *
          ((Equiv.Perm.sign σ : R) * (splitColumnMatrix G σ).det) := by ring
    _ = (Equiv.Perm.sign σ : R) *
          ((G.submatrix id (σ ∘ Sum.inl)).det *
            (G.submatrix id (σ ∘ Sum.inr)).det) := by rw [hdet]
    _ = _ := by ring

end RelativeConicArcs.AMELU
