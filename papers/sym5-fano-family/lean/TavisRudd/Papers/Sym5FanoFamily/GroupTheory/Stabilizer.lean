import TavisRudd.Papers.Sym5FanoFamily.PaperFacing.Division

/-!
# The stabilizer of zero for the reduced affine action

If b is a cocycle then b(x⁻¹y) is divisible by p^a precisely when
the residues of b(x) and b(y) coincide. Hence the fibers of the
pair of reductions are left cosets, even though the pair need not
be a homomorphism on the ambient group.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.Stabilizer

open groupCohomology
open scoped Pointwise

variable {p : ℕ} [Fact p.Prime] {G : Type} [Group G] {T : Rep ℤ_[p] G}

/-- A residue is zero exactly when its representative is a multiple. -/
theorem zero_iff (a : ℕ) (v : T) :
    (Submodule.Quotient.mk v : QuotSMulTop ((p : ℤ_[p]) ^ a) T) = 0 ↔
      ∃ u : T, (p : ℤ_[p]) ^ a • u = v := by
  rw [Submodule.Quotient.mk_eq_zero, Submodule.mem_smul_pointwise_iff_exists]
  simp only [Submodule.mem_top, true_and]

/-- Equality of residues is the coset relation for one coordinate. -/
theorem fiber_iff (b : cocycles₁ T) (a : ℕ) (x y : G) :
    (Submodule.Quotient.mk (b x) : QuotSMulTop ((p : ℤ_[p]) ^ a) T) =
      Submodule.Quotient.mk (b y) ↔
    (Submodule.Quotient.mk (b (x⁻¹ * y)) : QuotSMulTop ((p : ℤ_[p]) ^ a) T) = 0 := by
  have law := (mem_cocycles₁_iff b).mp b.property
  have h : b y - b x = T.ρ x (b (x⁻¹ * y)) := by
    simpa only [mul_inv_cancel_left, add_sub_cancel_right] using
      congrArg (fun z => z - b x) (law x (x⁻¹ * y))
  rw [eq_comm, Submodule.Quotient.eq, h, Submodule.mem_smul_pointwise_iff_exists, zero_iff]
  constructor
  · rintro ⟨u, -, hu⟩
    refine ⟨T.ρ x⁻¹ u, ?_⟩
    rw [← map_smul, hu, ← Module.End.mul_apply, ← map_mul, inv_mul_cancel, map_one]
    rfl
  · rintro ⟨u, hu⟩
    exact ⟨T.ρ x u, Submodule.mem_top, by rw [← map_smul, hu]⟩

/-- The group on which a single cocycle takes values in p^a T. -/
def single (b : cocycles₁ T) (a : ℕ) : Subgroup G where
  carrier := {g | (Submodule.Quotient.mk (b g) : QuotSMulTop ((p : ℤ_[p]) ^ a) T) = 0}
  one_mem' := by
    exact congrArg Submodule.Quotient.mk (cocycles₁_map_one b)
  mul_mem' {x y} hx hy := by
    have he := (fiber_iff b a x (x * y)).mpr (by rw [inv_mul_cancel_left]; exact hy)
    exact he.symm.trans hx
  inv_mem' {x} hx := by
    have he := (fiber_iff b a x 1).mp
      (Eq.trans hx (congrArg Submodule.Quotient.mk (cocycles₁_map_one b)).symm)
    rwa [mul_one] at he

/-- The simultaneous stabilizer of the two zero residues. -/
def pair (b c : cocycles₁ T) (a d : ℕ) : Subgroup G :=
  single b a ⊓ single c d

/-- The orbit map identifies the left cosets of the stabilizer with
the entire product of division targets. -/
noncomputable def cosets (b c : cocycles₁ T) (a d : ℕ)
    (hall : ∀ x y : T, ∃ g : G, b g = x ∧ c g = y) :
    (G ⧸ pair b c a d) ≃
      QuotSMulTop ((p : ℤ_[p]) ^ a) T × QuotSMulTop ((p : ℤ_[p]) ^ d) T := by
  let f : G → QuotSMulTop ((p : ℤ_[p]) ^ a) T × QuotSMulTop ((p : ℤ_[p]) ^ d) T :=
    fun g => (Submodule.Quotient.mk (b g), Submodule.Quotient.mk (c g))
  have hf : Function.Surjective f := by
    rintro ⟨u, v⟩
    obtain ⟨x, hx⟩ := Submodule.Quotient.mk_surjective _ u
    obtain ⟨y, hy⟩ := Submodule.Quotient.mk_surjective _ v
    obtain ⟨g, hg, hg'⟩ := hall x y
    exact ⟨g, Prod.ext ((congrArg Submodule.Quotient.mk hg).trans hx)
      ((congrArg Submodule.Quotient.mk hg').trans hy)⟩
  have hr : QuotientGroup.leftRel (pair b c a d) = Setoid.ker f := by
    ext x y
    rw [QuotientGroup.leftRel_apply]
    change x⁻¹ * y ∈ pair b c a d ↔ f x = f y
    rw [Prod.ext_iff]
    exact (and_congr (fiber_iff b a x y) (fiber_iff c d x y)).symm
  change Quotient (QuotientGroup.leftRel (pair b c a d)) ≃ _
  rw [hr]
  exact Setoid.quotientKerEquivOfSurjective _ hf

/-- Both powers contribute independently to the stabilizer index. -/
theorem index [Module.Free ℤ_[p] T] [Module.Finite ℤ_[p] T]
    {r : ℕ} (hr : Module.finrank ℤ_[p] T = r) (b c : cocycles₁ T) (a d : ℕ)
    (hall : ∀ x y : T, ∃ g : G, b g = x ∧ c g = y) :
    (pair b c a d).index = (p ^ (a + d)) ^ r :=
  (Nat.card_congr (cosets b c a d hall)).trans (PowerQuotient.card_pair hr a d)

end TavisRudd.Papers.Sym5FanoFamily.Stabilizer
