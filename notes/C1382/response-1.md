# C1382: response to cold read 1 of sym5-griffiths-density

Worker: claude-c1382-r1, 2026-12-06. Report answered: `notes/C1382/coldread-1.md` (paper at
048a29283). Revision commit: b7844c08e (and the commit that adds this file). Rendered numbers
below are those of the revised PDF (61 pages); labels are stable.

Numbering note: the referee's "Theorem 1.4" (`thm:quadratic-family`) is now **Theorem 1.5**; the
new **Theorem 1.4** (`thm:relative-intro`) is the residue-level criterion for j = f(v) asked for in
Major 2. The trust-boundary material is now **Section 7** (`sec:trust`); Limits is Section 8.

## Major comments

| #  | Comment                                             | Change (label)                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|----|-----------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| M1 | Thm 1.4 weaker than Thm 6.9; §7 caveat wrong        | `thm:quadratic-family` restated: −d ∈ Q₂₃^{×2} or d ∈ Q₄₇^{×2}, no unit condition; sentence "depends only on d modulo squares". Proof rewritten in §6.1: for f = 1728 − dv², (Loc) ⇔ −t₀d ∈ Q_p^{×2} (since 1728 − J₃(t₀) = −e²/t₀); t₀ = w has square class −11, a square in Q₂₃; −t₀ = 3·21² with 3 ≡ 12² mod 47. Applied through `lem:loc-gal` + `thm:relative`, not the residue-level lemma. Open Problem 2: the rescaling sentence deleted, replaced by the lift condition −t₀d ∈ Q_p^{×2}. Intro sentence "says nothing for … units …" replaced by "such as d = −7" (checked: 7 a non-residue mod 23, −7 a non-residue mod 47). v = ∞: paragraph after `lem:loc-gal`: if g is constant and f nonconstant, f(1/v) has numerator c·v^{deg h} with root 0, (Loc) holds, and v ↦ 1/v preserves height. |
| M2 | State the clean corollary in the introduction       | New `thm:relative-intro` (Theorem 1.4): f = G/H, (p,c) = (23,12) or (47,15), simple root of Ḡ − cH̄ with H̄ ≠ 0 there ⇒ density one. Proof in §6.1 after `lem:lift-criterion`. j = 1728 − dv² is now Theorem 1.5, introduced as an example ("show what the general statement adds"). Abstract's thin-family sentence is this criterion.                                                                                                                                       |
| M3 | Reproduce [RuddTower, Lemma 3.4, Prop. 3.7]         | `lem:moduli` now states and proves the coordinate (X₀(3) as coarse moduli space, degree 4 of j [Milne v1.31 §§6–8], μ: P¹ → X₀(3) of degree one, cusps; the formula 729/x for (R_x, ker φ_x) derived from pole orders and zeros of J₁, J₃, so no Fricke-involution citation is needed). Nonsingularity of E_x needed a new identity 4A′³+27B′² = −2⁸3¹²(x−5)⁶x³(x+27)², added to `velu.py` (bundle `identities`). `prop:specialization` now carries the full proof (checked line by line against the companion v0.4.0, ~/src/math-papers/sym5-griffiths-tower/local-classes.tex), citing SGA 4 XII §5, XVI, XVIII 2.9 (Var 2), 3.2.5 and `lem:fano-projector`. Dependency table, `sec:trust` text, import registry (`moduli` → MilneMF; `specialization` removed; `basechange` → SGA4 added), ledger C1, C8 and literature audit updated. |
| M4 | Primary sources                                     | Done what was reachable (see "Pinpoints" below). Related-work sentences corrected where the source differs: Zelinsky (number-field case assumes purity, Theorem 2), Voisin (general deformation of a CY threefold with h¹(T_X) ≠ 0, Theorem 4), Fakhruddin (Theorem 1.2, infinite rank in codimensions 3, 4 of the generic abelian fivefold). CM list checked against the LMFDB, now cited beside Silverman. Collino still only through Beauville; trust sentence keeps that statement. Audit header recounted: 56 works, 2 full text, 39 partial, 8 review only, 4 secondary only, 3 abstract/metadata only. |
| M5 | Convention errors; external enumeration             | `value_table.py` now recomputes N under all eight combinations of g/g⁻¹ in τ_g, p/p⁻¹ on y, hg/gh in b_{g,i}: always solvable; N = 5 (p) or 6 (p⁻¹) at both markings at 23, 1 or 4 at 47; sign of D gives −N. New paragraph after the controls of `prop:cert-computation` states this and that the printed vectors (four per marking at 23, three at 47), with the cubics, maps, class representatives and χ, make an independent enumeration a well-posed finite task. Python stdlib; Ergodis reason already in the program docstring. App. A and verification README updated; SHA256SUMS regenerated. |
| M6 | Road-map sentence                                   | Corrected: "Theorems 1.1 and 1.2 come from one statement about a one-parameter family, Theorem 4.2, applied to different certificates. At 23 it reads as follows." Theorem 1.3 unchanged.                                                                                                                                                                                                                                                                                   |

## Exposition (§4 of the report)

| Item | Change                                                                                                                                                                                                                                                                                              |
|------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4.1  | Abstract rewritten (150 tokens, one paragraph): Theorem 1.1, a₂₃ = ±3, one sentence on method, one on thin families (the j = f(v) criterion). README lede in step (bold sentence = Theorem 1.1; GitHub-safe math, Unicode elsewhere). The inconsistency "one/the single certificate" is gone.                            |
| 4.2  | README lede follows the abstract.                                                                                                                                                                                                                                                                   |
| 4.3  | "Dependencies and trust boundary" moved to its own Section 7 (`sec:trust`), table kept; the introduction keeps a three-line "Trust boundary" paragraph.                                                                                                                                              |
| 4.4  | ℓ₀ now only the base line (auxiliary prime → ℓ′; basis forms → 𝗅₀,𝗅₁,𝗅₂); local field K′ in `lem:integral-model`/`lem:return` → L′; classes ε_i → 𝖿_i, 𝖿′_i. The swap sign ε stays (renaming touches many lines); the notation-table caption now separates it from the transport characters ε_m. v, F, c, U, P, 𝒪, σ, μ: left; already listed in the caption. |
| 4.5  | §6.1 setup is now `setup:propagation` (Setup 6.7), numbered items (lift and y₀; ℓ′ and M; φ; S); statements cite it.                                                                                                                                                                                  |
| 4.6  | Appendix A opens with an inventory table (`tab:inventory`: directory, statements, tools); the prose details stay.                                                                                                                                                                                    |

## Minor comments

| #  | Action                                                                                                                                                       |
|----|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1  | Key idea: second fact now states (T) (3 ∣ a, a ≠ 0, no j = 1728 curve of trace a), then eigenvalues ±1 and no j ∈ {0,1728} in the isogeny class.            |
| 2  | "explicit finite Galois extension" → "a finite Galois extension of Q, whose factors are named but whose degree is not computed in full".                  |
| 3  | `def:good-residue`: assertions moved to a paragraph after the definition.                                                                                     |
| 4  | `lem:aj`: zero map of Hodge structures ⇒ zero map of G_{L′}-modules ⇒ Kummer image zero; corestriction step spelled out. `lem:base-change`: integral multiple made explicit. |
| 5  | `prop:sibling-sign` statement now says the standing hypotheses p ≠ 7, p ≡ 2 (3) are not assumed; the preceding note deleted.                                |
| 6  | Sentence after the definition of 𝒯_p: it may contain 5; statements using a residue as a parameter exclude 5 explicitly.                                     |
| 7  | Setup 3.9(1): one-line induction (C₁ K-rational; C_m ⊂ C_{m+1}; Lemma moduli on E_t/C_m).                                                                    |
| 8  | `lem:separation` statement: a² − 2p ≠ 0 (2p not a square) is what makes the local character nontrivial.                                                     |
| 9  | `thm:certificate`: "Let c ≥ 1 be any level as in Setup 3.9(2) … K⁺ = K_{c−1}".                                                                              |
| 10 | `lem:frobenius-criterion` now general only; the E₀ conclusion is a paragraph after its proof.                                                                |
| 11 | ū ≠ 0, −27 justified in `prop:chebotarev` and `prop:propagation` (J₃(−27) = 0 ≠ J).                                                                          |
| 12 | Setup 6.7(2): ℓ′ = 2 allowed when a is odd; paragraph after the setup: the propagated set depends on ℓ′, not on ι_p.                                       |
| 13 | `thm:relative`: "coprime in Q[v]"; (Loc) ⇒ (Gal) is now `lem:loc-gal`.                                                                                       |
| 14 | `lem:lift-47`: the −3Q^{×2} fact moved to a paragraph before the lemma.                                                                                       |
| 15 | Paragraph after Theorem 1.2: "does not reach, through Theorem 4.2, … This is an obstruction of the method, not a statement about the Griffiths groups".      |
| 16 | Theorem 1.2(1) parenthesis moved to a sentence after the theorem.                                                                                            |
| 17 | Proofs of Theorem 1.1 and `thm:relative` name the step (finite inclusion–exclusion, divergent Σ1/p, lower density). The large-sieve bound X^{5/6}(log X)^{−δ}: declined, it would need its own proof and nothing uses it. |
| 18 | Lemma B.5: hyperplanes through ℓ₀ ↔ lines of the projection plane, H′ ↔ q₁q₂, general because q₁, q₂ are.                                                  |
| 19 | Prop. B.6(3): replaced by "a nonconstant morphism would be surjective, and pullback injective on H¹ as in (2)".                                              |
| 20 | Lemma C.5: γ_s = c_s/2 in Z₇ introduced first; unit because c_s = ± a power of two (Lemma cert-degree).                                                   |
| 21 | Proof of Thm C.1(2): γ₃² = γ₋₃² by `lem:cert-c-constant`(3), and the non-square argument kept as an alternative (that lemma does not depend on Thm C.1).   |
| 22 | Table 3: column spec has four columns.                                                                                                                       |
| 23 | Declined: Remark 3.7 is marked unused and short; Prop. 7.1 (653) supports the difficulty paragraph and Open Problem 1. Kept.                                |
| 24 | arXiv 2612.* entries already had titles and year; month added. Hain and Kerr–Tayou already carry the published references, with "cited from arXiv" notes.  |
| 25 | No action (build clean: no overfull boxes, no warnings, checked by `check-manuscript.py`).                                                                   |

## Literature (§2.4–2.5)

Added, each identified from a consulted record (sub-agent record `notes/C1382/lit-r1-related-work.md`),
read depth in the audit: Harris 1983 (abstract), Otsubo 2012 (partial, Thm 1.1), Eskandari–Murty
2021 (review only, harmonic volume), Laga–Shnidman 2025 bielliptic Picard (partial, Thms 1.1,
1.5), Qiu–Zhang 2024 (partial, Thms 1.2.1, 1.3.1), Albano–Collino 1994 (partial, Thm 1), Rosenschon–
Srinivas 2010 (review only), Totaro 2016 (partial, Thm 3.1), Schreieder 2025 (partial, Thm 1.1),
Dummigan–Martin–Watkins 2009 (partial; in Open Problem 3), Serre *Topics in Galois Theory* Ch. 3
(metadata; thin set), Smith arXiv:1702.02325v2 (abstract; 100% statements in twist families).
Not added: Nori 1993 (review states no infinite-dimensionality), Laga–Shnidman *Vanishing
criteria* (erratum unread), Eskandari–Murty JRMS (expository). BDP17: whole-text search finds no
infinite-rank statement (rank ≥ 1 only); wording unchanged. "Thin set" vocabulary used in the
introduction before Theorem 1.4 and in Related work.

## For Tavis (confirm before export)

1. **Theorem 1.5 (`thm:quadratic-family`), statement.**
   - Old: "Let d ∈ Q^× be such that either d is a unit at 23 and −d is a square modulo 23, or d is
     a unit at 47 and −d is not a square modulo 47. Then … density one …"
   - New: "Let d ∈ Q^× be such that −d is a square in Q₂₃ or d is a square in Q₄₇. Then the set of
     v ∈ Q such that every elliptic curve E over a number field with j(E) = 1728 − dv² and without
     complex multiplication has ΠGriff³(E⁵_Q̄)_Q and ΠGriff³(E⁵_C)_Q infinite-dimensional has
     natural density one in Q, ordered by height." The d = 3 explicit set and CM sentence are
     unchanged.
2. **New Theorem 1.4 (`thm:relative-intro`).** "Let f ∈ Q(v), written f = G/H with G, H ∈ Z[v],
   and suppose that for (p, c) = (23, 12) or (47, 15), H ≢ 0 mod p and Ḡ − cH̄ ∈ F_p[v] has a
   simple root at which H̄ does not vanish. Then the set of v ∈ Q, not poles of f, such that every
   elliptic curve E over a number field with j(E) = f(v) and without CM has [the property] has
   natural density one in Q, ordered by height."
3. **Ledger row C16.**
   - Old "rests on" ends: "…; CM list; only d units at 23 (−d square) or at 47 (−d non-square) are
     covered".
   - New: "C3, C12, C14, C15; (Loc) for 1728 − dv² ⇔ −t₀d ∈ Q_p^{×2}, giving −d ∈ Q₂₃^{×2}
     (t₀ = w, −11 a square in Q₂₃) or d ∈ Q₄₇^{×2} (t₀ = −1323, 3 a square in Q₄₇); depends only on
     d mod squares; lift t₀ = −1323 …; CM list; d satisfying neither condition (e.g. d = −7) are not
     covered".
4. **Ledger row C15.** Old labels `thm:relative`, `lem:lift-criterion` (§6.1); new labels add
   `lem:loc-gal`, `thm:relative-intro` (§1, §6.1), and "rests on" adds: lower density by finite
   inclusion–exclusion; g nonconstant removable for nonconstant f by v ↦ 1/v; `thm:relative-intro`
   is the residue-level criterion for (23,9)/w and (47,40)/−1323.
5. **Ledger rows C1, C8** ("rests on" only): the tower-paper imports replaced by
   `prop:specialization` (proved here; SGA 4) and `lem:moduli` (proved here; Milne). No claim
   changes.
6. **New abstract.** "We prove that the symmetric-fifth summand of the rational Griffiths group of
   codimension-three cycles on E⁵ is infinite-dimensional, both over Q̄ and over C, for almost all
   elliptic curves E/Q. This holds with natural density one both among elliptic curves ordered by
   naive height and among rational j-invariants ordered by height, and in particular for every
   curve with good reduction at 23 and a₂₃(E) = ±3. The proof turns one local nonvanishing of a
   7-adic Abel–Jacobi class of a Fano-surface cycle, proved with computer assistance, into
   absolutely irreducible induced Galois representations of unbounded dimension along towers of
   3-isogenies, and carries it by Chebotarev's theorem to a set of primes of positive density. The
   method also reaches thin families: if a rational function f takes the value 12 modulo 23 with
   multiplicity one at a point where it is regular, the conclusion holds for j = f(v) with v ∈ Q in
   a set of density one."

No novelty row (N1–N4) changed.

## Pinpoints

Checked at source (cache key and SHA-256 in `literature-audit.md`): Clemens–Griffiths Thm 11.19
(p. 334), Thm 12.37 (p. 346), Prop. 13.1 (p. 347); Beauville Prop. 2 (p. 44) and the Collino sentence
(p. 45); Fakhruddin Thm 1.2; Zelinsky Thm 2; Voisin Thm 4; SGA 4 XVIII Thm 2.9 (Var 2), Thm 3.2.5;
Milne §6 p. 88, §7 p. 95, §8 Lemma 8.5, Thm 8.6; LMFDB CM list (full text); the new related-work
theorems listed above.

Unchecked: Collino LNM 947 original (bot wall, no zbMATH review); Silverman *Advanced Topics*
Appendix A (list itself checked via LMFDB); SGA 4 XII §5 and XVI (not cached; pinpoints as in the
companion's proof); Nori 1989, Ceresa, Bardelli, Collino–Pirola, Schoen 1986, Schoen 1993,
Beilinson 1987 (review or secondary only); Serre *Topics* section number (chapter only);
Shnidman–Sweeting quotations (verified earlier against the cached arXiv text, as recorded; no
second reader); MathSciNet NOT COVERED.

## Gates

- `python3 verification/check-claims.py`: 60 statements, 19 imports, 11 evidence entries, ledes and
  disclosures match.
- `make release-check`: pass on the committed tree (replay, claims, clean-build PDF identity; 61 pp.).
- `make detector-check`: pass (exit 0) on commit b7844c08e, including the PARI/GP replay of the lift and the regenerated value table.
- Process-word grep (`reviewer|referee|red team|forecast|registered|fixed before|draft|C13..|honest`)
  over the paper tree: only the AI disclosure's "drafting" and an existing zbMATH "reviewer's"
  quotation in `literature-audit.md`.
- Every SHA256SUMS entry tracked (`git ls-files --error-unmatch`).

## Decisions (Tavis, 2026-12-06)

- Abstract and README lede: no proof details (af820ea62); the body must keep everything, with a proof-map section.
- Approved: Theorem 1.5 wording (−d ∈ Q₂₃^{×2} or d ∈ Q₄₇^{×2}), new Theorem 1.4, claim-ledger rows C1, C8, C15, C16 as changed.
