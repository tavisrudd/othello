# C1427: the A₅ pencil as the A₅-equivariant Shimura curve; special families of cubic threefolds

Date: 2026-12-09. Lane `clebsch`. No manuscript edited. Bundle: notes/C1427/ (`shimura.py`,
`shimura.json`, `chordal_point.gp`, `chordal_point.out`, `SHA256SUMS`).

**Outcome: part (b) is pre-empted; part (a) survives in a sharpened form.** The novelty-extraction
pass (notes/novelty-extraction-conventions.md) is in §4. The card closes with the surviving result,
which is to go into the C1422 paper.

## 1. Pre-emption

Hartlieb, arXiv:2304.03214v2 (cached as `arXiv_2304.03214`).

- **Thm 0.4 (= Thm 6.1).** For finite G ⊂ GL(5, ℂ) satisfying his sufficient condition (★★) with
  dim M_G > 0, either M_G lies in the cyclic cubic locus (the Allcock–Carlson–Toledo ball quotient),
  or G ≅ A₄ or A₅ and M_G contains Klein's cubic. This uses Wei–Yu. It is exactly the card's
  part (b), the commutant/dimension test run over the Wei–Yu groups.
- **Prop. 5.7 and Thm 0.5.** The closure of J(M_{H₁}) is a one-dimensional special subvariety.
  H₁ ≅ A₅ with irreducible character χ₅, and M_{H₁} is our pencil. The A₄ family is a
  two-dimensional special subvariety (Prop. 5.2).
- Hartlieb notes that (★★) is sufficient but not necessary, and asks whether there are special
  J(M_G) with no H satisfying (★★) and M_G = M_H.

**Correction to Hartlieb.** Lemma 5.5 (proof) and Remark 5.8 place Y₆ (the cubic with
Aut = C₃ × S₅) in M_{H₁}. This is false. The unique A₅ ⊂ C₃ × S₅ acts on ℂ⁵ as 4 + 1 (Wei–Yu
Example 3.1(6), via the equation; notes/C1422/gate4-lit.md Q5), whereas H₁ acts irreducibly. Y₆ is
in the other component M_{H₂}. (notes/C1422/gate4.md §3.2.)

## 2. Surviving result: the curve, its arithmetic group, and the period map

**Proposition.** Let L be the six-axis lattice of a smooth member, with its golden 2-primary sheet
and 3-primary line C (notes/C1422/gate4.md §5.1).

1. The A₅-equivariant principally polarized locus of type L is Γ_L\ℍ, with
   Γ_L = Γ₀(3) ∩ Γ². Here Γ² is the preimage of A₃ ⊂ S₃ = SL₂(𝔽₂). This group has index 8 in
   SL₂(ℤ) and contains −1. The curve has genus 0, two cusps of widths 2 and 6, two elliptic points
   of order 3, and none of order 2. It is the "sign curve" of `cubic-gluing-resolvent`
   thm:main (4).
2. The period map t ↦ J(X_t), from the smooth locus of the signed pencil line, is an open
   immersion onto Γ_L\ℍ. Its complement is:
   - the two cusps (the Segre cubic t = 0 at width 2, the conference cubic t = ∞ at width 6);
   - the two elliptic points of order 3 (the five-A₂ members t² = −1/3);
   - the two chordal points t² = 9/5.

   These interior points are exactly the branch values of Theorem A. So **the Pfaffian map
   branches precisely over the points of the Shimura curve that are not intermediate Jacobians of
   smooth cubics.**

**Proof.**

- The commutant of A₅ in Sp(L ⊗ ℚ) is SL(U) acting on the T factor (H₁ ≅ W₅ ⊗ U with W₅ absolutely
  irreducible; the invariant alternating forms are B ⊗ ω_U).
- `shimura.py` certifies three facts:
  - The stabilizer of one axis cuts out T′ = T, so Γ_L ⊂ SL(T).
  - Γ_L ∩ SL₂(ℤ) is the preimage of its image mod 6, which has order 18 and equals
    {g : g fixes C mod 3} × {g : g mod 2 ∈ A₃}.
  - The cusp widths, the elliptic points (counted on cosets) and the genus are as stated.
- Forgetting the golden sheet maps Γ_L\ℍ → X₀(3) with degree [Γ₀(3) : Γ_L] = 2. The point maps
  to (𝓔, C), with j(𝓔) = j₂(z) and C = ker φ̂ (gate 4 §5.1).
- The signed t-line maps to X₀(3) by z = 9/t², also of degree 2. The period map commutes with these
  two maps, so it has degree 1. It is injective on the smooth locus.
- Complement:
  - **Cusps.** At t = 0 and t = ∞ the IJ degenerates.
  - **Elliptic points.** z = −27 is the elliptic point of X₀(3). It is unramified in the
    t-cover, so it gives the two elliptic points of Γ_L.
  - **Chordal points.** The chordal members are singular, and their limits are hyperelliptic
    Jacobians (Collino), not intermediate Jacobians of smooth cubics; see §3. ∎

**What is new relative to Hartlieb:** the identification of the curve and of Γ_L, the degree-one
period map, the complement, and the match with Theorem A's branch locus.

## 3. The chordal points (extraction candidate, cheap-tested; passes)

**Claim.** The two chordal points of Γ_L\ℍ are the Jacobian of the icosahedral hyperelliptic
genus-5 curve C : y² = x(x¹⁰ + 11x⁵ − 1), with its A₅ = PSL₂(5) action. The degree-12 form makes
−I act trivially, so Aut(C) ⊇ A₅ × C₂. H^{1,0}(C) = ⟨xⁱ dx/y⟩, i = 0..4, which is Sym⁴ = W₅, the
same type as the pencil.

**Test (`chordal_point.gp`).** At every prime p ≡ 1 mod 5 below 2000 (73 primes; the A₅ action is
defined over ℚ(ζ₅)), tr(Frob | H¹(C)) = 5·a_p(E), where E is the twist by −2 of the untwisted root
curve R′₅ : j = 2¹⁴/5 = j₁(5). Over all primes there is no match, as expected, because Galois acts
non-trivially on the A₅ structure.

So J(C) ~ E⁵ over ℚ(ζ₅) with an explicit E, consistent with Collino's chordal degeneration and with
the "E_ico⁵" limit attributed to Pinardin–Zhang (C1421 scoping table). Whether Pinardin–Zhang give E
explicitly was not checked.

Status: evidence, not proof. The proof route is: the A₅-ppav J(C) of type W₅ ⊗ U lies on an
A₅-Shimura curve; by Collino it is the limit of the pencil at the chordal member, so it lies on
Γ_L\ℍ; the isogeny class is then pinned by the norm axis at z = 5. This goes into the C1422 paper as
a remark; no new card.

## 4. Novelty-extraction pass

- **Adjacent gaps (three).**
  1. Hartlieb's question: (★★) is not necessary. Are there special J(M_G) with no H satisfying it?
  2. The A₄ special surface: explicit Shimura datum, and how the A₅ curve and Klein's cubic sit in it.
  3. The interior non-Jacobian points of the A₅ curve.
- **Candidates.**
  - **C1:** uniformize the A₅ curve. Surviving result, §2.
  - **C2:** the A₄ surface. H^{1,0}|A₄ = ω + ω̄ + 3, so the commutant is U(1,1) × SL₂ and the
    surface is a product of a unitary Shimura curve for ℚ(√−3) and a modular curve. The A₅ curve
    sits inside it.
  - **C3:** chordal points = icosahedral hyperelliptic Jacobian, §3.
  - **C4:** Theorem P for A₄: equivariant Pfaffian presentations over the A₄ surface, counted by
    H¹(A₄, H₁(J, ℤ)).
  - **C5:** Hartlieb's question (gap 1).
  - **C6:** the A₅ curve meets the cyclic ball quotient. Rejected: a cubic in both loci would have
    C₃ × A₅ with A₅ irreducible, and the C₃ would centralize an irreducible A₅, so it would be
    trivial in PGL₅.
- **Cheap tests of the top two.** C1 passes (proved, §2). C3 passes (§3, evidence).
- **Allocation.** None. C1 and C3 are folded into the C1422 paper. C2 and C4 are recorded here as
  the natural next special-family questions if the A₄ direction is wanted; C5 was not tested.
  Global C-ID maximum not needed (no allocation).

## 5. Certificates

| File                 | Role                                                       | Replay (cwd notes/C1427; prefix `taskset -c 0-2,4-14,16-23`) |
|----------------------|------------------------------------------------------------|-------------------------------------------------------------|
| `shimura.py`         | Γ_L, T′ = T, cusps, elliptic points, genus (imports C1422/gate4/lattice.py) | `uv run --no-project --with sympy==1.14.0 python -I shimura.py > shimura.json` |
| `shimura.json`       | output                                                     |                                                             |
| `chordal_point.gp`   | Frobenius-trace test for the icosahedral hyperelliptic curve | `nix shell nixpkgs#pari --command gp -q -f chordal_point.gp > chordal_point.out` |
| `chordal_point.out`  | output (PARI 2.17.3)                                       |                                                             |

The tools are SymPy and PARI; Ergodis has no kernel for these (gate4.md §6). Hashes: `SHA256SUMS`.

**Independent checks.**

- Γ_L by brute-force orbit computation, against the predicted Borel × A₃ description.
- The genus by Riemann–Hurwitz, consistent with `cubic-gluing-resolvent` thm:main (4).

**Not certified.**

- That Γ_L contains no non-integral elements beyond SL(T). This follows from T′ = T: Γ_L preserves
  T′ ⊗ e₀ = L ∩ (U ⊗ e₀).
- Collino's theorem and the Pinardin–Zhang attribution are cited, not reread.

## 6. Mystery ledger

| #  | Feature | Status |
|----|---------|--------|
| D1 | Why Theorem A's branch values are the non-Jacobian interior points | **settled** (§2): the presentation torsor degenerates where the point leaves the smooth-cubic Torelli image |
| D2 | Twist −2 of the chordal norm axis | open; small. Expected from the field of definition of the A₅ action on C |
| D3 | Ppavs at the elliptic points (five-A₂ limits, with C₃ × A₅ symmetry): is one a known Jacobian? | open; untested |

Discovery track: the Hartlieb Y₆ error was found while checking a named question, so it is not a
discovery-track entry.
