import Mathlib.Algebra.Group.ForwardDiff
import Mathlib.LinearAlgebra.Multilinear.Basic

/-!
# Finite differences of a multilinear product on a line

In degree d only the full subset contributes to the d-th difference.
The factors need not be symmetric.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.ProductDifference

open scoped fwdDiff

variable {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W]

/-- Differences of a variable coefficient times a fixed vector. -/
theorem scalar (n : ℕ) (f : K → K) (w : W) (t : K) :
    (Δ_[1]^[n] (fun r => f r • w)) t = (Δ_[1]^[n] f) t • w := by
  induction n generalizing t with
  | zero => rfl
  | succ n ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply']
    simp only [fwdDiff, ih, sub_smul]

/-- The top difference on a line is the factorial times the leading product. -/
theorem top {d : ℕ} (a : MultilinearMap K (fun _ : Fin d => V) W) (x y : V) (t : K) :
    (Δ_[1]^[d] (fun r : K => a (fun _ => r • y + x))) t =
      (d.factorial : K) • a (fun _ => y) := by
  let v (s : Finset (Fin d)) := s.piecewise (fun _ => y) (fun _ => x)
  have expansion : (fun r : K => a (fun _ => r • y + x)) =
      ∑ s : Finset (Fin d), fun r : K => r ^ s.card • a (v s) := by
    funext r
    rw [Finset.sum_apply, ← show (fun _ : Fin d => r • y) + (fun _ => x) =
      (fun _ => r • y + x) from rfl, a.map_add_univ]
    refine Finset.sum_congr rfl fun s _ => ?_
    have e := a.map_piecewise_smul (fun _ => r) (v s) s
    rw [Finset.prod_const] at e
    rw [← e]
    apply congrArg a
    funext i
    by_cases hi : i ∈ s <;> simp [v, hi]
  rw [expansion, fwdDiff_iter_finsetSum, Finset.sum_apply, Finset.sum_eq_single_of_mem
    Finset.univ (Finset.mem_univ _)]
  · simp only [Finset.card_univ, Fintype.card_fin]
    rw [scalar d (fun r : K => r ^ d), fwdDiff_iter_eq_factorial]
    simp [v]
  · intro s _ h
    have lt : s.card < d := by
      simpa using Finset.card_lt_card (Finset.ssubset_univ_iff.mpr h)
    rw [scalar d (fun r : K => r ^ s.card), fwdDiff_iter_pow_eq_zero_of_lt lt]
    simp

/-- Along an orbit parametrized by translation, the transvection
minus identity acts as forward difference. -/
theorem orbit (L : Module.End K W) (f : K → W) (h : ∀ r, L (f r) = f (r + 1))
    (n : ℕ) (t : K) : ((L - 1) ^ n) (f t) = (Δ_[1]^[n] f) t := by
  induction n generalizing t with
  | zero => rfl
  | succ n ih =>
    rw [pow_succ, Module.End.mul_apply, LinearMap.sub_apply, Module.End.one_apply,
      h, map_sub, ih, ih, Function.iterate_succ_apply']
    rfl

end TavisRudd.Papers.Sym5FanoFamily.ProductDifference
