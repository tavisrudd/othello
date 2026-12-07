# C1382: response to cold read 2 of sym5-griffiths-density

Worker: claude-c1382-r2, 2026-12-06. Report answered: `notes/C1382/coldread-2.md` (paper at
d2ad21612). Revision commit: 8ab49ebe2 (and the commit that adds this file). Rendered numbers are
those of the revised PDF (66 pages); labels are stable. New: Section 8 "The sibling sign at 653"
(`sec:653`, holds Proposition 8.1 `prop:653`); Limits is now Section 9.

## Major comments

| #    | Comment                                    | Action (label)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|------|--------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| M1.1 | Independent recomputation of the vectors   | Not in this round (supervisor: follow-on card). Paper keeps the statement that recomputation is a well-posed finite task, and adds that the fixed lines with edge values are published so membership, fixedness and values can be checked line by line (App. C after `prop:cert-computation`; App. A).                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| M1.2 | Which checks detect a shared-formula error | New paragraph "Errors common to the implementations" after the conventions paragraph of `prop:cert-computation`: checks (i)–(v) with what each excludes; Lefschetz numbers validate the lines, not the values; an error composing all edge maps with one endomorphism α of R scales N by a unit or kills it, so cannot create N ≠ 0; h₃ remark made exact: N_s = 1 + 3r₅ at both markings (new output of `value_table.py`), nonzero for r₅ = 6 and r₅ = 0, zero only for r₅ = 2; r₅ is tested by agreement of the two enumerations and by (ii).                                                                                                                                                                                                                          |
| M1.3 | Publish fixed lines with edge values       | `verification/fixed-lines-23/fixed-lines-data.txt.gz` (160,916 B; 437,879 B plain): 2578 lines per marking s = ±3, with f_i5(L) and routes, written by `enumerate.py --lines`, regenerated and compared (decompressed) by `enumerate.py --check` in the default replay. `verification/conjugate-47/fixed-lines-47-40-data.txt.gz` (458,709 B; 1,106,650 B plain): 6541 lines at s̄ (NEG=0), written by `conjcert.gp` with `LOUT`, compared by `replay47.sh` (`--detector`). Format documented in the verification README ("Published Fixed-Line Data") and the 23 file header; App. A paragraph; inventory table; evidence roles; SHA256SUMS and size table updated.                                                                                                     |
| M2   | Imported pinpoints at source               | Second-pass check recorded in `literature-audit.md` § "Pinpoint check at source, second pass": CG (3.7)/Lemma 3.4, §4, 10.2, 11.19, 12.37, 13.1; Beauville Prop. 2 and the Collino sentence; AK (1.4), (1.12), (1.16)(i), (3.3), (4.2) with a mixed-characteristic generality paragraph; BLR §1.2 Prop. 8; SGA 4 XII, XVI, XVIII; Milne Thm 3.2. Pinpoints sharpened in `prop:specialization`: SGA 4 XII Cor. 5.5(iii), XVI Cor. 2.2 (registry `basechange` updated). Registry `fano-albanese` gains the CG modulo-torsion convention. Lemma C.5 (`lem:cert-cohomology`): one-line UCT/Poincaré-duality derivation added. Collino original: NOT COVERED (attempts recorded). Header recount: 3 full text, 38 partial.                                                    |
| M3   | Proof map and Figure 1                     | Figure redrawn: machinery box ("Sections 2 and 3") feeds both Chebotarev boxes (drawn over crossings); curved "mod 7" arrows from both computer-assisted boxes into Props 6.4 and 6.8; dashed arrow 23 → 47 labelled Prop. C.9(1), #R₉(F₂₃) = 21 via Lemma B.7 (`lem:fano-triangle`); boxes spaced, labels off the crossings, no hyphenation in boxes; caption states that the mod-7 class, not the certificate, propagates. Text: Prop. 3.8 removed from Thm 4.2's list and placed in the explicit-theorems and density paragraphs; Lemmas 2.1–2.3 bullet added; Lemma B.7 in "local input"; "Density one" opens with "What propagates is the class modulo seven" and names the direct uses of Lemmas 3.5, 3.13, Prop. 3.6; "Thin families" names (G0) and its sources. |
| M4   | Lemma 3.4 at x = 5, −27                    | `lem:moduli`: statement now gives j of pair and quotient and the coordinate 729/x of (quotient, dual kernel) at every non-cuspidal x, and the last sentence for non-cuspidal t; proof adds "All non-cuspidal points": the quotient-pair map is a morphism of Y₀(3) by the coarse moduli property, equal to x ↦ 729/x on the dense open U, hence everywhere; the subgroup part now argues with an arbitrary pair (𝒞₀, C₀) instead of the models E_t. Also "with its proof" → "follows … the Fricke step is argued here by pole orders".                                                                                                                                                                                                                                   |
| M5   | Presentation                               | Commentary moved out of `thm:explicit` (reduction-type sentence), `thm:family` (dependence of K⁺, r), `lem:separation` (last two sentences, now after the proof), proof of `lem:loc-gal` (ramification sentence). Section 7 is now a five-item list (companions; certificate at 23; at 47; classical; other finite statements). App. A: programs' (i)–(ix) and (i)–(iv) as lists. Related work first paragraph: three-item list (transcendental parameters; curves and Jacobians; other mechanisms). Renames: Fricke morphism w → w₃ (proof of `lem:moduli`); residue c → j̄ in `thm:relative-intro`. Table 1 caption lists the remaining local meanings (F, f, G/H, v, w, S, c, P).                                                                                     |

## Minor comments

| #  | Action                                                                                                                                                                                 |
|----|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1  | Key idea: p ≥ 5, p ≠ 7, p ≡ 2 (3) and a good residue are the standing conditions (1), (2); "three local facts, its conditions (4), (3) and (5)". README Method matches.                |
| 2  | Abstract: "and, explicitly, for every curve"; "at a point of F₂₃ where it is regular". README lede identical.                                                                          |
| 3  | Thin-set sentence restricted to deg f ≥ 2; deg f = 1 differs from Theorem 1.1 only in the ordering.                                                                                    |
| 4  | Replaced: no condition on reduction at v; additive potentially good reduction is covered but not counted by the densities of (1).                                                      |
| 5  | After Theorem 1.5: no member of the set of primes other than 47 is exhibited.                                                                                                          |
| 6  | After Theorem 1.2: union density 1 − (1 − δ₂₃)(1 − δ₄₇) = 0.2341… for curves and 15/64 for j, the lower bounds from the two certificates alone (Lemma 5.4).                            |
| 7  | §2.2: marking algebra, half trace as half the pushforward along the degree-two finite morphism; "direct" = attached to t itself, the cycles of Thm 4.2 being its transports.           |
| 8  | Lemma 2.2 proof rewritten for line bundles (normal bundles of {O}×R and R×{O} trivial).                                                                                                |
| 9  | Definition 2.6 cites Milne Thm 3.2 and AK (1.12) for the extension; the later sentence now says Lemma 3.12 identifies it with the reduction.                                           |
| 10 | §3.2: 5 ∈ T_p not excluded in general; the cycles of (23,9) and (47,40) do not contain 5.                                                                                              |
| 11 | Definition 4.1(5): "which exists by (2), (3) and Proposition 3.6".                                                                                                                     |
| 12 | Lemma 3.11: last two sentences moved after the proof.                                                                                                                                  |
| 13 | Prop. 6.4 proof: p ≥ 17.                                                                                                                                                               |
| 14 | Setup 6.7(2): Q(R[7]) ⊂ Q_b (faithfulness of Sym⁵ ⊗ det⁻² on GL₂(F₇)); listed for readability.                                                                                         |
| 15 | Lemma 6.3: both uses of Lemma 3.13 at 23 now cite Theorem C.1(1) (9 is a good residue).                                                                                                |
| 16 | Prop. 8.1 moved to its own Section 8, "The sibling sign at 653".                                                                                                                       |
| 17 | Section 7: "proved here, following that paper"; Lemma 3.4 proof: "follows".                                                                                                            |
| 18 | Confirmed, no change: 10.5281/zenodo.24888529 is the v0.4.0 version DOI (Zenodo API record, recorded in C1375 response 3); the bib also gives the concept DOI 10.5281/zenodo.24886193. |
| 19 | See M3.                                                                                                                                                                                |
| 20 | README Method step 2: residues are values of t with j = J₃(t); condition reads "reduces, at a place with completion ℚ_p, to J₃ of a residue of the cycle other than 5".                |
| 21 | Remark 5.3: no certificate with p = 5 is exhibited; Prop. 3.8 and §6.1 exclude p = 5.                                                                                                  |
| 22 | "A first reading may retain …" moved to the top of Appendix C.                                                                                                                         |

Also from §2 of the report: the Shnidman–Sweeting quotations must be rechecked against the versions
current at publication (pre-publication check, not done now: the cited versions are those verified
in the audit). Section 7 "Theorems 1.1 and 1.5 add Chebotarev" now also names Theorem 1.4.

## Statements whose digest moved (no substance change)

`lem:moduli` (M4 extension to all non-cuspidal points, directed), `thm:explicit` and `thm:family`
(commentary moved out), `lem:separation` (remarks moved out), `thm:relative-intro` (c → j̄).
Claim map refreshed with `check-claims.py --update-map` after this review; no claim-ledger row
changed.

## Evidence

- New data: the two `.gz` files above, both in SHA256SUMS, git-tracked (`*.gz` is not ignored).
- `value_table.py` item 5: N with the h₃ entry r ∈ F₇: `[1, 4, 0, 3, 6, 2, 5]` at s = ±3.
- Changed programs: `enumerate.py` (`--lines`, data check), `conjcert.gp` (`LOUT` dump; the six
  `fixed-47-40-*.json` outputs unchanged), `replay47.sh` (data compare), `value_table.py`.

## Pinpoints

Checked at source this round (details and quotations in the audit): CG (3.7)/Lemma 3.4 (qualified:
CG work modulo torsion, harmless since H³(V,Z) is torsion-free), §4 (qualified: the family of lines
enters in §11), 10.2, 11.19, 12.37 (statement text only), 13.1 (image); Beauville Prop. 2 and the
Collino sentence (image); AK (1.4), (1.12), (1.16)(i) over a field, (3.3), (4.2) over a locally
noetherian base, with the base-change assembly for Z_p, Z_{p²} and the s-curve; BLR §1.2 Prop. 8;
SGA 4 XII Cor. 5.5(iii), XVI Cor. 2.2, XVIII 2.9 (Var 2), 3.2.5 (retyped edition); Milne Thm 3.2.

Unchecked: Collino LNM 947 (bot wall, 403, no open copy; NOT COVERED); CG 12.37 diagram and the
other CG items on page images (OCR only); AK blanket hypotheses on the page image and the proofs of
(3.3), (4.2) beyond their openings; SGA 4 in the 1973 print; the earlier list (Silverman App. A,
Nori, Ceresa, Bardelli, Collino–Pirola, Schoen 1986/1993, Beilinson, Serre *Topics* section);
MathSciNet NOT COVERED.

## Gates

- `python3 verification/check-claims.py`: 60 statements, 19 imports, 11 evidence entries, ledes and
  disclosures match.
- `make release-check`: pass on 8ab49ebe2 (replay, claims, clean-build PDF identity; 66 pp.).
- `make detector-check`: pass (exit 0) on 8ab49ebe2, including the regeneration and comparison of the 47 line data.
- Every SHA256SUMS entry tracked (`git ls-files --error-unmatch`).
- Process-word grep over the paper tree: only the AI disclosure's "drafting", the existing zbMATH
  "reviewer's" quotation in `literature-audit.md`, and a hash in `claim-map.json`.

## For Tavis

1. `lem:moduli` statement now covers every non-cuspidal x (the M4 repair); the old statement asserted
   the quotient j-invariant and the coordinate 729/x only on x(x−5)(x+27) ≠ 0.
2. The h₃ analysis (N = 1 + 3r₅) is a new paper-facing fact: nonvanishing at 23 depends on r₅ ≠ 2.
3. Data size: 0.62 MB of gzip in the repository and mirror.
