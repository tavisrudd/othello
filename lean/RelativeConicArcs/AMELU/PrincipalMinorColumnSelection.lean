import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Logic.Equiv.Set

/-!
# Principal minors by column selection

For a square matrix over a commutative ring, keep the columns in a chosen
subset of the finite index type and use identity columns on its complement.
The determinant of the resulting matrix is the principal minor on the
chosen subset. Reindexing rows and columns together puts the matrix in
block lower triangular form.
-/

namespace RelativeConicArcs.AMELU

variable {α R : Type*} [Fintype α] [DecidableEq α] [CommRing R]

/-- Use the columns of `M` on `T` and the corresponding identity columns on
the complement of `T`. -/
def principalColumnSelection (M : Matrix α α R) (T : Set α)
    [DecidablePred (· ∈ T)] : Matrix α α R :=
  fun i j => if j ∈ T then M i j else (1 : Matrix α α R) i j

/-- The determinant with columns of `M` on `T` and identity columns elsewhere
equals the principal minor on `T`, including the cases of an empty or full
subset. -/
theorem det_principalColumnSelection (M : Matrix α α R) (T : Set α)
    [DecidablePred (· ∈ T)] :
    (principalColumnSelection M T).det =
      (M.submatrix (fun i : T => i.val) (fun j : T => j.val)).det := by
  classical
  let e := Equiv.Set.sumCompl T
  let A := M.submatrix (fun i : T => i.val) (fun j : T => j.val)
  let C := M.submatrix (fun i : (Tᶜ : Set α) => i.val) (fun j : T => j.val)
  have hblocks : (principalColumnSelection M T).submatrix e e =
      Matrix.fromBlocks A 0 C (1 : Matrix (Tᶜ : Set α) (Tᶜ : Set α) R) := by
    ext i j
    rcases i with i | i <;> rcases j with j | j
    · simp [e, A, principalColumnSelection, j.property]
    · have hj : (j : α) ∉ T := j.property
      have hij : (i : α) ≠ (j : α) := fun h => hj (h ▸ i.property)
      change principalColumnSelection M T (i : α) (j : α) = 0
      simp [principalColumnSelection, hj, hij]
    · simp [e, C, principalColumnSelection, j.property]
    · have hj : (j : α) ∉ T := j.property
      simp [e, principalColumnSelection, hj, Matrix.one_apply, Subtype.ext_iff]
  calc
    (principalColumnSelection M T).det =
        ((principalColumnSelection M T).submatrix e e).det :=
      (Matrix.det_submatrix_equiv_self e _).symm
    _ = A.det := by rw [hblocks, Matrix.det_fromBlocks_zero₁₂, Matrix.det_one, mul_one]

end RelativeConicArcs.AMELU
