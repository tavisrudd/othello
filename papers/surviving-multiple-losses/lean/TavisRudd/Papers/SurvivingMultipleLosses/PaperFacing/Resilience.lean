import TavisRudd.Papers.SurvivingMultipleLosses.LinearAlgebra.Projection

/-!
# Whole-block losses

The selected list is indexed by I, with vulnerable subfamily U. A
failure deletes all coefficients at each of its indices. No comparison
of the images of distinct blocks is used.
-/

namespace TavisRudd.Papers.SurvivingMultipleLosses.Resilience

open Projection

variable {K I V : Type*} [Field K] [AddCommGroup V] [Module K V]
    {E : I → Type*} [∀ i, AddCommGroup (E i)] [∀ i, Module K (E i)]

/-- For a spanning list, resilience to at most k vulnerable losses
is equivalent to joint surjectivity for each permitted projection. -/
theorem resilience [Fintype I] (W : ∀ i, E i →ₗ[K] V) (U : Set I) (k : ℕ)
    (onto : Function.Surjective (blockSum W)) :
    (∀ F : Finset I, (F : Set I) ⊆ U → F.card ≤ k → survives (blockSum W) F) ↔
    (∀ F : Finset I, (F : Set I) ⊆ U → F.card ≤ k →
      Function.Surjective (project (blockSum W) F)) := by
  exact forall_congr' fun F => forall_congr' fun _ => forall_congr' fun _ =>
    criterion (blockSum W) onto F

/-- Empty loss asks for the original spanning condition. -/
theorem empty_loss (W : (∀ i, E i) →ₗ[K] V) :
    survives W ∅ ↔ Function.Surjective W := by
  constructor
  · intro h v
    obtain ⟨x,hx,_⟩ := h v
    exact ⟨x,hx⟩
  · intro h v
    obtain ⟨x,hx⟩ := h v
    exact ⟨x,hx,fun _ hi => False.elim hi⟩

/-- Losing all indices leaves precisely the zero space. -/
theorem full_loss (W : (∀ i, E i) →ₗ[K] V) :
    survives W Set.univ ↔ ∀ v : V, v = 0 := by
  constructor
  · intro h v
    obtain ⟨x,hx,h0⟩ := h v
    have e : x = 0 := funext fun i => h0 i (Set.mem_univ _)
    rw [← hx,e,map_zero]
  · intro h v
    exact ⟨0,(map_zero W).trans (h v).symm,fun _ _ => rfl⟩

/-- In the single-loss case each prescribed block value is realized
by one relation. The relation may vary with the index and value. -/
theorem single_loss (W : (∀ i, E i) →ₗ[K] V) (onto : Function.Surjective W) :
    (∀ i : I, survives W {i}) ↔
    ∀ (i : I) (y : E i), ∃ z : LinearMap.ker W, z.val i = y := by
  classical
  constructor
  · intro h i y
    let x : ∀ j, E j := Function.update 0 i y
    obtain ⟨z,hz⟩ := (criterion W onto {i}).mp (h i) (fun j => x j.val)
    refine ⟨z, ?_⟩
    have e : z.val i = x i := congrFun hz ⟨i,rfl⟩
    simpa [x] using e
  · intro h i
    apply (criterion W onto {i}).mpr
    intro y
    obtain ⟨z,hz⟩ := h i (y ⟨i,rfl⟩)
    refine ⟨z, ?_⟩
    funext j
    obtain ⟨j,hj⟩ := j
    change j = i at hj
    subst j
    exact hz

end TavisRudd.Papers.SurvivingMultipleLosses.Resilience
