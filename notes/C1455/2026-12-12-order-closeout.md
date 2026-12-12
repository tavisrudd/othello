# C1455 · Order, recurrence degree and the projective certificate

12 December 2026 · Private results and review record, cubic-threefolds. No public release, DOI or priority clearance.

## Read first

1. `sunset/sunset-order.pdf` (63e1d1a7a), ten pages. The proof of the projective order formula, including the minimum coefficient degree for a polynomial recurrence at unrestricted width. For $n\ge2$ positive lengths and multiplicities $n_j$, put $B(z)=\prod(1+\cdots+z^{n_j})$. The answer is
\[
 B(1)-[z^{\lfloor n/2\rfloor}]B-[z^{\lfloor(n-1)/2\rfloor}]B .
\]
For distinct masses this is the order conjectured by Lairez and Vanhove, arXiv:2209.10962v2, (4.6). The formula for all multiplicities and proof of minimality at special positive inputs are the principal targets. Additional signed-sum collisions never lower that order. A single period cannot directly certify projective exactness. Sections 5 and 6 supply the geometric passage.
2. `sunset/sunset-guide.pdf` (ea6b92c0e), cover and seven plates. Follow one four-edge example through the two rank losses and back from the cycle to a primitive. The figures are deterministic TeX constructions and schematic maps, with theorems identified where needed. This private guide has no public repository target.
3. `2026-12-12-radial-order.md` §§4–5 and `2026-12-12-radial-zero-infinity.md` give the finite and infinite local Jordan partitions using C1450 and C1454. `2026-12-12-projective-certificate.md` is the detailed geometric proof record and identifies the sources. These local tables are separate from the ten-page proof.
4. `2026-12-12-three-step-frontier.md` (13500179e). Exact simultaneous width and degree inequalities at three steps. For distinct lengths with no zero signed sum the minimal pairs are $(4,4),(5,3),(6,2)$. The two separate optima cannot generally be attained together.

## Validation

Rebuild locally from Othello with `nix develop ./papers/skewness-distribution#manuscript-pdf --command make -C notes/C1455/sunset -B check` or use the matching TeX Live and Poppler store paths on PATH. Only the private directory is a make target. Both PDFs were rebuilt with identical hashes, using the latter route.

| PDF | SHA-256 |
|---|---|
| `sunset-order.pdf` | `5a49c2d23ef00873d52304b86c7718b250260d13bc33586578a94de820747c02` |
| `sunset-guide.pdf` | `eb545eebd845c8e9b04109a1c3e090d977fc8c5efea7ec06992913a167bf92ca` |

Two fresh independent journal-style reads of e726b138d, in geometry and holonomic analysis, recommended minor revision. The responses at 63e1d1a7a make the Volterra bounds, logarithmic jump, auxiliary coordinates, remaining chart recursion and relative comparison explicit. The earlier component reviews included the boundary argument and the regular summand in stationary phase. A separate cold guide review recommended minor revision. Applied at ea6b92c0e, including the role of principal parts, the distinction between the second rank count and an explicit coordinate identification, and the generic-fibre comparison. Checked rendered plates in colour and grey and revisited changed content. A fresh reader of 4ee494165 verified the three-step local cancellations and fourth-order construction, with precision edits at 13500179e. All are internal reviews. Claims are analytical and proved by hand.

## Mystery ledger · ej + tt

* **Settled.** Why can a new balanced sum lower width but leave degree fixed? The width counts nonzero frequencies with occupation multiplicity. Two Laplace steps count levels in the nilpotent at the lower endpoint. Conjugating the one-loop logarithm detects individual mass changes even at a collision.
* **Settled.** Could the torus see too little of the projective complement? Ambient classes vanish on restriction to the original complement and the residue line lies in a simple summand. This turns one nonzero period into a faithful test. The primitive is regular on the original open set.
* **Settled at three steps.** Why can't one simultaneously optimize width and degree? The apparent points impose independent interpolation conditions on the next Euler multiplier. Positivity rules out their only potential coincidence. In higher rank one needs an analogous rank argument for the principal-part constraints. No general Pareto theorem is claimed.
* **Open boundary.** A Jordan class determines neither the apparent factors of a minimal scalar operator nor all the multiplicities in its leading polynomial. The plate and proof claim (4.6), with the separate notes giving information on the locus in (4.7)–(4.8). No claimed solution of every interpretation of that wording. The claim concerns closed periods, with no assertion about the uncut integral's boundary term.
* **Follow-through.** C1456 treats global monodromy, the semistable Hodge profile and the integral longest block. C1457 treats mass translates and the mirror pairing. C1458 treats arithmeticity of the momentum group.
* **Credit.** Read the dated Lairez and Vanhove reading notes and the banana, radial-degree and geometry audits in this directory. Full preprint reads of Lairez–Vanhove v2 and Vanhove v2 supplement targeted comparisons. The exact series, generic order proposal, graded counts and several geometric ingredients have clear predecessors. The comparisons are bounded. There is no claim of an exhaustive priority search.
