import TavisRudd.Papers.Sym5FanoFamily.LinearAlgebra.QuinticInertia
import TavisRudd.Papers.Sym5FanoFamily.LinearAlgebra.AffineInertia

/-!
# Four affine inertia actions on a six-dimensional torsor

Choose an origin and, for each generator, coordinates in which
its action on binary products is the upper unit transvection.
The product maps may differ. The geometric comparisons and the
passage from the fixed point counts to ramification are external.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.FourInertia

variable {p : ℕ} [Fact p.Prime] {V : Type*} [AddCommGroup V]
  [Module (ZMod p) V] [FiniteDimensional (ZMod p) V]

/-- Suppose four linear parts on a six-dimensional space over the
prime field of order p ≥ 7 each act on fivefold products by the
upper unit transvection, with nonzero pure first product in each
coordinate system. For arbitrary translations each affine action
on the p⁶ points has order p and fixes either zero or p points. -/
theorem bounds (hp : 7 ≤ p) (hd : Module.finrank (ZMod p) V = 6)
    (L : Fin 4 → Module.End (ZMod p) V) (b : Fin 4 → V)
    (a : Fin 4 → MultilinearMap (ZMod p) (fun _ : Fin 5 => Fin 2 → ZMod p) V)
    (hv : ∀ i, a i (fun _ => ![1, 0]) ≠ 0)
    (hu : ∀ i, FifthAction.Compatible (a i) (Quintic.upper (ZMod p)) (L i)) :
    Nat.card V = p ^ 6 ∧ ∀ i : Fin 4,
      orderOf (show Function.End V from fun x => L i x + b i) = p ∧
      (Nat.card {x : V // L i x + b i = x} = 0 ∨
       Nat.card {x : V // L i x + b i = x} = p) := by
  constructor
  · rw [Module.natCard_eq_pow_finrank (K := ZMod p), hd, Nat.card_eq_fintype_card, ZMod.card]
  intro i
  obtain ⟨hz, hn, hk⟩ := QuinticInertia.linear hp hd (L i) (a i) (hv i) (hu i)
  exact ⟨AffineInertia.order hp (L i) (b i) hz hn, AffineInertia.fixed (L i) (b i) hk⟩

end TavisRudd.Papers.Sym5FanoFamily.FourInertia
