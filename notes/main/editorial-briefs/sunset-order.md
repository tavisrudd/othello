# Editorial brief for `sunset-order`

**Private · Proposed · 2026-12-12 · Owner Tavis Rudd.** Source revision
`86ce7e635370137cc8b10a1248e76fb903026307` for
`papers/sunset-order/sunset-order.tex` (v0.2.0). Locators below use its TeX labels.

## Mathematical identity

**Object and question.** In dimension two with unit propagator powers, fix a
list of $n\ge2$ positive masses and vary the squared external momentum $s$.
What is the least order of an equation for the closed periods? How does the
answer change for the positive uncut integral when the class of equations or
the coefficient field changes?

**Principal results and quantifiers.** Lead with `th:main`. For every such
list the least projective exactness order (`eq:cert`) equals the minimal
homogeneous scalar order of the angular germ $G$ over $\mathbb C(s)$.
The module is simple. With mass multiplicities $n_j$, take $D,b,c$ as in
`eq:counts`; the order is $d=D-b-c$. The formula also holds with
indeterminate mass values of those multiplicities. Equal masses give $n-1$.
Pairwise distinct masses give $2^n-\binom{n+1}{\lfloor(n+1)/2\rfloor}$,
even if signed sums coincide.

Give `th:uncut` equal visibility after stating the closed order. For each
fixed positive list, the uncut integral $I$ has least homogeneous linear
order $d+1$ over $\mathbb C(s)$. If $P$ is any polynomial clearing of
the monic minimal closed operator, $PI$ is a nonzero polynomial in $s$.
Order $d$ is sharp for polynomial forcing and for polynomial differential
equations over the closed period field $K_L$, since the jets through
$I^{(d-1)}$ are algebraically independent over $K_L$.

**Decisive idea and bottlenecks.** Restoring two factorials removes one
vector per surviving Jordan chain at each step. Show why collisions of
signed-sum frequencies leave the weighted Bessel system cyclic and why the
Laplace endpoints give the exact rank loss. Then the extra logarithm of the
uncut integral forces the full algebraic translation group. The memorable
point is that the same $d$ measures closed rank and the sharp uncut order
even with closed periods available as coefficients.

**Proof spine.** Factor the twice-divided moments into Bessel systems and
prove cyclicity → apply Laplace twice, counting endpoint kernels → use the
compact residue and the orbit of the torus functional to identify the scalar
order with projective exactness → use the jump, endpoint analysis and positive
volume asymptotic to obtain polynomial forcing and the extra logarithm → use
the nonsplit affine extension and the closed Wronskian to force jet independence.

**Supporting results, boundaries and open cases.** `cor:source` gives a degree
bound and top possible coefficient for the polynomial source. `th:joint`
gives joint independence of $I_i^{(j)}$ for $0\le j<d_i$ over the combined
closed period fields when the closed systems are pairwise nonisomorphic on
the common punctured line. Different mass multisets with distinct subset
sums within each list suffice. Separation for general colliding lists remains
open here. `cor:moment-degree` interprets $d$ as the least maximal polynomial
coefficient degree in a moment recurrence of unrestricted width. Leading
coefficient and apparent-singularity multiplicities remain open here. Integral
arithmeticity, discrete affine translation lattices and extensions beyond the
specified closed period fields belong outside this scope.

## Intended readers

- **Primary.** Specialists in differential equations for Feynman integrals.
  They want minimal order under mass specialization and a sharp statement of
  what a source term buys. Assume Picard–Fuchs operators, maximal cuts and
  regular singular equations. A mathematical physics journal with a substantial
  periods or differential-equations readership is a plausible class. Confidence
  is moderate and venue-specific fit is open.
- **Vocabulary and bridge.** Use sunset (banana) once. Fix $s$ as momentum
  squared, $G=1/s+O(s^{-2})$, and the positive normalization of $I$ in
  `eq:positive`. Define $K_L$ using a basis of closed solutions **and** their
  derivatives. State the coefficient ring or field beside each order. Treat
  lists up to permutation when comparing multisets. For algebraic geometers
  give the single bridge from angular resolvent to closed torus period, then
  use the Gauss–Manin language. Keep moment recurrences and companion arithmetic
  out of the main navigation.
- **Calibration (targeted excerpts).** Lairez and Vanhove (2023), §4,
  Conjecture 4.0.1 and (4.6), display fixed-momentum order as a function of edge
  count. Keep the closed formula visible beside its stronger specialization
  quantifier. [Algorithms for Minimal Picard–Fuchs Operators of Feynman Integrals](https://arxiv.org/pdf/2209.10962v2)
- Bönisch, Fischbach, Klemm, Nega and Safari (2021), §§3.1 and 3.3–3.4,
  use a maximal-cut Bessel series to motivate the two factorials and then
  distinguish the inhomogeneous solution from the Frobenius basis. Give the
  rank diagram before the endpoint proof and state the $s$ versus inverse
  variable convention once. [Analytic Structure of All Loop Banana Amplitudes](https://arxiv.org/pdf/2008.10574v3)
- Vanhove (2026), §3.1, (30)–(32) and Proposition 3.1, names the operator and
  source separately before analyzing the source. Define “polynomial in $s$” at
  fixed masses beside `th:uncut`. Use the manuscript's own positive-volume
  normalization for its logarithmic coefficient.
  [The Multiloop Sunset to All Orders](https://arxiv.org/pdf/2603.03183v2)
- **Open calibration.** These examples ground notation and placement. The
  expected depth of the Gauss–Manin and affine arguments in a target journal
  remains untested. Confirm that the author wants to keep the joint theorem
  in the main narrative for the chosen audience.

## Placement and voice

- **Title, abstract, opening.** Keep Picard–Fuchs order in the title. In the
  abstract put the all-positive closed result first, then the three uncut
  orders and the extra-log mechanism. Introduce the four-edge example, state
  `th:main`, show $16\to10\to6$, then define $I$ and $K_L$ and state
  `th:uncut`. Keep the opening's three lists $(1,2,3,4)$, $(1,2,3,5)$,
  and $(1,1,3,5)$. They give a zero signed sum, a collision away from zero,
  and a repeated mass, with closed orders $6,6,5$.
- **Proof and supporting material.** Expand `lem:cyclic`, the endpoint case
  of `lem:lap`, and the Gysin comparison in `sec:all`. In the uncut proof keep
  the threshold endpoint in `prop:forcing`. Explain how `eq:toplog` forces
  nonsplitting and why the algebraic translations in `sec:affine` fix the
  coefficients of a proposed relation. Place joint independence and the moment
  recurrence after the main proof. Put the guide and PDF reproduction details
  with the README. Replace any second narration of the rank diagram with a
  reference to its two losses.
- **Protected passages and voice.** Keep the opening comparison of masses
  and the diagram directly after `th:main`. They carry the specialization and
  rank arguments. Preserve verbatim the TeX and README disclosures, author
  line, citation and license blocks. Name the subject of each verb (the
  transform removes, the jump spans, the translation fixes). Put hypotheses
  at the sentence where they first limit the claim.

## Gate

- **Recorded feedback.** `notes/C1462/2026-12-12-sunset-order-v0.2.0.md`
  records both opening readers asking for the earlier rank diagram, with
  different confidence and accessibility tradeoffs. Its recorded referee
  identified specialization and sharp nonlinear order as central, consistent
  with this brief. Retain the two-edge boundary exception, scalar clearing
  and the Schur step addressed after that read.
- **Author decision and evidence.** C1462 records the v0.2.0 scope. The venue
  and the proposed placement of joint independence await author approval.
  The locators above map to manuscript proofs with stated inputs (including
  Gauss–Manin regularity and the residue comparison). The affine argument
  proves the needed extension statement directly. The release record's
  pinned replay checks rendered artifacts. The proof of the extra logarithm
  fixes its own normalization via `lem:volume`. The existing comparison in
  `notes/C1460/2026-12-12-source-comparison.md` flags a printed-sign mismatch
  in the external normalization, relevant only if making an explicit
  coefficient comparison. This brief used source inspection and prior reviews.
- **Next review trigger.** A venue decision or change to a theorem's scope.
  Check the exact submission opening with a specialist and an adjacent reader
  for the coefficient fields, endpoint conditions, and joint hypothesis.
