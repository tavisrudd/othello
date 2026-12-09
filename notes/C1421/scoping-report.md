# C1421 scoping report: a capstone on the icosahedral cubic pencil

Date: 2026-12-09. Lane `clebsch`. No manuscript was edited. Companion files:
notes/C1421/literature-audit.md, notes/C1421/checks/ (scripts, certificates, SHA256SUMS).

Vibe: good. The four clusters sit on one pencil by exact dictionary, and two results that are not
in any of the papers fell out of the scoping checks: every member of the pencil is equivariantly
Pfaffian for the binary icosahedral group (a question left open in a preprint of October 2026), and
Klein's cubic is the member 9s ± (4 ± √−11)c, which becomes the chordal cubic at the prime 11.

## 1. Verdicts in brief

1. **Identification: yes, exactly.** The pencil ⟨s, c_S⟩ of `chordal-conference-reconstruction` is
   the nonstandard A₅ pencil P + tQ of `cubic-gluing-resolvent` and `six-axis-cubic-pencil`, and the
   marked family X_h of the `sym5-*` papers: Q = c_S on the nose, P + tQ = s + t·c_S, and
   X_h = h·s + 3c_S, so t = 3/h.
2. **Golden sheets: not the two chordal members as such.** The two golden sheets of the gluing
   packet are the two 𝔽₄-structures on the heart H = D₆/2D₆^∨, that is, the two-graph sign
   [S] ↔ [−S] (the torsor T_conf, the sign of t). The two chordal members are the fibre of that same
   double cover over the single modular value T = 729/5 (h² = 5), where the cover's field is ℚ(√5).
   This is `chordal-conference-reconstruction`'s T_ch = T₅ ∧ T_conf read on the modular curve.
3. **Proposal:** one short paper beside `chordal-conference-reconstruction`, centred on the pencil,
   with two new theorems (equivariant Pfaffians; special members and Klein's cubic at 11) and a
   dictionary section joining the four clusters.
4. **Bar:** the pencil paper **meets the bar** as "new and non-trivial", conditional on three gates
   (§7). The dictionary alone, and the broader "one golden conference operator" frame, **do not meet
   the bar** as standalone synthesis papers.
5. **Recommendation: conditional go** on the pencil paper; no-go on the broader frame as a paper
   (keep it as the series coda).

## 2. Checks (step 1 and the scoping probes)

Working directory notes/C1421/checks/. Every command is prefixed
`taskset -c 0-2,4-14,16-23 uv run --no-project --with <deps> python -I <script> > <certificate>`.
Hashes and byte counts: notes/C1421/checks/SHA256SUMS (replay with `sha256sum -c SHA256SUMS`).
SymPy/NumPy were used as directed by the task brief instead of Ergodis; these are planning
evidence, not paper evidence, and a paper would redo them under the reproducibility conventions.

| # | Script (deps)                               | Kind                         | What it certifies                                                                                                                                                                                                                                                                   | What it does not                                                             |
|---|---------------------------------------------|------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------|
| 1 | check_identification.py (sympy)             | exact, ℚ and ℚ(√5)           | PSL₂(5) on ℙ¹(𝔽₅) has two orbits of ten triples; the Paley triple sign is constant on each; Q = ĉ_S; the outer coset negates Q; the sum-zero module has character (5,1,−1,0,0); 300·det X_r = 5P + 3rQ for both r; T = 729/5 and −27 are the chordal and 5A₂ values; J(729/5) = 2¹⁴31³/5³. Heart: φ_S preserves D₆ and 2D₆^∨, φ² = φ + 1 on H, φ_{−S} = φ + 1, End_{𝔽₂A₅}(H) has four elements, the outer coset is Frobenius-semilinear; Smith form of 6I − J on ℤ^Ω/ℤ𝟙 is (1,6,6,6,6). | That the 2-primary discriminant module of the six-axis polarization is H ⊗ E[2] (short hand argument, §3.2); nothing about the actual gluing kernel. |
| 2 | check_special_members.py (sympy, numpy)     | exact algebra; counts are evidence | Factorizations of (T+27)(T+3)³ − jT at the rational CM values; the factor T² − 10T + 729 is (T − 5)² mod 11. Affine point counts of every member over 𝔽_p, p ∈ {7,13,19,23,31,37,67}: the Fermat count is matched at t² = −3 (T = −243) at every prime where that t exists; the Klein count is matched exactly at the roots of T² − 10T + 729 at p = 23 and 67. Members at T = 5 over 𝔽₁₁ have twelve rational singular points. | Equal counts are necessary, not sufficient; at supersingular primes many members tie; at p = 31, 37 the Klein model is a nontrivial twist and does not match. |
| 3 | check_wider_clusters.py (sympy)             | exact                        | X_h = (h−1)p₃ + 6g₃ equals h·s + 3c_S on the hyperplane; J(729/z) = J₁(z). The rows of B in `conference-noise-metastability` are the ten nodes of the Segre cubic, each once; C₁₀ = ½BBᵀ − 3I is their signed Gram matrix and satisfies C² = 9I with the stated couplings. The order-six matrix C₆ of that paper has the two-graph of S (60 isomorphisms, 60 to −S). | The three-phase block of the certificate tested a guess about the twenty minima and is uninformative (ledger M6). |
| 4 | check_klein_location.py (numpy)             | numerical, double precision  | Builds PSL₂(11) on the odd Weil representation, its invariant cubic F, an icosahedral subgroup and the six D₁₀-fixed coordinates; F = a·s + b·c with relative residual below 10⁻⁸ and T = 81(b/a)² = 5 + 8√−11 to nine digits, t = ±(4 + √−11)/9.                               | Not a proof. An exact certificate over ℚ(ζ₁₁, √5) is gate G2.                |
| 5 | check_equivariant_pfaffian.py (numpy)       | numerical, double precision  | dim Hom_{2.A₅}(Sym⁴U, ∧²Sym⁵U) = 2; Pf(αM₁ + βM₂) lies in the pencil for every sampled (α:β) (residual 10⁻¹⁴); the induced map ℙ¹ → ℙ¹ is given by two binary cubics with no common root, so it has degree three and is onto.                                                   | Not a proof; no closed formula for the map (gate G1).                        |
| 6 | check_klein_mod11.py (sympy)                | exact, 𝔽₁₁ and 𝔽₁₃           | The standard model x₀²x₁ + … of Klein's cubic has one 𝔽₁₁-rational singular point (1,3,9,5,4), Hessian rank three there, and singular scheme of length 11; at p = 13 it is smooth.                                                                                                 | Whether (1,3,9,5,4) is the only geometric singular point.                    |

## 3. The dictionary

### 3.1 Parameters

Write a member as s + t·c_S, with s = Σx³ and c_S the triangle cubic of the Paley two-graph.

| Coordinate                           | Paper                                                  | Relation                                     |
|--------------------------------------|--------------------------------------------------------|----------------------------------------------|
| [a : b] in a·s + b·c_S               | `chordal-conference-reconstruction`                    | t = b/a                                      |
| t in P + tQ; T = 81t²                | `cubic-gluing-resolvent`, `six-axis-cubic-pencil`      | Q = c_S                                      |
| h in (h−1)p₃ + 6g₃; z = h²           | `sym5-fano-family`, `sym5-fano-selmer`                 | h = 3/t, z = 729/T                           |
| s with θ = 6/(s−1); t_sym5 = s²      | `sym5-griffiths-density`, `-tower`, `-exceptional`, `-all-depth`, `sym5-fano-heights` | s = h, t_sym5 = z, d = z − 5 |
| τ with t = 3(η(3τ)/η(τ))⁶            | `cubic-gluing-resolvent` (eq. eta-t)                   | z = (η(τ)/η(3τ))¹²                           |

The Fricke involution of X₀(3) is h ↦ 27/h, that is t ↦ 1/(3t): it is the passage between the two
markings ±s, ±r = 27/s of the `sym5-*` papers and between the root curve R and the quotient curve E
(norm axis: j = J(T) = J₁(z)).

### 3.2 Special members

| Member                       | t²            | z = h²           | Modular meaning                         | Geometry                                                   | Source                                            |
|------------------------------|---------------|------------------|-----------------------------------------|------------------------------------------------------------|---------------------------------------------------|
| Segre cubic s                | 0             | ∞                | cusp                                    | ten nodes = the 3+3 partitions                             | classical; all clusters                           |
| conference cubic c_S         | ∞             | 0                | cusp, Fricke image of s                 | six nodes = Ω; Aut = S₅                                    | `chordal-conference-reconstruction`; CTZ          |
| chordal pair 5s ± 3√5·c      | 9/5           | 5                | interior, j = 2¹⁴31³/5³                 | secant of a rational normal quartic; limit Jacobian ~ E_ico⁵ | Pinardin–Zhang; `cubic-gluing-resolvent`; d = 0 in `sym5-*` |
| 5A₂ pair c ± √−3·s           | −1/3          | −27              | j = 0, fixed by Fricke, elliptic point  | five cusps; branch of the cyclic cubic cover               | Pinardin–Zhang; `cubic-gluing-resolvent`          |
| Fermat cubic s ± √−3·c       | −3            | −3               | CM, discriminants −27 and −3            | smooth; the one separated-variable point                   | location **new here** (check 2, evidence)         |
| Klein's cubic 9s ± (4±√−11)c | (4±√−11)²/81  | 5 ∓ 8√−11        | Heegner point of discriminant −11, Fricke-conjugate pair | smooth; PSL₂(11); z ≡ 5 at the prime above 11 | location **new here** (checks 2, 4, evidence)     |
| 176c2 fibres                 |               | −11 and −729/11  | the Selmer fibre and its Fricke partner | reduce at 11 to c_S and to s                               | `sym5-fano-selmer`; notes/C1361/report.org        |
| s ± c/√3                     | 1/3           | 27               | CM −12, other Fricke fixed point        | smooth                                                     | check 2                                           |

Remarks. (i) The six singular members of `chordal-conference-reconstruction`
(`prop:singular-members`) are exactly the two cusps and the two deleted interior values of
`cubic-gluing-resolvent`; the papers do not cite each other for this. (ii) The Fricke involution
exchanges the Segre and conference cubics. It is not a projective equivalence; it is an isogeny of
intermediate Jacobians, and no geometric correspondence between X_t and X_{1/(3t)} is recorded
anywhere (ledger M3). (iii) Klein's z differs from the chordal value by 8√−11 = d, the twist
parameter of the root curve.

### 3.3 The 𝔽₄ heart and the golden sheets

H = D₆/2D₆^∨ is the heart of the permutation module 𝔽₂^Ω (sum-zero vectors modulo 𝟙). It is at once
the commutator heart of `chordal-conference-reconstruction` (`prop:commutator-heart`) and the
2-primary part of the discriminant of the six-axis form 6I − J on ℤ^Ω/ℤ𝟙 (the dual lattice is
⅙A₅ over A₅^∨, and A₅ ∩ 2A₅^∨ = 2A₅ + ℤ(6e_ω − 𝟙), which is 𝟙 modulo 2). End(H) = 𝔽₄, generated by
the golden operator φ_S = (I + S)/2 with φ² = φ + 1, and S ↦ −S is the Frobenius (check 1). The
2-primary discriminant of E ⊗ (ℤ^Ω/ℤ𝟙) is H ⊗ E[2] = H ⊗_{𝔽₄} (𝔽₄ ⊗ E[2]), whose A₅-stable halves
are the five points of ℙ¹_{𝔽₄}(𝔽₄ ⊗ E[2]): three rational, two "golden". "Golden" is literal: 𝔽₄ is
ℤ[φ]/2. The actual gluing kernel is a fixed submodule, so it identifies the two 𝔽₄-structures on H
(the two-graphs [S], [−S]) with the two orientations of E[2]. That is `cubic-gluing-resolvent`'s
r = 9t, now with its two sides named by `chordal-conference-reconstruction`'s
`prop:global-negation-frobenius`. The step "the kernel is 𝔽₄-linear for either structure" is forced
by End(H) = 𝔽₄; the choice of sheet is `six-axis-cubic-pencil`'s theorem and is not rederived.

## 4. Result map (step 2 and the coordinator's additions)

"On the pencil" means the paper's objects are members of s + t·c_S or invariants of the family;
"carrier only" means it uses the six points, S or the codes but no cubic of the pencil.

| Cluster                       | Paper                                              | What lives there                                                                                                                         | Link to the pencil                                                   | Status of the link            |
|-------------------------------|----------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|-------------------------------|
| Finite fields, codes          | `clebsch-rigidity`                                 | Clebsch hexagon in PG(2,11), [6,3,4]₁₁ code, deep-hole conic, B² = 5I, support cubic                                                     | support cubic = c_S; hexagon = frame in W_{±√5} mod 11               | checked (C1418 series review) |
|                               | `clebsch-factorization`                            | B₃/𝔽₇ and H₃/𝔽₁₁ trades, signed cubic μ₃; q ∈ {5,7,11} is Galois's theorem                                                               | top part of μ₃ = catalecticant / J₃; projection to a chordal member  | first half checked; second not re-derived |
|                               | `clebsch-cubic-phase`                              | [[22,10,2]]₁₁, [[14,6,2]]₇ cubic-phase codes; logical cubic with chordal restriction and a conference cubic                              | on the pencil over 𝔽₁₁                                               | read (04-shadow.tex:14-22)    |
|                               | `q13-passant-code`                                 | [78,36,12]₂ code, 𝔽₈ commutant                                                                                                           | none (series companion)                                              | thematic                      |
|                               | `mds_css_transversal_groups`, `equivariant-robust-completion` | Clebsch six-arc as AME(6,11) example; C₁₀ × A₅ on syndromes; hexagon in PG(2,11)                                             | carrier only                                                         | read (coordinator pointers)   |
| Characteristic zero, operator | `clebsch-passages`                                 | Hitchin's cover z² = 5J₀; triangle cubic as Pfaffian; Segre cubic in Joubert coordinates; aligned four-sets                              | c_S and s; golden projectors                                         | series review                 |
|                               | `chordal-conference-reconstruction`                | the pencil, frame determinants, reconstruction, T_ch, 𝔽₄ heart                                                                           | is the pencil                                                        | —                             |
|                               | `golden-operator`                                  | six cubic coordinates as Pfaffians and as determinants between golden eigenspaces; Segre → Igusa polar map; order-ten matrix by Naimark–Gram | cross-frame determinant = c_S; Segre member                       | abstract and l.622–640 read   |
|                               | `conference-cut-spectra`                           | order six is the one cut-rigid order; Joubert coordinates on the Segre cubic                                                             | carrier and Segre member                                             | read (l.71, 120–126)          |
| Complex geometry              | `six-axis-cubic-pencil`                            | 6I − J polarization, gluing packet, minimal class algebraic, universal CH₀-triviality of every smooth member, Fermat point               | is the pencil                                                        | check 1                       |
|                               | `cubic-gluing-resolvent`                           | J(T), X₀(3), X₀(6), sign cover r = 9t, mod-two monodromy C₃, chordal limit ~ E_ico⁵                                                      | is the pencil                                                        | check 1                       |
|                               | `cubic-stabilization-m1`                           | X × ℙ¹ irrational for every smooth cubic                                                                                                 | applies to members; not about the family                             | notes/C1361                   |
|                               | `elliptic-integral-hodge`                          | integral Hodge on products of elliptic curves                                                                                            | cites the pencil in open problems only                               | grep                          |
| Arithmetic                    | `sym5-fano-selmer`, `sym5-fano-family`, `sym5-fano-heights`, `sym5-fano-second-fibre` | Fano cycles on E⁵ from two members (a Fricke pair); Selmer rank two for 176c2; heights; density-one family | X_h = h·s + 3c_S; base line ℓ₀; root curve R_z                       | check 3                       |
|                               | `sym5-griffiths-density`, `-tower`, `-exceptional`, `-all-depth`, `-level3` | infinite-dimensional Sym⁵ Griffiths groups along 3-isogeny towers on X₀(3)                                         | same family 𝒱_s; d = z − 5 is the chordal point                      | read (coordinator pointers)   |
|                               | `sym3-*`                                           | Sym³ cycles (Buhler–Schoen–Top)                                                                                                          | not on this pencil                                                   | not examined                  |
| Oscillators                   | `conference-noise-metastability`                   | ten oscillators, fifteen circles, six binary states; order-six landscape with twenty minima on the dodecahedral graph                    | oscillators = the ten nodes of s; binary states = Ω; C₆ ≅ S          | check 3                       |
|                               | C1414 packet note 02                               | twelve-site icosahedral cluster, Gram I + B/√5, K_odd = (J₁−J₂)B − J₃I                                                                   | Gram = 2P_r                                                          | by inspection                 |
|                               | C1415 triage                                       | Marvel–Strogatz–Kleinberg jammed states are the order-six and order-ten Paley signings                                                   | carrier only                                                         | read (triage l.11–14)         |

Cards read for the map: C914 (Fermat in the pencil), C921 (cancelled), C940 (the three-way split
that produced `six-axis-cubic-pencil`), C1311, C1318, C1361 (the earlier cross-paper audit, whose
identification of the pencil modulo 11 this report extends to characteristic zero and to the
modular parameter), C1362 (two-adic use of the gluing kernel), C1414, C1223.

**The M₀,₆ bridge: discarded.** The Segre cubic is the GIT quotient of six points on ℙ¹
(classical), and Watanabe–Strogatz constants of motion are cross-ratios. But the conference-coupled
system is not Möbius-invariant: the couplings are signed and not uniform, and the cross-ratio
criterion recorded in notes/C1415/2026-12-09-strogatz-triage.md (Thibeault et al., Theorem 3)
requires conditions the signed matrix does not obviously satisfy. No statement was found or
verified that ties the dynamics of either paper to a point of the Segre cubic. The verified link is
static: the ten oscillators are the ten nodes.

## 5. The ten threads of the broader frame

| #  | Thread                                                  | Verdict                    | Evidence                                                                                                                                                 |
|----|---------------------------------------------------------|----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1  | S² = 5I and the golden idempotent                       | identity                   | one matrix up to switching in every paper listed (check 3 for C₆; series review §5.3)                                                                    |
| 2  | Other orders (10, 26); square versus non-square n − 1   | one identity, rest thematic | order ten is the Gram matrix of the Segre nodes (check 3); order 26 (C1403, C1404) has no link to the six points                                         |
| 3  | Mod-2 / 𝔽₄ hearts                                        | identity for three of five | H, the gluing packet and the E[2]-torsor are one object (§3.3). The hexacode (`mds_css_transversal_groups` sections 01, 03) was not linked; the 𝔽₈ of `q13-passant-code` is a different mechanism (ζ₇) |
| 4  | Elliptic curves and intermediate Jacobians              | identity                   | R, E, J₃, J₁, X₀(3), X₀(6) are the same curves in `sym5-*` and `cubic-gluing-resolvent` (check 3)                                                        |
| 5  | Binary-forms invariant theory                           | identity, partly unchecked | chordal = catalecticant; Klein's f₁₂ (`rem:binary-forms`); μ₃ ↔ J₃ checked at q = 7, 11 only                                                             |
| 6  | Arcs and conics in PG(2,q)                              | thematic                   | only the hexagon itself touches the pencil                                                                                                               |
| 7  | Exceptional primes and Galois's theorem                 | real at 5, 7, 11; else incidental | q ∈ {5,7,11} in `clebsch-factorization` is Galois's theorem; A₄ ⊂ A₅ gives Fermat and A₅ ⊂ PSL₂(11) gives Klein in this pencil; 13, 23, 43, 47 are auxiliary primes |
| 8  | Reconstruction up to a residual ambiguity               | thematic, with one identity | T_ch = T₅ ∧ T_conf is the sign cover of `cubic-gluing-resolvent`                                                                                         |
| 9  | The ambiguity is a Galois or Frobenius action           | identity where 3 and 8 are | √5, 𝔽₄-Frobenius, t ↦ −t; the 𝔽₈ case is an analogy                                                                                                      |
| 10 | Degeneracy broken by a finer effect                     | thematic                   | no shared statement                                                                                                                                      |

## 6. Literature (step 3)

Record: notes/C1421/literature-audit.md (no source at full text; MathSciNet, zbMATH, Google Scholar
not covered). What is already unified in print:

1. Segre cubic, six points on ℙ¹, Igusa quartic, level-two modular threefolds: classical and
   thoroughly unified (Coble, Hunt, Dolgachev, Howard–Millson–Snowden–Vakil).
2. The A₅ pencil over ℂ with its chordal and 5A₂ members: Pinardin–Zhang. Its six-nodal and Segre
   members with S₅: Cheltsov–Tschinkel–Zhang. Klein and Fermat lie in it: Hartlieb. A₅-unirationality
   of its smooth members: Ballard–Duncan–Zhang, who call it the pencil of the Klein and Segre cubics.
3. Not found in print: a modular parameter for the pencil; the parameters of the Klein and Fermat
   members; the reduction of Klein's cubic at 11; the equivariant Pfaffian statement (stated as
   likely, without a reason, in Ballard–Duncan–Zhang Remark 5.6); any treatment joining the
   finite-field, Hodge-theoretic, arithmetic and dynamical appearances.
4. The genre exists: the Wiman–Edge pencil papers of Dolgachev, Farb and Looijenga study one
   A₅-invariant pencil through its special members and a modular interpretation. That is the model
   and the standard to be judged against.

## 7. Proposal (step 4)

**Title.** *The Icosahedral Cubic Pencil: Pfaffian Presentations, a Modular Parameter, and Klein's
Cubic at Eleven.*

**Abstract (draft).** The cubic threefolds invariant under the icosahedral group acting on six
points form a pencil spanned by the Segre cubic and the triangle cubic of the conference two-graph.
We prove that every member of the pencil is a Pfaffian equivariantly for the binary icosahedral
group: the equivariant skew presentations form a projective line, and the map sending a presentation
to its cubic has degree three. We locate the Fermat cubic at s ± √−3·c and Klein's cubic at
9s ± (4 ± √−11)c, and show that Klein's cubic degenerates at the prime 11 to the chordal cubic, the
secant variety of a rational normal quartic on whose twelve 𝔽₁₁-points PSL₂(11) acts. In the
modular parameter of the pencil the Segre and conference cubics are the two cusps of a double cover
of X₀(3) and are exchanged by the Fricke involution, the chordal and cuspidal members are its other
boundary points, and the Fermat and Klein cubics are complex-multiplication points. The two golden
sheets of the two-primary gluing packet of the intermediate Jacobians are the two 𝔽₄-structures on
the heart of the six-point permutation module, exchanged by negating the conference matrix.

**Candidate theorems.**

- **A. Equivariant Pfaffians.** Let U be the two-dimensional representation of 2.A₅, W = Sym⁴U,
  V = Sym⁵U. Then Hom_{2.A₅}(W, ∧²V) is two-dimensional, Pf(αM₁ + βM₂) is a member of the pencil
  for every (α : β), and the resulting map ℙ¹ → ℙ¹ has degree three. Hence every member is
  2.A₅-equivariantly Pfaffian in the sense of Tschinkel–Zhang, and Theorem 5.4 of
  Ballard–Duncan–Zhang follows from their Theorem 3.3.
  *Sketch.* ∧²Sym⁵U = Sym⁸U ⊕ Sym⁴U ⊕ Sym⁰U as SL₂-modules and Sym⁸U restricts to A₅ as W₄ ⊕ W₅,
  so the multiplicity is two. The Pfaffian of an equivariant map is an invariant cubic, so it lies
  in the pencil, and the coefficients are binary cubics in (α, β). The two S₅-stable presentations
  give the six-nodal and the Segre cubic (Tschinkel–Zhang §7), so the map is not constant, and a
  non-constant map of projective lines is onto.
  *Unproved.* That the Pfaffian vanishes identically for no (α : β) (numerically the two cubics have
  no common root); the closed formula for the map, its branch members, and which member the
  SL₂-equivariant presentation gives (expected: a chordal member, since the only SL₂-invariant cubic
  on Sym⁴U is the catalecticant). Evidence: check 5.
- **B. Special members.** (i) The Fermat cubic is s ± √−3·c. (ii) Klein's cubic is
  9s ± (4 ± √−11)c, z = 5 ∓ 8√−11. (iii) Over the ring of integers of ℚ(√−11) localized at √−11,
  this model reduces to the chordal cubic 5s ± 3√5·c with √5 ≡ ±4, while the standard model
  x₀²x₁ + … has a single rational singular point with singular scheme of length 11. (iv) In the
  parameter t = 3(η(3τ)/η(τ))⁶ these are the points of §3.2.
  *Sketch.* (i) from the monomial realization of W₅ induced from A₄. (ii) by an exact version of
  check 4 over ℚ(ζ₁₁, √5). (iii) from (ii), since √−11 ≡ 0 gives t² ≡ 16/81 ≡ 9/5 modulo 11, and
  from check 6. (iv) from `cubic-gluing-resolvent` `thm:main`, cited.
  *Unproved.* (i) and (ii) are evidence only (checks 2, 4). This settles open problem 2 of
  `chordal-conference-reconstruction`. It is the cubic-threefold analogue of the double-conic
  reduction of Klein's quartic at 7.
- **C. The heart.** The statement of §3.3. Short; proved by check 1 and Schur's lemma, given the
  cited six-axis theorems.

**What is unified, and why not before.** One table (§3.2) and one dictionary (§3.1) put the
Clebsch-series cubics, the gluing and CH₀ results, the Fano-cycle family and the ten-oscillator
network on one line with one parameter. It was not done before because the three internal clusters
use three parametrizations (t, h, and [a : b]) and were written in separate lanes; the external
literature has the pencil over ℂ but neither the modular parameter nor the finite-field and
arithmetic sides.

**Outline.** 1 Introduction and Theorems A–C. 2 The pencil and its three parametrizations (cited).
3 Equivariant Pfaffians. 4 Fermat and Klein; the prime 11. 5 The modular table and the Fricke
exchange. 6 The 𝔽₄ heart and the gluing packet. 7 Dictionary: codes, Fano cycles, oscillators (one
table, pointers only). Conclusion with open problems; coda; verification; disclosure copied
verbatim.

**Cite versus reprove.** Cite: `chordal-conference-reconstruction` (`thm:pencil`,
`thm:frame-determinant`, `prop:twelve-points`, `prop:global-negation-frobenius`),
`cubic-gluing-resolvent` (`thm:main`, `prop:chordal-factor`), `six-axis-cubic-pencil` (relative
six-axis source, gluing packet, CH₀), `sym5-fano-selmer` (the family and R, E), Pinardin–Zhang,
Cheltsov–Tschinkel–Zhang, Tschinkel–Zhang, Ballard–Duncan–Zhang, Hartlieb. Reprove: nothing large;
the identification Q = c_S and X_h = h·s + 3c_S in a paragraph each. Prove: A, B, C.

**Relation to `chordal-conference-reconstruction`.** Sits beside it. That paper is exported as is;
the new paper answers its open problem 2, and uses its frame determinants and heart.

**Assessment against the bar.**

- *New and non-trivial:* **meets the bar**, conditionally. Theorem A answers a question stated as
  open in a current preprint by the group most active on this pencil, by an argument that is short
  but was evidently not seen. Theorem B gives two explicit members the literature places in the
  pencil without locating, and a degeneration statement with a classical analogue. Neither is deep;
  together they are a real note. The condition is the three gates below.
- *Synthesis:* the dictionary alone **does not meet the bar**. Its inputs are the author's own
  papers, the identifications are a change of variable once seen, and C1361 already recorded the
  core of it. It earns its place as a section of a paper that has Theorems A and B.
- *Broader frame ("one golden conference operator, residual ambiguities as Galois actions"):*
  **does not meet the bar** as a paper. Threads 1, 3, 4, 5, 8, 9 are identities but they are the
  pencil; threads 2, 6, 7, 10 are thematic or reach objects (order 26, 𝔽₈, PG(2,13)) with no
  verified link. A uniform theorem deriving the exceptional cases from Galois's theorem was not
  formulated: the only instances in hand are the two subgroup inclusions of thread 7 and
  `clebsch-factorization`'s q ∈ {5,7,11}. It is the right frame for the series coda and the
  portfolio summary, not for a theorem.
- *Recommendation between the two framings:* the pencil.

**Gates.**

- G1. Exact proof of Theorem A with the closed formula for the degree-three map (exact arithmetic
  over ℚ(ζ₅) or ℚ(√5); Ergodis first).
- G2. Exact certificates for the Fermat and Klein parameters.
- G3. Full-text reads of Tschinkel–Zhang, Ballard–Duncan–Zhang, Cheltsov–Tschinkel–Zhang (smooth
  cubics), Pinardin–Zhang, Adler 1978 and Debarre–Laface–Roulleau, and a forward-citation pass on
  the first two over three citation graphs.

**Risks.** (1) Priority: Theorem A is one observation away from Tschinkel–Zhang §7, and that group
publishes quickly; the value decays with time. (2) Adler or Edge may already locate Klein's cubic
relative to an icosahedral subgroup, in other words. (3) A referee may find A too easy for a
standalone paper; B and the table carry it then. (4) Series sprawl: a sixth Clebsch paper.

**Cost.** Small: the exact certificates are routine, the manuscript is short, and nothing needs a
heavy build. One cold referee read before release, per the style guide.

## 8. Go/no-go (step 5)

**Conditional go** on the pencil paper of §7, started soon because of risk (1). If G1 fails, or G3
finds Theorem A in print, the remainder (Theorem B and the table) **does not meet the bar** as a
capstone: fold B into a remark-level note or the next revision cycle and close the idea as no-go.
**No-go** on a synthesis-only paper and on the broader frame as a paper.

## 9. Mystery ledger (after the ej + tt pass)

| #   | Feature                                                                                                   | Status                                                                                                                                                          |
|-----|-----------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| M1  | Do the golden sheets equal the chordal members?                                                           | settled: no; the sheets are T_conf, the chordal pair is its fibre over h² = 5 (§1 item 2, §3.3)                                                                 |
| M2  | Klein's standard model at 11 versus a chordal limit: a stable limit would contradict uniqueness of limits | settled for the purpose: the singular scheme has length 11 (check 6), so the standard fibre is not an A₂ cubic. The search snippet saying "A₂" is unverified against Debarre–Laface–Roulleau (gate G3). Open: is the point geometrically unique |
| M3  | Fricke exchanges the ten-nodal and six-nodal cubics                                                       | open: no geometric correspondence X_t ⇝ X_{1/(3t)} is known; the `sym5-*` papers use the pair only through isogenous Jacobians                                  |
| M4  | Where is the Fermat cubic: T = −3 or its Fricke image                                                     | settled by evidence: T = −243, t² = −3, at every tested prime; proof is gate G2                                                                                 |
| M5  | Point counts at p = 31, 37 do not match Klein at the predicted t                                          | explained, not analysed: the two models are twisted forms; matches occur at p ≡ 1 (mod 11)                                                                      |
| M6  | Meaning of the twenty minima of the order-six landscape                                                   | open: a three-phase guess was wrong (check 3). Twenty is the number of triples of Ω and of dodecahedron vertices; no identification verified                    |
| M7  | Formula and branch points of the Pfaffian map                                                             | open: gate G1                                                                                                                                                   |
| M8  | The 176c2 fibre z = −11 and Klein's z = 5 ∓ 8√−11 both single out 11                                      | unexplained; possibly incidental                                                                                                                                |
| M9  | Hessian value −1620 versus c₁₁ = 1620/1331 (notes/C1361/report.org S1)                                    | untouched; owned by the cubic-threefolds lane                                                                                                                   |
| M10 | Does a uniform Galois statement exist (A₄ ⊂ A₅ ↔ Fermat, A₅ ⊂ PSL₂(11) ↔ Klein, S₄ ⊂ PSL₂(7) ↔ ?)         | open and thematic; would be the route by which the broader frame could reach the bar                                                                            |
| M11 | Hexacode and the heart H                                                                                  | not checked                                                                                                                                                     |
| M12 | M₀,₆ and oscillator constants of motion                                                                   | discarded (§4)                                                                                                                                                  |

Closeout: the ej pass produced checks 4–6 (Klein's location, the Pfaffian map, the fibre at 11),
which were not in the brief but were cheap and decide the verdict. Everything found was looked for,
so there is no discovery-track entry. Foreign-work note for the coordinator: none.

## 10. Next step

Allocate a card for gates G1–G3 (not allocated here; `go clebsch`).

## Addendum: ej/tt pass (2026-12-09, coordinator)

Check `checks/cm_points.py` (output `cm_points.out`, hashes `cm_points.sha256`) evaluates the two
Sym⁵ j-maps j_root(z) = (z+27)(z+3)³/z and j_quot(z) = (z+27)(z+243)³/z³ at the special members
(z = h², member h·s + 3c):

| member | z | j_root | j_quot | reading |
|---|---|---|---|---|
| Fermat s ± √−3·c | −3 | 0 | −12288000 | CM by discriminants −3 and −27 |
| Klein 9s + (4 ± √−11)c | (4 ∓ √−11)² | −32768 | −32768 | CM by −11 on both curves (3 splits in ℚ(√−11)) |
| five-A₂ pair | −27 | 0 | 0 | Fricke fixed point, discriminant −3 |
| z = 27 | 27 | 54000 | 54000 | Fricke fixed point, discriminant −12; member √3·s ± c, not yet identified |
| chordal pair | 5 | 2¹⁴/5 | 488095744/125 | not a CM point |

Reading (to be proved): z is a Hauptmodul of X₀(3) for the pair (root curve, quotient curve), the
involution z ↦ 729/z is the Fricke involution (it exchanges the cusps s and c), and the special
members of the pencil sit at CM points of small discriminant. Known in part: the Klein and Fermat
cubic threefolds have intermediate Jacobians isogenous to E⁵ with CM by ℚ(√−11) and ℚ(√−3)
(Adler; Roulleau). Open: whether IJ(X_z) ~ E_z⁵ for every member (the Sym⁵ papers prove it for
their two cubics); what the z = 27 member is; whether the three Pfaffian presentations of
Theorem A (degree-3 map ℙ¹ → ℙ¹) are the three rational sheets of the gluing packet (compare the
branch points of the Pfaffian map with the discriminant of the rational triple). Priority: check
Cheltsov–Shramov, *Cremona Groups and the Icosahedron* (2015) before any claim.
