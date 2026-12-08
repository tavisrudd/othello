# C1404 literature audit: binary eigenvectors, stratified Laplace selection, C1395 recalled citations

- Date: 2026-12-08. Card `C1404`, lane `conference-networks`. Audits `notes/C1404/2026-12-08-report.md`
  and the recalled-citation list of `notes/C1395/2026-12-08-fable-review.md` (M2, G3, tt-3..tt-8, Sec. 9).
- Protocol: `notes/literature-audit-conventions.md`. Cache: `/tmp/persistent/tavis/lit-search/`.
- **Opening count.** Sources named: 55. Read at `full text`: **0**. `partial` (cached bytes, sections
  listed): **13**. `secondary only`: 3. `abstract/metadata only`: 38. Unresolved identifier: 1
  (Bernstein-Gelfand). Items with no source to resolve (the review's unnamed ETF reference, Mosco,
  Fick-Jacobs original) are listed as gaps, not counted. MathSciNet NOT COVERED; zbMATH Open not queried. Every verdict below rests on
  partial reads of the specific sections named, never on an end-to-end read.

## 0. Verdicts in one screen

| # | Claim (C1404 report)                                                                                       | Closest prior work                                                                                                                  | Verdict                                         |
|---|------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------|
| 1 | Binary `+l` eigenvectors of the Paley conference matrix of order `q+1`, `q = l^2` <-> regular 2-partitions of `P(q)` with eigenvalue `(l-1)/2`, size `l(l-1)/2` | Seidel switching: binary eigenvectors of a Seidel matrix = regular graphs in the switching class; BvM Prop. 1.1.4 and Sec. 8.10; Bailey-Nagy-Smaldore Sec. 6.1 | **known** (classical; reformulation)            |
| 2 | Equivalent form: indicator = const + ridge functions along the `(l+1)/2` square directions                  | Positive eigenspace of `P(l^2)` = span of balanced characteristic functions of canonical cliques (lines of square directions): Goryainov-Lin | **known**                                       |
| 3 | Count 6 at order 10                                                                                        | Petersen / `T(5)` in the unique regular two-graph on 10 points                                                                     | **known** (classical; auditor's inference, see Sec. 2.3) |
| 4 | Count 130 at order 26, one orbit, stabilizer of order 120                                                   | BvM Sec. 10.9, Table 10.1 + BMS 1981: Paley two-graph (group 15600) contains exactly one SRG(26,10,3,4) type, `A10`, group order 120; `15600/120 = 130` | **known up to a one-line derivation** (not stated as a count in the sources read) |
| 5 | Classification at order 26: 30 unions of two parallel lines + 100 "carry sets"                              | Bailey-Cameron-Gavrilyuk-Goryainov Thm 5.4: `(n-3)`-perfect sets of any Latin-square graph are unions of rows/columns/letters or inflations of *corner sets* `{(i,j): i+j < n-1}` in a cyclic Latin square; `P(25) = LS_3(5)` (cyclic) | **known** (the carry set is their corner set)   |
| 6 | Count 5726 at order 50 (labelled SRGs of the Paley(49) two-graph, up to complement convention), orbit structure | Partial: line-union family (BNS Sec. 6.1), vertex-transitive member with group `C25 : C4` of order 100 (BNS Thm 6.4; Byzov 2026). No enumeration of the switching class located | **not found within the recorded search** (count); family members partially known |
| 7 | Laplace exponent `r/2 + kappa/4` ("each quartic mode counts 1/4")                                           | Moessner-Chalker equipartition count (physics); quasi-homogeneous RLCT; Lin's ideal-RLCT additivity                                  | **partially known** (heuristic + algebraic-analytic analogues) |
| 8 | Selection rule: weak-noise Gibbs measure concentrates on points of minimal Laplace exponent                 | Watanabe SLT (free energy governed by minimal RLCT; LLC = local exponent, global = min); Hwang 1980 (highest-dimensional minimum manifolds win: smooth-stratum case) | **partially known** (principle known; resolution-free two-level/three-level sufficient conditions with explicit constants not found) |
| 9 | Theorems A-C as stated (shell estimate, `kappa < 2 r~`, realized rays)                                       | Lin 2010 (Newton-polyhedral RLCT of ideals, nondegeneracy); Varchenko 1976                                                         | **not found within the recorded search**, framed as a resolution-free special case of RLCT theory |
| 10 | `E_eps[U/eps] -> lambda` estimator                                                                         | LLC estimator `n beta* E[L_n - L_n(w*)]` (Lau et al., Def. 2); Watanabe WBIC                                                      | **known** (standard estimator; cite)            |
| 11 | Barrierless/entropic metastability on stratified ground loci, timescale inversion (Conjecture T)          | Hsu 2025 (narrow tubes), Zwanzig 1992, Bet-Jacquier-Nardi 2021 (zero barrier, discrete)                                             | **not found within the recorded search** (all metadata-level; weak negative) |

Consequences for C1404 (auditor's own): report Mystery 6 is answered for 130 (orbit-stabilizer on the
Paley two-graph, `|Aut A10| = 120`); tt-2's Baer-subline speculation is moot; tt-1's "Schur-closed
partition classification" is, at order 26, Bailey et al. Thm 5.4. Order 50 is the open combinatorial
frontier: compute the `PSigmaL(2,49)`-orbits of the 5726 states (the report gives only
apex-stabilizer orbits) and match them against Byzov's/BNS's group-100 graph (predicted orbit size
`117600/100 = 1176`) and the BNS line-union graphs.

## 1. Cached sources read at `partial` depth

| Key (SHA-256 prefix)                          | Source, version                                                                                                                     | Sections relied on                                                                                                                                 |
|-----------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| `10.1017/9781009057226` (`fa73d72e`)          | A. E. Brouwer, H. Van Maldeghem, *Strongly Regular Graphs*, CUP 2022 (DOI per Crossref). Version read: author PDF `srgw.pdf`, not the print edition | Sec. 1.1.13 (regular sets, Props 1.1.3, 1.1.4, "In descendants of regular two-graphs, switching sets are regular sets"); Sec. 2.2.8 opening; Sec. 8.10 opening; Sec. 10.9 incl. Table 10.1 and the B15 = Paley(25) = `LS_3(5)` cyclic sentence; Sec. 10.18 opening |
| `10.1007/BFb0092256` (`ac9d300a`)             | F. C. Bussemaker, R. A. Mathon, J. J. Seidel, *Tables of two-graphs*, LNM (1981), 70-112 (Crossref)                                  | Paragraph on `n = 26` and `n = 50` (four two-graphs on 26 points, groups 15600/72/39/6, first = Paley; 18 conference two-graphs on 50 points) |
| `arXiv:1802.01001` (`6537fa76`)               | R. A. Bailey, P. J. Cameron, A. L. Gavrilyuk, S. V. Goryainov, *Equitable partitions of Latin-square graphs*, arXiv v1 (Feb 2018); published J. Combin. Des. 27(3) 142-160, DOI `10.1002/jcd.21634` (Crossref; published version not read) | Abstract, Sec. 1, Sec. 5.3 (Construction 2, Thm 5.3, corner-set definition), statements of Thms 5.4, 5.5. Proof of 5.5 not read |
| `arXiv:2605.17376` (`1ed919b0`)               | R. A. Bailey, P. J. Cameron, S. Zhou, *Equitable partitions of regular graphs, and perfect sets in normal Cayley graphs*, arXiv v1 (May 2026) | Abstract, Sec. 1, reference [1]                                                                                                                  |
| `arXiv:2608.30330` (`9ab7a83a`)               | R. F. Bailey, G. P. Nagy, V. Smaldore, *Vertex-transitive strongly regular graphs in the switching class of doubly transitive two-graphs*, arXiv v2 (25 Nov 2026) | Abstract; Sec. 6 opening (Paley descendant = `P(q)` + isolated vertex); Sec. 6.1 (SRG parameters; line-union construction `P(q,Y)`); Thm 6.4 and proof |
| `arXiv:2608.24414` (`1cf5667b`)               | V. A. Byzov, *The partition of Paley graphs into Petersen graphs and a new strongly regular graph with parameters (50,21,8,9)*, arXiv v1 (Aug 2026) | Abstract; Sec. 1 opening; end of Sec. 3.2 (group `C25 : C4`, order 100; lies in a two-graph with group 117600; realised from `P(49)`); refs [15]-[17] |
| `10.3390/sym15020408` (`85e11dd9`)            | M. Maksimović, *On some regular two-graphs up to 50 vertices*, Symmetry 15 (2023) 408 (published version)                           | Abstract; Sec. 3.3 opening; table captions. Tables 8-12 garbled in extraction, not relied on                                                       |
| `arXiv:1801.00438` (`57d21120`)               | S. Goryainov, V. V. Kabanov, L. Shalaginov, A. Valyuzhenich, *On eigenfunctions and maximal cliques of Paley graphs of square order*, arXiv v1 | Abstract, Sec. 1 opening                                                                                                                         |
| `arXiv:2104.08839` (`8ae8155f`)               | S. Goryainov, H. Lin, *On balanced characteristic functions of canonical cliques in Paley graphs of square order*, arXiv v2 (Apr 2021) | Abstract (main theorem: balanced characteristic functions of canonical cliques span the `(q-1)/2`-eigenspace of `P(q^2)`), Sec. 1.1                 |
| `arXiv:2611.25727` (`7fe84491`)               | B. De Bruyn, S. Goryainov, Y. Xie, W. Yan, F. Zullo, *Fourier bases from optimal eigenfunctions of Paley graphs of square order*, arXiv v2 (Nov 2026) | Abstract, first paragraph of Sec. 1                                                                                                              |
| `arXiv:2308.12108` (`e3217285`)               | E. Lau, Z. Furman, G. Wang, D. Murfet, S. Wei, *The local learning coefficient*, arXiv (2023)                                       | Sec. 3 Def. 1 (local exponent and multiplicity; global = Watanabe's), Def. 2 (estimator `n beta* E[L_n - L_n(w*)]`)                              |
| `arXiv:1003.5338` (`a162cf4e`)                | S. Lin, *Ideal-theoretic strategies for asymptotic approximation of marginal likelihood integrals*, arXiv; published J. Algebraic Statistics 8(1) (2017), DOI `10.18409/jas.v8i1.47` (Crossref; published version not read) | Sec. 3 opening; Prop. 3.4, Cor. 3.5; the sum-of-squares relation `RLCT(f_1^2+...+f_r^2) = (lambda, theta) => RLCT(f_1..f_r) = (2 lambda, theta)`; Prop. 3.7 (sum of ideals in separate variables: exponents add) |
| `arXiv:cond-mat/9807384` (`fc64d1f1`)         | R. Moessner, J. T. Chalker, PRB 58 (1998) 12049 (preprint read; from C1395 audit)                                                    | Heat-capacity passage: "each quadratic mode contributes `k_B/2`, and each quartic mode `k_B/4`" (text lines 3092-3106). New section relative to C1395 |

## 2. Combinatorics (audit question 1)

### 2.1 The reduction is a reformulation of Seidel switching (verdict: known)

Auditor's derivation (own): with apex `+1`, `x = (1; 1 - 2 chi_N)`, `Cx = l x` forces `|N| = l(l-1)/2`,
each vertex of `N` with `(l^2-1)/4` Paley neighbours in `N`, each vertex outside with `(l-1)^2/4`:
a regular set with `d - e = (l-1)/2`, the positive restricted eigenvalue `r`. A `+-1` eigenvector
`x` of a Seidel matrix `S` means `D_x S D_x 1 = theta 1`, i.e. the graph switched by `x` is regular.
So binary `+l` eigenvectors (apex-normalised) are the regular graphs of one fixed valency,
`(n-1 +- l)/2` depending on the sign convention for `C`, in the switching class of the Paley two-graph.

Sources: BvM Sec. 8.10 (regular two-graphs; SRG in switching class has spectrum `(k-r)^1 r^{f+1} s^g`
or `(k-s)^1 r^f s^{g+1}`); BvM Prop. 1.1.4 (switching `K_1 + Gamma` w.r.t. a regular set of size
`k - c`, `{c, d-e} = {r, s}`, gives an SRG; with `Gamma = P(l^2)` the set is `X \ N`, size `l(l+1)/2`);
BvM line "In descendants of regular two-graphs, switching sets are regular sets" (converse); BNS Sec. 6
(descendant of the linear two-graph at `infinity` is `P(q)` + isolated vertex; the SRG parameter sets
force `q` square; line-union construction). The ridge-function form is the eigenspace description:
Goryainov-Lin's theorem (canonical cliques = lines of square directions) gives exactly
"`chi_N - const` lies in the span of ridge functions along the square directions" (auditor's
translation of their statement).

### 2.2 Order 26: count and classification are known (verdict: known)

- BvM Sec. 10.9 and Table 10.1: four regular two-graphs on 26 points, groups 6, 72, 39, 15600; the
  15600 one ("D") contains only `A10`, `|Aut A10| = 120`, descendants all `B15` = `P(25)`. BMS 1981
  identifies the 15600 two-graph as the Paley two-graph. Auditor's derivation: an isomorphism between
  two graphs of one switching class is an automorphism of the two-graph, so the labelled copies of
  `A10` form one `Aut`-orbit of size `15600/120 = 130`. This matches the report's 130, "one orbit",
  and "stabilizer of order 120" exactly. The count itself is not printed in the sources read.
- Bailey et al. Thm 5.4: in any Latin-square graph of order `n`, an `(n-3)`-perfect set is a disjoint
  union of rows, columns, letters, or an inflation of a corner set. BvM: `P(25)` is `LS_3(5)` of the
  cyclic Latin square, eigenvalue `n - 3 = 2 = (l-1)/2`. For `n = 5` prime the only inflation is
  trivial. So the size-10 sets are two parallel lines of a square direction (30) or corner sets
  `{(i,j) : i + j < n - 1}` after relabelling rows, columns, letters (their Construction 2). The
  corner set meets rows in `4,3,2,1,0`, columns likewise, letters in `1,2,3,4,0`: this is the C1404
  "carry set". The number 100 of corner sets was not checked by the audit; it is implied by the
  report's count and the theorem.
- Bailey-Cameron-Zhou 2026 gives only necessary conditions in normal Cayley graphs; nothing on Paley.

### 2.3 Order 10 (verdict: known, classical)

`P(9)` + apex: the unique regular two-graph on 10 points; the regular graphs are Petersen and its
complement `T(5)`; `720/120 = 6`. Auditor's statement from the same orbit-stabilizer argument; the
two-graph group order 720 was not read in a source this session.

### 2.4 Order 50 (verdict: count not found)

- The Paley(49) two-graph has group 117600 (Byzov, citing Maksimović 2023). Byzov's SRG(50,21,8,9)
  (group `C25 : C4`, order 100) lies in a two-graph of that order and is "realised from `P(49)`".
  BNS Thm 6.4 (`q = p^{2e} > 9`, `p = 3 mod 4`; covers `q = 49`): exactly two vertex-transitive SRG
  types in the switching class, complementary, group conjugate to `C_{(q+1)/2} : C_{4e}` (order 100
  at `q = 49`). The line-union graphs `P(q,Y)` (BNS Sec. 6.1) are the report's 140 "unions of three
  parallel lines" up to the complement convention (auditor's identification).
- Maksimović 2023 classifies SRG(50,21,8,9) only with an automorphism of order six; no enumeration of
  the Paley(49) switching class located. No source gives 5726 or the number of SRG types in that class.
- Perfect 2-colourings of `LS_m(n)` with `m >= 4` (Paley(49) is `LS_4(7)`): no classification located;
  Bailey et al. cover `m = 3` only.
- Forward screen of Bailey et al. (DOI `10.1002/jcd.21634`): citing counts OpenAlex 15
  (`W2786855816`), Crossref 9, Semantic Scholar 17. Largest set (S2, 17 records, all returned) screened
  on title with discriminator `Paley|net|Latin|switching|two-graph|conference|square order`: 0 hits
  beyond Bailey-Cameron-Zhou 2026 (already read). Empty vs error: each API returned HTTP 200 JSON with
  a count field.

### 2.5 Directions / ridge functions / tomography (verdict: related, not the same object)

`D`-additive sets in discrete tomography (membership given by the *sign* of a sum of line functions;
uniquely determined by X-rays): Fishburn-Lagarias-Reeds-Shepp 1991, Gardner-Gritzmann 1997
(metadata only). Our sets satisfy the stronger exact identity, so they are additive (auditor's own).
Rédei/direction-problem and Kiss-Somlai literature was not searched individually: open gap, but
Sec. 2.1-2.2 already settle the claim.

## 3. Analysis and probability (audit question 2)

- Exponent `r/2 + kappa/4`: the Moessner-Chalker equipartition rule (quadratic mode `1/2`, quartic
  mode `1/4`) is this count as physics heuristic; `U/eps => Gamma(lambda)` is its energy-equipartition
  form (auditor's own reading). Lin Prop. 3.7 gives additivity of exponents for ideals in separate
  variables and the factor-two convention: the report's "lambda is half the RLCT of the ideal generated
  by `F`" is correct in Lin's convention (verified at the line quoted in Sec. 1).
- Selection: Lau et al. Def. 1 states the local exponent and that the global coefficient is
  Watanabe's (2001); the "global = min of local" phrasing came from a search-result snippet of that
  paper, not verified at text. Watanabe 2009 book: metadata only. Hwang 1980 (AoP 8(6) 1177-1182,
  DOI `10.1214/aop/1176994579`): abstract (search snippet) says the limit lives on the
  highest-dimensional minimum manifolds, which is the report's smooth-stratum special case. Full text
  refused (Project Euclid returned HTML). Hwang 1981 PAMS 82, 446-451: snippet only.
- Theorems A-C (two-level shell estimate, condition `kappa < 2 r~`, realized-ray three-level
  criterion, explicit `c_p`): no predecessor found in the sources above; closest are Newton-polyhedral
  RLCT computations (Lin Sec. 4, not read; Varchenko 1976, metadata). Verdict: not found within the
  recorded search, which is weak (SLT and singularity-theory literature large; MathSciNet not covered).
  Manuscript framing should be "resolution-free sufficient conditions in the RLCT framework", citing
  Watanabe, Lin, Varchenko.
- Rigorous order by disorder (statics): Biskup-Chayes-Kivelson 2004, Biskup-Chayes-Nussinov 2005
  (metadata only).
- Entropic / barrierless metastability: Hsu 2025 arXiv `2511.21548` (narrow tubes; metadata);
  Bet-Jacquier-Nardi, JSP 184 (2021), DOI `10.1007/s10955-021-02788-0` (zero barrier between
  degenerate metastable states, discrete; metadata); Assal-Bony-Michel arXiv `2202.02208` (title
  matches C1395's AIF item; identity with `10.5802/aif.3636` not checked). No source on polynomial
  timescales along degenerate quartic ground strata found.
- Noisy Kuramoto with signed couplings: Hong-Strogatz PRL 106 (2011) 054102 (metadata). No
  conference-matrix noise-selection source found (C1395 already searched OpenAlex).

## 4. C1395 recalled citations (audit question 3)

All resolved by Crossref `query.bibliographic` (top hit) or by DOI / arXiv API. Depth for every row:
`abstract/metadata only` (Crossref record) unless noted. "Fit" = whether the title/abstract supports
the use proposed in the review; content beyond the title is unverified.

| Recalled as                            | Verified bibliographic data (source of the data)                                                                                         | Fit / flag                                                                                      |
|----------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------|
| Landim-Marcondes-Seo                   | *A resolvent approach to metastability*, JEMS 27(4) 1563-1618, DOI `10.4171/jems/1398` (Crossref issued-year 2023); arXiv `2102.00998` | exists; fits G3 (architecture)                                                                  |
| Berglund-Gentz                         | *The Eyring-Kramers law for potentials with nonquadratic saddles*, Markov Process. Related Fields 16(3) (2010) 549-598 (arXiv `0807.1681` journal_ref; no Crossref record) | exists; positive-barrier only                                                                   |
| Freidlin-Wentzell graph diffusions     | *Diffusion processes on graphs and the averaging principle*, Ann. Probab. 21(4) 2215-2245 (1993), DOI `10.1214/aop/1176989018`        | exists; it is averaging of Hamiltonian flows onto a graph, analogy only for tt-3                |
| Avelin-Julin-Viitasaari                | *Geometric characterization of the Eyring-Kramers formula*, CMP 404(1) 401-437 (2023), DOI `10.1007/s00220-023-04845-z`               | exists. **This is the anonymous "Degenerate EK (2023)" row of the C1395 audit**: add authors there |
| Menz-Schlichting                       | *Poincaré and logarithmic Sobolev inequalities by decomposition of the energy landscape*, Ann. Probab. 42(5) 1809-1884 (2014), DOI `10.1214/14-aop908` | exists; fits Sec. 8 Poincaré                                                                   |
| Zwanzig / Fick-Jacobs                  | Zwanzig, *Diffusion past an entropy barrier*, J. Phys. Chem. 96(10) 3926-3930 (1992), DOI `10.1021/j100189a004`. Fick-Jacobs original not resolved | exists                                                                                          |
| Kapovich-Millson                       | *The symplectic geometry of polygons in Euclidean space*, JDG 44(3) 479-513 (1996), DOI `10.4310/jdg/1214459218`                       | exists; fits polygon spaces                                                                     |
| Kuchment-Zeng                          | *Convergence of spectra of mesoscopic systems collapsing onto a graph*, JMAA 258(2) 671-700 (2001), DOI `10.1006/jmaa.2000.7415`       | exists                                                                                          |
| Post                                   | *Spectral convergence of quasi-one-dimensional spaces*, AHP 7(5) 933-973 (2006), DOI `10.1007/s00023-006-0272-x`; book *Spectral Analysis on Graph-like Spaces*, LNM (2012), DOI `10.1007/978-3-642-23840-6` | exist                                                                                           |
| Watanabe SLT                           | *Algebraic Geometry and Statistical Learning Theory*, CUP 2009, DOI `10.1017/cbo9780511800474`                                         | exists; see Sec. 3                                                                              |
| Equiangular tight frames               | no specific work named by the review                                                                                                      | **unspecified**: name a source before citing                                                    |
| Ling-Xu-Bandeira                       | *On the landscape of synchronization networks: a perspective from nonconvex optimization*, SIAM J. Optim. 29(3) 1879-1907 (2019), DOI `10.1137/18m1217644` | exists                                                                                          |
| McRae-Boumal                           | *Benign landscapes of low-dimensional relaxations for orthogonal synchronization on general graphs*, SIAM J. Optim. 34(2) 1427-1454 (2024), DOI `10.1137/23m1584642` | exists; **title is "orthogonal synchronization", not "orthogonal group synchronization"**        |
| Kuwae-Shioya                           | *Convergence of spectral structures: a functional analytic theory and its applications to spectral geometry*, CAG 11(4) 599-673 (2003), DOI `10.4310/cag.2003.v11.n4.a1` | exists; fits tt-4 / G3                                                                          |
| Ethier-Kurtz Thm 1.6.1                 | *Markov Processes: Characterization and Convergence*, Wiley 1986, DOI `10.1002/9780470316658`                                          | book exists; **theorem number and its varying-space form unverified**                           |
| Mosco                                  | not resolved this session                                                                                                                 | gap                                                                                             |
| Bakry-Émery                            | *Diffusions hypercontractives*, LNM (1985) 177-206, DOI `10.1007/bfb0075847`                                                            | exists                                                                                          |
| Holley-Stroock                         | *Logarithmic Sobolev inequalities and stochastic Ising models*, JSP 46(5-6) 1159-1194 (1987), DOI `10.1007/bf01011161`                 | exists                                                                                          |
| Muckenhoupt                            | *Hardy's inequality with weights*, Studia Math. 44 31-38 (1972), DOI `10.4064/sm-44-1-31-38`                                           | exists                                                                                          |
| Halmos                                 | *Two subspaces*, Trans. AMS 144 381-389 (1969), DOI `10.1090/s0002-9947-1969-0251519-5`                                                | exists; C1395 audit row lacked DOI                                                              |
| Laurent (torsion points)               | *Équations diophantiennes exponentielles*, Invent. Math. 78(2) 299-327 (1984), DOI `10.1007/bf01388597`                                | exists; that this is the torsion-coset theorem is recalled, not verified                         |
| Aliev-Smyth                            | *Solving algebraic equations in roots of unity*, Forum Math. 24(3) 641-665 (2012), DOI `10.1515/form.2011.087`                          | exists                                                                                          |
| Evertse-Schlickewei-Schmidt            | *Linear equations in variables which lie in a multiplicative group*, Ann. of Math. 155(3) (2002), first page 807, DOI `10.2307/3062133` | exists                                                                                          |
| Blokhuis                               | *On subsets of GF(q^2) with square differences*, Indag. Math. (Proc.) 87(4) 369-372 (1984), DOI `10.1016/1385-7258(84)90036-2`         | exists                                                                                          |
| Sziklai                                | *On subsets of GF(q^2) with dth power differences*, Discrete Math. 208-209 547-555 (1999), DOI `10.1016/s0012-365x(99)00096-5`         | exists                                                                                          |
| Hanson-Petridis                        | *Refined estimates concerning sumsets contained in the roots of unity*, Proc. LMS 122(3) 353-358, DOI `10.1112/plms.12322` (Crossref issued-year 2020) | exists                                                                                          |
| Demailly-Kollár (C1404 tt-3)           | *Semi-continuity of complex singularity exponents and Kähler-Einstein metrics on Fano orbifolds*, Ann. Sci. ENS 34(4) 525-556 (2001), DOI `10.1016/s0012-9593(01)01069-2` | exists; fits                                                                                    |
| Atiyah (C1404 Sec. 2)                  | *Resolution of singularities and division of distributions*, CPAM 23(2) 145-150 (1970), DOI `10.1002/cpa.3160230202`                   | exists                                                                                          |
| Bernstein-Gelfand (C1404 Sec. 2)       | Crossref top hit was unrelated                                                                                                            | **unresolved**: do not cite until checked                                                       |
| Hwang (new)                            | Ann. Probab. 8(6) 1177-1182 (1980), DOI `10.1214/aop/1176994579`                                                                        | new must-cite                                                                                   |
| Varchenko (new)                        | *Newton polyhedra and estimation of oscillating integrals*, Funct. Anal. Appl. 10(3) 175-196 (1976), DOI `10.1007/bf01075524`          | related                                                                                         |
| Biskup-Chayes-Kivelson / -Nussinov (new) | AHP 5(6) 1181-1205 (2004), DOI `10.1007/s00023-004-0196-2`; CMP 255(2) 253-292 (2005), DOI `10.1007/s00220-004-1272-7`                 | related                                                                                         |
| Gardner-Gritzmann; Fishburn et al. (new) | Trans. AMS 349 2271-2295 (1997), DOI `10.1090/s0002-9947-97-01741-8`; Discrete Math. 91(2) 149-159 (1991), DOI `10.1016/0012-365x(91)90106-c` | related                                                                                         |

No recalled citation turned out not to exist. Defects: McRae-Boumal title wording; Ethier-Kurtz
theorem number unverified; ETF item names no source; Bernstein-Gelfand and Mosco unresolved; C1395
audit's anonymous "Degenerate EK (2023)" row is Avelin-Julin-Viitasaari.

`secondary only` (via BvM, depth partial): Paulus 1973 thesis and Rozenfel'd (Sec. 10.9 refs [606],
[632]); De Bruyn-Suzuki, *Intriguing sets of vertices of regular graphs*, Graphs Combin. (BvM ref
[263]); bibliographic detail beyond BvM's reference line not asserted.

## 5. Must-cite lists

For `papers/conference-noise-metastability` (parent): Seidel switching / regular two-graphs (BvM
Sec. 8.10, BMS 1981) for the six binary states as the Petersen-type graphs of the switching class;
Moessner-Chalker quartic-mode count; Watanabe 2009 and Hwang 1980 for the selection principle;
Avelin-Julin-Viitasaari, Berglund-Gentz, Landim-Marcondes-Seo, Menz-Schlichting, Muckenhoupt,
Holley-Stroock, Bakry-Émery, Kuwae-Shioya or Ethier-Kurtz (after checking the theorem number);
Hong-Strogatz for signed coupling.

For a C1404 follow-up paper: BvM Prop. 1.1.4, Sec. 8.10, Sec. 10.9; BMS 1981; Bailey et al. 2019
(Thm 5.4, corner sets); Goryainov-Lin 2021; Bailey-Nagy-Smaldore 2026; Byzov 2026; Maksimović 2023;
Watanabe 2009; Lin 2017; Lau et al. 2023 (estimator); Hwang 1980; Varchenko 1976; Demailly-Kollár
2001. Any novelty sentence must drop "new combinatorial reduction" and the 130 classification; the
5726 count and its orbit structure may be claimed only as "not found" with MathSciNet NOT COVERED.

## 6. Search log (verbatim queries, stop conditions)

| Service             | Query                                                                                                                         | Result / stop                                                                                                |
|---------------------|-------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------|
| litcache `list`     | `rg -i 'paley|conference|seidel|two-graph|switch|intriguing|tight|equitable|perfect|watanabe|landim|...'` over titles         | BMS 1981, BvM 2022, `1801.00438` found cached; stop: list exhausted                                          |
| WebSearch (ext.)    | `equitable 2-partitions Latin square graphs OR Paley graph perfect 2-colorings classification`                               | Bailey et al. 2018, Bailey-Cameron-Zhou 2026; first page only                                                |
| WebSearch (ext.)    | `strongly regular graphs (50,21,8,9) switching class Paley two-graph 50 vertices`                                            | Byzov, BNS, Maksimović 2023; first page only                                                                 |
| WebSearch (ext.)    | `equitable partitions OR "regular sets" OR "Cameron-Liebler" net graphs LS_m(n) Latin square type ... Paley graph square order` | no `LS_m`, `m >= 4` classification; first page only                                                          |
| WebSearch           | `"Paley graph" "perfect 2-colorings" OR "equitable 2-partitions" OR "intriguing sets" square order eigenvalue`                | Goryainov-Lin, De Bruyn et al. 2026; first page only                                                         |
| WebSearch           | `discrete tomography additive sets uniquely determined by X-rays finite plane Z_p^2 directions sum of ridge functions 0-1 function` | tomography background only                                                                                   |
| WebSearch           | `Hwang "Laplace's method revisited" weak convergence ... degenerate minima limit Gibbs measure`                               | Hwang 1980, 1981 abstracts                                                                                   |
| WebSearch (ext.)    | `rigorous metastability entropic barrier zero energy barrier diffusion degenerate ground state manifold polynomial time scale small noise` | Hsu 2025, Bet-Jacquier-Nardi 2021, Assal-Bony-Michel; no direct match                                        |
| WebSearch           | `singular learning theory posterior concentrates on singularity with smallest real log canonical threshold local learning coefficient Laplace integral selection` | Lau et al. 2023                                                                                              |
| Crossref API        | `query.bibliographic=<author title>` rows=1, one per row of Sec. 4; empty result prints `EMPTY`, errors print `ERROR`           | HTTP 429 on 5 queries, retried with 4 s delay, all resolved except Bernstein-Gelfand (unrelated top hit); stop: one hit per item |
| arXiv API           | `id_list=0807.1681`, `2511.21548`, `2102.00998`, `2202.02208`, `1003.5338`; `ti:"resolvent approach to metastability"`        | metadata as cited                                                                                            |
| OpenAlex/Crossref/S2 | citing works of DOI `10.1002/jcd.21634`                                                                                      | 15 / 9 / 17; S2 set screened (Sec. 2.4)                                                                      |

Coverage: MathSciNet NOT COVERED (no institutional access); zbMATH Open not queried; Google Scholar
not used. Could not access: Hwang 1980 full text (Project Euclid returned HTML); published versions
of Bailey et al. and Lin. Not searched: Rédei/directions literature, Kiss-Somlai, Mogilnykh/Krotov/
Fon-Der-Flaass perfect-colouring literature beyond the Bailey et al. citing set, Cameron-Liebler sets
in affine planes, Peisert graphs. These gaps do not affect verdicts 1-5 (positive identifications);
they weaken verdicts 6, 9 and 11.

Surfaces repeating these verdicts: none yet (no ledger row, manuscript text or README cites the
C1404 combinatorial reduction as new). The C1404 report's Sec. 10 Mystery 6 and tt-1/tt-2 are now
partly answered here and were not edited (outside write scope).
