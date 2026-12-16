import TavisRudd.Papers.Sym5FanoFamily.Arithmetic.TateImage
import TavisRudd.Papers.Sym5FanoFamily.Arithmetic.FifthAction
import TavisRudd.Papers.Sym5FanoFamily.PaperFacing.Overlattice

/-!
# Division degree from a residual scalar

The Tate action is given in a basis. The two comparison maps express
the integral and residual determinant-twisted fifth powers. Both kernel
statements concern the same full Tate representation.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.TateLift

open MinusPower Overlattice
open groupCohomology GlobalClasses PlaneClasses BasisTransport FieldRestriction
open scoped Pointwise ModuleCat.Algebra

variable {p : ℕ} [Fact p.Prime] {Ω : Type} [Field Ω] [Algebra ℚ Ω]
  {T : Rep ℤ_[p] (Ω ≃ₐ[ℚ] Ω)} [TopologicalSpace T]
  {V : Rep ℚ_[p] (Ω ≃ₐ[ℚ] Ω)}

variable [IsGalois ℚ Ω] [Module.Free ℤ_[p] T] [Module.Finite ℤ_[p] T]
  [T2Space T] [ContinuousSMul ℤ_[p] T] [ContinuousAdd T]
  {A : Rep (ZMod p) (Ω ≃ₐ[ℚ] Ω)}

/-- Given the arithmetic comparisons and residual data, derive
the full scalar lift and the degree theorem for M. -/
theorem of_residual [Representation.IsIrreducible A.ρ]
    (hr : Module.finrank ℤ_[p] T = 6)
    (hp : 2 < p) (q : (Ω ≃ₐ[ℚ] Ω) →* (Tate p)ˣ) (hq : Continuous q)
    (hminus : ∃ g, reduce (q g).val = -1)
    (aT : MultilinearMap ℤ_[p] (fun _ : Fin 5 => Fin 2 → ℤ_[p]) T)
    (genT : Submodule.span ℤ_[p] (Set.range aT) = ⊤)
    (actT : ∀ g, FifthAction.Compatible aT (q g).val (T.ρ g))
    (aA : MultilinearMap (ZMod p) (fun _ : Fin 5 => Fin 2 → ZMod p) A)
    (genA : Submodule.span (ZMod p) (Set.range aA) = ⊤)
    (actA : ∀ g, FifthAction.Compatible aA (reduce (q g).val) (A.ρ g))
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
    (hspan : ∀ w : V, ∃ m : ℕ, ∃ x : T, (p : ℚ_[p]) ^ m • w = j x)
    (M : Submodule ℤ_[p] (H1 V)) (h : lattice j hj b c ≤ M)
    [Finite (M ⧸ (lattice j hj b c).submoduleOf M)] : Conclusion j hj b c M := by
  obtain ⟨z, hz⟩ := TateImage.lift hp q hq hminus
  have hT (n) (hn : n ∈ q.ker) : ∀ x : T, T.ρ n x = x := by
    have ht := actT n
    rw [MonoidHom.mem_ker.mp hn, Units.val_one] at ht
    exact FifthAction.trivial genT ht
  have hk (n) (hn : n ∈ q.ker) : ∀ x : A, A.ρ n x = x := by
    have ha := actA n
    rw [MonoidHom.mem_ker.mp hn, Units.val_one, reduce, map_one] at ha
    exact FifthAction.trivial genA ha
  have hs := actA z
  rw [hz, reduce, map_neg, map_one] at hs
  exact Overlattice.of_independent hr hp q hq hT hk z (TateImage.central q hz)
    (FifthAction.minus genA hs) u v hv hu hline s t hi b c hb hc e he j hj hinj hlin hspan M h

end TavisRudd.Papers.Sym5FanoFamily.TateLift
