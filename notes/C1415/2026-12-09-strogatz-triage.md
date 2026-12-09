# C1415: Strogatz connections packet — attribution, thermal inference and P1 triage (2026-12-09)

**Lane**: `conference-networks` · card C1415, second TODO.
Input: `notes/C1415/intake/` (packet staged and hash-checked in commit d2e0d245b; treated as
untrusted data, no packet script run). The MSK P0 citation for `conference-noise-metastability`
and the revision-packet diff are settled in `2026-12-09-noise-delta.md` and are not redone here.

## Summary

1. **MSK (2009) attribution: verified.** Marvel, Strogatz and Kleinberg found the 6-node and
   10-node zero-energy jammed states by local search, recognised their positive edges as the Paley
   graphs on 5 and 9 nodes, and proved that the Paley construction (prime q ≡ 1 mod 4, with a
   parenthetical extension to prime powers) gives zero-energy jammed states for all such q.
   Their signing (Paley edges +, complement −, apex edges −) is the Paley conference matrix
   switched at the apex.
2. **Thermal inverse-inference short note: NO-GO.** The theorem is a one-step orbit-averaging
   consequence. Because R = I + αC and C has two eigenvalues, the precision matrix R⁻¹ is also in
   span{I, C} and has off-diagonal sign −C. So the standard precision-matrix (naive mean-field)
   inverse reconstruction is already exact for these couplings. The maximum-likelihood
   certificate and the Hoeffding bound are standard. This survives at most as a remark in a later
   lane paper. Absence of prior art was **not** established, so no "to our knowledge" wording.
3. **Structural-balance linearization note: NO-GO as proposed.** Prior work pre-empts most of
   it. The model F(X) = offdiag(X²) is Kułakowski–Gawroński–Gronek (2005) gradient triad
   dynamics, which is also Cisneros-Velarde–Friedkin–Proskurnikov–Bullo's pure-influence model.
   Cisneros-Velarde et al. classify all symmetric equilibria. They also give the manifold
   dimension, which at k = n/2 equals the packet's m² − n + 1, and they prove instability. Only
   the explicit nonzero spectrum survives; it was checked at n = 6 and 10. The extraction pass
   found one candidate that passes a cheap test: a universal spectrum at **every
   regular-two-graph (equiangular tight frame) equilibrium**. It is proposed as a card, not
   allocated.
4. **P1 cross-paper remarks.**
   - `chordal-conference-reconstruction`: an optional one-clause MSK attribution. It is best done
     in C1414's Rauschning–Slodowy pass.
   - `clebsch-passages`, `conference-cut-spectra`, `m0n-forgetful-rigidity`,
     `compositional-recovery` and all other papers: no-go from this card (reasons below).
5. **Scripts.** No packet script was promoted, because no go disposition needs one. One
   triage-grade check bundle was written fresh (`c1415_cheap_checks.*`). Replay passes.
6. **Order-26 track.** No duplication; the coordination recommendation is below. GKZ20 is NOT
   COVERED at full text, and C1414's packet cites it only through this packet's claim.

Read depth: **0 sources at full text**. Ten were read in part (MSK09, MKKS11, MMS09,
Cisneros-Velarde et al., the Vaccario et al. survey, Thibeault et al. 2025/26, TCD26, Légaré et
al., Nguyen–Zecchina–Berg, and the Brouwer Paulus web page). The C1404 audit is used as a
secondary source only. The rest were read at abstract or metadata level only. No verdict here needs a negative.
Every no-go rests on located prior work or on elementary content, not on an absence.

## 1. Literature audit

Cache keys are those of `/tmp/persistent/tavis/lit-search` (`litcache.py get <key>`). Every
fetched PDF was added to the cache. Bibliographic details come from Crossref
(`api.crossref.org/works/<doi>`, queried 2026-12-09) unless stated otherwise.

| Source | Version read · access | Depth | Sections relied on | Finding |
|---|---|---|---|---|
| **MSK09** Marvel, Strogatz, Kleinberg, *Energy Landscape of Social Balance*, PRL 103(19) 198701 (2009), DOI 10.1103/PhysRevLett.103.198701 | arXiv:0906.2893 (latest), key `arXiv:0906.2893`, sha256 `170857a9…2a377`; PRL version not read | partial | Eq. (1) energy U; jammed / strict-jammed definitions; U ≤ 0 bound; search result ("5-cycle of positive edges and all other edges negative" at n = 6; a 10-node example; about 7 in 10⁸ searches reach zero-energy jammed states); Paley construction and proof; remark that two-graph constructions (bilinear forms mod 2, projective planes) give strict jammed families approaching U = 0 | **Verified**: the order-6 and order-10 Paley signings are zero-energy jammed states; the construction is explicitly Paley, credited to Paley and related to Seidel's two-graphs |
| **MKKS11** Marvel, Kleinberg, Kleinberg, Strogatz, *Continuous-time model of structural balance*, PNAS 108(5) 1771–1776 (2011), DOI 10.1073/pnas.1013213108 | arXiv:1010.1814v1 (titled "Analysis of a continuous-time model of structural balance"), key `arXiv:1010.1814`, sha256 `b31d9cb7…11d2fb` | partial | model Ẋ = X² **with diagonal (self-appraisal) entries**; explicit solution X(t) = X(0)[I − tX(0)]⁻¹ (their eq. 4) | Verified. Packet's conference specialisation X(t) = [C + (n−1)tI]/[1 − (n−1)t²] is immediate (auditor's check: X(0)=C, C²=(n−1)I). Their model is **not** the zero-diagonal model of packet note 03 §4 |
| **MMS09** Marvel, Mirollo, Strogatz, *Identical phase oscillators with global sinusoidal coupling evolve by Möbius group action*, Chaos 19(4) 043104 (2009), DOI 10.1063/1.3247089 | arXiv:0904.1680v2, key `arXiv:0904.1680`, sha256 `334daeda…bc19` | partial | abstract; group definition (three-parameter subgroup of fractional linear maps preserving the unit disc); orientation-preserving flow map; N − 3 cross ratios as constants of motion (§V) | Verified: the group is the disc-automorphism group (orientation-preserving, ≅ PSL₂(ℝ)); this matches the packet's PSL vs PGL caveat |
| **TCD26** Thibeault, Claveau, Allard, Desrosiers, *Operator-theoretic approach to the partial integration of randomly coupled phase oscillators*, J. Phys. Complexity 7, 045013 (2026), DOI 10.1088/2632-072X/aeb0ff | arXiv:2607.02617v1, key `arXiv:2607.02617`, sha256 `ca2f8b3c…272f`; journal version not read | partial | abstract, introduction, reference [1] | Metadata in packet confirmed (journal version dated 2026-11-02). The general cross-ratio theorem is in their earlier paper (next row) |
| Thibeault, Claveau, Allard, Desrosiers, *Kuramoto meets Koopman: Constants of motion, symmetries, and network motifs* | arXiv:2504.06248v6, key `arXiv:2504.06248`, sha256 `ce68a5a7…4c9ed` | partial | Theorem 3 (cross-ratio conservation): c_abcd is a constant of motion of the Kuramoto model **iff** conditions 3.1–3.3 on outgoing interactions within {a,b,c,d}, incoming interactions from outside, and shifted frequencies hold | **Pre-empts** packet note 04 §2's "common generator ⇒ uniform coupling" red-team example; the conclusion that signed Paley coupling has no global WS reduction is an immediate corollary (auditor's inference) |
| Taga, Nakao, *Watanabe–Strogatz invariants in the Liouvillian dynamics …* | arXiv:2603.18809v1, key `arXiv:2603.18809`, sha256 `a0de0626…468d` | abstract/metadata only | title page / abstract | adjacent 2026 WS work; no claim rests on it |
| **CV21** Cisneros-Velarde, Friedkin, Proskurnikov, Bullo, *Structural Balance via Gradient Flows Over Signed Graphs*, IEEE TAC 66(7) 3169–3183 (2021), DOI 10.1109/TAC.2020.3018435 | arXiv:1909.11281v1, key `arXiv:1909.11281`, sha256 `c5794287…d2be1`; TAC version not read | partial | Def. 3.1 (pure-influence model Ẋ = X² − diag(X²) on zero-diagonal matrices); Lemma 4.1 (nSt(n,k) analytic manifold of dimension (k−1)n + 1 − k(k+1)/2); Lemma 4.2, Thm 4.4 (irreducible symmetric equilibria Z* = pVVᵀ − qI, V ∈ nSt(n,k)), Thm 4.5; Thm 5.2; Lemma 5.4 (D(Z*) ≥ 0 ⇒ unstable, trace argument) | **Pre-empts** note 03 §§4–5 except the explicit spectrum. Auditor's inference: a scaled symmetric conference matrix is the k = n/2 case of Thm 4.4 (C = s(2P₊ − I), diag P₊ = ½); dim{VVᵀ} = (k−1)n + 1 − k² = m² − n + 1 at k = m = n/2, which is the packet's manifold dimension |
| Kułakowski, Gawroński, Gronek, *The Heider balance: a continuous approach*, IJMPC 16(5) 707–716 (2005), DOI 10.1142/s012918310500742x | not fetched | metadata only (Crossref); model statement via the Vaccario et al. survey (secondary, partial) | — | Original unbounded gradient triad dynamics ẋ_ij = Σ_k x_ik x_kj on zero-diagonal symmetric matrices (survey eq. 32), i.e. F(X) = offdiag(X²) |
| Vaccario, Górski, Andres, Mariani, Hołyst, *Structural balance in complex networks: from measurement to dynamics, emergence and implications* (2026) | arXiv:2611.21963v1, key `arXiv:2611.21963`, sha256 `c59f36c9…710290` | partial | §4.2 (GTD definition), §4.2.3 (Jacobian analysis; even N admits degenerate fixed points where Σ_k x_ik x_kj vanish, giving zero Jacobian eigenvalues), §4.5.1–4.5.2 (jammed states); keyword screen "paley", "conference matri", "hadamard" | no hits for Paley / conference / Hadamard; no conference-equilibrium spectrum in the survey |
| Dykema, Strawn, *Manifold structure of spaces of spherical tight frames* | arXiv:math/0307367v2, key `arXiv:math/0307367`, sha256 `569b5d28…d7b9` | abstract/metadata only | abstract | packet's citation is apt; not needed once CV21 Lemma 4.1 is in hand |
| Légaré, Légaré, Doyon, Desrosiers, *Analytical prediction of correlations from connectivity in phase-oscillator networks* (2026) | arXiv:2612.02251v2, key `arXiv:2612.02251`, sha256 `390269ee…70bd83` | partial | abstract; introduction; §"Third-order extension and inverse reconstruction" | perturbative (weak-coupling) ensemble correlations of deterministic Kuramoto networks over random initial phases; connectivity is recovered from the **precision matrix**. Not Gibbs and not exact, but it is the closest inverse-correlation precedent and uses the same precision-matrix route that the conference identity makes exact |
| Panaggio, Ciocanel, Lazarus, Topaz, Xu, *Model reconstruction from temporal data for coupled oscillator networks* | arXiv:1905.01408v1, key `arXiv:1905.01408`, sha256 `9380316d…0d16` | abstract/metadata only | title page | trajectory-based inference; not the equilibrium setting |
| Nguyen, Zecchina, Berg, *Inverse statistical problems: from the inverse Ising problem to data science* | arXiv:1702.01522v4, key `arXiv:1702.01522`, sha256 `8c532dea…501a` | partial | keyword screen (transitiv, automorphism, gauge, frustrat: no symmetry-identifiability discussion); mean-field reconstruction passage (couplings from the inverse correlation matrix; Kappen–Rodríguez) | standard precision / mean-field inversion is the baseline that the conference identity makes exact |
| Tyagi, Marruzzo, Pagnani, Antenucci, Leuzzi, *Regularization and decimation pseudolikelihood approaches to statistical inference in XY-spin models* | arXiv:1603.05101, key `arXiv:1603.05101`, sha256 `2221d166…b16e66` | abstract/metadata only | abstract | inverse XY with arbitrary disordered couplings exists as a field; no symmetry result seen |
| **GKZ20** Gyürki, Klin, Ziv-Av, *The Paulus–Rozenfeld–Thompson Graph on 26 Vertices Revisited and Related Combinatorial Structures*, in *Isomorphisms, Symmetry and Computations in Algebraic Graph Theory*, Springer Proc. Math. Stat., pp. 73–154 (2020), DOI 10.1007/978-3-030-32808-5_4 | **could not access**: the Springer PDF returned an HTML login page; arXiv API queries (`ti:Paulus AND ti:Rozenfeld`, `au:Gyurki`, `all:"Paulus-Rozenfeld-Thompson"`, `au:Ziv_Av AND au:Klin`) found no preprint; Crossref has no abstract | metadata only | — | **NOT COVERED.** The packet's §25 claims (130 copies of T, cut-12 relations with catalogue nos. 59 and 78, automorphism orders 24 and 8) are unverified |
| Brouwer, *Paulus graphs* web page, aeb.win.tue.nl/graphs/Paulus.html | WebFetch extraction (model-summarised) | partial | statements on the 10 SRG(26,10,3,4), 4 regular two-graphs on 26 points, P26.10 group order 120 | does not state the 130 count |
| C1404 literature audit, `notes/C1404/2026-12-08-literature-audit.md` row 4 (internal) | repository | secondary only (its own sources: Brouwer–Van Maldeghem §10.9, Table 10.1; BMS 1981, at its recorded depths) | row 4 | 130 = 15600/120, "known up to a one-line derivation". GKZ20 is therefore not needed for the 130 count |
| Colbourn, Pulleyblank, *Matroid Steiner problems, the Tutte polynomial and network reliability*, JCTB 47(1) 20–31 (1989), DOI 10.1016/0095-8956(89)90062-2 | not fetched | metadata only | — | packet metadata confirmed |
| Callaway, Newman, Strogatz, Watts, *Network robustness and fragility: percolation on random graphs*, PRL 85(25) 5468–5471 (2000), DOI 10.1103/PhysRevLett.85.5468 | not fetched | metadata only | — | packet metadata confirmed |
| Taylor, *Two-graphs and doubly transitive groups*, JCTA 61, 113–122 (1992), DOI 10.1016/0097-3165(92)90056-z | not fetched | metadata only | — | the expected classification source for the thermal theorem's hypothesis class (extraction E2). Content not read |

**Citation-graph record (CV21 forward citations).** Seed DOI 10.1109/TAC.2020.3018435 (OpenAlex
W2976826026; arXiv:1909.11281). The counts disagree: OpenAlex 12
(`/works?filter=cites:W2976826026`), Crossref 9 (`is-referenced-by-count`), Semantic Scholar 12
(`/paper/arXiv:1909.11281`; the DOI lookup returned "not found", which is an indexing gap, not
an empty result). The OpenAlex set was screened on title only, with the discriminator "does the
title indicate a linearization or spectrum at conference or tight-frame equilibria". No title
did. No verdict rests on this screen, because both dispositions are no-go.

**Web searches (verbatim).**
1. `structural balance dynamics "conference matrix" equilibrium Jacobian eigenvalues X^2 - diag(X^2)`
2. `inverse XY model coupling reconstruction from phase correlations pseudolikelihood frustrated signed couplings`
3. `Ising model correlations sign equal coupling sign edge-transitive automorphism signed graph switching frustrated equilibrium`
4. `frustrated XY model "Paley" OR "conference matrix" ground states correlations oscillators`
5. `Gyürki Klin Ziv-Av "Paulus-Rozenfeld-Thompson graph on 26 vertices revisited" arXiv`

None returned a Paley or conference-matrix result in XY, Ising or structural-balance dynamics.
This search is thin and licenses no negative.

**Coverage.** MathSciNet and Google Scholar were NOT COVERED. GKZ20 full text and all published
(non-arXiv) versions were not read.

## 2. Dispositions

### 2a. Thermal correlation reconstruction (packet note 01) — NO-GO

The packet's argument is correct as far as checked. Signed pair transitivity forces
R = I + αC with α = E W / M. Positivity d(EW)/dβ = Var W gives α > 0 for β > 0. The
triage check reproduces R = I + αC exactly on the n = 6 four-phase grid at β ∈ {0.1, 0.7, 2.0}
(bundle §3).

Reasons for no-go:

1. **No new mechanism.** Invariance of the law under the symmetry group of the couplings makes
   two-point functions constant on edge orbits. This is the standard symmetry argument, and the
   packet itself rates it "too elementary" if nothing more survives (note 01 §7).
2. **Existing reconstructions are already exact here** (auditor's inference). C² = (n−1)I gives
   R⁻¹ = (I − αC)/(1 − α²(n−1)) for every finite β (α < 1/√(n−1) off the ground set). So the
   precision-matrix / naive mean-field inverse (NZB17's mean-field reconstruction; Légaré et al.'s
   precision route) returns −C up to a positive factor. The triage check confirms sign(R⁻¹)
   off-diagonal = −C at all three β. "Correlation signs recover C" is therefore a symmetry special
   case of existing inverse methods, not a new estimator.
3. The orbit maximum-likelihood certificate and the Hoeffding union bound are routine. The
   symmetry-breaking counterexample (one state weighted 6/11) shows that the hypotheses matter,
   but it is a caveat, not a result.

Surviving value: a remark for a later conference-networks paper. Its correct class is the
two-graphs whose automorphism group is transitive on unordered pairs. These are regular (two
Seidel eigenvalues), so R and R⁻¹ both lie in span{I, S}. Their classification is expected in
Taylor (1992), metadata only; this is the auditor's lead, not a read claim. No card is proposed.

### 2b. Structural-balance linearization (packet note 03 §§4–5) — NO-GO as proposed; extraction pass run

Pre-emption (§1 table):

- the model is GTD (Kułakowski et al. 2005) = CV21's pure-influence model;
- conference equilibria are the k = n/2 case of CV21 Thm 4.4;
- the local equilibrium manifold has dimension m² − n + 1 by CV21 Lemma 4.1;
- the sphere-projected flow is CV21's gradient system;
- instability is CV21 Lemma 5.4.

The Riccati special solution is MKKS11. What survives is the explicit spectrum 0^(m²+2−n),
(±√(2n))^(n−1), (±2√(n−1))^(m(m+1)/2−n), together with "kernel = tangent space" (normal
hyperbolicity). The triage check confirms the spectrum numerically at n = 6, 10. The packet's
resolvent-compression proof was read and is plausible; it was not independently re-derived.

**Adjacent-crown extraction** (per `notes/novelty-extraction-conventions.md`). Gaps inspected:
CV21's stated open problems (generic convergence; classification of asymmetric equilibria) and
the survey's §4.2.3 degenerate even-N fixed points.

| # | Candidate | Cheap test | Outcome |
|---|---|---|---|
| E1 | Universal linearization at **every regular-two-graph (ETF) equilibrium** S/‖S‖ of the projected model. A two-eigenvalue Seidel matrix satisfies S² − (ρ₁+ρ₂)S = −ρ₁ρ₂I, so it is a CV21 Thm 4.4 equilibrium with constant-modulus entries, and the compression step needs only Z∘Z = c(J − I) | Jacobian at the order-16 regular two-graph (Seidel matrix J − I − 2A of the 4×4 rook's graph, eigenvalues 3¹⁰, (−5)⁶) | **Pass.** The spectrum ×‖S‖ is 8³⁹, (−1+√33)¹⁵, 4¹ (radial), 0⁴⁵, (−1−√33)¹⁵, (−8)⁵. The kernel 45 equals CV21's dim{VVᵀ} = (k−1)n+1−k² at n = 16, k = 10. The conference cases reproduce the GTD spectrum scaled by 1/√(n(n−1)). Closed form in (n, ρ₁, ρ₂) is not yet derived |
| E2 | Thermal-inference class = pair-transitive two-graphs; R, R⁻¹ ∈ span{I, S} | algebra (two eigenvalues) + n = 6 grid check | **Pass as a remark**, not a paper (see 2a) |
| E3 | Bounded GTD (survey eq. 35, factor 1 − x²): conference sign matrices are the even-N fixed points where every Σ_k x_ik x_kj vanishes; centre-manifold stability | not tested | open, low priority |
| E4 | Slow drift on the equilibrium manifold under perturbation of the cubic energy (packet C3) | not tested | open |
| E5 | Oriented forgetful-graph deck involution (packet D1) | not tested | belongs to the `m0n-forgetful-rigidity` owner |
| E6 | Generic-convergence conjecture of CV21 | not tested | out of scope |

E1 is proposed as a card (§6). It is still elementary, so its gate is a literature check of
GTD/CV21 forward citations before any note.

### 2c. P1 cross-paper remarks

Anchors come from bounded greps of the live sources on 2026-12-09. No paper was edited.

| Paper | Disposition | Reason |
|---|---|---|
| `chordal-conference-reconstruction` | **Optional go (one clause)**, to be applied in C1414's Rauschning–Slodowy attribution pass so the paper is edited once | The order-six conference class is exactly MSK's 6-node jammed state. A one-clause precedent is generous and cheap. The general-n defect identity is **no-go**: it is a one-line extension of the existing Lemma's proof, since λ₃(t) = (n−6)/4 + σ(t)Σ_{p⊂t} m(p)/4 gives 16|A| = Σ m² + (n−6)·C(n,3). The paper's scope is order six, and Gillespie and Iranmanesh–Askari Farsangi are already cited for the general counts |
| `clebsch-passages` | **No-go** | `rem:alignment-query-count` (sections/05-conference-operator.tex) already says that order-three minors are twice the triangle signs and "return the two-graph outright". So the packet's "triangle response is the stronger invariant" is already stated. MSK adds motivation but no mathematics to a Hitchin/Clebsch paper |
| `conference-cut-spectra` | **No-go now** | The bridge cites the order-26 tangent-nullity census, which is unpublished and owned by C1403/C1404/C1414. C1414 already carries a P1 contextualisation for this paper; revisit there |
| `m0n-forgetful-rigidity` | **No-go (default)**; owner's optional text below | No mathematical consequence. WS trajectories preserve the moduli and do not move along forgetful edges. A citation would only note that M₀,ₙ(ℝ) also arises as WS invariant space |
| `compositional-recovery` | **No-go from this lane**; flag to its owner | Matroid-port reliability is classical (Colbourn–Pulleyblank 1989, metadata only). `refs.bib` has a `Colbourn1987` entry, but no `\cite` of it was found in `sections/` by bounded grep. The owner decides |
| `clebsch-rigidity`, `clebsch-factorization`, `clebsch-cubic-phase`, `continuation-graph-rigidity`, portfolio overview | **No-go** | the packet itself marks these optional; there is no mathematical link |

**Proposed text (chordal, optional).** Anchor: `papers/chordal-conference-reconstruction/
chordal_conference_reconstruction.tex`, the attribution paragraph, after the sentence ending
"and the order-six switching class is classical \cite{BMS1979}." Insert:

> It is also the zero-energy jammed state found by Marvel, Strogatz and Kleinberg in the
> discrete social-balance model \cite{MarvelStrogatzKleinberg2009}, whose positive edges form a
> five-cycle.

Bib entry: Marvel, Strogatz, Kleinberg, *Energy landscape of social balance*, Phys. Rev. Lett.
103 (2009), 198701, doi:10.1103/PhysRevLett.103.198701. Reuse the key already used in
`conference-noise-metastability` if one exists.

**Optional text (m0n, owner's call).** Anchor: `papers/m0n-forgetful-rigidity/
m0n_forgetful_rigidity.tex`, end of `\paragraph{Real projective consistency.}`:

> The same real moduli occur as constants of motion in Watanabe–Strogatz theory: identical phase
> oscillators under a common sinusoidal drive evolve by Möbius maps of the unit disc, which
> preserve all cross-ratios \cite{MarvelMirolloStrogatz2009}. That group is orientation-preserving,
> isomorphic to $\mathrm{PSL}_2(\R)$, so the oscillator invariants retain a cyclic orientation that
> $M_{0,n}(\R)$ forgets.

Bib entry: Marvel, Mirollo, Strogatz, Chaos 19 (2009), 043104, doi:10.1063/1.3247089.

Neither text makes a novelty claim, so no claim–proof–novelty ledger row is needed.

## 3. Evidence bundle (triage-grade)

- Script: `notes/C1415/c1415_cheap_checks.py` (5697 bytes, sha256 `553c61df…82966c`), written
  fresh; no packet code imported.
- Output: `notes/C1415/c1415_cheap_checks.json` (1825 bytes, sha256 `cddccca3…6cf28`).
  Manifest: `c1415_cheap_checks.sha256`.
- Replay (cwd `notes/C1415`):
  `OMP_NUM_THREADS=4 nix shell --impure --expr 'with import <nixpkgs> {}; python3.withPackages (p: [p.numpy])' --command python3 -I c1415_cheap_checks.py --check c1415_cheap_checks.json`
  prints `OK`. Python 3.13.18, NumPy 2.4.4, Nix 2.34.9. The script is deterministic and uses no
  randomness.
- **What it certifies.** These are floating-point checks only, eigenvalues rounded to 6 decimals.
  They cover the packet's conference spectrum at n = 6, 10; R = I + αC and the sign of R⁻¹ on the
  exact 4⁵-configuration grid at n = 6, β ∈ {0.1, 0.7, 2.0}; and the E1 spectra at n = 6, 10, 16.
- **What it does not certify.** No exact or interval arithmetic. The E1 closed form is not
  derived. Nothing beyond n = 16. It is not a paper-facing certificate.
- **Independent cross-checks.** At n = 6, 10 the GTD Jacobian matches an analytic formula (the
  packet's proposition). Two separately coded Jacobians (GTD, projected) agree after scaling by
  1/√(n(n−1)) on the nonzero spectrum. The n = 16 kernel matches CV21's dimension formula.
- **Tool choice.** Native Ergodis was not used. This is a few small dense symmetric
  eigenproblems with no finite-field or certificate kernel involved; NumPy via nix is the minimal
  tool. A promoted (go) version would need exact arithmetic (an annihilating polynomial plus
  trace moments, as in the packet's `audit.py`), and Ergodis should be tried first.
- Packet scripts (`audit.py`, `equilibrium.py`, `orbits.py`, `rigid_graph.py`) were read
  (`audit.py`) or skimmed for I/O only. None was promoted or run.

## 4. Order-26 Paley oscillator geometry — coordination (no work done here)

- **Ownership.** C1414 (started) owns reciprocal/rank-strata geometry at n = 26. C1404 (started)
  owns stratified noise selection, the order-26 test and Conjecture U. C1403 (todo) has nearly the
  same scope as C1404 (130 states, stratum test, Conjecture U). Recommend that Tavis merge or
  cancel C1403 into C1404.
- **Hand-over.** Packet note 02 and `audit.py`/`orbits.py`/`rigid_graph.py` should go to C1414 as
  untrusted inputs: the tangent-nullity census by smaller cut 6/8/10/12/12 with nullities
  7/5/3/1/4 and counts 845/1300/2340/1950/1950; the bipartite vs nonbipartite cubic split at
  cut 12; the 130-vertex degree-30 graph with the stated six-value spectrum.
- **Agreement of independent counts.** Three independent sources give 1950 locally
  one-dimensional branches: the packet's nullity-1 pairs, C1403's "1950 isolated arcs k = 11"
  and C1414's "1,950 one-dimensional tori". C1414 should record the identification explicitly.
- **Known material.** The ridge decomposition of E₊ in packet note 02 §1 is known (Goryainov–Lin,
  per C1404 audit row 2, secondary). The 130 count is known (C1404 audit row 4). Neither is a
  novelty item.
- **Provenance defect.** C1414's packet (`MATH_FIRST_LITERATURE.md` line 49) says "the earlier
  Strogatz audit already established" the GKZ20 orbital facts. That audit is this packet, and its
  GKZ20 claims are **unverified** (§1, NOT COVERED). Whoever writes the order-26 paper needs
  GKZ20 §25 at full text, most likely through institutional access (Tavis), before citing
  catalogue numbers or orbital claims.

## 5. Mystery ledger

| # | Item | Status after the closing extra-value and blind-spot pass |
|---|---|---|
| M1 | Order-16 regular-two-graph spectrum contains −1 ± √33 | **open.** The closed form in (n, ρ₁, ρ₂) is not derived. Owning successor: proposed card P-A |
| M2 | CV21 citing counts: Crossref 9 vs OpenAlex 12 vs Semantic Scholar 12, and S2 does not resolve the DOI | **settled as an indexing difference**; no verdict depends on it |
| M3 | GKZ20 §25 claims (catalogue nos. 59, 78; automorphism orders 24, 8) | **open.** Evidence gap: full text. Owner: C1414 / the order-26 paper. Circular provenance flagged (§4) |
| M4 | Three independent derivations agree on 1950 rigid branches at n = 26 | **settled as agreement**; formal identification left to C1414 |
| M5 | Is the order-16 regular two-graph pair-transitive, so that the thermal identity applies beyond Paley? | **open**, cheap: compute the two-graph automorphism group. Folded into P-A's literature step via Taylor 1992 |
| M6 | MSK's search found only two zero-energy examples (orders 6 and 10), with probability about 7·10⁻⁸ at n = 10 | **no mystery**: both are Paley; the rarity is MSK's own observation (Antal et al. scaling) |

The extra-value pass also settled the following: the defect identity generalises by a one-line
change to the chordal Lemma (§2c), and the thermal theorem's natural class is two-graph
pair-transitivity rather than Paley (§2a).

## 6. Proposed cards (not allocated)

- **P-A (conference-networks).** *Universal linearization of structural-balance gradient flows
  at regular-two-graph equilibria.*
  - Derive the closed-form spectrum of the projected pure-influence / GTD Jacobian at S/‖S‖ for
    every two-eigenvalue Seidel matrix, as a function of (n, ρ₁, ρ₂).
  - Prove that the kernel is the tangent space of CV21's nSt equilibrium manifold (normal
    hyperbolicity).
  - Run a forward-citation audit of Kułakowski et al. 2005 and CV21 (three services), and check
    Taylor 1992 for pair-transitive two-graphs (M5).
  - Gate: an exact bundle (annihilating polynomial plus trace moments, at n = 6, 10, 16, 28, 36)
    plus the audit; then decide remark vs short note.
  - Origin: C1415 extraction E1.
- No card is proposed for the thermal note, the WS moduli, or functional percolation.

## 7. Surfaces checklist

No verdict in any ledger changed. Surfaces that may repeat packet claims and should not quote
them:

- C1414's `MATH_FIRST_LITERATURE.md` (GKZ20 provenance, flagged);
- any future order-26 manuscript;
- the public portfolio overview (the packet suggests a sentence; not recommended until a paper
  carries the link).
