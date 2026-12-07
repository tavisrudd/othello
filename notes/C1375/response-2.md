# C1375 response to cold referee read 2 (sym5-griffiths-density)

2026-12-06. Answers `notes/C1375/coldread-2.md` (Fable, accept after minor revision). Title and
abstract unchanged (no error found in them). Companion checked: sym5-fano-selmer v0.6.0, commit
0fb7435 (`sections/02-fano-cycles.tex` identical to the monorepo copy, SHA-256
`0dccca2214ecd1cf711a2b56e8951461d8cf2ab514f7626a44940c3a8ffacdc9`).

## Summary of the revision

1. New Appendix B "The Fano cycles" (`appendix-fano.tex`, label `app:fano`) reproduces Selmer §2
   with proofs: pencil, A₅ conventions, `lem:fano-W` (W absolutely irreducible over Q and F₇,
   invariant forms = dot product), `lem:fano-swap` (Selmer Lemma 2.1), `lem:fano-h1` (Selmer
   display (1), Betti form over C, ℓ-adic by comparison), residual conics / Q₀ / D_s / Φ_s / ρ_s
   (§2.3 recipe; identities I1–I4 of `detector-23/identities.py`, incl. constant term −α),
   `lem:fano-signs`, `lem:cert-degree` (moved here, now for every admissible s ∈ C),
   `prop:fano-edge` (Selmer Prop 2.4(1)–(2) plus the triangle constant), `lem:fano-projector`
   (Selmer Prop 2.6), the cycles Z_s, X_t, B. Certificate appendix is now C.
2. `lem:return` (Major 3) proved in full at a general good residue.
3. Second blind enumeration `verification/fixed-lines-23/` (Major 4), in the default replay.
4. `prop:653` (Major 5) now tabulates both 20-cycles; `sibling.py` extended.
5. Trust paragraph, Table 1, claim map, registries, ledger, READMEs, literature record updated.

## Major comments

**M1 (Selmer §2 unrefereed).** Done: Appendix B. Classical inputs, each at a verified pinpoint
from the literature cache:
- display (1): Clemens–Griffiths (12.2)–(12.4), Theorem 12.37 (tangent bundle theorem; cache
  `10.2307/1970801`, OCR text read) and Roulleau, arXiv:0804.1861v2, Proposition 12 (automorphisms
  act through the projectivized differential; cache SHA-256 `afc1e45e…`, §2.2–2.4 read). Route:
  T₀Alb(S) ≅ V projectively A₅-equivariantly; A₅ perfect ⇒ linear; H^{1,0} ≅ W_C, so H¹(S,Q) ≅
  W⊗U. This replaces the companion's Griffiths-residue sketch (Griffiths' residue paper is not in the
  cache, so it was not cited).
- "rational map from a smooth variety to an abelian variety is a morphism": Milne, *Abelian
  Varieties* v2.0 (2008), Theorem 3.2 (cache `author:Milne-AV-2008`, SHA-256 `f5ca4e63…`).
- Fano scheme (Altman–Kleiman), Néron property (BLR), continuous class (Jannsen (3.23), Remark
  (6.15)(c)) as before.
- Computations: the §2.3 identities were already exact checks in `detector-23/identities.py`
  (I1 cubic decomposition, I2 leading coefficient, I3 ρ_s lands on R_t, I4 conic discriminant);
  κ identities in `density23.py`. No new computation needed. Nothing stays imported from Selmer §2.
- Still imported (stated in the trust paragraph and Table 1): tower Lemma 3.4 (modular
  coordinate) and Proposition 3.7 (specialization). Remarks citing other companion results are
  marked as not used.

**M2 (independence sentence).** Replaced by the precise list: Selmer §2 reproduced (App. B);
Props 4.1(1), 5.3 arguments reproduced; tower Lemma 3.4 and Prop 3.7 imported; return lemma proved
here after tower Lemma 3.8; App. C "re-derives, with the same objects, the steps of the proof of
the detector theorem … it is the same method, so an error in that common skeleton would affect
both", differing only in the direct test class (no graph functional) and the normalization up to a
nonzero square; the enumeration has two implementations sharing only formulas. Same wording in the
App. C "Method and sources" paragraph and the ledger's method attributions.

**M3 (return lemma).** `lem:return` now has a four-part proof (markings and scalars; Fano scheme;
edge maps; specialization) that names, for each unit, the condition of
`def:good-residue` supplying it: s−1, θ, μ (so Q₀ smooth: θμ ≠ 0), α, t+3 (so k_s), t, t+27, t−5,
disc and constant term of Φ_s, smoothness via the proper singular locus, incidence open meeting the
generic fibre by openness of the smooth structure map, Néron extension and agreement with the
reduced recipe (Milne Thm 3.2 on the integral special fibre), coefficients ±½ ∈ Z₍₇₎, p ≠ 7.

**M4 (second enumeration).** Done, blind: a sub-agent wrote
`verification/fixed-lines-23/enumerate.py` from a written specification only (forbidden to read
`detector-23/` or any paper file). Different method: F_{23^n} by Zech-log tables over a primitive
trinomial (Rabin + primitivity tested), twisted forms from the cycle decomposition of h, every
fixed line found through its unique point on the hyperplane y₀ = 0 (or inside it, deduplicated by
RREF), every line checked at all 24 points, recipe and group law in its own arithmetic.
Anchors were given (Φ_s, R₉, Lefschetz counts); the χ-vectors were not. Results agree exactly with
`prop:cert-computation`: counts 375/555/530/530/588 at both markings; vectors s=3: 0,
(3,3,3,3,0), (5,0,0,0,0), (5,0,0,0,0), (6,6,6,0,0); s=−3: 0, (0,0,3,3,0), (2,0,0,0,0), (2,0,0,0,0),
(6,6,6,0,0); triangle routes 235+135 = 370 and 315+97 = 412; incidence open 328 and 312; zero
route mismatches. Standard library, about 25 s; in `replay.sh` (default). Ergodis not used (no
extension fields above order 256, no elliptic-curve group law; recorded in the docstring).
- `enumerate.py` 34762 bytes, SHA-256 `bc868d548dc26ba0fef918d5911b27663745647ab2bc23d8fff76a74b9cfb338`
- `fixed-lines.json` 8678 bytes, SHA-256 `3266b101212bcabef0ae34f5f0ef2de1e34c351d35670bb52f1a39f5cc0bdeec`
- Evidence entry `fixedlines23`; replay `bash verification/replay.sh`.

**M5 (653).** `sibling.py` now tabulates both cycles (direct counts over F_{p²} at every step,
asserted equal to the closed form; a fast count is checked against the plain one at the two
recorded siblings). Result: the cycles through 468 and 642 are distinct; each has exactly ten
residues satisfying (5). At 165, 296, 508, 539, 647 (first cycle) and 207, 230, 361 (second) the
trace is 3 and Frobenius has eigenvalue 1 on T/7, so (4) is not excluded; at the other twelve the
trace is −3 and H¹(F_p,T) = 0, so (4) fails. All forty residues are squares. Conditions (2)
(smoothness, incidence open) and (4) are not computed, so no certificate is claimed. `prop:653` now
has parts (1)–(2); §7 says (5) "fails at the steps into the residues of w and −11, and holds at
half of the other residues of their cycles"; Open Problem 1 asks whether one of the eight is a
certificate. `sibling.py` 15619 bytes `5d44d81d…be0`, `sibling.json` 24392 bytes `a9a72ff5…2137`;
default replay now ≈45 s.

## Minor comments

1. `\subset D` → `\subset\mathcal T_p`.
2. `[F′:K′]` → `[\widetilde K′:K′]`.
3. Referee right: the companion's display is its equation (1) (checked in its `.aux`). All "(2.1)"
   citations are gone; the display is now `lem:fano-h1`.
4. Appendix A lists 375, 555, 530, 530, 588 for h = 1, h₂, h₅, h₅′, h₃, the order of
   `prop:cert-computation`(3).
5. Resolved by the move: `lem:cert-degree` now precedes `lem:cert-edge` (in App. B).
6. `lem:separation`: s̄ ∉ F_p so s̄ ∉ {0, −27, 5} and R_s̄ is nonsingular; a² − 2p ≠ 0 because 2p
   is not a square.
7. `thm:certificate` proof split into "Distinct characters" and "Nonvanishing".
8. `thm:density-one`: "every elliptic curve over a number field with j-invariant j".
9. `def:good-residue` moved to §2.2 (before first use); the incidence open is defined over any field
   of characteristic ≠ 2, 3 (§2.2 and App. B.2); f₄₅ over F_p is the extension of the reduced recipe.
10. `prop:sibling-sign`: a sentence before it says only p ≥ 5 is used; proof says the lifted roots
    avoid 0, −27, 5, so E_ỹ and R_ỹ are elliptic with good reduction.
11. `lem:sieve`(1): d ≤ min((X/4)^{1/12}, (X/27)^{1/12}) ≤ X^{1/12}, with the reason.
12. `rem:crater`: the depth-zero reading of Kohel/Sutherland is marked as our inference (3 ∤ the
    conductor of Z[π]); −83 and −2603 are stated to be fundamental.
13. Checked. **The referee's suggestion is wrong as stated**: an element of PGL₂(F₅) ∖ A₅ that
    preserves ℓ₀ (e.g. z ↦ 2z) commutes with ι and conjugates ȷ to ιȷ, so it carries f₄₅ at −s to
    a map with the signs of f′ at s, not to f₄₅; Selmer Lemma 2.1 does not give γ₃² = γ₋₃². The
    equality is nevertheless true: new `rem:cert-gamma` proves c_s² is locally constant on the
    admissible locus in C (complement of finitely many points; Néron extension of f₄₅ in families;
    the cup product determines ℰ up to sign), so γ_s² is the same at both markings (not used). The
    same analysis shows the old sentence "N₃ = N₋₃ is not an independent confirmation" was wrong;
    it is replaced by "the two markings are separate computations" with the reason.
14. `rem:equidistribution`: "not used below"; [Q_b:Q] = 7⁶·2016 (Q(𝒜) = Q(E₀[7]) since GL₂(F₇)
    acts faithfully on 𝒜); stated as the Q_b-factor of [M:Q], the rest not computed.
15. `rem:local-group`: the coordinates are i = 2, 5 of Selmer Remark 3.6 (monomials e₁^{5−i}e₂^i,
    eigenvalues 1 and 23), i.e. types x̄²ȳ³ and x̄⁵ with i counting x̄ (checked against the remark).
16. `lem:transport`: for an isogeny the commutation with Π is used only on cohomology.
17. Collino now cited through Beauville §3, proof of Corollary 3 ("H₁(F,Z) is torsion free [3]"),
    checked in the cached text. The paper's literature record had Beauville's title wrong ("The
    fundamental group of the Fano surface"); corrected to "On the second lower quotient of the
    fundamental group" (the bibliography was already right).
18. README: "11 ≤ p ≤ 199".
19. Intro: the tower paper works over Q with an explicit 3-adic level of 176c2 and controls torsion
    through its mod-7 image; here Serre's open image theorem and the uniform torsion bound replace
    both.
20. Not claimed, with reasons (§7): a sieve over F is not proved, and the degree-one condition can
    fail entirely: if F ⊃ Q(√−3), no p ≡ 2 mod 3 has a degree-one place, so the method gives nothing
    over F. Theorems 1.2 and `thm:per-prime` already cover number fields at degree-one places.

## Trust boundary as now stated

Proved here: §§2–6, App. B, App. C (computer-assisted through `prop:cert-computation`).
Imported from companions: tower Lemma 3.4, Prop 3.7. Classical: Altman–Kleiman,
Clemens–Griffiths (11.19, 12.37, 13.1), Roulleau Prop 12, Milne Thm 3.2, Collino via Beauville,
Beauville Prop 2, BLR, SGA 4½, Jannsen, Serre (open image, Chebotarev), Silverman, Néron–Ogg–
Shafarevich, Bertini. Same-method caveat for App. C stated. (0,6) remains a corroboration.

## Gates

- `make -C papers/sym5-griffiths-density`: exit 0, no warnings; 39 pages (was 33).
- `make release-check`: exit 0; 42 statements, 20 imports, 6 evidence entries; PDF byte-identical.
- `make detector-check`: exit 0 in 6 min 29 s; Λ₂₃(cl B) = (0,6), all controls, N₃ = N₋₃ = 5; default replay incl. second enumeration passes.

## Surfaces updated

`sym5_griffiths_density.tex`, `cycles.tex`, `machinery.tex`, `certificates.tex`,
`applications.tex`, `appendix-certificate.tex`, new `appendix-fano.tex`, `refs.bib` (Roulleau,
MilneAV), PDF, `README.md` (table; lede unchanged), `verification/README.md`, `replay.sh`,
`check-claims.py` (inventory includes `fixed-lines-23`), `claim-map.json`, `imported-sources.json`
(removed `selmer-edge`, `selmer-geometry`; added `tangent-bundle`, `aut-compat`, `rational-maps`,
`continuous-class`), `evidence.json` (`fixedlines23`; `sibling` role), `claim-ledger.md` (C1, C2,
C9, new C10, method attribution), `literature-audit.md` (37 works: 1 full, 27 partial; Roulleau,
Milne, Clemens–Griffiths §12; Beauville title).
