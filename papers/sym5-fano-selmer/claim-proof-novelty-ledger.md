# Claim, proof, and novelty ledger

Status of this ledger: revised draft, December 2026, in step with
`sym5_fano_selmer.tex` and its sections. It is the single home of every
novelty statement for this paper (`notes/literature-audit-conventions.md`,
"Novelty text has one home"). The literature audit was run on 3 December 2026
(`literature-audit.md`); its verdicts are rows N1 to N3 in § Novelty below.
The manuscript quotes rows N1 and N2 once, at the end of the Related work
paragraph of the introduction. No other surface may state them.

Review verdicts are those of the internal cold referee
`notes/C1308/2026-12-01-fable-cold-referee-report.md` (sections C1 to C4; its
recommendation was major revision with the two headline claims treated
separately), of `notes/C1308/2026-12-01-referee-response.md`, and of the four
controls requested by that referee, `notes/C1322/K1` to `K4` (2026-12-03).
The verdicts apply to the source reports. The manuscript itself has had two
cold referee reads (`notes/C1322/cold-referee-report.md`, PDF at `51de1a25b`,
and `notes/C1322/cold-referee-report-2.md`, PDF at `832a13bfc`; both major
revision); the revisions answering them are recorded in
`notes/C1322/response-to-cold-referee.md` and
`notes/C1322/response-to-cold-referee-2.md`. The canonical-proof review
`notes/C1322/report--canonical-proofs.org` is the source of the v2 targets
marked "(canonical review)". There has been no external referee
and no Lean formalization. The order-two proof was reviewed separately in
`notes/C1331/review--assembled-order-two.org` (including its follow-up)
and `notes/C1331/review--cold-referee-order-two.org`. These reviewed the
assembled research proof before manuscript integration. The latter
recommended major revision for exposition and verification of imported
geometry. It independently replayed the detection at 71 and checked
the algebraic interfaces described below.

Version plan. In v1 the theorems are computer-assisted and cite the
certificates of the computational supplement `verification/` (copied from the
source bundles with hashes rechecked), with K1 to K4 as second routes. "Depends on
computation" says whether the claim would be unproved today without a
certificate. "Proof in manuscript" is one of: proved in text; computer-assisted
(a text proof that cites named certificates); conditional.

Scope. Held back from this manuscript: the mirror-field descent, the
Fricke-seed family over the field of the square root of 94, and the
Heegner-point computations. The density statement for the reciprocal family
and the very-general complex nonvanishing of the source tasks are also not in
the manuscript.

## Summary

| ID  | Labels                                                                                          | Claim in brief                                                   | Proof in manuscript      | Review and controls                              | Depends on computation |
|-----|-------------------------------------------------------------------------------------------------|------------------------------------------------------------------|--------------------------|--------------------------------------------------|------------------------|
| B1  | `thm:selmer-basis`                                                                              | cl(A), cl(B) are a basis of the integral Selmer lattice          | computer-assisted        | no error found; K1, K2, K3 consistent            | yes                    |
| B2  | `prop:edge-maps`, `prop:sym5-projector`, `def:fano-cycle`                                       | Edge maps; projector integral at 7; Fano cycle null-homologous   | proved in text           | step checked in the basis proof                  | no                     |
| B3  | `lem:models`, `def:cycles-AB`, `prop:reciprocal-pair`                                           | Two rational cycles on one E^5 with coefficients integral at 7   | computer-assisted        | sampled                                          | identities only        |
| B4  | `thm:graph-functional` (1), (2)                                                                 | Graph functional is a functional of the class; isogeny transport | proved in text           | no error found                                   | no                     |
| B5  | `thm:graph-functional` (3), `lem:calibration`, `lem:fano-cohomology`, `lem:arithmetic-diagonal` | Evaluation by fixed lines; scale 4                               | computer-assisted        | no error found; K4 direct value agrees (mod 13)  | calibration evaluation |
| B6  | `lem:smoothness`, `lem:detector`, `prop:independence`, `cor:independence`                       | Rows (0,1), (3,0), (5,2) at 23, 97, 653; minors 4, 2, 6          | computer-assisted        | fragile point removed by K1                      | yes                    |
| B7  | `prop:griffiths`                                                                                | Independence modulo algebraic equivalence                        | proved in text           | standard                                         | through B6             |
| B8  | `prop:local-conditions`, `cor:cycles-in-selmer`, `lem:torsion-free`                             | Local conditions; cycles in the Selmer lattice; freeness         | proved in text           | checked by hand                                  | no                     |
| B9  | `prop:image`, `prop:induced`, `cor:kummer`, `prop:kummer-space`                                 | Induced module; Kummer space of dimension 4 + delta              | proved in text           | checked by hand                                  | field data only        |
| B10 | `lem:ordinary`, `prop:unit-kernel`, `cor:two-plus-delta`                                        | Four units, two equations, kernel of rank two                    | computer-assisted        | architecture checked; K2 consistent              | yes                    |
| B11 | `lem:index-prime`, `lem:integrality`, `prop:class-number`, `lem:overgroup`, `lem:packing`       | Class-number identity; index 290709; bound 22776299              | computer-assisted        | checked by hand                                  | yes                    |
| B12 | `prop:hecke-value`, `cor:delta-zero`                                                            | Enclosure of the octic Hecke value; class-group parts vanish     | computer-assisted        | set-up checked; K3 agrees in Re and Im           | yes                    |
| B13 | `thm:upper-bound`                                                                               | Selmer rank at most two, no Riemann hypothesis                   | computer-assisted        | credible; architecture checked                   | yes                    |
| B14 | `thm:analytic-order`, `lem:sym5-local`, `lem:sym5-analytic`                                     | Exact central order two and equality with the seven-adic rank  | computer-assisted        | C1331 assembled proof reviewed                   | yes                    |
| B15 | `rem:conditional-order` (historical)                                                            | Earlier order-two strategy                                      | superseded by B14, B17–B20 | record of earlier review                       | n/a                    |
| B16 | `cor:cycles-units`                                                                              | Reductions of the cycles span the unit kernel                    | proved in text (from B1) | K2: compatibility across three primes            | through B1             |
| B17 | `thm:fano-class-29` | Cycle A has a nonzero rational 29-adic Selmer class over F | computer-assisted | graph and recount independently replayed | yes |
| B18 | `thm:actual-packet-comparison` | Fixed auxiliary period under central nonvanishing, actual packets and integral concentration | proved in text using imported results | comparison and its inputs reviewed in C1331 | small local inputs |
| B19 | `prop:integral-reciprocity`, `lem:projected-finite` | Integral projection and coefficient-valued reciprocity force vanishing over F | proved in text using imported results | interfaces reviewed in C1331 | through B17 and B18 and local admissibility |
| B20 | `subsec:rational-factor`, `lem:central-derivative` | Twist isolation and exact multiplicity two over Q | computer-assisted | analytic programs read by C1331 referee | yes |

## Rows

Paths are relative to the repository root. Hashes and replay commands for
every certificate are in `verification/README.md`.

### B1 `thm:selmer-basis`

- Statement. For E: y^2 = x^3 - x^2 - 77x + 289 and T = Sym^5 T_7(E)(-2), the
  seven-adic étale Abel–Jacobi classes of the two Fano cycles A, B form a basis
  over the seven-adic integers of Sel(T), the inverse image of the Bloch–Kato
  group in the cohomology of T unramified outside 2, 7, 11 and infinity. The
  Selmer dimension is two. Computer-assisted; no Riemann hypothesis.
- Proof in manuscript. Section 5: `cor:cycles-in-selmer`, `lem:torsion-free`,
  `cor:independence`, `thm:upper-bound`, Nakayama.
- Proof source. `notes/C1308/report--176c2-basis-reader.org`; outline in
  `notes/cubic-threefolds/findings.org` `#basis`.
- Review. "I found no mathematical error. I regard the Selmer basis theorem
  as probably correct and as a computer-assisted theorem." The three weakest
  links named by the referee and their state: (a) the exact zero at 23: K1
  measured the missing entry and a third row, so no single zero carries
  independence; (b) the octic value: K3 agrees by a separate PARI program,
  non-rigorous; (c) no cross-check between cycles and descent: K2 predicted
  the 653 row before it was measured.
- v1 proof route. Certificate-backed: rows B6, B10 to B13, then freeness and
  Nakayama.
- v2 target route. Same architecture with a fourth row at 1409 (1087 is
  excluded: #E(F_1087) = 1120 is even).
- Computational supplement. See B6, B10, B11, B12.
- Novelty. Rows N1 and N2 below.
- Open gaps. Renewed review after the revision; the imported statements still
  marked UNVERIFIED in `refs.bib` (the Bloch–Kato dimension formula locator,
  now also cited through Dainobu Proposition 5.2, B8; the Néron mapping
  property locator, B5; Collino's torsion-freeness of H_1 of the Fano
  surface, read only through Beauville §3, B5).

### B2 `prop:edge-maps`, `prop:sym5-projector`, `def:fano-cycle`

- Statement. The oriented edge maps f_ij from the Fano surface to the root
  curve are equivariant for A_5, antisymmetric, and act on H^1 through
  (e_i - e_j) tensor a fixed isomorphism; triangles sum to a two-torsion
  constant; the star of five maps is an isogeny on the Albanese. The
  projector with denominator 5! selects the symmetric fifth power and is
  integral at every prime at least 7; every projected cycle of codimension
  three is homologically trivial with class in H^1 of the twisted symmetric
  fifth power.
- Proof in manuscript. Section 2, in text. The H^1 argument for the edge maps
  replaces the multiplicity-one argument of the source by the common
  eigenspace of the two involutions; it uses that H^1 of the Fano surface is
  W tensor a two-dimensional space (cited from Hartlieb and the Griffiths
  residue).
- Proof source. `notes/C1305/report--fifth-symmetric-power.org`;
  `notes/C1307/report--elliptic-factor.org`; `notes/C1307/report--fano-shadow.org`.
- Review. Integrality at seven of projectors and half-traces is step 1 of
  the basis proof, which the referee read without objection.
- Depends on computation. No, apart from the identification of the curve
  r^2 = f(v) with the root model (an identity of invariants).
- Audit fix (C1322 internal computational audit). The sign of ρ is now fixed
  in the text: ρ(u,r) = (k^2(αu^2+β/3), k^3 α r) for f = αv^3+βv^2+γv+δ, the
  choice that reproduces the archive's signs; the other sign negates every
  log of `tab:raw` and changes no rank or minor.
- Note on the companion paper. The basis claim does **not** depend on the
  integral Künneth projectors of the companion paper
  (`notes/C1311/report--fourier-priority-audit.org` `#bridge`). The manuscript
  cites the companion in one remark (`rem:paper-a`), for context. Revision 3:
  cited as the Zenodo release (concept DOI 10.5281/zenodo.24770027, v0.4.0);
  the remark now describes the companion's actual results (integral Hodge
  conjecture in codimension at most four for products of elliptic curves;
  a conditional remark on powers of cubic threefolds), since v0.4.0 does not
  state the algebraicity of integral Künneth projectors claimed before.
- Literature. Smoothness, dimension two and geometric connectedness of the
  Fano scheme over any field: Altman–Kleiman (1.4), (1.12), (1.16)(i); over
  a discrete valuation ring: their Theorem (4.2) on the universal family,
  by base change (auditor's inference). The isotypic decomposition of H^1
  is argued in the text; Hartlieb, proof of Proposition 5.7 and Remark 5.8,
  is cited for comparison (his Proposition 5.7 does not itself state it).
- Open gaps. None from the literature audit.

### B3 `lem:models`, `def:cycles-AB`, `prop:reciprocal-pair`

- Statement. E_{-11} is isomorphic to E over the rationals; R_{729/z} is the
  twist of E_z by delta(z), a square at z = -11. A is half the trace of the
  Fano cycle from the two markings above z = -11, pushed through the
  3-isogeny; B is half the trace above w = -729/11, carried by the
  isomorphism with scale -21/11. Both are cycles over the rationals with
  coefficients in the localization of the integers at 7.
- Proof in manuscript. Text, with the identities of `lem:models` cited to the
  certificate `reciprocal_pair`.
- Proof source. `notes/C1308/report--reciprocal-pair.org`;
  `notes/C1308/report--rational-pair-97.org`.
- Review. Sampled by the cold referee.
- Depends on computation. Identities between rational functions only. The
  drafting session rechecked them independently in PARI (twist identity,
  Vélu coefficients, isomorphism [24, -192, 0, 0], the half-cubic formula).
- Revision. The models are elliptic exactly when z(z+27)(z-5) is nonzero;
  discriminants 2^12 3^12 z (z+27)^2 (z-5)^6 and 2^12 3^12 z^3 (z+27)^2
  (z-5)^6 are now stated (referee minor comment).

### B4 `thm:graph-functional` parts (1) and (2)

- Statement. At a good prime p with 7 exactly dividing the order of E(F_p)
  and p not 1 modulo 7, intersection of the reduced cycle with two graphs of
  Frobenius and pushforward to the fifth factor is a homomorphism of the
  global class, through its reduction modulo 7. Under an isogeny of degree
  prime to 7 the value transforms by the square of the degree and the
  isogeny.
- Proof in manuscript. Section 3.2, Steps 6 and 7, in text.
- Proof source. `notes/C1308/report--rational-pair-97.org` `#graph-functional`;
  `notes/C1307/report--frobenius-intersection.org`.
- Review. Followed by the referee, no error found.
- Depends on computation. No.
- Literature. Compatibility of the Abel–Jacobi class with specialization:
  Buhler–Schoen–Top, Proposition 3.1 (cited in Step 7 since the audit).
- Revision 3 (third referee, minor). Part (2) now states the hypothesis
  ΠY = Y, which covers the application; the proof says why only the (1,1)
  Künneth components of the graph classes enter (Π self-transpose and
  commuting with isogeny pullback and pushforward).
  Hochschild–Serre for continuous cohomology and the cycle class: Jannsen
  (3.4), (3.23).
- Open gaps. None from the literature audit.

### B5 `thm:graph-functional` part (3), `lem:calibration`, `lem:fano-cohomology`, `lem:arithmetic-diagonal`

- Statement. On a Fano cycle the graph functional equals 8 times a linear
  form in the logarithms of the sums of elliptic images of the lines fixed by
  hF, h in A_5. Ingredients: Néron extension of the edge maps; integrality of
  the projector, of c = 1 - e_1 - e_W and of averaging; H^1 and H^2 of the
  Fano surface modulo 7 with cup form 4 I_0; degree 16 of two disjoint edge
  maps; the arithmetic diagonal identity; multiplicity one of fixed lines.
- Proof in manuscript. One theorem with a seven-step proof in Section 3.2,
  coefficient rings stated at each step (referee major comment 4).
- Proof source. `notes/C1307/report--frobenius-intersection.org`
  `#geometric-pairing`; `notes/C1308/report--marking-and-detector.org`;
  `notes/C1308/report--rational-pair-97.org` `#graph-functional`.
- Review. No error found. K4 (complete): direct intersection at the member
  s = 2, p = 61, coefficients mod 13 gives the graph functional log 5, equal
  to the prediction of the method; it confirms 4 I_0 by point counts in eight
  of nine test pairs, including the degree-16 pair. K4 works in an analogous
  setting (coefficient prime 13), so it tests the mechanism, not the rows
  of B6.
- Revision 2. The hypothesis "#R_z(F_p) odd" is removed from part (3): the
  triangle relation now carries a constant t_ij in R(F_p)[2], which log_G and
  the cohomology classes x, y do not see (proof in Step 1). `lem:calibration`
  now names the parameter scheme U (smooth X_s, nonsingular D and R_z), the
  Néron extension of f_45, f_23 over U, and constancy of the degree as an
  alternating sum of Euler characteristics of line bundles (Hartshorne V
  Ex. 1.1, III.9.9; standard, locators not reread). The calibration cubic is
  renamed f_9 (F is Frobenius).
- v2 target (canonical review P1). The scale four from the polarization:
  f_45 ∘ f_45^† = [±4] from θ|_S ≡ 2C_L and the hyperelliptic structure of
  D, removing the witness at s = 3, the non-CM member and the family
  argument. Needs the locator of θ|_S ≡ 2C_L and the multiplicity in step 5.
- v2 target (canonical review P3). Define Λ_p intrinsically as the pairing of
  the Frobenius coinvariant with the dual invariant x^3y^2; state
  `lem:arithmetic-diagonal` as a general rigidity lemma for a finite group
  action and a central idempotent; read L as End_{A_5}(∧^2W)^∨ (dim 3 = 1+0+2)
  through the Cauchy decomposition.
- Revision. The calibration witness is printed in `lem:calibration`: R′:
  Y^2 = X^3 + 6X^2 + 3X − 1, isomorphism (X, Y) ↦ (X + 2, Y) to R_9, lines
  L_1 = ⟨e1−e4, e3−e5⟩, L_2 = ⟨e1−e5, e2−e4⟩, values f′(L_1) = −f_23(L_1) =
  (15, −57) = P, f′(L_2) = −f_23(L_2) = −P; hence f′ = −f_23 exactly (the
  earlier text called the values differences and said ±).
- Depends on computation. The calibration uses one explicit evaluation at the
  member s = 3 (`frobenius-intersection`, `calibration()`).
- Literature. Class theta^3/3!: Clemens–Griffiths, Proposition 13.1 (full
  statement read); the earlier citation to Roulleau was replaced. Index two
  of the exterior square in H^2: Beauville, §3 Proposition 2 and the exact
  sequence of Remark 4. The previous locator "Corollary 3" did not support
  the use (it concerns the lower central series).
- Open gaps. Torsion-freeness of H_1(S, Z) is due to Collino (LNM 947), not
  consulted; it is read only as recalled in Beauville §3 (secondary depth).
  Néron mapping property, BLR §1.2: book not accessible, locator
  UNVERIFIED.

### B6 `lem:smoothness`, `lem:detector`, `prop:independence`, `cor:independence`

- Statement. Detector rows (5,5,2,0,1) for p = 2 and (0,2,2,5,3) for p = 6
  modulo 7. Graph rows of (A, B) modulo 7: (0,1) at 23, (3,0) at 97, (5,2) at
  653; minors 4, 2, 6. The classes are independent modulo 7.
- Proof source. `notes/C1308/report--rational-pair-97.org`;
  `notes/C1322/K1/report--k1-independence-row.org`.
- Review. The referee's fragile point (determinant resting on the zero of A
  at 23) is removed: K1 computed B at 97 (zero), recomputed A at 23 with a
  different enumerator and the second evaluator (zero again), and added the
  row at 653. All three minors vanish only if both zeros are wrong in one
  correlated way.
- v1 proof route. Certificate-backed: `notes/C1308/rational_pair_97.json`,
  `notes/C1308/detector_rows.json`, `notes/C1322/K1/k1_independence_row.json`.
- v2 target route. A fourth row at 1087 or 1409 for a minor without a zero
  (since revision 2, 1087 is admissible: the odd-order hypothesis was removed;
  #E(F_1087) = 1120).
- v2 target (canonical review P2). The detector lemma as one polynomial
  identity in p over Z[1/30][p]; the method should fail exactly when
  3a_p^2 ≡ 2p (mod ℓ) (scan over thirteen ℓ in the review), which also opens
  p ≡ 3, 5 (mod 7) through F^2. Needs the symbolic run; the factor is
  empirical.
- Revision. Transport table `tab:transport` (generators, T_1, images,
  logarithms) added, with the verifier `verification/transport_table.py`.
  `rem:prime-choice` records that residue 4 is found in the span by the K1
  prime scan but is not covered by `lem:detector`. Revision 2: the odd-order
  condition is dropped and 1087 is listed with 23, 97, 653, 1409, 1453.
- Audit fixes (C1322 internal computational audit). `lem:detector` now says
  the row for p ≡ 2 is determined only modulo the raw relation (1,3,3,3,0);
  all choices give the same h_p·r. Section 7 attributes `tab:raw` to the K1
  outputs and documents that `twist_fixed_lines.json` records the w-markings
  at 23 with the opposite sign (logs against a point mapping to −G_R; its
  own transport gives the same entry of B); the Lefschetz assertion is stated
  for the four classes h_2, h_5, h_5′, h_3 (identity not enumerated); the
  chord check is described as asserted (agreement where it runs, at least one
  per class; counts equal the orbits at 23 and 97). No number changed.
- Depends on computation. Yes.
- Open gaps. K1 shares the fixed-class evaluator, the detector row and the
  transport with the original computation. No structural reason for the two
  zeros or for B = -A at 653 is known (`prob:zeros`).

### B7 `prop:griffiths`

- Statement. No nontrivial rational combination of A and B is algebraically
  equivalent to zero over the algebraic closure or over the complex numbers.
- Proof in manuscript. Section 5, in text, from the lower bound
  (`cor:independence`), freeness (`lem:torsion-free`) and the irreducibility
  of the Hodge structure of the symmetric fifth power for a curve without
  complex multiplication. It no longer passes through B1, so it does not
  depend on the upper bound or on the octic value.
- Review. "Standard and fine for non-CM E."
- Revision 2. The passage from C to the algebraic closure is spelled out:
  spread the data over a ring finitely generated over a number field,
  shrink to a smooth base, specialize at a closed point.

### B8 `prop:local-conditions`, `cor:cycles-in-selmer`, `lem:torsion-free`

- Statement. H^1(Q_p, V) = 0 for p not 7; the finite part at 7 is the image
  of the cohomology of the rank-three ordinary submodule, integrally; the
  residual cohomology at 2 vanishes; the integral cohomology at 11 is cyclic
  of order 7 and unramified; the cycle classes are Selmer; the Selmer lattice
  is free and its reduction injects into H^1(Q, T/7).
- Proof in manuscript. Section 4.1, in text.
- Proof source. `notes/C1308/report--selmer-and-central-value.org`;
  `notes/C1308/report--seven-adic-selmer-descent.org`.
- Review. Checked by hand by the referee.
- Literature. Nizioł, Theorem 3.2 (Invent. Math. 127, 1997): the image of
  the cycle class map on homologically trivial cycles of a smooth projective
  scheme over a complete discrete valuation ring of mixed characteristic
  lies in H^1_f. Matches the use in `cor:cycles-in-selmer`.
- Open gaps. The Bloch–Kato dimension formula is cited to Bloch–Kato without
  a locator; the paper could not be accessed. The formula is stated, with
  attribution to Nguyen Quang Do, in Dainobu Proposition 5.2 (read).

### B9 `prop:image`, `prop:induced`, `cor:kummer`, `prop:kummer-space`

- Statement. The image on E[7] is GL_2(F_7). Exact sequence
  0 → T/7 → Ind χ → E[7] ε^3 → 0 with χ = η ε^3. H^1(Q, T/7) is the kernel of
  the moment in the θ-part of M^× modulo seventh powers, θ = ε/χ. Reductions
  of Selmer classes have valuations divisible by 7; the space of such classes
  is an extension of the θ-part of Cl(M)[7] by four unit directions.
- Proof in manuscript. Sections 4.2 and 4.3, in text; explicit field data from
  the certificate `selmer_descent_fields`.
- Proof source. `notes/C1308/report--seven-adic-selmer-descent.org`.
- Review. Exact sequence, surjectivity, local analysis, unit rank and absence
  of seventh roots of unity checked by hand.

### B10 `lem:ordinary`, `prop:unit-kernel`, `cor:two-plus-delta`

- Statement. The localization at the degree-one place above 7 and the moment
  at 65731 vanish on reductions of Selmer classes. On four explicit units the
  rows are (0,2,4,4) and second moment coordinates (4,4,1,4); they are
  independent, with kernel spanned by u1 u3^6 u4 and u2 u3^3. Selmer rank at
  most 2 + delta.
- Proof source. `notes/C1308/report--conditional-selmer-basis.org`
  `#unit-kernel`; `notes/C1308/report--selmer-descent-unit-tests.org`.
- Review. Architecture checked, including an internal sanity check (one
  moment coordinate vanishes identically on the units). K2: the moments of
  the two kernel units also vanish at 67033 and 88607.
- Revision (referee major comment 2). All classes are θ-projections
  e_θ = (1/6) Σ θ(σ)^{−j} σ^j with θ(σ) = 5; the rows are evaluated on
  u_θ = Π σ^j(u)^{3^j}, a representative of −e_θ[u], as the certificate
  does. The loc_7 test is applied to u_θ (PARI discrete log in
  (O/P^3)^× ⊗ F_7, ratio to z_θ), not to u; the earlier form z − z^2/2 was
  not what the certificate computes and was removed. The line-log matrices
  (det 3 for θ, det 4 for θ^{−1}) are printed.
- v1 proof route. Certificate-backed: `notes/C1308/selmer_basis.sha256`.
- Revision 2. New witness `verification/residue_markings.json`: torsion basis,
  Weil pairing, line generators and the six places of M above each line at
  65731, 67033, 88607, with the residues of the four units at the 48 places
  above 65731; the program recomputes the projected line logs and moments
  and asserts agreement with `selmer_unit_basis.json`.
- Depends on computation. Yes.

### B11 `lem:index-prime`, `lem:integrality`, `prop:class-number`, `lem:overgroup`, `lem:packing`

- Statement. N = 12^4 h_rel / d is a positive integer whose 7-adic valuation
  is the length of the two faithful 7-class components.
  |L_K(1,ψ)|^2 = (4π)^8 |det Ω|^2 N / (q_ψ [C:G]) with q_ψ = 2^16 7^9 11^6.
  A subgroup G' with [G':G] = 290709; [C:G'] at most 22776299.
- Proof in manuscript. Section 4.5, in logical order (referee C2 concern 3):
  integrality, class-number identity, larger subgroup, index bound. The
  capitulation argument at 2 and 3 is in text.
- Proof source. `notes/C1308/report--relative-class-number.org`;
  `notes/C1308/report--hecke-value-estimate.org`.
- Review. Class-number step, capitulation at 2 and 3, covolume identity and
  packing bound checked by hand.
- Revision (referee major comment 4). The constant 256·12^4 is now derived in
  the text as a product of five local factors (4 for the length-3 orbit,
  12 n_v^2 per free orbit); the certificate's exact determinant agrees.
  `lem:packing` now states the Gershgorin lower form (rounding < 0.51,
  shift 25), the conservative Fincke–Pohst relaxation (41,368,797 vectors
  visited, a superset of the ball), the relative-norm test u·σ^3(u) ≡ 1 at
  four primes above 65731, and vol(B) ≥ 72770.78179…; the earlier text's
  vol(B) > 72770 did not imply the bound 22,776,299 and has been corrected.
  P_0 is printed as the certified interval [0.859331523172514,
  0.859331523172515]. `lem:integrality` now splits Z_ℓ[Δ] by the factors of
  x^6 − 1 instead of by characters (referee minor comment).
- v1 proof route. Certificate-backed: `selmer_relative_regulator`,
  `hecke_value_estimate` (unit identities), `hecke_unit_separation`.
- Revision 2. `hecke_unit_separation.json` records `enumeration_evidence`:
  Gram scale 2^20, largest rounding error 0.498101, shift 25, SHA-256 of the
  integral form, of the LLL transform and of the enumeration input; replayed
  twice byte for byte. Class number of K attributed to
  `selmer_descent_rows` (bnfcertify) in the text, matching the README.
- Revision 3 (third referee, major comment 2). New `lem:directed-fp` states
  and proves the completeness invariant of the fixed-point Fincke–Pohst
  recursion: box |y_i| ≤ L_i by Cauchy–Schwarz; |c_i − S Σ u_ij y_j| ≤
  ½ Σ L_j ≤ δ_i; e_i ≤ S|t_i|; κ_i ≤ V S^2 d_i t_i^2; hence the pruning
  inequality never fails on a point of the ellipsoid. `lem:packing` step 2
  now gives the parameters as the code uses them (S = 2^16, V = 2^10,
  δ_i = Σ_{j>i} L_j, d_i' = ⌊V d_i⌋, last nonzero coordinate positive,
  overflow asserts), and step 3 states the test exactly (two σ^3-orbits of
  degree-one primes above 65731). Read against `hecke_unit_separation.py`
  and `hecke_unit_shell.c`: the code matches the lemma; no mismatch.
- Audit fixes (C1322 internal computational audit). `hecke_unit_separation.py`
  now asserts that its σ^3 polynomial maps the generator of M to a root of
  the defining polynomial and permutes the 48 roots mod 65731 as a
  fixed-point-free involution; rerun byte-identical, manifest updated.
  `lem:packing` step 3 says so, and the qfminim comparison reads "31 vectors
  counting 0 and both signs". No number changed.
- Depends on computation. Yes.

### B12 `prop:hecke-value`, `cor:delta-zero`

- Statement. 0.859331516026 < |L_K(1,ψ)|^2 < 0.859331530319; also
  Re L_K(1,ψ) ∈ [0.926538261234, 0.926538268943] and
  Im L_K(1,ψ) ∈ [−0.029297896260, −0.029297888551] (c = 10). Hence
  N = [C:G'], N is prime to 7, and both faithful 7-class components vanish.
- Convention fixed in the manuscript (`conv:psi`). ψ = ι∘(η ε^2) with
  ι(3) = e^{πi/3}; ψ is 1 on the prime above 11 of ramification index one and
  ζ_6^2 on the prime of index seven. The partner ψ' = ι∘(η' ε^2) has the
  values exchanged and the same L-function. The C1308 certificate uses ψ; the
  K3 script selected ψ'.
- Proof source. `notes/C1308/report--unconditional-selmer-basis.org`.
- Review. Analytic set-up checked by hand. The two certified quadratures
  share the prime stream, the moment table, PARI and Arb. K3: a separate PARI
  evaluation gives 0.85933152317 with estimated error 2e-11, inside the
  enclosure; non-rigorous. Its complex value 0.92653826509 − 0.02929789241 i
  lies in the Re and Im enclosures and is within 1e-11 of the certified
  finite-product ball in each part; the same sign of Im confirms that K3 and
  the certificate use the same character, not complex conjugates.
- v1 proof route. Certificate-backed: `hecke_ray_character`,
  `hecke_value_integral`.
- v2 target route. No structural proof of the vanishing of the two components
  is known (`prob:class-group`).
- Revision 3 (third referee, major comment 3). Step (iii) now defines the
  moment table (μ_{m,j} = Σ (lcm(1..44)/k) a_k(p) (n − m)^j over bins m =
  n with its last max(0, ⌊log2 n⌋ − 7) bits cleared, so 0 ≤ (n−m)/m <
  1/128), proves the Taylor remainder bound (ratio ≤ 72/(22·128) for
  j ≥ 21, first term ≤ C(71,21)/128^21, absolute mass ≤ 8 (129/128)^3
  log ζ(3)) giving 4.745e-27, and the Rankin bound with b = 3/4 giving
  8.13e-29, and says how the balls are formed. Read against
  `hecke_prime_moments.cpp` and `log_values`: the code matches; the code's
  `centre` is the left endpoint of the bin (the text no longer says
  "centre").
- Depends on computation. Yes.
- Literature. Continuation, entireness and functional equation of the Hecke
  L-function: Tate, Number theoretic background, (3.5.3)–(3.5.5) (cited
  from C1322; partial read, `literature-audit.md` record 34).
- Revision (referee major comment 5). The contour formula is restricted to
  c ≥ 7 (Stirling: the integrand is of size |t|^{25−4c} on Re w = 7); the
  certificate uses c = 10, 11. Error budget table `tab:hecke-budget` added.
  The certificate now also records Re and Im of the finite-product value and
  their enclosures, widened by the modulus bound (i)+(ii), which bounds each
  part; earlier output fields unchanged on replay.
- Revision 2 (second referee, major comment 2). New `lem:trapezoid`
  (Trefethen–Weideman Theorem 5.1 with the boundary lines kept apart; read in
  the cached paper) used by both analytic certificates, and `lem:prime-tail`:
  Σ_{p>X} p^{−7} ≤ (7/(6(log X − 1.1)) − 1/(log X − 1)) X^{−6} < 2.2446e−54 at
  X = 4·10^8 from Dusart, arXiv:1002.0442v1, Theorem 6.9 (6.6) (read). The
  certified tail now uses this bound; exact prime counts (2.1441e−54) are a
  check only. The elementary bound X^{−6}/6 is eighteen times larger and
  would not separate (the canonical review's suggestion fails). Weight on
  Re w = 7 integrated exactly (W_10 = 7848090412646400/86822723,
  W_11 = 45524312064000/392863) with |w−1| ≥ 6, |w| ≥ 7; J_2, J_4, node,
  Taylor/binning (4.75e−27) and omitted prime powers (8.2e−29) printed.
  Euler tail 3.853e−9 (c = 10), 4.939e−9 (c = 11). Phragmén–Lindelöf applied
  to the entire Λ g_c with polynomial growth from Rademacher's convexity
  bound as stated in Thorner–Zaman, arXiv:1604.01750v2, Lemma 2.3 (read;
  Rademacher's paper itself not accessible). ζ(Re w)^8 range corrected to
  Re w > 1. Separation: |H/H_0 − 1| < 8.32e−9 < 1/22776299. The notation is
  now H = |L_K(1,ψ)|^2 and H_0 (was P, P_0).
- Open gaps. No replay of the octic certificate independent of its author.
  Replay from the supplement: about two minutes with twenty jobs.
- v2 target (canonical review P6, declined for v1). Restate the class-number
  identity at s = 0 over Z[ξ] (leading term |L^{(4)}(0,ψ)/4!|^2, constant 12
  as a resultant). Declined in v1: the certified quantity is L_K(1,ψ), so the
  s = 0 form needs the functional equation back to s = 1 and does not shorten
  the proof.

### B13 `thm:upper-bound`

- Statement. The reduction of Sel(T) lies in the two-dimensional unit kernel;
  the Selmer rank is at most two. No Riemann hypothesis.
- Proof in manuscript. `cor:two-plus-delta` with `cor:delta-zero`.
- Review. "Credible; architecture checked."
- Depends on computation. Yes (B10, B11, B12).
- Analytic inputs. Through B12 only: the Hecke functional equation, now
  cited (Tate (3.5.3)–(3.5.5)). It does not use B14.

### B14 `thm:analytic-order`, `lem:sym5-local`, `lem:sym5-analytic`

- Statement. Entire, even functional equation, 40.146611 < L''(3) <
  40.146971; exact order two and equality with the seven-adic Selmer
  dimension. `lem:sym5-local`: Euler factors 1 at 2 and
  (1 − 11^{−s})^{−1} at 11, conductor 2^12·11^5, sign +1, gamma factor
  Γ_C(s)Γ_C(s−1)Γ_C(s−2). `lem:sym5-analytic`: the completed function is
  entire, bounded in vertical strips, Λ(s) = Λ(6 − s).
- Proof in manuscript. Section 6. `lem:sym5-local` by hand from Tate's
  local constants: at 11, Sym^5 of the special representation (one Jordan
  block), a = 5, w = −1; at 2, σ_2 = χ ⊗ σ' with χ the character of Q_2(i)
  and σ' the tame representation of the twist E' (conductor 44), σ' =
  Ind θ from Q_2(ζ_3) with θ of order six, so Sym^5 σ_2 ≅ σ_2 ⊕ σ_2 ⊕ χν ⊕
  χν^{−1}, a = 12, w = w(σ_2)^2·χ(−1) = −1; at ∞, w = i^6 i^4 i^2 = +1.
  `lem:sym5-analytic` by the chain: modularity (BCDT, as used in
  Newton–Thorne II Cor. B) and Carayol Théorème (A), Corollaire 0.8 for
  local–global compatibility of π_E at every p; Newton–Thorne II Theorem A
  with the defining property of Sym^n π (§1); Henniart 2002 Théorème 1.3 (L
  and ε of pairs, contragredients) at finite places; Cogdell, Lecture 8 §3
  (archimedean factors via the parameter) and Theorem 9.1 (entire, bounded,
  functional equation for GL_6 × GL_1). Then contour formula and three
  explicit error bounds; the enclosure from the certificate. The derivative
  enclosure alone gives order zero or two. The final proof uses B17–B20
  to obtain exact vanishing and positive even order two. The dimension
  comparison then uses B1 independently.
- Proof source. `notes/C1308/report--selmer-and-central-value.org`; outline
  in `notes/cubic-threefolds/findings.org` `#analytic`; local derivation and
  checks in `notes/C1322/analytic/` (C1322).
- Review. Accepted; certificate replayed byte for byte. Local lemma checked
  two ways (`notes/C1322/analytic/`): coefficients from point counts and the
  hand-derived bad factors equal `lfunsympow`'s to 20000; `lfuncheckfeq`
  defect 2^−58 at 2^12·11^5, sign +1, and ≥ 2^−4 for the other sign and for
  2^a·11^5 (10 ≤ a ≤ 13), 2^11·11^4, 2^12·11^4. Control: the twist
  decomposition predicts the exponents at 2 of Sym^n, n ≤ 8, and the signs
  for odd n ≤ 9; all agree with `lfunsympow`.
- v1 proof route. Certificate-backed: `central_derivative`. Computed inputs
  of the local lemma: the conductor exponents 4 and 2 at 2 of E and E'
  (Tate's algorithm in PARI).
- Depends on computation. Yes.
- Revision. Error budget table `tab:central-budget` added. The stated
  interval for L''(3) is computed by the certificate from unrounded balls;
  from the rounded JSON entries one gets only (40.146577, 40.147006), which
  also suffices; the text says so. The hypotheses of the four external
  results in `lem:sym5-analytic` are stated before its proof.
- Literature. Newton–Thorne II (Publ. IHÉS 134, 2021) Theorem A gives
  cuspidality of Sym^n for every regular algebraic non-CM cuspidal π of GL_2
  over Q, including those supercuspidal at some prime (paper I excluded
  these; σ_2 is supercuspidal, induced from Q_2(ζ_3)). Read depths in
  `literature-audit.md` records 16 and 34–41.
- Revision 2. The discretization bound of the quadrature is now an
  application of `lem:trapezoid` (x_0 = 2, a = 1, J_± ≤ 2D(2±1)/(3πϑ));
  the numbers are unchanged. The canonical review's P8 (the theorem needs only
  [z^2]Φ > 0) is a v2 restatement, not adopted.
- Before the order-two revision. (1) Boundedness in vertical strips for GL_6 × GL_1 is taken
  from Cogdell Theorem 9.1, whose text attributes it in this range to
  Gelbart–Shahidi; Gelbart–Shahidi is held at abstract/metadata depth. The
  Godement–Jacquet route (Goldfeld–Jacquet Theorem 9.1, read) gives
  boundedness for the standard L-function, but the identification of the
  Godement–Jacquet local factors with the JPSS factors for Π_p × 1 was not
  checked in a consulted source. (2) BCDT is cited through Newton–Thorne
  II's use of it (not consulted). (3) The conductor exponents of E and E'
  at 2 are computed, not derived by hand (Ogg's formula gives the same
  values from Kodaira types I0*, IV* and v_2(Δ) = 8, not cited).
- Current boundedness input. JPSS §§5.1–5.2 identifies the rank-one
  Rankin–Selberg and matrix-coefficient fractional ideals with the
  standard shift. The boundedness route then uses Goldfeld–Jacquet
  Theorem 9.1. Bibliographic depth and the remaining primary-source
  boundaries are in the order-two addendum to `literature-audit.md`.

### B15 Historical record of `rem:conditional-order`

Revisions 1–3 used the conditional remark below. The order-two revision
replaces that remark with the proof recorded in B17–B20.

- Statement. Exact order two, conditional on the mod-29 computation (now
  listed in the remark as input (0)) and three named hypotheses: the
  localized cohomology comparison for unitary groups of rank six and seven at
  the levels used; the transfer of Peng's reciprocity law to the integral
  boundary class; Lee's theorem as used. It also uses a 29-adic class that is
  not among the certificates of this paper, and the three twist values of
  `cm_transfer`.
- Proof source. `notes/C1308/report--localized-comparison.org`;
  `notes/C1308/report--joint-frobenius-and-period.org`;
  `notes/C1308/report--order-two-at-29.org`;
  `notes/C1308/report--central-vanishing-base-change.org`.
- Review. "Unproved. I found no error." Must not enter a manuscript as a
  theorem.
- v1 and v2. A conditional remark only, appearing once.
- Revision 3 (third referee, major comment 4). Moved to the questions section
  as "A possible route" and shortened to a strategy: Peng Theorem A (read,
  audit record 43) plus four named inputs (a) a nonzero class of A over F at
  an admissible prime, not computed here; (b) Peng Hypothesis 3.2.3 for
  ranks six and seven (Prop 3.2.4 defers the proof); (c) the reciprocity law
  of the proof of Thm 5.1.8; (d) Lee Thm 2.0.1. The remark says the
  implication from (a)–(d) has not been shown. Dropped: the unspecified
  levels, the mod-29 claim, the publication-status sentence. Kept: the
  three certified twist values of `cm_transfer`.
- Open gaps. Specialist verification; publication status of every automorphic
  input (the remark says it was not verified); cache and hash the preprints.

### B16 `cor:cycles-units`

- Statement. Under the Kummer description the reductions modulo 7 of cl(A)
  and cl(B) span the plane generated by u1 u3^6 u4 and u2 u3^3.
- Proof in manuscript. Immediate from B13 and B1.
- Control. K2 (`notes/C1322/K2/report--k2-cycles-against-descent.org`): the
  change of basis fitted at 23 and 97 predicted the graph row (5,2) at 653
  from the unit row (2,2), committed before K1 measured it. Two scalar
  conditions beyond the fit. The fitted matrix absorbs any fixed invertible
  change, so K2 tests compatibility across primes and cannot detect an error
  common to all primes (universal scale, fixed half-trace or transport
  factor); the manuscript says this. The heuristic probabilities 1/49 (K2)
  and 1/13 (K4) were removed in revision 3 (third referee, minor). The comparison map of K2 is not part of the
  manuscript.

### B17 `thm:fano-class-29` (A)

- Statement. The rational half-trace of cycle A gives an integral finite
  class at 29. Its mod-29 graph functional at 71 is the Kummer class of
  `(20,32)`, and the class survives rationally over the biquadratic field F.
- Dependencies. B2–B5 supply the projector, marked cycles and graph
  construction. Jannsen (3.4) identifies the degree-five edge map.
  Clemens–Griffiths Proposition 13.1 and Beauville §3 Proposition 2
  and Remark 4 enter the geometric cup and its index-two comparison.
  Apply the good-reduction regulator used in B8 at 29. Local Tate
  duality and the Frobenius and inertia weights handle other primes.
- Proof in manuscript. Functoriality identifies the graph with the
  elliptic Kummer class after specialization. Two oriented contractions
  give the unit 26 on the sole coinvariant. The degree-16 calibration
  gives cup scale four; the based-star correction vanishes. The
  two-sided central projector gives the arithmetic lift used in the
  signed two-trace identity. Its two logs are 81 and 63 at both
  markings; transport yields the point above. The determinant at 5
  excludes global 29-primary invariants in the rational-to-integral
  quotient, and restriction followed by corestriction multiplies by four.
- Evidence. `verification/graph-two-traces-71.gp`,
  `verification/recount-two-traces-71.py` and their compact outputs,
  with the two marked incidence inputs and enumerator dependencies
  pinned by `verification/SHA256SUMS`. Provenance and source replay
  are in `notes/C1331/recount-two-traces-71.sha256`,
  `report--independent-graph-29.org`, `report--two-traces-at-71.org`
  and `report--recount-two-traces-71.org` in the same directory.
  `verification/admissibility_29.json` records the residual determinant
  and other local tests from `notes/C1308/`.
- Review. The cold referee replayed the GP identities and fresh line
  recount, checked both smoothness tests and examined the calibration
  and degree argument for the isogeny identity. The recount shares
  the marked incidence formulas with the original calculation. The
  referee took the separate determinant and rigidity inputs from their
  recorded checks.

### B18 `thm:actual-packet-comparison` (B)

- Statement. Under central nonvanishing over F, fix the period and levels
  before the raising prime and the modulus. At each allowed neat level
  and after every finite enlargement of the omitted set, the localized
  generic-fibre cohomology is free in middle degree and vanishes
  elsewhere. Cuspidal base changes have actual multiplicity space
  `D_π^c`. The two tower members for a six-plus-one parameter give the
  six-block and the line, with separate invariant spaces at each level.
- Globalization. Peng Theorems 4.2.1 and 4.3.3, Proposition 4.3.1,
  Lemma 5.1.4, Proposition 5.1.5 and the construction of Theorem 5.1.8
  provide the local types and period. The proof checks that both places
  over 349 use the same fixed global groups, enforces avoidance at the
  place in the class of 13, repairs coherence at 11 and preserves
  spherical vectors at 29. Peng Lemma 3.9.1 and LTXZZ Appendix D.2
  fix the definite period vector and transferable levels.
- Rational comparison. Peng Proposition 2.1.1 and Lemma 3.4.6 with
  Chen–Zou Theorem 2.6 and Corollary 7.6 give relevant generic
  contributors. Lee Theorem 2.0.1 gives spectral containment and the
  rank-one comparison of LTXZZ Proposition 3.2.11 fixes the
  conjugate orientation via determinant twists. KMSW Theorems
  1.6.1(5) and 1.7.1 (generic pure inner case) and Atobe Theorem A.4 give
  the swap and the complementary Hodge–Tate weights. Patrikis–Taylor
  Theorem D and Varma Theorem 1 give the irreducible companion and
  transfer the inertia spectrum. The manuscript proves reconstruction
  on the disconnected group, with the seventh-root inertia scalar
  excluding a hidden character after the connected weights and
  stabilizers have been recovered.
- Integral concentration. Yang–Zhu Example 1.3 and Theorem 1.5 apply
  to the proper generic fibre. The simultaneous split-place tests
  use the class of 23 for rank six and joint wild inertia at 349
  for rank seven. Chebotarev chooses the testing prime beyond the
  omitted set. Properness gives mod-29 concentration and the
  coefficient sequence gives integral freeness.
- Proof sources. The C1331 reports on two-place globalization,
  the spherical auxiliary at 29, localized cohomology, congruent
  packet inputs, disconnected reconstruction and fixed Hecke images.
  The cold referee examined the reconstruction, levels and arithmetic
  interfaces. The imported packet classification is audited only to
  the depth recorded in `literature-audit.md`.

### B19 `prop:integral-reciprocity`, `lem:projected-finite` (C)

- Statement. Under the temporary nonvanishing assumption, A and B
  construct a global Tate-dual class modulo each sufficiently large
  power of the fixed uniformizer. At the selected prime its pairing
  with the multiplied Fano class has exponent at least `m-a-b-c`.
  The sum elsewhere has exponent at most the different exponent
  `d`. Coefficient-valued global reciprocity contradicts these
  bounds for `m>a+b+c+d`.
- Moving prime and Hecke transport. The joint Frobenius argument in
  `notes/C1308/report--joint-frobenius-and-period.org` detects the
  named class on the raising line. Even nonvanishing from the definite
  quotient precedes patching: LTXZZ Deformation Theorem 3.6.3 and
  Remark 3.6.4 with D0–D4, then LTXZZ §6.4, Proposition 6.4.1 and
  Lemma 6.4.2, give the comparison over a finite-length congruence
  ring. LTXZZ Proposition B.4.3(1) and Lemma 8.1.7 give odd level
  transport. In the fixed modules the finite-image generator proof
  includes the period character before removing the moving prime.
- Integral diagram. Peng Setup 3.7.2 and Propositions 3.7.7–8 set
  the levels and compare the specialized diagonal via Liu Definition
  2.15 and Theorems 2.16, 2.18 and LTXZZ Proposition 7.2.7.
  LTXZZ Lemmas 5.6.2, 5.9.3, 5.11.2–3 and 7.2.5 give the factor
  description. The new saturated filtration leaves just one
  residual-one graded piece, with scalar Frobenius on the entire
  block. This proves that the singular quotient commutes with the
  Hecke and coefficient ideal. LTXZZ Theorem 5.11.5(3),
  Construction 5.11.7 and Theorem 7.2.8 give the evaluation of the
  period functional up to a unit, which suffices for the exponent.
- Projection. Strip the torsion of the single fixed odd eigenquotient
  with bounded loss, average the order-seven inertia element
  integrally on its free lattice, and choose an even coordinate
  losslessly on the simple local line. Peng's polarization
  identifies the extracted coefficient with the Tate dual of the
  named class. These maps precede the local pairing.
- Finite conditions. Nekovář–Nizioł, the diagram before Theorem 5.9
  and Remark 5.10, give the rational de Rham extension after integral
  odd projection. Crystallinity and the local dimension formula give
  the rational finite condition. Bloch–Kato Corollary 3.8.4 supplies that identity. LTXZZ
  Definition 2.4.2 and Lemma 2.4.3(2) give Fontaine–Laffaille reduction and functoriality under the
  finite even quotient. Away from 29 use unramifiedness at good
  places, including the other place over the raising prime, and the
  fixed multiplication at bad places. LTXZZ Lemmas 2.2.3, 2.2.7 and
  2.4.3 and Peng Theorem 3.9.2 give the local pairings and global sum.
- Proof sources. C1331 reports on moving even deformation, fixed
  Hecke images and even extraction, the filtered product, the
  nearby-cycle gate, the integral boundary, the potential functional
  and the odd integral projection. The cold referee checked the
  fixed-image argument, projection, saturated filtration and uniform
  loss calculation against the supplied factor statements. The
  comparison uses the imported geometry and patching results at the
  stated scope; referee review did not reproduce those proofs.

### B20 `subsec:rational-factor`, `lem:central-derivative` (D)

- Statement. C gives central vanishing over F. Artin formalism,
  including the ramified factors, expresses this as the product of
  the rational factor and the three quadratic twists. Their certified
  central intervals are `(0.945,0.947)`, `(5.389,5.392)` and
  `(0.383,0.386)`. The rational factor vanishes, its positive
  functional-equation sign makes the order even, and the derivative enclosure excludes
  order four or higher. The sharper Taylor coefficient interval
  follows after substituting the established zero.
- Evidence. `verification/cm_transfer.py` and
  `verification/central_derivative.py` with their JSON outputs and
  the supplement manifest. Source bundles and replay are in
  `notes/C1308/report--central-vanishing-base-change.org` and
  `report--selmer-and-central-value.org`. PARI 2.17.3 supplies
  conductors, local factors and Dirichlet coefficients; the explicit
  contour bounds certify the analytic tails and discretization,
  with ball arithmetic for the retained finite sums.
- Review. The C1331 cold referee read the contour argument and both
  programs, and checked the exact implication from the intervals.
  That review did not rerun the long sums or independently derive
  the ramified PARI factors. The earlier derivative replay is
  recorded in B14. The seven-adic rank comparison uses B1 after
  the analytic proof, with no comparison of Selmer ranks at 7 and 29.

**December 4 revision to B18–B20.** The fixed-prime argument now gives spherical globalization separately (`lem:spherical-globalization-29`) and states the levels in the actual packet comparison. Peng's Theorem 5.1.8 quantifies over each admissible place. Table `tab:peng-admissibility` checks Definition 5.1.6 for this even representation, using the inert Frobenius class of 13 for the simple residual fixed line. The restricted packet comparison and the integral diagonal-cycle reciprocity remain part of the manuscript's proof. Lemma `lem:singular-specialization` derives base change for the singular group by keeping the full tame coinvariant quotient, including its torsion. Table `tab:singular-lattices` identifies the lattices and the Hecke action. The central-derivative producer supplies the bound in `lem:central-derivative`.

**Computational review of B11–B12.** The supplement's `producer-audit.md` traces the conductor, named Frobenius value, Gauss sum, Euler factors, bin moments and complex enclosure, and the one-sided pruning inequalities for the unit enumeration. The direct finite control `moment-check.py` checks the C++ collector on 11 records, including two primes contributing to one bin. It compares 51 rows of 42 integer coefficients. This complements the previous full byte-for-byte replays. The full computation still depends on the stated numerical estimates and trusted producer implementations.

### B21 `thm:sha-seven` and the seven-primary leading coefficient

- **Claim.** For `D=V/T`, use the image of rational finite local cohomology at every place. The discrete Bloch–Kato Shafarevich–Tate quotient vanishes at seven. The archimedean component factor is 1 in the stated integral Betti lattice. The conjectural rational factor of the uncompleted leading coefficient is a seven-adic unit in the two named cycle bases.
- **Proof.** The connecting map away from seven and the saturated ordinary quotient at seven place every class of order seven in the two-dimensional kernel already certified in B9–B13. The rational Selmer image is divisible of corank two, so the discrete quotient has no elements of order seven. Three integral swaps compute the real component quotient. At eleven the entire order-seven group is unramified. The integral self-duality at seven, the two primitive comparison bases, good crystalline reduction at seven and the local factors account for its predicted valuation.
- **Imports and scope.** Bloch–Kato, §5, and Dummigan–Watkins, §§2–4, specify the conditions and factors. The rationality and unit assertion assumes the motivic comparison and nondegeneracy in the positive-rank leading-term conjecture. The discrete quotient and component factor are unconditional consequences in the conventions stated. The argument inherits the computational inputs of B1–B13. The height determinant remains unknown. No priority claim.

## Novelty

Search depth for every row: `literature-audit.md` (3 December 2026): arXiv
and zbMATH Open queries, three-graph forward citations of Buhler–Schoen–Top,
Collino–Naranjo–Pirola and Hartlieb, web discovery queries, and the sources
read there. MathSciNet and Google Scholar NOT COVERED, so every sentence keeps
the qualifier "to our knowledge" (revision 3 replaced the dated search
qualifier with it at the third referee's request).

### N1 Fano surfaces as a source of cycles on powers of an elliptic curve

- Claim. The Fano cycle of a member of the icosahedral pencil, pushed to
  R_z^5 by the edge maps and projected to the symmetric fifth power, gives a
  homologically trivial cycle on a fifth power of an elliptic curve (B2, B3).
- Closest sources. Collino–Naranjo–Pirola (the Fano cycle and its normal
  function, general cubic, Hodge-theoretic); Fassina (rank of that normal
  function); Hartlieb (the pencil and the isogeny to E^5). None constructs
  cycles on E^5 or evaluates the Fano cycle arithmetically.
- Verdict. Not found within the audited scope.
- Permissible sentence (quoted in the introduction since revision 3): "To
  our knowledge, [...] Fano surfaces of cubic threefolds have not previously
  been used to produce cycles on powers of an elliptic curve."

### N2 A cycle basis of a Selmer group of rank greater than one for a symmetric power

- Claim. B1: an explicit Z_7-basis by algebraic cycles of the integral
  Bloch–Kato Selmer lattice of Sym^5 T_7(E)(-2), of rank two, with a proved
  upper bound.
- Closest sources. Buhler–Schoen–Top: Griffiths group of the Sym^3 motive of
  E^3 of rank at least two for infinitely many curves, by a lower bound only,
  compared with empirical L-orders; no Selmer upper bound. LTXZZ: rank one
  from a diagonal cycle for Rankin–Selberg motives. Peng, Loeffler–Zerbes:
  analytic rank zero (vanishing). Mundy: one Selmer class for Sym^3,
  conditional. Shnidman–Sweeting: Griffiths rank at least one for Sym^3 in a
  family. Martin–Watkins: numerical double zeros of L(Sym^5 E, s), no cycles.
- Verdict. Not found within the audited scope. The lower-bound half is
  partially anticipated in method and in rank (two) for Sym^3 by
  Buhler–Schoen–Top.
- Permissible sentence (quoted in the introduction since revision 3): "To
  our knowledge, no earlier basis by algebraic cycles of a Bloch–Kato Selmer
  group of rank greater than one of a symmetric power of an elliptic curve
  has been given [...]."

### N3 Method of the lower bound

- Claim. B4, B5: graph-of-Frobenius functionals on reductions of the cycle,
  evaluated through the arithmetic diagonal by lines fixed by twisted
  Frobenius maps.
- Closest sources. Buhler–Schoen–Top §0, §3 (reduction modulo p and pairing
  with a correspondence over the finite field); Ellenberg–Logan–Srinivasan
  (pairing the reduced Ceresa cycle with the graph of Frobenius at many
  primes); Schoen 1995 (cycle class over finite fields via Hochschild–Serre).
- Verdict. Partially anticipated: the reduce-and-pair-with-Frobenius
  principle is in these sources. The evaluation through an A_5-idempotent
  diagonal and fixed lines was not found, but this was searched only through
  the queries of the audit.
- Permissible sentence. None asserting priority. Use the positioning in the
  introduction ("Our lower bound follows the same route, with the graphs of
  Frobenius as the correspondences").

**Second presentation revision, B18–B20 (December 2026).** The proof of
`lem:spherical-globalization-29` identifies the two finite coordinate
spans, the independent evaluations outside the prescribed places, the lowest vector at
infinity and the supercuspidal factor that kills all constant terms.
`lem:spectral-reconstruction` isolates the characteristic-zero argument
used in B18. The common Hodge–Tate cocharacter fixes the multiplicities
on the identity component. In the two-block case the order-seven element
distinguishes the remaining line on the other components. The two tower
summands then specialize to their own invariant spaces at finite level.
In `prop:integral-reciprocity` both outer modules are identified over
the same finite-length congruence ring. The common rank uses the fixed
minimal-place transfer in LTXZZ. The product bidegrees and the residue
coefficient sequence now precede the saturation deduction. Proofs in
prose and the cited automorphic, deformation and nearby-cycle theorems
supply these steps. The computational certificates concern other inputs.
