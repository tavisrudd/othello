import TavisRudd.Papers.Sym5FanoFamily.Cohomology.KernelTest
import TavisRudd.Papers.Sym5FanoFamily.PaperFacing.Lift

/-!
# Saturation of the global cohomology plane

Suppose a subgroup fixes the lattice and the cocycles attain every
pair of lattice values on it. The rational plane then meets the image
of integral cohomology in exactly the integral span. Every allowed
combination admits a continuous representative.
The hypotheses on the image replace the paper's argument by clearing
denominators. Local Selmer conditions are separate.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.Saturation

open groupCohomology GlobalClasses
open scoped Pointwise ModuleCat.Algebra

variable {p : ℕ} [Fact p.Prime] {G : Type} [Group G] [TopologicalSpace G]
  {T : Rep ℤ_[p] G} [TopologicalSpace T] {V : Rep ℚ_[p] G}

/-- The global independence, intersection equality and continuous
integral witnesses for all rational combinations in the plane. -/
def Saturated (j : T →+ V) (hj : ∀ g x, j (T.ρ g x) = V.ρ g (j x))
    (b c : cocycles₁ T) : Prop :=
  let X := rationalClass j hj b
  let Y := rationalClass j hj c
  LinearIndependent ℚ_[p] ![X, Y] ∧
    (Submodule.span ℚ_[p] ({X, Y} : Set (H1 V)) : Set (H1 V)) ∩
      ((onH1 j hj).range : Set (H1 V)) =
        (Submodule.span ℤ_[p] ({X, Y} : Set (H1 V)) : Set (H1 V)) ∧
    ∀ α β : ℚ_[p],
      (α • X + β • Y ∈ (onH1 j hj).range ↔ ‖α‖ ≤ 1 ∧ ‖β‖ ≤ 1) ∧
      (‖α‖ ≤ 1 → ‖β‖ ≤ 1 → ∃ u : cocycles₁ T, Continuous u ∧
        α • X + β • Y = rationalClass j hj u)

variable [ContinuousSMul ℤ_[p] T] [ContinuousAdd T]

/-- Two integral coefficients give a continuous integral cocycle
representing the prescribed rational linear combination. -/
theorem sufficient (j : T →+ V) (hj : ∀ g x, j (T.ρ g x) = V.ρ g (j x))
    (hlin : ∀ (r : ℤ_[p]) (x : T), j (r • x) = (r : ℚ_[p]) • j x)
    (b c : cocycles₁ T) (hb : Continuous b) (hc : Continuous c)
    (α β : ℚ_[p]) (ha : ‖α‖ ≤ 1) (hd : ‖β‖ ≤ 1) :
    ∃ u : cocycles₁ T, Continuous u ∧
      α • rationalClass j hj b + β • rationalClass j hj c = rationalClass j hj u := by
  let r : ℤ_[p] := ⟨α, ha⟩
  let s : ℤ_[p] := ⟨β, hd⟩
  refine ⟨r • b + s • c, ?_, ?_⟩
  · exact ((continuous_const (y := r)).smul hb).add ((continuous_const (y := s)).smul hc)
  · unfold rationalClass
    rw [← map_smul, ← map_smul, ← map_add]
    apply congrArg
    apply Subtype.ext
    funext g
    change α • j (b g) + β • j (c g) = j (r • b g + s • c g)
    rw [map_add, hlin, hlin]

variable [Module.Free ℤ_[p] T] [Module.Finite ℤ_[p] T]

/-- In any positive finite free rank, the full joint image forces
independence and saturation in global rational H¹. -/
theorem of_joint {n : ℕ} (hr : Module.finrank ℤ_[p] T = n + 1)
    (C : Subgroup G) (hC : ∀ g ∈ C, ∀ x : T, T.ρ g x = x)
    (b c : cocycles₁ T) (hb : Continuous b) (hc : Continuous c)
    (hall : ∀ x y : T, ∃ g ∈ C, b g = x ∧ c g = y)
    (j : T →+ V) (hj : ∀ g x, j (T.ρ g x) = V.ρ g (j x))
    (hinj : Function.Injective j)
    (hlin : ∀ (r : ℤ_[p]) (x : T), j (r • x) = (r : ℚ_[p]) • j x)
    (hspan : ∀ w : V, ∃ m : ℕ, ∃ x : T, (p : ℚ_[p]) ^ m • w = j x) :
    Saturated j hj b c := by
  let B := Module.finBasisOfFinrankEq ℤ_[p] T hr
  have criterion (α β : ℚ_[p]) :
      α • rationalClass j hj b + β • rationalClass j hj c ∈ (onH1 j hj).range ↔
        ‖α‖ ≤ 1 ∧ ‖β‖ ≤ 1 := by
    refine ⟨KernelTest.necessary C b c hr j hj hinj hlin hspan hC hall, ?_⟩
    rintro ⟨ha, hd⟩
    obtain ⟨u, -, hu⟩ := sufficient j hj hlin b c hb hc α β ha hd
    exact (mem_range j hj _).mpr ⟨u, hu⟩
  refine ⟨KernelTest.independent C b c j hj hinj hspan hC hall (B 0) (B.ne_zero 0),
    ?_, fun α β => ⟨criterion α β, sufficient j hj hlin b c hb hc α β⟩⟩
  ext z
  constructor
  · rintro ⟨hz, hi⟩
    obtain ⟨α, β, rfl⟩ := Submodule.mem_span_pair.mp hz
    obtain ⟨ha, hd⟩ := (criterion α β).mp hi
    exact Submodule.mem_span_pair.mpr ⟨⟨α, ha⟩, ⟨β, hd⟩, rfl⟩
  · intro hz
    obtain ⟨r, s, rfl⟩ := Submodule.mem_span_pair.mp hz
    exact ⟨Submodule.mem_span_pair.mpr ⟨(r : ℚ_[p]), (s : ℚ_[p]), rfl⟩,
      (criterion r s).mpr ⟨r.property, s.property⟩⟩

variable [CompactSpace G] {Q : Type*} [Group Q] [TopologicalSpace Q] [T1Space Q]
  [T2Space T] {A : Rep (ZMod p) G}

/-- For the rank-six application, deduce saturation from the two
independent residual classes and the full-kernel comparison data. -/
theorem of_independent [Representation.IsIrreducible A.ρ]
    (hr : Module.finrank ℤ_[p] T = 6)
    (hp : 2 < p) (q : G →* Q) (hq : Continuous q)
    (hT : ∀ n ∈ q.ker, ∀ x : T, T.ρ n x = x)
    (hk : ∀ n ∈ q.ker, ∀ x : A, A.ρ n x = x)
    (z : G) (hz : ∀ g, Commute (q z) (q g)) (hs : ∀ x : A, A.ρ z x = -x)
    (u : G) (v : A) (hv : v ≠ 0) (hu : A.ρ u v = v)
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
    Saturated j hj b c :=
  of_joint (n := 5) hr q.ker hT b c hb hc
    (Lift.integral_image hp q hq hT hk z hz hs u v hv hu hline s t hi b c hb hc e he)
    j hj hinj hlin hspan

end TavisRudd.Papers.Sym5FanoFamily.Saturation
