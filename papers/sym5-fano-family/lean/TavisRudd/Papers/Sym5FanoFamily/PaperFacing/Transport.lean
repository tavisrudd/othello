import TavisRudd.Papers.Sym5FanoFamily.Cohomology.BasisTransport
import TavisRudd.Papers.Sym5FanoFamily.PaperFacing.AdaptedBasis
import TavisRudd.Papers.Sym5FanoFamily.PaperFacing.ExactLattice

/-!
# The prescribed inclusion and the original cocycles

Extend the initial pair linearly to the smaller lattice N. The Smith
basis of N changes the cocycles, but their joint image persists on
the same kernel. A single field realizes precisely the larger lattice
M in the resulting rational coordinates.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.Transport

open groupCohomology Denominators Combination Witness BasisTransport
open scoped Pointwise

variable {p : ℕ} [Fact p.Prime] {M : Type*} [AddCommGroup M] [Module ℤ_[p] M]

/-- The rational coefficients in the adapted basis of N represent an
element of M in its corresponding basis w. -/
def Coordinates (w : Module.Basis (Fin 2) ℤ_[p] M) (a : Fin 2 → ℕ) (α β : ℚ_[p]) : Prop :=
  ∃ m : M, (w.equivFun m 0 : ℚ_[p]) = α * (p : ℚ_[p]) ^ a 0 ∧
    (w.equivFun m 1 : ℚ_[p]) = β * (p : ℚ_[p]) ^ a 1

/-- The two norm bounds characterize the image of the actual lattice. -/
theorem coordinates_iff (w : Module.Basis (Fin 2) ℤ_[p] M) (a : Fin 2 → ℕ) (α β : ℚ_[p]) :
    Coordinates w a α β ↔ InLattice (a 0) (a 1) α β := by
  constructor
  · rintro ⟨m, h₀, h₁⟩
    unfold InLattice
    rw [← h₀, ← h₁]
    exact ⟨(w.equivFun m 0).property, (w.equivFun m 1).property⟩
  · intro h
    let r : ℤ_[p] := ⟨α * (p : ℚ_[p]) ^ a 0, h.1⟩
    let s : ℤ_[p] := ⟨β * (p : ℚ_[p]) ^ a 1, h.2⟩
    refine ⟨w.equivFun.symm ![r, s], ?_⟩
    rw [w.equivFun.apply_symm_apply]
    exact ⟨rfl, rfl⟩

variable {Ω : Type} [Field Ω] [Algebra ℚ Ω]
  {T : Rep ℤ_[p] (Ω ≃ₐ[ℚ] Ω)} [TopologicalSpace T]
  {V : Rep ℚ_[p] (Ω ≃ₐ[ℚ] Ω)}

/-- A single number field attains the degree bound for the adapted
pair. Every competing degree is divisible by the sixth power of the
index. The criterion covers all rational combinations at once. -/
def Realizes (w : Module.Basis (Fin 2) ℤ_[p] M) (a : Fin 2 → ℕ) (index : ℕ)
    (j : T →+ V) (hj : ∀ g x, j (T.ρ g x) = V.ρ g (j x)) (b c : cocycles₁ T) : Prop :=
  (∃ K : IntermediateField ℚ Ω, FiniteDimensional ℚ K ∧
    Module.finrank ℚ K = index ^ 6 ∧ K.fixingSubgroup = Stabilizer.pair b c (a 0) (a 1) ∧
    ∀ α β : ℚ_[p],
      (Integral K.fixingSubgroup j hj b c α β ↔ Coordinates w a α β) ∧
      (Coordinates w a α β → Pointwise K.fixingSubgroup j hj b c α β)) ∧
  ∀ L : IntermediateField ℚ Ω, FiniteDimensional ℚ L →
    IntegralOver L.fixingSubgroup j hj (a 0) b → IntegralOver L.fixingSubgroup j hj (a 1) c →
    index ^ 6 ∣ Module.finrank ℚ L

variable [Module.IsTorsionFree ℤ_[p] M] [IsGalois ℚ Ω]
  [Module.Finite ℤ_[p] T] [Module.Free ℤ_[p] T] [T2Space T]
  [ContinuousSMul ℤ_[p] T] [ContinuousAdd T]

/-- The joint image of the initial pair suffices for every finite-index
extension of the original lattice. -/
theorem of_joint (N : Submodule ℤ_[p] M) [Finite (M ⧸ N)]
    (E : Module.Basis (Fin 2) ℤ_[p] N) (hr : Module.finrank ℤ_[p] T = 6)
    (C : Subgroup (Ω ≃ₐ[ℚ] Ω)) [C.Normal] (hC : ∀ g ∈ C, ∀ x : T, T.ρ g x = x)
    (b c : cocycles₁ T) (hb : Continuous b) (hc : Continuous c)
    (hall : ∀ x y : T, ∃ g ∈ C, b g = x ∧ c g = y)
    (j : T →+ V) (hj : ∀ g x, j (T.ρ g x) = V.ρ g (j x))
    (hinj : Function.Injective j)
    (hlin : ∀ (r : ℤ_[p]) (x : T), j (r • x) = (r : ℚ_[p]) • j x)
    (hspan : ∀ w : V, ∃ m : ℕ, ∃ x : T, (p : ℚ_[p]) ^ m • w = j x) :
    ∃ (y : Module.Basis (Fin 2) ℤ_[p] N) (w : Module.Basis (Fin 2) ℤ_[p] M)
      (a : Fin 2 → ℕ), (∀ i, (y i : M) = (p : ℤ_[p]) ^ a i • w i) ∧
      Nat.card (M ⧸ N) = p ^ (a 0 + a 1) ∧
      Realizes w a (Nat.card (M ⧸ N)) j hj (family E b c (y 0)) (family E b c (y 1)) := by
  obtain ⟨y, w, a, hdiag, hs, -⟩ := AdaptedBasis.order N E hr
  refine ⟨y, w, a, hdiag, hs, ?_⟩
  let B := family E b c
  have hB := BasisTransport.continuous E b c hb hc
  have hy := joint E y b c C hall
  constructor
  · have hamb (x v : T) : ∃ g, B (y 0) g = x ∧ B (y 1) g = v := by
      obtain ⟨g, -, hg⟩ := hy x v
      exact ⟨g, hg⟩
    obtain ⟨K, hK, hd, hfix, h₀, h₁⟩ := Realization.exists_field hr (B (y 0)) (B (y 1))
      (hB _) (hB _) hamb j hj (a 0) (a 1)
    refine ⟨K, hK, hd.trans (congrArg (· ^ 6) hs.symm), hfix, ?_⟩
    intro α β
    have he := ExactLattice.criterion hr C hC j hj hinj hlin hspan (B (y 0)) (B (y 1))
      hy K.fixingSubgroup (a 0) (a 1) hfix h₀ h₁ α β
    exact ⟨he.1.trans (coordinates_iff w a α β).symm, he.2 ∘ (coordinates_iff w a α β).mp⟩
  · intro L hL h₀ h₁
    exact (Division.degree_dvd hr C hC (B (y 0)) (B (y 1)) hy j hj hinj hspan L
      (a 0) (a 1) (Nat.card (M ⧸ N)) hs h₀ h₁).1

variable {Q : Type*} [Group Q] [TopologicalSpace Q] [T1Space Q]
  {A : Rep (ZMod p) (Ω ≃ₐ[ℚ] Ω)}

/-- From independence in the initial basis, derive exact realization
and degree divisibility with the actual quotient order. -/
theorem of_independent [Representation.IsIrreducible A.ρ]
    (N : Submodule ℤ_[p] M) [Finite (M ⧸ N)] (E : Module.Basis (Fin 2) ℤ_[p] N)
    (hr : Module.finrank ℤ_[p] T = 6)
    (hp : 2 < p) (q : (Ω ≃ₐ[ℚ] Ω) →* Q) (hq : Continuous q)
    (hT : ∀ n ∈ q.ker, ∀ x : T, T.ρ n x = x)
    (hk : ∀ n ∈ q.ker, ∀ x : A, A.ρ n x = x)
    (z : Ω ≃ₐ[ℚ] Ω) (hz : ∀ g, Commute (q z) (q g)) (hs : ∀ x : A, A.ρ z x = -x)
    (u : Ω ≃ₐ[ℚ] Ω) (v : A) (hv : v ≠ 0) (hu : A.ρ u v = v)
    (hline : ∀ x, A.ρ u x = x → ∃ a : ZMod p, x = a • v)
    (s t : cocycles₁ A) (hi : LinearIndependent (ZMod p) ![H1π A s, H1π A t])
    (b c : cocycles₁ T) (hb : Continuous b) (hc : Continuous c)
    (e : (T ⧸ (p : ℤ_[p]) • (⊤ : Submodule ℤ_[p] T)) ≃+ A)
    (he : ∀ n ∈ q.ker, e (Submodule.Quotient.mk (b n)) = s n ∧
      e (Submodule.Quotient.mk (c n)) = t n)
    (j : T →+ V) (hj : ∀ g x, j (T.ρ g x) = V.ρ g (j x))
    (hinj : Function.Injective j)
    (hlin : ∀ (r : ℤ_[p]) (x : T), j (r • x) = (r : ℚ_[p]) • j x)
    (hspan : ∀ w : V, ∃ m : ℕ, ∃ x : T, (p : ℚ_[p]) ^ m • w = j x) :
    ∃ (y : Module.Basis (Fin 2) ℤ_[p] N) (w : Module.Basis (Fin 2) ℤ_[p] M)
      (a : Fin 2 → ℕ), (∀ i, (y i : M) = (p : ℤ_[p]) ^ a i • w i) ∧
      Nat.card (M ⧸ N) = p ^ (a 0 + a 1) ∧
      Realizes w a (Nat.card (M ⧸ N)) j hj (family E b c (y 0)) (family E b c (y 1)) :=
  of_joint N E hr q.ker hT b c hb hc
    (Lift.integral_image hp q hq hT hk z hz hs u v hv hu hline s t hi b c hb hc e he)
    j hj hinj hlin hspan

end TavisRudd.Papers.Sym5FanoFamily.Transport
