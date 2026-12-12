# Older results worth recovering for the deposit sprint

12 December 2026 · Private portfolio review · pre-11 December results

**Keep A and B moving.** If a proof in the new batch stalls, the best older independent candidate is the order-ten pencil theorem. The cheapest substantive extension of a current preprint appears to be the fixed-test upper bound in C880. Prepare these only after Tavis chooses their public scope. Neither research card authorizes a manuscript edit.

The baseline was the 8 December refresh at `dc8fdef39`, with results through 7 December. Its current path is `notes/work-summary-results-snapshot.md`. Compared the full list of 45 entries in `papers/summary/ABSTRACTS.md` with the catalogue, `THREADS.md`, verification guide, live card summaries and selected research and manuscript passages. The repository count differs from the entry count because companions can share a repository. Sol and Terra screened separate lane groups. This is a shortlist, not an external priority search or a fresh proof review of the portfolio.

## 1. Three candidates

**C1015 · relconic · finite and incidence geometers.** Ten projective lines, no three concurrent, have 45 pairwise intersections. Suppose a one-factorization of the complete graph on the ten lines groups these points into nine matchings of five, each matching collinear. The claim is that the nine lines joining those sets are concurrent over every field. This would take the matching-design question in `arcs_complete_outside_conic` from combinatorial incidence to a forced global geometry. The source is `notes/2026-08-30-c1015-match9-global-obstruction.md`, especially “Universal order-ten pencil theorem” and its rooted exceptional-case argument. Have a fresh reader verify the Hamilton-pair reduction and the three Hesse lines without the 396-class census. Credit the prior field restriction in the regular case separately. The odd nine-point completion requires a further balance condition. Exclude it from the unconditional claim. This is a candidate for a short independent note, subject to the broader priority check in the source.

**C880 · clebsch · combinatorics and query complexity.** `clebsch-passages` already gives the adaptive leading constant $1/2$, the nonadaptive entropy floor and an explicit nonadaptive upper bound with leading constant $3$ (`sections/05-conference-operator.tex`, around lines 968–1004). The increment in `notes/2026-08-19-c880-nonadaptive-constant.md` is $9/8$ in place of $3$. The simple argument below makes this upper bound independent of finite optimality certificates. Recheck the claim against the whole target release and the aligned-design literature before inclusion. The separately certified $g(8)=17$ in `notes/2026-08-30-c880-exact-eight-point-attachment.md` is optional. The exact asymptotic nonadaptive constant remains open.

**Historical C676 · complete-ports · coding and matroid theory.** The question is whether full repair reliability retains enough information to price the cheapest repair when some helpers fail. The internal report `notes/2026-07-26-c676-pointed-tutte-filtration.md` already gives two represented rank-four systems over $\mathbb F_7$ with identical pointed subset profiles but radius-three success probabilities $2s^3-s^6$ and $2s^3-s^5$. The difference is precisely whether the two triples share a helper. The earlier field-nine illustration is unnecessary for that separation. Compare this against the final `compositional-recovery` reliability section and its evidence before proposing a supplement. Ask when the richer labelled composition data in that paper preserve the entire distribution of minimum repair cost. An example alone does not establish a new compositional theorem. C676 is a historical source label, not a live dispatch.

## 2. A short certificate-free proof for the C880 upper bound

Take the seven-point recognition theorem of `clebsch-passages` as input. Ask all 35 tests on seven points, and fix one of the two complementary orientations. At each later step the old two-graph is known. Represent it by a graph of bits $e_{ij}$, and write $x_i$ for the edge bit joining a new point to $i$. The attachment is defined up to a common flip. A test on the new point and $i,j,k$ reports whether the three bits

\[
 e_{ij}+x_i+x_j,\quad e_{ik}+x_i+x_k,\quad e_{jk}+x_j+x_k
\]

are equal in $\mathbb F_2$. Indeed they are the three triple parities through the new point and the fourth is their sum.

Compare two different attachments. Their difference cuts the old points into two nonempty parts. On a mixed triple two crossing bits flip together and the third stays fixed. Exactly one of the two tests reports alignment if the two crossing bits agree, and neither reports alignment if they disagree. Thus failure to separate requires a proper two-colouring of the graph on crossing pairs, joining the two pairs seen in each mixed triple. Conversely a proper colouring gives an example of failure by taking the first attachment zero and assigning the crossing edge bits those colours. This is the cut criterion from the August notes.

On five old points take **any nine of the ten triples**. For a $1+4$ cut the graph is $K_4$ minus at most one edge, which contains a triangle. For a $2+3$ cut it contains two disjoint triangles before omission, so one survives. Thus nine tests suffice. For completeness, two omitted triples either share one vertex or share two. In the first case isolate their common vertex. The crossing graph is contained in $K_4$ minus a perfect matching. In the second case take their two unshared vertices as the side of size two. The crossing graph is contained in two copies of the same three-vertex path joined by a matching of corresponding vertices. Both graphs are bipartite. Hence $g(5)=9$.

Fix one old anchor and partition the other $m-1$ points into groups of four, padding the last group with distinct earlier nonanchor points if needed. Apply the nine tests to each group plus the anchor. The anchor fixes the common flip across groups. All choices can be made in advance, including every omitted triple. This gives

\[
 35+9\sum_{m=7}^{n-1}\left\lceil\frac{m-1}{4}\right\rceil
 =\frac98 n^2+O(n).
\]

The proof uses neither $g(6)$ nor the eight-point solver. The gain for the sprint is a shorter argument for an existing internal result. It gives no lower bound of $9/8$ for arbitrary fixed families.

## 3. Other lanes and false starts

- `dihedral-schreier-node-kayles` and `nofil-finite-geometry-outcomes` are outside the 45-entry catalogue. Reconcile C1235 with C307 on the second dihedral class, and C1236 with C265–66 on the projective and sharpness questions, before assuming either older draft is release-ready.
- C967's jet-quotient construction needs its normalization, small-field certificates and comparison with asymmetric GRS codes. C1432's characteristic-seven collision needs an actual identification of the matching carriers. A shared prime is insufficient. C1408's perturbative crossover in `conference-noise-metastability` is a separate mathematical experiment.
- `high_weight_grs_cosets` already advertises the software. C970’s historical release gate is not evidence of an unclaimed paper. C1428’s explicit preimage torsor appears in `icosahedral-cubic-pencil`, Theorem B. The generic Mordell–Weil question is separate. `cubic-theta-notes` includes both the classification and the oscillator-variance identity in `optics.tex`. Do not count these again.
- Keep the old Hadamard multiplier and equiangular-line tasks C741 and C737 behind a refreshed status and literature check. No long runs belong in this review. The older snapshot's solved examples and unassigned-result labels alone cannot establish present readiness.

**Mystery ledger.** The cheap closeout was to ask which measurements in C880 are actually needed for the upper bound. The triangle argument removes both finite-search dependencies and explains why an arbitrary single omission works. The sharp global fixed-test constant, nine-point balance in C1015 and an invariant sufficient for all bounded-repair cost distributions remain separate questions.
