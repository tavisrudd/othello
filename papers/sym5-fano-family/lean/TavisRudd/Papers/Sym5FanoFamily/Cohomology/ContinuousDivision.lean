import TavisRudd.Papers.Sym5FanoFamily.GroupTheory.Stabilizer

/-!
# Continuous division on the stabilizer

Multiplication by p^a embeds the compact lattice as a closed subspace.
On a subgroup where b always lies in this subspace its unique pointwise
quotient is continuous. Cancellation gives the cocycle identity.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.ContinuousDivision

open groupCohomology Denominators Stabilizer

variable {p : ℕ} [Fact p.Prime] {G : Type} [Group G]
  {T : Rep ℤ_[p] G}

/-- A pointwise division gives the required equality of rational
classes for every equivariant coefficient map. -/
theorem integral {V : Rep ℚ_[p] G} (i : T →+ V)
    (hi : ∀ g x, i (T.ρ g x) = V.ρ g (i x))
    (b : cocycles₁ T) (a : ℕ) (H : Subgroup G)
    (u : cocycles₁ (Rep.res H.subtype T))
    (hu : ∀ h : H, (p : ℤ_[p]) ^ a • (u h : T) = b h.val) :
    IntegralOver H i hi a b := by
  refine ⟨u, congrArg (H1π (Rep.res H.subtype V)) ?_⟩
  apply Subtype.ext
  funext h
  change ((p : ℚ_[p]) ^ a)⁻¹ • i (b h.val) = i (u h)
  have hp : (p : ℚ_[p]) ≠ 0 := Nat.cast_ne_zero.mpr (Fact.out : p.Prime).ne_zero
  rw [← hu h, ← Nat.cast_pow, ← Nat.cast_pow, map_natCast_smul i ℤ_[p] ℚ_[p], Nat.cast_pow,
    inv_smul_smul₀ (pow_ne_zero a hp)]

variable [Module.Free ℤ_[p] T]
  [TopologicalSpace T] [T2Space T] [CompactSpace T] [ContinuousSMul ℤ_[p] T]

/-- Multiplication by p^a is a homeomorphism onto a closed subspace. -/
theorem power_embedding (a : ℕ) :
    Topology.IsClosedEmbedding (fun x : T => (p : ℤ_[p]) ^ a • x) := by
  have hp : (p : ℤ_[p]) ≠ 0 := Nat.cast_ne_zero.mpr (Fact.out : p.Prime).ne_zero
  exact (continuous_const.smul continuous_id).isClosedEmbedding
    (smul_right_injective T (pow_ne_zero a hp))

variable [TopologicalSpace G]

/-- The stabilizer for one coordinate is closed without any topology
on the quotient. -/
theorem closed (b : cocycles₁ T) (hb : Continuous b) (a : ℕ) :
    IsClosed (single b a : Set G) := by
  have h : (single b a : Set G) = b ⁻¹' Set.range (fun x : T => (p : ℤ_[p]) ^ a • x) := by
    ext g
    exact zero_iff a (b g)
  rw [h]
  exact (power_embedding (T := T) a).isClosed_range.preimage hb

/-- A continuous integral representative of the divided restriction,
with pointwise equality before passing to cohomology. -/
theorem exists_divided (b : cocycles₁ T) (hb : Continuous b) (a : ℕ)
    (H : Subgroup G) (hH : H ≤ single b a) :
    ∃ u : cocycles₁ (Rep.res H.subtype T), Continuous (fun h : H => (u h : T)) ∧
      ∀ h : H, (p : ℤ_[p]) ^ a • (u h : T) = b h.val := by
  have he (h : H) : ∃ x : T, (p : ℤ_[p]) ^ a • x = b h.val :=
    (zero_iff a (b h.val)).mp (hH h.property)
  choose u hu using he
  have hm := power_embedding (T := T) a
  have hmem : u ∈ cocycles₁ (Rep.res H.subtype T) := by
    apply (mem_cocycles₁_iff _).mpr
    intro x y
    change u (x * y) = T.ρ x.val (u y) + u x
    apply hm.injective
    change (p : ℤ_[p]) ^ a • u (x * y) = (p : ℤ_[p]) ^ a • (T.ρ x.val (u y) + u x)
    rw [hu, smul_add, ← map_smul, hu, hu]
    exact (mem_cocycles₁_iff b).mp b.property x.val y.val
  refine ⟨⟨u, hmem⟩, ?_, hu⟩
  change Continuous u
  apply hm.isEmbedding.continuous_iff.mpr
  change Continuous (fun h : H => (p : ℤ_[p]) ^ a • u h)
  simp_rw [hu]
  exact hb.comp continuous_subtype_val

end TavisRudd.Papers.Sym5FanoFamily.ContinuousDivision
