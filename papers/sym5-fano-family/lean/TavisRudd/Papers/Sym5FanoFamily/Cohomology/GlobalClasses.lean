import TavisRudd.Papers.Sym5FanoFamily.Cohomology.Denominators

/-!
# Changing coefficients in global degree one

The coefficient map need only be additive and equivariant. Its map
on ordinary global cohomology is constructed by descent and need
not be injective.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.GlobalClasses

open groupCohomology

variable {p : ℕ} [Fact p.Prime] {G : Type} [Group G]
  {T : Rep ℤ_[p] G} {V : Rep ℚ_[p] G}

/-- Include the values of an integral cocycle in the rational module. -/
noncomputable def includeCocycle (j : T →+ V) (hj : ∀ g x, j (T.ρ g x) = V.ρ g (j x))
    (b : cocycles₁ T) : cocycles₁ V :=
  ⟨fun g => j (b g), (mem_cocycles₁_iff _).mpr fun g h => by
    change j (b (g * h)) = V.ρ g (j (b h)) + j (b g)
    rw [(mem_cocycles₁_iff b).mp b.property, map_add, hj]⟩

variable (j : T →+ V) (hj : ∀ g x, j (T.ρ g x) = V.ρ g (j x))

/-- The rational class of the included cocycle. -/
noncomputable def rationalClass (b : cocycles₁ T) : H1 V :=
  H1π V (includeCocycle j hj b)

/-- The coefficient map descends to cohomology because it sends a
coboundary with witness x to the coboundary with witness j(x). -/
theorem exists_map :
    ∃ F : H1 T →+ H1 V, ∀ b : cocycles₁ T, F (H1π T b) = rationalClass j hj b := by
  have surj : Function.Surjective (H1π T) := by
    intro x
    exact H1_induction_on x (fun b => ⟨b, rfl⟩)
  let f := fun x => rationalClass j hj (Function.surjInv surj x)
  have hf (b : cocycles₁ T) : f (H1π T b) = rationalClass j hj b := by
    obtain ⟨x, hx⟩ := (H1π_eq_iff _ _).mp (Function.rightInverse_surjInv surj (H1π T b))
    apply (H1π_eq_iff _ _).mpr
    refine ⟨j x, ?_⟩
    funext g
    change V.ρ g (j x) - j x = j ((Function.surjInv surj (H1π T b)) g) - j (b g)
    rw [← hj, ← map_sub, ← map_sub]
    exact congrArg j (congrFun hx g)
  refine ⟨{ toFun := f, map_zero' := ?_, map_add' := ?_ }, hf⟩
  · rw [← show H1π T 0 = 0 from map_zero (H1π T).hom, hf, rationalClass]
    have hz : includeCocycle j hj 0 = 0 := by
      apply Subtype.ext
      funext g
      exact map_zero j
    rw [hz, map_zero]
  · intro x y
    obtain ⟨b, rfl⟩ := surj x
    obtain ⟨c, rfl⟩ := surj y
    rw [← map_add, hf, hf, hf]
    unfold rationalClass
    rw [← map_add]
    apply congrArg
    apply Subtype.ext
    funext g
    exact map_add j (b g) (c g)

/-- The map on ordinary H¹ induced by the coefficient inclusion. -/
noncomputable def onH1 : H1 T →+ H1 V := (exists_map j hj).choose

/-- The induced map agrees with inclusion on every representative. -/
theorem onH1_apply (u : cocycles₁ T) :
    onH1 j hj (H1π T u) = rationalClass j hj u :=
  (exists_map j hj).choose_spec u

/-- The image on H¹ consists exactly of classes of included integral cocycles. -/
theorem mem_range (x : H1 V) :
    x ∈ (onH1 j hj).range ↔ ∃ u : cocycles₁ T, x = rationalClass j hj u := by
  have h := onH1_apply j hj
  constructor
  · rintro ⟨y, rfl⟩
    exact H1_induction_on y (fun b => ⟨b, h b⟩)
  · rintro ⟨u, rfl⟩
    exact ⟨H1π T u, h u⟩

end TavisRudd.Papers.Sym5FanoFamily.GlobalClasses
