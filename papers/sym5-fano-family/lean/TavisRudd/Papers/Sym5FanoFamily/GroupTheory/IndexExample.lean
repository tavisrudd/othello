import TavisRudd.Papers.Sym5FanoFamily.GroupTheory.RelativeIndex
import Mathlib.GroupTheory.Perm.Sign
import Mathlib.Data.Nat.Prime.Basic

/-!
# A nonnormal subgroup in the index argument

The point stabilizer in the symmetric group on three letters has
index three and is not normal. Its relative index in the alternating
group is also three.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.IndexExample

open Equiv MulAction

/-- The normality hypothesis on the translation subgroup suffices even
for the nonnormal point stabilizer in the symmetric group on three letters. -/
theorem nonnormal_stabilizer :
    ¬ (stabilizer (Perm (Fin 3)) (0 : Fin 3)).Normal ∧
    (stabilizer (Perm (Fin 3)) (0 : Fin 3)).index = 3 ∧
    (stabilizer (Perm (Fin 3)) (0 : Fin 3)).relIndex Perm.sign.ker = 3 := by
  let H := stabilizer (Perm (Fin 3)) (0 : Fin 3)
  let C := (Perm.sign : Perm (Fin 3) →* ℤˣ).ker
  let a : Perm (Fin 3) := swap 0 1
  let b : Perm (Fin 3) := swap 1 2
  have hb : b ∈ H := by
    change b 0 = 0
    exact (by decide : swap (1 : Fin 3) 2 0 = 0)
  have hn : ¬ H.Normal := by
    intro h
    have he := h.conj_mem b hb a
    change (a * b * a⁻¹) 0 = 0 at he
    exact (by decide : (swap (0 : Fin 3) 1 * swap 1 2 * (swap 0 1)⁻¹ : Perm (Fin 3)) 0 ≠ 0) he
  have hi : H.index = 3 := by
    letI : IsPretransitive (Perm (Fin 3)) (Fin 3) :=
      ⟨fun x y => ⟨swap x y, swap_apply_left x y⟩⟩
    exact (index_stabilizer_of_transitive (Perm (Fin 3)) (0 : Fin 3)).trans (Nat.card_fin 3)
  have hm : a * b ∈ C := by
    change Perm.sign (swap (0 : Fin 3) 1 * swap 1 2) = 1
    rw [map_mul, Perm.sign_swap (by decide : (0 : Fin 3) ≠ 1),
      Perm.sign_swap (by decide : (1 : Fin 3) ≠ 2), neg_mul_neg, one_mul]
  have hd := RelativeIndex.relIndex_dvd C H
  rw [hi] at hd
  refine ⟨hn, hi, ((Nat.dvd_prime (by decide : Nat.Prime 3)).mp hd).resolve_left ?_⟩
  intro h
  have he := Subgroup.relIndex_eq_one.mp h hm
  change (a * b) 0 = 0 at he
  exact (by decide : (swap (0 : Fin 3) 1 * swap 1 2 : Perm (Fin 3)) 0 ≠ 0) he

end TavisRudd.Papers.Sym5FanoFamily.IndexExample
