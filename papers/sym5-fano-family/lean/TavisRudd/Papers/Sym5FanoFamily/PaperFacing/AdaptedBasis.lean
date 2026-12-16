import TavisRudd.Papers.Sym5FanoFamily.Arithmetic.ElementaryDivisors

/-!
# Order of the translation target from a lattice inclusion

Read the two exponents and the order of the quotient from one Smith
decomposition. The same exponents determine the two division targets.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.AdaptedBasis

variable {p : ℕ} [Fact p.Prime] {M : Type*} [AddCommGroup M] [Module ℤ_[p] M]
  [Module.IsTorsionFree ℤ_[p] M] {T : Type*} [AddCommGroup T] [Module ℤ_[p] T]
  [Module.Free ℤ_[p] T] [Module.Finite ℤ_[p] T]

/-- Choose the basis and recover s⁶ as the order of the two targets,
with s the actual index of the given lattice. -/
theorem order (N : Submodule ℤ_[p] M) [Finite (M ⧸ N)] (e : Module.Basis (Fin 2) ℤ_[p] N)
    (hr : Module.finrank ℤ_[p] T = 6) :
    ∃ (y : Module.Basis (Fin 2) ℤ_[p] N) (z : Module.Basis (Fin 2) ℤ_[p] M)
      (a : Fin 2 → ℕ), (∀ i, (y i : M) = (p : ℤ_[p]) ^ a i • z i) ∧
      Nat.card (M ⧸ N) = p ^ (a 0 + a 1) ∧
      Nat.card (QuotSMulTop ((p : ℤ_[p]) ^ a 0) T × QuotSMulTop ((p : ℤ_[p]) ^ a 1) T) =
        Nat.card (M ⧸ N) ^ 6 := by
  obtain ⟨y, z, a, h, hs⟩ := ElementaryDivisors.adapted N e
  exact ⟨y, z, a, h, hs, (PowerQuotient.card_pair hr (a 0) (a 1)).trans
    (congrArg (· ^ 6) hs.symm)⟩

end TavisRudd.Papers.Sym5FanoFamily.AdaptedBasis
