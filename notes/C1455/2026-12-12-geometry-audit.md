# C1455 · Geometry comparison for the projective certificate

**12 December 2026 · Private · 8 works, 0 full text, 8 partial** (9 PDF versions).
This is a bounded comparison with §§2–5 of 2026-12-12-projective-certificate.md.
No priority verdict, citation closure or independent proof review.

**Closest matches.** Hulek and Verrill already give the exact four-loop chart
and a projective small resolution for nonzero parameters off the torus
discriminant [1]. Kotlewski gives the arbitrary-dimensional family, its
birational complete intersection and signed discriminant [3]. The all-loop
banana literature explicitly discusses smooth resolutions and the
holomorphic residue [4,5]. For the certificate, keep the boundary calculation
and the argument taking one period back to a regular primitive. The reason
for each is specified below.

## Geometry

Write n for the number of masses, ℓ = n−1 for loops and d = n−2 for
hypersurface dimension. The following identifications and limits are my
comparison. The source statements refer only to the passages specified.
All external texts were read in shared litcache PDF extractions. Each
identifier below is the cache key, followed by the PDF SHA-256.

### 1. Klaus Hulek and Helena Verrill, On modularity of rigid and nonrigid Calabi-Yau varieties associated to the root lattice A₄

**partial** · preprint v5 · §2.2 opening, §3.2 (10)–(11), Remark 3.3,
Lemma 3.7, §§3.2.2–3 around Lemmas 3.9–10 and Proposition 3.11,
§3.2.5 Definitions 3.15, 3.18, Lemma 3.16 with parts of its proof,
Remark 3.17 and Proposition 3.19.

`arXiv:math/0304169` · SHA-256
`878b9e839117a271039e890a736ca209e4182a85ab8e7eda16488f6dc76245f0`


Take n = 5, Xᵢ = 1/xᵢ, aᵢ = mᵢ² and a₆ = s. Their (10) is the
torus equation. Their 120 Weyl chambers give the type A₄ permutohedral
charts. Successive Xᵢ/Xᵢ₊₁ are exactly the certificate's tᵢ. Thus (11)
is literally AB = sP. The torus criterion (13) uses squares of the five
coordinates and the square of their sum. Over ℂ this excludes the signed
squares for a smooth torus fiber. Their boundary still has 30 nodes.
Definition 3.18 blows up ten surfaces, giving a small projective
resolution of those nodes. Proposition 3.19 applies off the indicated torus locus with
the nonvanishing convention of Remark 3.3. Equality of masses is allowed.

The local center (19) is y = a₁ + a₂x = 0 after relabeling, hence
(y,A) in (11). This is the certificate's choice of a component at that
boundary divisor. It identifies a local operation. The paper blows up
surfaces on the threefold. I have not identified its global resolution
with every ordering of the ambient blowups in §3.

### 2. Philip Candelas, Xenia de la Ossa, Pyry Kuusela and Joseph McGovern, Mirror Symmetry for Five-Parameter Hulek-Verrill Manifolds

**partial** · preprint v3 · §2 around (2.1)–(2.2), §2.2 opening construction,
§2.3 pp. 19–20 on the polytopes.

`arXiv:2111.02440` · SHA-256
`db69cace3e8cce40529a6873b7979a4dd0ef0c6253161adf7758207ac8ddc9fc`


They describe the 30 singularities and smooth family of small resolutions
off the discriminant. Their (2.2) uses six homogeneous coordinates with
sum zero and weighted reciprocal sum zero. On the torus this introduces
one auxiliary coordinate. The two opposite simplices in dimension five
give the toric complete intersection. Distinguish this ambient dimension
from the four-dimensional fan of [1].

### 3. Sören Kotlewski, Flux Compactifications and Feynman Integrals – Calabi-Yau Geometries in Physics

**partial** · Mainz dissertation dated 19 July 2024 · §5.5.1 pp. 98–100
through (5.142), including notes 85–88, §6 p. 139 crossing to p. 140
on banana periods and bibliography [142], [180].

`10.25358/openscience-10735` · SHA-256
`15703ff59f2615bf19f926b8ea9209ad5c0b138c4a5534301f41e703535f3661`


His n is our d. In (5.136) use Xᵢ = 1/xᵢ and zⁱ = mᵢ²/s. Equations
(5.134)–(5.135) give the polytope and opposite simplices. In
(5.139)–(5.140), eliminate y = −ΣXᵢ from Σzⁱ/Xᵢ + 1/y = 0 to recover
(5.136). The author calls this the resolved model. The Jacobian test
(5.141) and product (5.142) give precisely the nonzero signed squares
on this slice. The parameters are independent before restriction.
Use p. 139 for the loop count ℓ−1 in dimension. The introductory
n+1 on p. 98 conflicts with that count and with (5.136).

The equations as displayed use invertible coordinates. A check there
does not inspect all strata of a projective closure or track the form
under a map to the original projective space. I would cite this as an
all-dimensional birational construction and discriminant computation.
I would not use the broad statement on birational invariance of rational
cohomology on p. 99 to justify restriction in §5.

### 4. Albrecht Klemm, Christoph Nega and Reza Safari, The ℓ-loop banana amplitude from GKZ systems and relative Calabi-Yau periods

**partial** · published JHEP04(2020)088 · §2.2 opening, §2.2.1 around
(2.9) and triangulations near (2.16), §2.2.2 around (2.19)–(2.20)
and the subsequent discussion of maximal unipotent monodromy.

`10.1007/jhep04(2020)088` · SHA-256
`551dea9aa957a0c88e703df687e37e24beb8fba47fb16227567c876c9f14ea8c`

Same work, preprint v2, **partial** · §§2.2–2.2.1 opening and (2.5)–(2.9).

`arXiv:1912.06201` · SHA-256
`d45ebe5f464d30d9299e9089050411cd4321c5fc50d507f62174a9e75a288388`


They explicitly describe a smooth Calabi–Yau resolution in the toric
construction. The vertices in (2.6) are the Aℓ roots written with one
coordinate suppressed. Equations (2.7)–(2.8) give the dual. Equation
(2.9) uses general coefficients with the physical parameters embedded
in them. The authors discuss triangulation dependence and give the
residue, closed periods and maximal cut. Their normalization in (2.19)
includes a₀. Compare periods only after accounting for this parameter
factor, which matters for equality of monic operators.

### 5. Kilian Bönisch, Fabian Fischbach, Albrecht Klemm, Christoph Nega and Reza Safari, Analytic Structure of all Loop Banana Amplitudes

**partial** · preprint v3 · §2 around (2.4)–(2.5) through the discussion
of the physical slice immediately following the residue description.

`arXiv:2008.10574` · SHA-256
`30aa3560e698a1c2464648af0e39590356d3a4147613f4cb56b8c3fb215f4379`


They use a smooth toric family, give its holomorphic form by residue
and discuss reduction from the larger GKZ parameter space to ℓ+1 physical
parameters. For §3 the exact issue with importing generic smoothness
is visible in [1]. Even general physical parameters at ℓ = 4 leave 30
boundary nodes on that Weyl model. This observation is specific to
that model and does not contradict existence of smooth resolutions.
One needs to specify the further modification or another smooth model
and compare forms. The certificate checks this directly for fixed masses
by following the Jacobian and pole through the ambient centers.

## Periods and minimality

### 6. Michael Bogner, Algebraic characterization of differential operators of Calabi-Yau type

**partial** · preprint v1 · §2 setup, Definition 2.1 and the immediately
following hypotheses.

`arXiv:1304.5434` · SHA-256
`a0623235c17f55b56b402dab018289b50e4b7ce812e4b3448b537355c41a32cb`


The minimal connection relation of a section defines its Picard–Fuchs
operator. Definition 2.1 specializes to the rank-one top filtration.
Irreducibility of the variation generated by the section and derivatives
is a restriction imposed immediately afterwards. This is useful terminology
but supplies no automatic irreducibility test for a mass specialization.

### 7. Pierre Deligne, Théorie de Hodge II

**partial** · published IHÉS 40 (1971) · §4.2 statements (4.2.5),
(4.2.6) with note, (4.2.8)(i)–(ii) and proof on the commutant and
isotypic summands, opening of (4.2.9).

`10.1007/BF02684692` · SHA-256
`748edefb44fded8af67869abfed87062d66977d25b5d12f7d014f1810a063c3f`


For smooth proper cohomology (4.2.5) gives applicability, (4.2.6)
semisimplicity, and (4.2.8) the Hodge structure on flat endomorphisms,
compatibility with evaluation and composition and type (0,0) of the
center. In the certificate the graded matrix argument further splits
multiplicities by degree-zero primitive projectors. Central projectors
alone would select an isotypic summand. The one-dimensional top piece
selects one simple summand after the finer splitting. This is my reading
of the deduction in §4, not an attribution of the sunset application to
Deligne.

### 8. Pierre Vanhove, The multiloop sunset to all orders

**partial** · preprint v2, 15 July 2026 · abstract opening, end of
introduction and §3.1 (30)–(33).

`arXiv:2603.03183` · SHA-256
`c0d096179ad2dfe8d82cf7d44290a033ad16c8538eb8fa63900d73b974b8915b`


The abstract covers arbitrary mass configurations. Section 3.1 states
the inhomogeneous sunset equation for generic masses and gives the
order in (32), matching the distinct-mass expression with L = n−1.
This passage concerns the amplitude with source term. It should not
be used to infer that a homogeneous operator for one cut has a primitive
regular on the whole projective complement.

## Mystery ledger · ej + tt

* **Settled locally.** The four-loop match extends to the choice of
  blowup ideal, by (11) and (19) of [1]. The extra coordinate in [2,3]
  can be eliminated on the torus. Neither comparison requires equal masses.
* **Settled distinction.** One holomorphic local solution near a maximal
  unipotent point [4] and one holomorphic top-form line [4,6] are
  different inputs. For §5 the operative test is a nonzero functional
  on the simple image of [7]'s Hodge-theoretic setup after the certificate's
  restriction argument. Its continuations span the dual there. This
  explains why one period suffices without simplicity of all cohomology.
* **Evidence limit.** To substitute a birational model from [3–5] for
  §§3–5 would require boundary smoothness on the chosen mass slice,
  extension of the residue without exceptional poles, and a comparison
  killing ambient classes on the original open. The passages checked
  do not supply that chain together. No further geometric coincidence
  needs explaining for this comparison. No claim about unexamined texts.

## Search and access record

12 December 2026, web.run. W denotes search_query, L literature_search_query,
short responses. Counts are displayed title/URL rows, including duplicates
and snippet headings, capped at ten for the first three W queries, five
for subsequent W and six for L. 127 W and 24 L rows. Zero means the
service explicitly returned empty results. I selected by titles and
selected snippets for massive graph geometry, explicit resolutions,
all-dimensional analogues and top-form minimality. The local cache
supplemented discovery via title and passage screening. Three additional
cached candidates screened by heading or keyword hits for geometry and
irreducibility were not used as evidence. Citation graphs, MathSciNet, zbMATH and Google Scholar were not covered. Stop at eight
compared works. No selected work remained inaccessible.

PDFs were checked with litcache get before download. For [4] the initial
arXiv transfer stopped at 1 MiB. The complete www.arxiv.org copy matched
that prefix and replaced the incomplete cache entry. The published copy
and [3] came via INSPIRE. Hashes refer to complete PDFs. Only [4] was
compared across versions, locally at the resolution discussion.

~~~text
W 10  banana Feynman hypersurface resolution arbitrary masses Calabi Yau 2026 arxiv
W 10  sunset graph crepant resolution permutohedral banana toric geometry arxiv
W 10  Calabi Yau period minimal Picard Fuchs irreducible local system holomorphic form Deligne
W 5  "banana" "resolution" Calabi-Yau all loop site:arxiv.org banana motives desingularization
W 5  "sunset" "resolution" site:arxiv.org hypersurfaces Picard Fuchs all loop 2026
W 5  site:arxiv.org toric root lattice A4 Calabi Yau Hulek Verrill resolution general dimension
W 5  site:arxiv.org Bogner Calabi-Yau operators irreducible Deligne holomorphic period
W 5  "Hulek-Verrill" higher dimensions resolution Calabi Yau 2026 arxiv
W 5  "banana integrals" "resolution" Calabi-Yau 2026 arbitrary loop Hulek Verrill geometry
W 5  "sunset" "motives" all loops singularities banana graphs Bloch Kerr Vanhove resolution higher dimensions
W 5  "banana" "permutohedral" Calabi Yau Feynman 2026
W 0  "banana" "desingularization" Feynman hypersurface 2026 all loops resolutions site:arxiv.org
W 1  "banana" "Calabi-Yau" 2026 all-loop resolution higher dimensional Feynman hypersurface site:arxiv.org after:2026-01-01
W 0  "Hulek-Verrill" "resolution" higher-dimensional varieties all dimensions site:arxiv.org after:2025-01-01
W 5  "banana" "crepant resolution" Feynman graph Calabi-Yau all loops singularities
W 5  "irreducible" "Deligne" "Calabi-Yau operators" Picard Fuchs minimal factor period
W 2  "irreducible" "Deligne" "Picard-Fuchs" Calabi-Yau subvariation holomorphic form rank one site:arxiv.org
W 5  "resolution" "banana" Feynman integrals Calabi-Yau arxiv 2026 sunrise diagram motives banana varieties arbitrary loop order Pichon
W 4  "sunrise" "crepant" banana Calabi-Yau Feynman hypersurfaces resolution 2026
W 5  "banana graphs" resolution singularities hypersurfaces massive sunset graph motives 2026 Calabi-Yau
W 5  "Hulek-Verrill" "n-folds" higher dimension Calabi-Yau smooth resolutions
W 5  "Flux Compactifications and" Hulek Verrill thesis Mainz doi
W 5  "resolved Hulek-Verrill" resolution n-folds arxiv
W 0  "Hulek-Verrill n-folds" resolution site:arxiv.org
W 5  "Hulek-Verrill" "resolution" banana 2026 Calabi Yau Feynman arbitrary dimensions
W 5  "banana" "Hulek-Verrill" all loop geometry 2026 unequal masses
W 5  "sunset" graph "resolution of singularities" Feynman integral 2025 2026 all loops
L 6  banana graph hypersurface crepant resolution Calabi-Yau arbitrary masses
L 6  Hulek Verrill varieties desingularization arbitrary dimension toric root lattices A
L 6  banana Feynman graph smooth resolution blowups sunset hypersurface 2026
L 6  irreducibility Picard-Fuchs operator Deligne Calabi Yau top holomorphic form
~~~
