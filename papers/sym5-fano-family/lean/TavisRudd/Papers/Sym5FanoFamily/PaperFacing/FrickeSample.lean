import TavisRudd.Papers.Sym5FanoFamily.Arithmetic.FrickeBox
import TavisRudd.Papers.Sym5FanoFamily.Arithmetic.FrickeSign

/-!
# The positively signed sample on the z-line

The sign comparison is assumed only for eligible oriented fractions.
The progression sieve supplies the sample separately.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.FrickeSample

open FrickeSign FrickeBox FrickeCount FrickeRatio ArithmeticFunction
open scoped ArithmeticFunction.Moebius

/-- The local sign calculation needed on the rectangular sample. -/
def paired (h : ℕ) (W : ℚ → ℤ) : Prop :=
  ∀ x y : ℕ, 0 < x → 0 < y → Nat.Coprime x y → Squarefree x → Squarefree y →
    x ≡ 1 [MOD h] → y ≡ 1 [MOD h] → (1:ℚ)/2 ≤ (x:ℚ)/y → (x:ℚ)/y ≤ 4 →
    W (point x y) = W 27 * μ x * μ y ∧ W (point y x) = W 27 * μ x * μ y

/-- Each input has one selected forward parameter. -/
def parameter (W : ℚ → ℤ) (r p : ℕ) (i : ℕ × ℕ) : ℚ :=
  point (multiplier (W 27) r p i.1 i.2 * i.1) i.2

/-- Both the progression conditions and the scale constraints hold
throughout the finite sample. -/
def sample (h r p : ℕ) (X : ℝ) (s : Finset (ℕ × ℕ)) : Prop :=
  ∀ i ∈ s, sifted h r p i.1 i.2 ∧ box r X i.1 i.2

/-- The chosen multiplier is one of the two prescribed multipliers. -/
theorem choice (w : ℤ) (r p t y : ℕ) :
    multiplier w r p t y = r ∨ multiplier w r p t y = p := by
  unfold multiplier
  split <;> simp

variable {h r p : ℕ} {W : ℚ → ℤ} {X : ℝ} {s : Finset (ℕ × ℕ)}

/-- Divisibility recovers the multiplier after the oriented fraction
has recovered numerator and denominator. -/
theorem injective (pr : primes h r p) (W : ℚ → ℤ) (pos : 0 < X)
    (hs : sample h r p X s) : Set.InjOn (parameter W r p) s := by
  intro i hi j hj eq
  have hr := (product pr).1
  have hl := pr.2.2.2.1
  have hu := pr.2.2.2.2.1
  have ci := choice (W 27) r p i.1 i.2
  have cj := choice (W 27) r p j.1 j.2
  have a := valid pr (hs i hi).1 ci
  have b := valid pr (hs j hj).1 cj
  have yi := (bounds hr hl hu ci pos (hs i hi).2).2.1
  have yj := (bounds hr hl hu cj pos (hs j hj).2).2.1
  have e := recover hr pr.2.1 hl a.1 b.1 ci cj yi yj a.2.1 b.2.1 eq
  exact Prod.ext e.1 e.2

/-- The selected orientation and its reverse both have sign one
and height at most 108rX, without evaluating W(27). -/
theorem endpoints (pr : primes h r p) (law : paired h W)
    (hw : W 27 = 1 ∨ W 27 = -1) (pos : 0 < X) (hs : sample h r p X s)
    (i : ℕ × ℕ) (hi : i ∈ s) :
    let z := parameter W r p i
    W z = 1 ∧ W (reverse z) = 1 ∧ (height z : ℝ) ≤ 108*r*X ∧
      (height (reverse z) : ℝ) ≤ 108*r*X := by
  obtain ⟨sf,bx⟩ := hs i hi
  have cm := choice (W 27) r p i.1 i.2
  obtain ⟨_,cop,sx,sy,mx,my⟩ := valid pr sf cm
  obtain ⟨hx,hy,l,u,hf,hr⟩ := bounds (product pr).1 pr.2.2.2.1 pr.2.2.2.2.1 cm pos bx
  obtain ⟨a,b⟩ := law _ _ hx hy cop sx sy mx my l u
  have sign := (FrickeSign.positive pr sf hw).2
  dsimp only [parameter]
  rw [exchange hx hy]
  exact ⟨a.trans sign,b.trans sign,hf,hr⟩

/-- A forward reduced numerator contains a multiplier greater than one.
Every sampled denominator is coprime to both multipliers. Consequently
two forward parameters can never be reciprocal partners. -/
theorem apart (pr : primes h r p) (W : ℚ → ℤ) (pos : 0 < X)
    (hs : sample h r p X s) (i : ℕ × ℕ) (hi : i ∈ s) (j : ℕ × ℕ) (hj : j ∈ s) :
    parameter W r p i ≠ reverse (parameter W r p j) := by
  have hr := (product pr).1
  have hl := pr.2.2.2.1
  have hu := pr.2.2.2.2.1
  let m := multiplier (W 27) r p i.1 i.2
  have ci : m = r ∨ m = p := choice _ _ _ _ _
  have cj := choice (W 27) r p j.1 j.2
  have a := valid pr (hs i hi).1 ci
  have b := valid pr (hs j hj).1 cj
  have yi := (bounds hr hl hu ci pos (hs i hi).2).2.1
  have bj := bounds hr hl hu cj pos (hs j hj).2
  intro eq
  unfold parameter at eq
  rw [exchange bj.1 bj.2.1] at eq
  have e := (reduced yi bj.1 a.2.1 b.2.1.symm eq).1
  have divides : m ∣ j.2 := ⟨i.1, e.symm⟩
  have cop := coprime (hs j hj).1.2.2.2.2
  have cm : Nat.Coprime m j.2 := ci.elim (fun h => h.symm ▸ cop.1) (fun h => h.symm ▸ cop.2)
  have d : m ∣ 1 := cm.gcd_eq_one ▸ Nat.dvd_gcd (dvd_refl m) divides
  have le := Nat.le_of_dvd Nat.one_pos d
  obtain ⟨_,hp,_,_,_,u,v,h₁,h₂,_,_,_,er⟩ := pr
  have h₃ := Nat.le_of_dvd hr (show u ∣ r by rw [er]; exact dvd_mul_right _ _)
  have h₄ := h₁.one_lt
  omega

end TavisRudd.Papers.Sym5FanoFamily.FrickeSample
