# C1375: appendix "The certificate at 23" — report

2026-12-06. Paper: `papers/sym5-griffiths-density/`. New file
`appendix-certificate.tex` (Appendix B, about five and a half pages in the PDF).

## Result

The appendix proves, without the detector theorem of sym5-fano-selmer (its §3):

- `thm:cert23`: (1) 9 is a good residue at 23 with markings ±3; (2) the image of
  cl(X̄_9) in H^1(F_23, T_{R_9}/7) is nonzero.
- `cor:loc23`: loc_23(cl(B) mod 7) = inf(ȳ) with ȳ ≠ 0, i.e. `eq:loc23`, and the
  first part of `eq:C23`. This is everything the main body draws from "the
  certificate at 23".

No gap or error was found in the companion's argument; the stop rule did not
trigger. Small repairs the specialized proof makes (they agree with
`notes/C1375/redteam-detector-proof.md`) are listed under "Differences".

## Structure of the proof

1. Test functional Θ(a) = ∫_{R^5} a ∪ ϑ, ϑ = x⊗x⊗x⊗y⊗y, with x the Lang-torsor
   class of χ: R(F_23) → F_7 and y the unique lift of the Frobenius eigenclass
   of eigenvalue 2 in H^1(R̄, F_7(1)). Θ ≠ 0 on [X̄_9] gives (2).
2. `lem:cert-edge`: smooth model over Z_23, edge maps on the special fibre as
   Néron specializations, agreement with the recipe on its domain, the three
   relations (triangle constant is 0 because #R(F_23) = 21 is odd); unit
   conditions listed.
3. `lem:cert-degree`: (f_45, f′): S → R_9 × R′ has degree 16 (four non-base
   transversals of two skew lines on a smooth cubic surface; D^(2) → Pic^2
   birational; norm map of degree 4). Hence f_45 is not constant and
   E(f_45^*ξ, f_45^*η) = c_s ∫ξη with c_s | 16.
4. `lem:cert-cohomology`: mod-7 cohomology of the Fano surface: basis x_i, y_i;
   ∧²H^1 ≅ H^2; ∫ abcd = γ_s² I_0 with γ_s² ∈ {1, 2, 4}.
5. `lem:cert-diagonal`: (1 × c)^*[Δ] equals its Künneth (2,2) expression in
   arithmetic cohomology; the H^1(F_23, H^3) ambiguity dies by Schur.
6. `lem:cert-fixed`: m_{g,i}(ℓ_S) = γ_s² b_{g,i} (pullback along (1, gF)).
7. `lem:cert-value`: Θ([Z̄_s]) = (1/5) D(ℓ_S).
8. `prop:cert-computation` (computer-checked) gives N_s = 5, so
   Θ([Z̄_s]) = γ_s², and Θ([X̄_9]) = (γ_3² + γ_{−3}²)/2 ≠ 0 because −1 is not a
   square mod 7.

## Differences from the companion's proof

- No Frobenius graphs and no λ_p: the functional is a cup product with an
  explicit class. The companion's Step 6 identity "class of the origin = x ∪ y"
  and its Step 7 are not needed (the link to loc_23 is the paper's own
  `lem:return` and `lem:transport`).
- Calibration: only the geometric half of the companion's Lemma 3.3 is used
  (degree 16 of (f_45, f′)), rederived. Its computer-assisted half (the witness
  f′ = −f_23 at s = 3, Nagell–Lutz, the deformation argument giving γ² = 4 for
  all members) is not used: orthogonality of (e_4−e_5)⊗U and (e_2−e_3)⊗U gives
  c_s c′_s = 16 directly, so γ_s is a 7-adic unit. The exact value γ² = 4, hence
  the value (0,6), appears only in `rem:cert-normalization`, marked as unused.
- Collino's torsion-freeness is invoked before passing from Z_7 to F_7
  (redteam item 2). Beauville's index two is still cited: it supplies
  b_2 = 45 / surjectivity of ∧²H^1 → H^2 mod 7, which the Künneth argument
  needs; nondegeneracy of I_0 is also checked directly (rank 45).
- Special-fibre edge maps defined as Néron specializations with the unit
  conditions (redteam item 4).
- The ±s agreement is not presented as evidence; the appendix says the two
  markings are exchanged by the marking-swap permutation. Both markings are
  needed because X̄_9 is their half sum; the conclusion does not need
  γ_3 = γ_{−3} (redteam item 1).
- Non-generic incidences are described and counted (redteam item 6); see
  "Computations".
- F^*y = 2y is derived from uniqueness of the lift, with F a k-morphism.

## What the paper still cites from sym5-fano-selmer, and why

- §2 only: the pencil, labels, recipe, (2.1) H^1(S) ≅ W ⊗ U, Definition 2.3,
  Proposition 2.4(1),(2), Lemma 2.1 (import `selmer-edge`), plus the existing
  `selmer-geometry` (definitions of Z_s, B, the projector). These are the
  construction of the objects, not the detector. Proposition 2.4(2) needs
  "f_45 not constant", which the companion takes from its Lemma 3.3; the
  appendix supplies it (`lem:cert-degree`).
- Theorem 3.2 is cited as the origin of the method; Lemma 3.3, Definition 3.1
  and Proposition 3.9 only in the remark comparing normalizations.

Replaced (no longer needed by this paper): Theorem 3.2(1)–(3) and its proof
(Steps 1–7), Lemma 3.3 (calibration), Lemma 3.4, Lemma 3.5 (arithmetic
diagonal), Lemma 3.7 (smoothness) at 23, Lemma 3.8 (detector rows),
Proposition 3.9 at 23.

## Classical sources and read depth

| Source                                              | Pinpoint                               | Depth / access                                                                                                                                              |
|-----------------------------------------------------|----------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Clemens–Griffiths, Ann. of Math. 95 (1972)          | Thm 11.19, Prop 13.1                   | `partial`: both statements read; cache key `10.2307/1970801`, SHA-256 `6cfe96ec…7a60a60`                                                                    |
| Beauville, Springer PROMS 71 (2014)                 | §3, Prop 2 and proof                   | `partial`: §3 complete; key `web:beauville-Pi1`, SHA-256 `1b1d714c…c6cbf4`                                                                                  |
| Collino, LNM 947 (1982)                             | torsion-freeness of H_1                | `secondary only`, through Beauville §3 (partial); text not reached                                                                                          |
| Deligne, SGA 4½, Cycle                              | Théorème 2.3.8(ii)                     | `partial`: 2.3.7–2.3.8 statement, from a scan with poor OCR, not checked against page images; key `book:SGA4half-leiden-scan`, SHA-256 `8ce1bc1c…41d38969` |
| Altman–Kleiman, Compositio 34 (1977)                | (1.4), (1.12), (1.16)(i), (4.2)        | `partial` (earlier audit, sym5-fano-selmer item 18); locators re-found in the cached text                                                                   |
| BLR, Néron Models                                   | §1.2 Prop 8                            | locator not re-verified here (cached scan has no usable text); status as in the earlier audits                                                              |
| Bertini's theorem; lines on a smooth cubic surface  | by name                                | no source consulted; cited by name without pinpoint. The count of transversals is given with a short proof                                                  |

Bibliographic data for the three new bib entries were copied from
`papers/sym5-fano-selmer/refs.bib` (consulted there). The paper's
`literature-audit.md` was not edited (outside the allowed set); these rows
should be added to it.

## Computations and replay

New: `verification/detector-23/certificate.py` → `certificate.json`
(SHA-256 in `detector-23/SHA256SUMS`: `a62fdef8…` and `3a370bc3…`). It reuses
the modules of the independent implementation and asserts equality of its
logarithms with `results.json`. It certifies, for s = ±3 over F_23:

- Φ_s = 21v³+6v²+12v+2 and 8v³+2v²+v+15, discriminants 3 and 9, constant terms
  2 and 15; 328 and 312 of the 375 F_23-lines lie in the incidence open;
- I_0 has rank 45 over F_7; dim L = 3; rank of the m_{g,i} is 2; D in the span;
- routes: of 12,890 pairs (L, i) per marking the recipe is defined at the first
  g in 12,520 (s = 3) and 12,478 (s = −3); in the remaining 370 and 412 all
  four direct expressions are undefined (line meets gℓ_0, projection tangent to
  Q_0, or through the point of Q_0 with L_w = 0) and a triangle
  f_ij + f_j5 is used; reason counts are in the JSON; all defined direct
  routes agree (39,921 and 39,924 comparisons, 0 mismatches);
- the 300 equations m_{g,i}(ℓ) = b_{g,i} are consistent; N_3 = N_{−3} = 5;
- table of (c_3 N_3 + c_{−3} N_{−3})/10 mod 7 over c ∈ {1,2,4}²: all nonzero;
  entry (4,4) is 4, the companion's value.

Node question: the two residual lines over a point of Q_0 meet on ℓ_0, so a
line through the node meets ℓ_0 and is outside the recipe's domain; a
coincident pair (r = 0) still gives the point (u, 0) of D. No r ↦ −r ambiguity
arises for a line missing ℓ_0, since its incidence point has λ = 1.

It does not certify the lemmas that turn N_s ≠ 0 into the nonvanishing.
Independent replay: the fixed-line data are those of `run.py`, already
compared with the companion's published rows (`comparison.json`); the route
agreement and the consistency of 300 equations in 3 unknowns are internal
cross-checks. No second implementation of `certificate.py` exists.

Tooling: Ergodis was considered first; as recorded for the detector bundle
(`notes/C1375/detector-23/README.md`, "Tooling") it has no extension fields
above order 256 and no elliptic-curve group law, and the check needs
F_{23^10} and R(F_23); Evolve has no rule search to apply. Plain Python,
reusing the bundle's modules. Run time: `certificate.py` 2 min 25 s on one
core, under 1 GiB.

Replay (from `papers/sym5-griffiths-density`):

```sh
make detector-check   # checksums, regenerates five JSON outputs, byte comparison
```

## Gates

- `make -C papers/sym5-griffiths-density`: exit 0 (no overfull boxes or warnings).
- `make release-check`: exit 0; 34 statements, 19 imports, 4 evidence entries;
  PDF byte-identical to a clean build.
- `make detector-check`: exit 0 in 6 min 12 s (checksums; five JSON outputs regenerated and
  byte-identical; Λ_23(cl B) = (0,6), all controls; N_3 = N_{−3} = 5).

## Changes needed outside the appendix (not made; for the referee-response round)

1. Abstract, introduction ("All results depend on one input…", "Dependencies
   and trust boundary"), Theorems 1.1–1.3, `prop:certificate-23`,
   `prop:chebotarev`, `thm:per-prime`: drop "Assume the certificate at 23" and
   the description of it as an imported input; cite `thm:cert23` /
   `cor:loc23`.
2. §2.3 (`subsec:c23`): the detector Λ_p and `eq:C23` can be replaced by the
   statement of `cor:loc23`; `eq:loc23` is now proved there.
3. `prop:certificate-23`, condition (4): cite `thm:cert23`(2) directly (the
   current route through `eq:loc23` and back is valid but circular in
   presentation); condition (2): cite `thm:cert23`(1).
4. `lem:spread` and `prop:chebotarev` annotations: `\imports{cert23}` →
   `\uses{thm:cert23}`; then the `cert23` import entry can be removed.
5. Table 1, row 2 ("Detector Λ_23 and its factorization…"): no longer an
   input. Row 1 should add "(2.1), Prop. 2.4(2)". Row 3 was updated.
6. Appendix A, last paragraph ("The certificate at 23 is computed in…"):
   reword; mention `certificate.py`.
7. Paper `README.md` verification table, row "Certificate at 23": now "proved
   in Appendix B; finite computation in this package".
8. `literature-audit.md`: add the source rows above. `claim-ledger.md`: no
   novelty claim is made by the appendix (method attributed to the companion).
9. Open Problem 1 and "Limits": the dependence is now on a computer-assisted
   proof in this paper rather than on an imported value.

## Commits

One commit for the appendix, registries and verification bundle (subject "C1375: appendix
proving the certificate at 23…"), and one for this report.
