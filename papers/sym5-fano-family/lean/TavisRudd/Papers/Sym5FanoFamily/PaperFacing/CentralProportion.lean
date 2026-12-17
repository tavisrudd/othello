import TavisRudd.Papers.Sym5FanoFamily.PaperFacing.FrickeSample
import Mathlib.Data.Complex.Basic

/-!
# The conditional central proportion bound

The proof counts rational parameters. The two choices at each stage
are made separately for each input. A zero product never identifies
a predetermined factor.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.CentralProportion

open FrickeCount FrickeRatio FrickeSign FrickeSample

/-- A quadratic lower bound for the number of sifted pairs at each
sufficiently large real scale. This is the sieve input. -/
def sieve (h r p : ℕ) : Prop :=
  ∃ c X₀ : ℝ, 0 < c ∧ 0 < X₀ ∧ ∀ X : ℝ, X₀ ≤ X →
    ∃ s : Finset (ℕ × ℕ), sample h r p X s ∧ c*X^2 ≤ s.card

/-- A successful parameter on the open z-line with its sign, order
and nonzero rational class. The order predicate means order at least two. -/
def success (U : ℚ → Prop) (W : ℚ → ℤ) (double nonzero : ℚ → Prop)
    (H : ℝ) (z : ℚ) : Prop :=
  U z ∧ (height z : ℝ) ≤ H ∧ W z = 1 ∧ double z ∧ nonzero z

variable {h r p : ℕ} {W : ℚ → ℤ} {U double nonzero : ℚ → Prop}

/-- On a finite sample, exclude either bad endpoint before using
the central product. Both orientations must carry a rational class.
Parity turns a vanishing factor at a positive sign into the order bound. -/
theorem finite_bound (pr : primes h r p) (law : paired h W)
    (hw : W 27 = 1 ∨ W 27 = -1) (bad : Finset ℚ)
    (classes : ∀ z ∉ bad, U z ∧ nonzero z)
    (L : ℚ → ℂ) (parity : ∀ z, U z → W z = 1 → L z = 0 → double z)
    {X : ℝ} (pos : 0 < X) {s : Finset (ℕ × ℕ)} (hs : sample h r p X s)
    (transfer : ∀ i ∈ s, let z := parameter W r p i
      z ∉ bad → reverse z ∉ bad → nonzero z → L z * L (reverse z) = 0) :
    ∃ out : Finset ℚ, (∀ z ∈ out, success U W double nonzero (108*r*X) z) ∧
      s.card ≤ bad.card + out.card := by
  apply FrickeCount.separated s _ (injective pr W pos hs) (apart pr W pos hs) bad
  intro i hi a b
  obtain ⟨uf,cf⟩ := classes _ a
  obtain ⟨ur,cr⟩ := classes _ b
  obtain ⟨wf,wr,hf,hr⟩ := endpoints pr law hw pos hs i hi
  rcases mul_eq_zero.mp (transfer i hi a b cf) with left | right
  · exact Or.inl ⟨uf,hf,wf,parity _ uf wf left,cf⟩
  · exact Or.inr ⟨ur,hr,wr,parity _ ur wr right,cr⟩

/-- For all sufficiently large real H, a positive constant times H²
distinct rational parameters meet the three requirements. The local
sign law, sieve, exceptional set, rational classes, transfer and
functional equation remain hypotheses. -/
theorem lower (pr : primes h r p) (law : paired h W)
    (hw : W 27 = 1 ∨ W 27 = -1) (supply : sieve h r p) (bad : Finset ℚ)
    (classes : ∀ z ∉ bad, U z ∧ nonzero z)
    (L : ℚ → ℂ) (parity : ∀ z, U z → W z = 1 → L z = 0 → double z)
    (transfer : ∀ X : ℝ, 0 < X → ∀ s, sample h r p X s → ∀ i ∈ s,
      let z := parameter W r p i
      z ∉ bad → reverse z ∉ bad → nonzero z → L z * L (reverse z) = 0) :
    ∃ C H₀ : ℝ, 0 < C ∧ ∀ H : ℝ, H₀ ≤ H →
      ∃ out : Finset ℚ, (∀ z ∈ out, success U W double nonzero H z) ∧
        C*H^2 ≤ out.card := by
  obtain ⟨c,X₀,hc,h₀,large⟩ := supply
  have hr := (FrickeSign.product pr).1
  let D : ℝ := 108*r
  have hd : 0 < D := by unfold D; positivity
  refine ⟨c / (2*D^2), max X₀ (max 1 (2*bad.card/c)) * D, by positivity, ?_⟩
  intro H big
  let X := H / D
  obtain ⟨hx, rest⟩ := max_le_iff.mp ((le_div_iff₀ hd).mpr big)
  obtain ⟨one,cost⟩ := max_le_iff.mp rest
  have pos : 0 < X := h₀.trans_le hx
  have budget : 2*(bad.card : ℝ) ≤ c*X^2 := by
    have h : 2*(bad.card : ℝ) ≤ X*c := (div_le_iff₀ hc).mp cost
    have g : X ≤ X^2 := by nlinarith [show 1 ≤ X from one]
    exact h.trans (by rw [mul_comm]; exact mul_le_mul_of_nonneg_left g hc.le)
  obtain ⟨s,hs,sz⟩ := large X hx
  obtain ⟨out,good,hout⟩ := finite_bound pr law hw bad classes L parity pos hs
    (transfer X pos s hs)
  have scale : D * X = H := mul_div_cancel₀ _ hd.ne'
  change ∀ z ∈ out, success U W double nonzero (D * X) z at good
  rw [scale] at good
  refine ⟨out,good,?_⟩
  have cnt : (s.card : ℝ) ≤ bad.card + out.card := by exact_mod_cast hout
  rw [← scale, mul_pow D X]
  have e : c / (2 * D^2) * (D^2 * X^2) = c*X^2/2 := by field_simp
  rw [e]
  linarith

end TavisRudd.Papers.Sym5FanoFamily.CentralProportion
