import TavisRudd.Papers.Sym5FanoFamily.Arithmetic.PowerQuotient

/-!
# Testing an integral scalar on a primitive vector

If a rational scalar sends the whole lattice into itself, apply it to
one basis vector. A scalar of norm greater than one would express that
basis vector as a multiple of an element of the maximal ideal.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.Multiplier

variable {p : ℕ} [Fact p.Prime] {T V : Type*}
  [AddCommGroup T] [Module ℤ_[p] T] [Module.Free ℤ_[p] T] [Module.Finite ℤ_[p] T]
  [AddCommGroup V] [Module ℚ_[p] V]

/-- A scalar preserving a nonzero free lattice has norm at most one. -/
theorem norm_le_one {n : ℕ} (hr : Module.finrank ℤ_[p] T = n + 1)
    (j : T →+ V) (hinj : Function.Injective j)
    (hlin : ∀ (r : ℤ_[p]) (x : T), j (r • x) = (r : ℚ_[p]) • j x)
    (γ : ℚ_[p]) (h : ∀ x : T, γ • j x ∈ j.range) : ‖γ‖ ≤ 1 := by
  by_contra! hγ
  have hne : γ ≠ 0 := by
    intro he
    rw [he, norm_zero] at hγ
    exact not_lt_of_ge zero_le_one hγ
  have hi : ‖γ⁻¹‖ < 1 := by
    rw [norm_inv]
    exact inv_lt_one_of_one_lt₀ hγ
  let r : ℤ_[p] := ⟨γ⁻¹, hi.le⟩
  let B := Module.finBasisOfFinrankEq ℤ_[p] T hr
  obtain ⟨y, hy⟩ := h (B 0)
  have he : r • y = B 0 := by
    apply hinj
    rw [hlin, hy]
    exact inv_smul_smul₀ hne _
  have hm : r * B.equivFun y 0 = 1 := by
    have hcoord := congrArg (fun x => B.equivFun x 0) he
    simpa only [map_smul, Pi.smul_apply, smul_eq_mul, Module.Basis.equivFun_self,
      if_true] using hcoord
  have hlt := PadicInt.norm_lt_one_mul (z1 := B.equivFun y 0) (z2 := r) hi
  rw [mul_comm, hm, norm_one] at hlt
  exact lt_irrefl _ hlt

end TavisRudd.Papers.Sym5FanoFamily.Multiplier
