import Mathlib.Algebra.Module.LinearMap.Basic

/-!
Recovery of the alternating map from off-diagonal reciprocity.
The index may include unit rescalings.  A mark is its underlying prime.
-/
namespace RayWitness

variable {R V I P : Type*} [CommRing R] [AddCommGroup V] [Module R V]
abbrev Row (R V : Type*) [CommRing R] [AddCommGroup V] [Module R V] := V →ₗ[R] R

theorem recover (mark : I → P) (a : I → Row R V) (z : I → V)
    (realize : ∀ f : Row R V, ∀ i j, ∃ k, mark k ≠ mark i ∧ mark k ≠ mark j ∧ a k = f)
    (sep : ∀ x y : V, (∀ f : Row R V, f x = f y) → x = y)
    (edge : ∀ i j, mark i ≠ mark j → a i (z j) = -(a j (z i)))
    (two : ∀ x : R, x = -x → x = 0) (base : I) :
    ∃ B : Row R V →ₗ[R] V, (∀ i, B (a i) = z i) ∧
      (∀ f g : Row R V, f (B g) = -(g (B f))) ∧ (∀ f : Row R V, f (B f) = 0) := by
  have expand : ∀ i j, a i (z j) = -(a j (z i)) := by
    intro i j
    obtain ⟨k, ki, _, hk⟩ := realize (a j) i j
    have eq : z j = z k := by
      apply sep
      intro f
      obtain ⟨l, lj, lk, hl⟩ := realize f j k
      rw [← hl, edge l j lj, edge l k lk, hk]
    rw [eq, edge i k (Ne.symm ki), hk]
  have onto : ∀ f : Row R V, ∃ i, a i = f := by
    intro f
    obtain ⟨i, _, _, h⟩ := realize f base base
    exact ⟨i,h⟩
  let pick := fun f => Classical.choose (onto f)
  have hp : ∀ f, a (pick f) = f := fun f => Classical.choose_spec (onto f)
  let b := fun f => z (pick f)
  have formula (g f : Row R V) : g (b f) = -(f (b g)) := by
    simpa only [hp, b] using expand (pick g) (pick f)
  let B : Row R V →ₗ[R] V := {
    toFun := b
    map_add' := by
      intro f g
      apply sep
      intro h
      rw [map_add, formula h (f + g), formula h f, formula h g,
        LinearMap.add_apply, neg_add]
    map_smul' := by
      intro c f
      apply sep
      intro h
      change h (b (c • f)) = h (c • b f)
      rw [map_smul, formula h (c • f), formula h f,
        LinearMap.smul_apply, smul_neg] }
  refine ⟨B, ?_, formula, fun f => two _ (formula f f)⟩
  intro i
  apply sep
  intro g
  change g (b (a i)) = g (z i)
  rw [formula]
  exact (show g (z i) = -(a i (b g)) by
    simpa only [hp, b] using expand (pick g) i).symm

end RayWitness
