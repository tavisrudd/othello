import Mathlib.Algebra.Algebra.Basic
import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Algebra.Field.Basic

/-!
The residual associative pairing behind C1733. Arithmetic freeness,
the socle description and the period inputs are separate hypotheses.
-/
namespace PeriodTest

variable {K R : Type*} [Field K] [CommRing R] [Algebra K R]

/-- All products of n members of the maximal ideal kill x. -/
def killed (m : R → Prop) : ℕ → R → Prop
  | 0, x => x = 0
  | n+1, x => ∀ a, m a → killed m n (a*x)

theorem reach (m : R → Prop) (n : ℕ) (x : R)
    (hx : x ≠ 0) (hn : killed m n x) :
    ∃ y, y*x ≠ 0 ∧ ∀ a, m a → a*(y*x) = 0 := by
  induction n generalizing x with
  | zero => exact (hx hn).elim
  | succ n ih =>
    by_cases h : ∀ a, m a → a*x = 0
    · exact ⟨1, by simpa only [one_mul], by simpa only [one_mul]⟩
    · have hex : ∃ a, m a ∧ a*x ≠ 0 := by
        by_contra e
        exact h fun a ha => by
          by_contra nz
          exact e ⟨a, ha, nz⟩
      obtain ⟨a, ha, nz⟩ := hex
      obtain ⟨y, hy, hy'⟩ := ih (a*x) nz (hn a ha)
      exact ⟨y*a, by rwa [mul_assoc], by simpa only [mul_assoc] using hy'⟩

/-- Full pairing on the local algebra, allowing redundant tests. -/
theorem detect {I : Type*} (word : I → R) (onto : Function.Surjective word)
    (L : R →ₗ[K] K) (m : R → Prop) (n : ℕ) (nil : ∀ x, killed m n x)
    (j : R) (hj : j ≠ 0)
    (line : ∀ x, (∀ a, m a → a*x = 0) → ∃ c : K, x = c • j)
    (stable : ∀ y, ∃ c : K, y*j = c • j) :
    (∀ x : R, (∀ i, L (word i * x) = 0) → x = 0) ↔ L j ≠ 0 := by
  constructor
  · intro h he
    apply hj
    apply h
    intro i
    obtain ⟨c,hc⟩ := stable (word i)
    rw [hc, map_smul, he, smul_zero]
  · intro h x hx
    by_contra nz
    obtain ⟨y, hy, hy'⟩ := reach m n x nz (nil x)
    obtain ⟨c,hc⟩ := line _ hy'
    obtain ⟨i,rfl⟩ := onto y
    have eq := hx i
    rw [hc, map_smul, smul_eq_mul] at eq
    have hzero := (mul_eq_zero.mp eq).resolve_right h
    exact hy (by rw [hc, hzero, zero_smul])

/-- Fourth difference on a rank-one operator. The two rows can
be conjugates, or can come from different period tests. -/
def fourth (c : K) (a b : ℕ → K) : K :=
  c * (a 4 * b 0 - 4 * a 3 * b 1 + 6 * a 2 * b 2 -
       4 * a 1 * b 3 + a 0 * b 4)

theorem fourth_detect (c : K) (hc : c ≠ 0) (h6 : (6 : K) ≠ 0)
    (a b : ℕ → K) (a0 : a 0 = 0) (b0 : b 0 = 0)
    (a1 : a 1 = 0) (b1 : b 1 = 0) :
    fourth c a b ≠ 0 ↔ a 2 ≠ 0 ∧ b 2 ≠ 0 := by
  simp [fourth, hc, h6, a0, a1, b0, b1, mul_eq_zero]

end PeriodTest
