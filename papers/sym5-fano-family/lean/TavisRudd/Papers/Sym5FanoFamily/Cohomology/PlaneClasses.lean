import TavisRudd.Papers.Sym5FanoFamily.Cohomology.BasisTransport
import TavisRudd.Papers.Sym5FanoFamily.Cohomology.GlobalClasses
import TavisRudd.Papers.Sym5FanoFamily.LinearAlgebra.Plane

/-!
# The lattice family represents its actual elements

Extending the two original cocycles linearly on the smaller lattice
gives a representative for every element of that lattice in rational
cohomology, in particular for the adapted basis vectors.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.PlaneClasses

open groupCohomology GlobalClasses BasisTransport
open scoped ModuleCat.Algebra

variable {p : ℕ} [Fact p.Prime] {G : Type} [Group G]
  {T : Rep ℤ_[p] G} {V : Rep ℚ_[p] G}
  (j : T →+ V) (hj : ∀ g x, j (T.ρ g x) = V.ρ g (j x))
  (b c : cocycles₁ T)

/-- The original pair of global rational classes. -/
noncomputable def pair : Fin 2 → H1 V :=
  ![rationalClass j hj b, rationalClass j hj c]

/-- The smaller lattice as a submodule of rational cohomology. -/
noncomputable def lattice : Submodule ℤ_[p] (H1 V) :=
  Submodule.span ℤ_[p] (Set.range (pair j hj b c))

/-- The rational plane in global cohomology. -/
noncomputable def plane : Submodule ℚ_[p] (H1 V) :=
  Submodule.span ℚ_[p] (Set.range (pair j hj b c))

/-- The class of any member of the linear family agrees with the
inclusion of its parameter into rational cohomology. -/
theorem represents (hlin : ∀ (r : ℤ_[p]) (x : T), j (r • x) = (r : ℚ_[p]) • j x)
    {M : Submodule ℤ_[p] (H1 V)}
    (E : Module.Basis (Fin 2) ℤ_[p] ((lattice j hj b c).submoduleOf M))
    (hE : ∀ i, ((E i : M) : H1 V) = pair j hj b c i)
    (n : (lattice j hj b c).submoduleOf M) :
    rationalClass j hj (family E b c n) = ((n : M) : H1 V) := by
  have h := E.sum_repr n
  rw [Fin.sum_univ_two] at h
  rw [← h, map_add, map_smul, map_smul, family, Module.Basis.constr_basis,
    Module.Basis.constr_basis]
  let r := E.repr n 0
  let s := E.repr n 1
  change rationalClass j hj (r • b + s • c) =
    (r : ℚ_[p]) • ((E 0 : M) : H1 V) + (s : ℚ_[p]) • ((E 1 : M) : H1 V)
  rw [hE, hE]
  change rationalClass j hj (r • b + s • c) =
    (r : ℚ_[p]) • rationalClass j hj b + (s : ℚ_[p]) • rationalClass j hj c
  unfold rationalClass
  rw [← map_smul, ← map_smul, ← map_add]
  apply congrArg
  apply Subtype.ext
  funext g
  change j (r • b g + s • c g) = (r : ℚ_[p]) • j (b g) + (s : ℚ_[p]) • j (c g)
  rw [map_add, hlin, hlin]

end TavisRudd.Papers.Sym5FanoFamily.PlaneClasses
