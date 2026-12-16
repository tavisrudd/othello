import TavisRudd.Papers.Sym5FanoFamily.Arithmetic.Quintic
import TavisRudd.Papers.Sym5FanoFamily.LinearAlgebra.ChainAction
import Mathlib.Data.Nat.Prime.Factorial
import Mathlib.Algebra.Field.ZMod

/-!
# The residual quintic module in characteristic at least seven

The transvection and Weyl formulas on a single affine orbit suffice
to prove irreducibility, the fixed line and generation by products.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.QuinticAction

open Quintic

variable {p : ℕ} [Fact p.Prime] {G V : Type*} [Group G] [AddCommGroup V]
  [Module (ZMod p) V] [FiniteDimensional (ZMod p) V]

/-- A nonzero starting product gives a full chain. In particular
the products span without an independent generation hypothesis. -/
theorem criteria (hp : 7 ≤ p) (hd : Module.finrank (ZMod p) V = 6)
    (ρ : Representation (ZMod p) G V) (u w : G)
    (a : MultilinearMap (ZMod p) (fun _ : Fin 5 => Fin 2 → ZMod p) V)
    (hv : a (fun _ => ![0, 1]) ≠ 0)
    (hu : FifthAction.Compatible a (upper (ZMod p)) (ρ u))
    (hw : FifthAction.Compatible a (weyl (ZMod p)) (ρ w)) :
    Representation.IsIrreducible ρ ∧ Submodule.span (ZMod p) (Set.range a) = ⊤ ∧
      ∃ y : V, y ≠ 0 ∧ ρ u y = y ∧ ∀ x, ρ u x = x → ∃ c : ZMod p, x = c • y := by
  let N := ρ u - 1
  let v := a (fun _ => ![0, 1])
  let c : ZMod p := Nat.factorial 5
  have hc : c ≠ 0 := by
    unfold c
    rw [Ne, ZMod.natCast_eq_zero_iff, (Fact.out : p.Prime).dvd_factorial]
    omega
  have ret : ρ w ((N ^ (5 : ℕ)) v) = c • v := by
    unfold N v c
    rw [difference a _ hu, map_smul, exchange a _ hw]
  have hn : (N ^ (5 : ℕ)) v ≠ 0 := by
    intro h
    rw [h, map_zero] at ret
    exact smul_ne_zero hc hv ret.symm
  have hz := sixth a _ hu
  obtain ⟨hir, hline⟩ := ChainAction.simple ρ u w N rfl (d := 5) hd v hn hz c hc ret
  refine ⟨hir, ?_, hline⟩
  apply (FullChain.ranks (d := 5) hd hn hz).1
  intro j
  suffices h : ∀ t : ZMod p, (N ^ j) (a (fun _ => ![t, 1])) ∈
      Submodule.span (ZMod p) (Set.range a) from h 0
  induction j with
  | zero => exact fun t => Submodule.subset_span ⟨_, rfl⟩
  | succ j ih =>
    intro t
    rw [pow_succ, Module.End.mul_apply, show N = ρ u - 1 from rfl,
      LinearMap.sub_apply, Module.End.one_apply, translate a _ hu, map_sub]
    exact Submodule.sub_mem _ (ih _) (ih _)

end TavisRudd.Papers.Sym5FanoFamily.QuinticAction
