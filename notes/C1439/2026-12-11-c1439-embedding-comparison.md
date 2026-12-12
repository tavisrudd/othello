# C1439 · Literature comparison for the unmarked nodal theorem

11 December 2026 · **Full-text count in this comparison is zero.** Section-level checks, metadata and the earlier audited records below. No priority verdict. The two proof reports are `2026-12-11-c1439-nodal-reconstruction.md` and `2026-12-11-c1439-unmarked-embedding.md`.

## Recommended scope

Lead a complex algebraic geometry paper with the open immersion of the nodal cubic moduli space into the reduced second Voronoi closure of the intermediate-Jacobian locus. Present a single normalized theta gradient as the local defining system upstairs. Include the one-ray recognition of the characteristic, stabilizers modulo sign and contraction to stable curve Torelli. Keep the explicit ten-node chart as an example with integral coordinates. The order-five modular, five-adic and cycle arguments have independent inputs and should have separate claim ledgers. The seven-direction test is a distinct application of restricted infinitesimal variation.

The question for priority is whether the **whole reduced germ of the intermediate-Jacobian closure**, at an arbitrary cubic with only ordinary nodes, is identified with its unmarked cubic deformation quotient. Separate that from extending a map to a resolution, determining a generic boundary fiber, or proving Torelli for a different period domain.

## Evidence by claim

1. **Extension and boundary divisors.** [Casalaina-Martin–Grushevsky–Hulek–Laza](https://doi.org/10.1112/plms.12375) (CGHL) give the wonderful-model extension and matroidal image. Their Theorem 0.4, not just the rank-two classification, is essential here. It restricts the divisorial images on the toroidal boundary to A and B. Their Theorem 6.4 gives the one-node case with extension data. The deduction that the B closure misses all nodal periods uses the full stable Torelli fiber after choosing a ray. The step from generic A to all branches also uses properness and continuity of pointed cubic reconstruction. Partial, preprint v2 §§5–7 and introduction as specified in the unmarked report, cache `arXiv:1510.08891` SHA-256 `d5b3c69094eee70d5486542952f394308e3aa4bdbc5762a85588ebae4b2d7753`. Published passages checked separately at partial depth in the original C1439 referee review. Collino–Murre is secondary only via CGHL §6.1.
2. **Earlier question and theta equations.** [Casalaina-Martin–Laza](https://arxiv.org/abs/0710.5329v2), partial via browser PDF, Remark 5.7, explicitly discuss the toroidal question and obstacles to a Prym extension. The previous `2026-12-11-c1439-referee-and-prior-art-review.md` records the partial checks on Grushevsky–Hulek (arXiv:1103.1857v2 and 1103.1858v2, selected boundary passages, browser) and Grushevsky–Salvati Manni (arXiv:2307.05238v2, introduction, Theorem 5 and §5 proof, SHA-256 `07c4aa2ae8865a8468629444ec8f7539fb1f46cb1bd53a44809c69aa1c17dad6`). Credit the gradient method and distinguish the other components of a theta-gradient locus. The argument here uses an ordinary node to recognize a specific characteristic and rules out additional branches by geometry of A and B.
3. **Stable curves and automorphisms.** [Caporaso–Viviani](https://arxiv.org/abs/0904.4039v4), partial introduction and §5.1 including Example 5.1.4 and Theorem 5.1.5(2), cache `arXiv:0904.4039v4` SHA-256 `c98acd3ae2af9ef63b51eddb4b72c5184b6eaf1c045fdfe132c8c7a894478de2`, supply the singleton-fiber theorem. [Abreu–Pacini–Pagani](https://arxiv.org/abs/2609.17502v1), partial Theorem 7.28 and the end of its proof, cache `arXiv:2609.17502v1` SHA-256 `4a894d134ed9a365332497873ace8073615ad099e54bea35c0ff5651e22d25ff`, identify the stable semiabelic pair automorphisms of a 3-edge-connected nonhyperelliptic curve. The five-dimensional toroidal stabilizer calculation here is direct. It does not require comparing automorphism groups across an Alexeev normalization.
4. **Adjacent work.** See the marked report §7 for the partial versioned checks and hashes of the ball-quotient theorem of Allcock–Carlson–Toledo, the pointed six-node result of Hassett–Tschinkel and the integral Segre configuration of Engel–de Gaay Fortman–Schreieder. The ball period uses a cyclic fourfold. The six-node result starts with a curve. The integral configuration is an input to the frame argument.
5. **Theses.** [Frinak](https://math.colorado.edu/~casa/teaching/mentoring/frinakthesis.pdf), partial, university PDF via browser, §13.1 in the earlier review plus the introduction and the compactified Jacobian description on PDF p. 137 here. [Havasi, *Geometric realization of strata in the boundary of the intermediate Jacobian locus*](https://www.colorado.edu/math/graduate-program/cu-boulder-mathematics-theses), 2016, metadata only here. The listing links to an institutional ProQuest proxy. Full coverage of Havasi is the main unresolved source gap. No inference from that missing text.

## Bounded searches

On December 11 the following exact requests used the title and abstract fields when present. For CGHL the API totals were OpenAlex 21 on the work record but 20 in the citing list (all 20 returned, 16 abstracts), Crossref 6 and Semantic Scholar 17 (all 17 returned with terminal pagination, 14 abstracts). The three seed lookups returned the correct title. These were successful responses. A refusal or missing record was never counted as zero.

```text
https://api.openalex.org/works/W1918161788
https://api.openalex.org/works?filter=cites:W1918161788&per_page=100
https://api.crossref.org/works/10.1112/plms.12375
https://api.semanticscholar.org/graph/v1/paper/DOI:10.1112/plms.12375?fields=title,externalIds,citationCount
https://api.semanticscholar.org/graph/v1/paper/DOI:10.1112/plms.12375/citations?limit=100&fields=title,abstract,externalIds
(?i)torelli|cubic threefold|nodal cubic|intermediate jacobian|tor[o]idal|semiabelic|semi-abelic|theta gradient|voronoi
```

The pattern selected 12 OpenAlex and 13 Semantic Scholar entries, 17 different title strings (including typography variants). The second screen sought an assertion of reconstruction or local isomorphism at nodal cubic periods. The boundary dissertations above merit particular attention. OpenAlex's one-record count discrepancy remains. No exhaustive forward-citation conclusion follows.

zbMATH Open `https://api.zbmath.org/v1/document/_search`, `results_per_page=50`, title screen for the same question. The respective `search_string` values `ti:"cubic threefolds" & (ti:torelli | ti:jacobians)` and `ti:"cubic threefold" & ti:jacobian` returned all 10 and 6 of the stated totals. The results include CGHL, theta-locus class calculations, the one-node theorem and symmetry-restricted cases.

Ranked web discovery below used titles and snippets. The first two returned rows per query were checked directly (only one for the Frinak query). Across all nine responses the 94 returned blocks including duplicates were also filtered on their text by the conjunction of `/cubic threefold|cubiques à trois/i` and `/torelli|injectivi|nodal|singularities|intermediate jacobian|tor(o|oi)dal/i`. The 51 hits gave 37 distinct truncated 68-character heading strings, inspected for relevant period and degenerations results. This is a sample, with no stable total for the web index.

```text
"cubic threefolds" "Voronoi" period map local embedding nodal "Torelli" 2026
Torelli "nodal cubic threefolds" "intermediate Jacobian" toroidal isomorphism embedding stabilizer arxiv
"Geometric Realization of Strata in the Boundary" intermediate jacobian Havasi pdf degree map injectivity
"Frinak" theta cubic threefold "Torelli" degenerations Prym dissertation "nodes"
"intermediate Jacobian" "nodal cubic threefolds" 2026 toroidal "injectivity" -fourfold
"Torelli" "nodal cubic" site:hexagonmath.org
"cubic threefold" "extended period map" "nodal" intermediate jacobians rank injective extension
"nodal cubic threefolds" Torelli "semiabelic" OR "semi-abelic" period map
"Geometric Realization of Strata" Havasi site:scholar.colorado.edu OR site:proquest.com OR site:colorado.edu
```

Additional discovery only, arXiv literature search `"nodal cubic threefolds" toroidal Torelli compactification intermediate Jacobian theta gradient injectivity` led to CGHL. Hexagon direct `/search?q=` requests for `cubic threefold`, `Torelli` and `intermediate Jacobian` returned HTTP 403. Native Hexagon, MathSciNet and Google Scholar are **not covered**. No claim rests on an absence of results in those services.

## Mystery ledger

The distinction that survived the comparison is whole-germ control after forgetting the marking. Two independent cold mathematical reads recommended minor revision, one expressly conditional on the marked report. Their suggestions led to the local multiplication-by-two argument and the distinction between projective and symplectic actions on the contracted ray. The latter compatibility proof was added after review. The remaining question is the scope of the inaccessible thesis and any comparable prior result. A third independent referee considered the combined chain through the stabilizer theorem, including the new compatibility proof, and recommended minor revision. The reports now specify the period convention and the local toroidal quotient reference. The final two corollaries in §§8–9 should be checked with the next manuscript read. The source gap remains.
