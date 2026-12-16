import Mathlib.Algebra.Field.ZMod
import Mathlib.Algebra.Module.ZMod
import Mathlib.RepresentationTheory.Irreducible

/-!
# Separating the two coordinates of a stable additive image

Project onto one copy. If the other coordinate vanishes on the
projection kernel, the image is the graph of a commuting endomorphism.
Otherwise the vertical subgroup is nonzero and irreducibility suffices.
The common source need not commute.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.Separation

variable {p : ℕ} [Fact p.Prime] {G N M : Type*} [Group G] [AddGroup N]
  [AddCommGroup M] [Module (ZMod p) M]

/-- When the first coordinate determines the second, the second is a
scalar multiple of the first under the scalar commutant hypothesis. -/
theorem scalar_of_kernel_le (ρ : Representation (ZMod p) G M)
    (hscalar : ∀ L : M →ₗ[ZMod p] M, (∀ g x, L (ρ g x) = ρ g (L x)) →
      ∃ a : ZMod p, ∀ x, L x = a • x)
    (f h : N →+ M) (hf : Function.Surjective f)
    (hst : ∀ g n, ∃ m, f m = ρ g (f n) ∧ h m = ρ g (h n))
    (hle : f.ker ≤ h.ker) :
    ∃ a : ZMod p, ∀ n, h n = a • f n := by
  choose s hs using hf
  have fac (n : N) : h (s (f n)) = h n := by
    have hn : s (f n) - n ∈ f.ker := by
      change f (s (f n) - n) = 0
      rw [map_sub, hs, sub_self]
    exact sub_eq_zero.mp ((map_sub h _ _).symm.trans (hle hn))
  let u : M →+ M :=
    { toFun := fun x => h (s x)
      map_zero' := hle (show s 0 ∈ f.ker from hs 0)
      map_add' := by
        intro x y
        have e := fac (s x + s y)
        rw [map_add, hs, hs, map_add] at e
        exact e }
  have comm (g : G) (x : M) : u (ρ g x) = ρ g (u x) := by
    obtain ⟨m, hm, hm'⟩ := hst g (s x)
    rw [hs] at hm
    rw [← hm]
    exact (fac m).trans hm'
  obtain ⟨a, ha⟩ := hscalar (u.toZModLinearMap p) comm
  exact ⟨a, fun n => (fac n).symm.trans (ha (f n))⟩

/-- A stable pair with a surjective first projection and no scalar
relation attains every ordered pair. Only one copy must be simple. -/
theorem joint_surjective (ρ : Representation (ZMod p) G M)
    [Representation.IsIrreducible ρ]
    (hscalar : ∀ L : M →ₗ[ZMod p] M, (∀ g x, L (ρ g x) = ρ g (L x)) →
      ∃ a : ZMod p, ∀ x, L x = a • x)
    (f h : N →+ M) (hf : Function.Surjective f)
    (hst : ∀ g n, ∃ m, f m = ρ g (f n) ∧ h m = ρ g (h n))
    (hne : ∀ a : ZMod p, ¬ ∀ n, h n = a • f n) :
    ∀ x y : M, ∃ n, f n = x ∧ h n = y := by
  let V := f.ker.map h
  have stable (g : G) (v : M) (hv : v ∈ V) : ρ g v ∈ V := by
    obtain ⟨n, hn, rfl⟩ := hv
    obtain ⟨m, hm, hm'⟩ := hst g n
    change f n = 0 at hn
    rw [hn, map_zero] at hm
    exact ⟨m, hm, hm'⟩
  let W : Subrepresentation ρ :=
    ⟨AddSubgroup.toZModSubmodule p V, fun g x => stable g x⟩
  rcases eq_bot_or_eq_top W with hw | hw
  · have hle : f.ker ≤ h.ker := by
      intro n hn
      have e : h n ∈ W.toSubmodule := show h n ∈ V from ⟨n, hn, rfl⟩
      rw [hw] at e
      exact e
    obtain ⟨a, ha⟩ := scalar_of_kernel_le ρ hscalar f h hf hst hle
    exact (hne a ha).elim
  · intro x y
    obtain ⟨n, hn⟩ := hf x
    have hv : y - h n ∈ V := by
      change y - h n ∈ W.toSubmodule
      rw [hw]
      exact Submodule.mem_top
    obtain ⟨m, hm, hm'⟩ := hv
    change f m = 0 at hm
    exact ⟨m + n, by rw [map_add, hm, zero_add, hn], by rw [map_add, hm', sub_add_cancel]⟩

/-- The diagonal has two surjective projections but misses any pair
with unequal coordinates. -/
theorem diagonal_obstruction [Nontrivial M] (f : N →+ M) (hf : Function.Surjective f) :
    Function.Surjective (fun n => (f n, f n).1) ∧
    Function.Surjective (fun n => (f n, f n).2) ∧
    ¬ Function.Surjective (fun n => (f n, f n)) := by
  refine ⟨hf, hf, fun h => ?_⟩
  obtain ⟨x, y, hxy⟩ := exists_pair_ne M
  obtain ⟨n, hn⟩ := h (x, y)
  exact hxy ((congrArg Prod.fst hn).symm.trans (congrArg Prod.snd hn))

/-- A single element with a fixed line determines the commutant.
An equivariant endomorphism acts by a scalar on that line, hence
on the whole irreducible representation. -/
theorem scalar_of_fixed_line (ρ : Representation (ZMod p) G M)
    [Representation.IsIrreducible ρ] (u : G) (v : M) (hv : v ≠ 0)
    (hu : ρ u v = v) (hline : ∀ x, ρ u x = x → ∃ a : ZMod p, x = a • v)
    (L : M →ₗ[ZMod p] M) (hc : ∀ g x, L (ρ g x) = ρ g (L x)) :
    ∃ a : ZMod p, ∀ x, L x = a • x := by
  obtain ⟨a, ha⟩ := hline (L v) (by rw [← hc, hu])
  let W : Subrepresentation ρ :=
    { toSubmodule := LinearMap.ker (L - a • LinearMap.id)
      apply_mem_toSubmodule := by
        intro g x hx
        change L x - a • x = 0 at hx
        change L (ρ g x) - a • ρ g x = 0
        rw [hc, sub_eq_zero.mp hx, map_smul, sub_self] }
  have h : v ∈ W.toSubmodule := sub_eq_zero.mpr ha
  rcases eq_bot_or_eq_top W with hw | hw
  · rw [hw] at h
    exact (hv h).elim
  · refine ⟨a, fun x => ?_⟩
    have hx : x ∈ W.toSubmodule := by
      rw [hw]
      exact Submodule.mem_top
    exact sub_eq_zero.mp hx

end TavisRudd.Papers.Sym5FanoFamily.Separation
