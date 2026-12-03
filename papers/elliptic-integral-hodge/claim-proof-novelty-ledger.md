# Claim, proof, and novelty ledger

Status of this ledger: draft scaffold. It is the single home of every novelty
statement for this paper (`notes/literature-audit-conventions.md`, "Novelty
text has one home"). **No row below authorizes a "to our knowledge" sentence:**
the formal literature audit in `literature-audit.md` has not been run. The
novelty entries quote the internal referee's spot check and the targeted
Fourier audit, both of which rest on partial reads.

Review verdicts are those of the internal referee pass
`notes/C1311/report--fable-review.org` ("Correctness, theorem by theorem" and
the addendum): *verified*, *verified at reading level*, *plausible with
gaps*, *not reviewed*. There has been no external referee and no Lean
formalization.

Version plan. In v1 a claim may rest on an existing certificate, cited as an
external verification artifact and labelled computer-assisted. In v2 every
proof of record is structural, and computations are cross-checks, worked
examples and sanity tests. "Depends on computation" says whether the claim
would be unproved today without the certificate.

## Summary

| ID  | Label                        | Claim in brief                                                          | Review verdict                | Depends on computation |
|-----|------------------------------|-------------------------------------------------------------------------|-------------------------------|------------------------|
| A1  | `thm:main`                   | Codimension and dimension two, three; all degrees to seven repeats      | verified                      | no                     |
| A2  | `lem:class-formula`          | Projected class is transversal determinants over the covolume           | verified                      | no                     |
| A3  | `lem:balancing`              | Row scaling makes the projected class primitive                         | verified                      | no                     |
| A4  | `lem:free-row`               | One free row covers the four-slot space and a six-slot kernel           | verified (two cases)          | no                     |
| A5  | `lem:separation`             | Three probes per slot generate the six-slot lattice                     | verified, tested              | no                     |
| A6  | `prop:kunneth-reduction`     | Reduction to singleton blocks of one isogeny class                      | verified given Imai           | no                     |
| A7  | `lem:cm-slots`               | One CM class: divisor products generate, unequal conductors             | verified                      | no                     |
| A8  | `thm:three-leaf`             | Divisor products generate locally iff the hull has at most three leaves | verified at reading level     | no                     |
| A9  | `prop:four-branch`           | Four branches: quotient of order p to the least depth                   | verified at reading level     | no                     |
| A10 | `thm:depth-gap`              | Depth gaps give an algebraic basis at one prime, every dimension        | verified                      | no                     |
| A11 | `cor:unbounded-order`        | Cyclic quotient of order at least p^e at a fixed prime                  | verified                      | no                     |
| A12 | `prop:eightfold-families`    | Two binary octet families: quotient of order 2^max(0,N-2)               | verified as computer-assisted | yes                    |
| A13 | `prop:eight-separation`      | Eight slots: contraction kernels separate for p at least five           | verified at reading level     | no                     |
| A14 | `lem:correspondence-closure` | Correspondences in the divisor ring preserve the divisor ring           | verified (pushforward case)   | no                     |
| A15 | `cor:kernels`                | Graphs, projectors, Fourier, divided powers lie in the divisor ring     | not reviewed line by line     | no                     |
| A16 | `thm:six-axis-powers`        | Divisor products generate on all powers of the six-axis Jacobians       | not reviewed                  | no                     |
| A17 | `prop:cubic-transfer`        | From powers of J(X) to powers of X                                      | not reviewed                  | no                     |
| C1  | `prop:permanent-point`       | Top divisor products span the content of the permanent form             | not reviewed                  | no                     |
| C2  | `prop:local-content`         | p divides the content iff some ramification index is at least p         | not reviewed                  | no                     |
| C3  | `rem:content-not-factorial`  | The factorial product formula fails for e at least 2p                   | not reviewed                  | no                     |
| C4  | `thm:quartic-cm`             | Quartic CM surfaces: codimension two, three on all powers               | not reviewed                  | yes                    |
| C5  | `thm:sextic-cm`              | Sextic CM threefolds: point class and codimension two on A              | not reviewed                  | no                     |
| C6  | `lem:unramified-real`        | Primes unramified in the real field: all degrees, all powers            | not reviewed                  | no                     |
| C7  | `prop:sextic-powers`         | Computed cokernels on powers of sextic CM threefolds                    | not reviewed                  | yes                    |
| C8  | `cor:zeta7`                  | Jacobian of y^2 = x^7 - 1: codimension two, three on all powers         | not reviewed                  | yes                    |
| O1  | `prob:eight-slots`           | Eight singleton slots in one non-CM class                               | open                          | n/a                    |
| O2  | `conj:association`           | Integral association conjecture                                         | open                          | n/a                    |
| O3  | `conj:cm-threshold`          | CM threshold in every dimension                                         | open                          | n/a                    |

Rows C1 to C8 and O3 belong to the self-contained section
`sections/09-cm-abelian-varieties.tex` and move with it if that section
becomes a separate note.

## Rows

Paths are relative to the repository root. SHA-256 values are those recorded
in the adjacent `.sha256` manifests on 2026-12-02.

### A1 `thm:main`

- Statement. On a product of complex elliptic curves every integral Hodge
  class of codimension two or three, and of dimension two or three, is
  algebraic; all degrees when no non-CM isogeny class occurs more than seven
  times.
- Proof source. `notes/C1311/report--free-row-generation.org` (codimension
  three and assembly); `notes/C1311/report--grassmannian-normalization.org`
  `#four` (codimension two).
- Review. Codimension three: verified step by step. Codimension two and its
  inputs: verified. Consolidated manuscript proof: not written.
- v1 proof route. Structural: rows A2 to A7 in sequence.
- v2 target route. Same four-lemma chain, with all six free slots in A5.
  Lean target: A3 first (pure linear algebra over a valuation ring).
- Computational supplement. None load-bearing. Worked examples:
  `notes/C1311/free-row-generation.gp` with
  `notes/C1311/free-row-generation.json`
  (`b44482a52173bff8767c418215a012bbebc66df23824d1f4607d21b1be2d8395`),
  three sextets, six binary rank jobs; `notes/C1311/quartet-transfer.gp` with
  `notes/C1311/quartet-transfer.json`
  (`9680712d89980e258c6d32d24a69a9759581136fffbb44693c4f89eb87ea90c7`).
- Novelty. Referee spot check: "looks new" for codimension two on arbitrary
  elliptic products, for codimension three, and for all degrees through seven
  non-CM repeats. Known parts: divisors (Lefschetz); one-cycles and the
  exchange of codimension and dimension (Beckmann–de Gaay Fortman); abelian
  threefolds (Grabowski). Claimed earlier in unrefereed preprints: self-powers
  and isomorphic factors (Liu; rStation 136). Formally new part, if the audit
  confirms: codimension two and three with at least four factors, and the
  middle degrees on six and seven factors. The Fourier audit found no proof
  in its sources or screened citing titles and "does not establish absolute
  priority".
- Open gaps. Formal literature audit. Consolidated proof. External referee.

### A2 `lem:class-formula`

- Statement. The multilinear component of the class of the connected image of
  a multiplicity plane is the vector of transversal determinants divided by
  the covolume of the full column lattice.
- Proof source. `notes/C1311/report--grassmannian-normalization.org`
  `#balancing`; `notes/C1311/report--free-row-generation.org` `#realization`;
  `notes/C1311/report--quartet-surface-transfer.org` `#surface`.
- Review. Verified. Largest residual risk named by the referee: every machine
  check of this normalization shared one code lineage.
- v1 proof route. Structural.
- v2 target route. Same; state once which of H^1 and H_1 carries the rows.
- Computational supplement. Independent Plücker-vector replay
  `notes/C1311/balancing-independent.gp` with
  `notes/C1311/balancing-independent.json`
  (`203698439c6731d4dead6aae3ac97cddca2ce5d2aea621ee4913486a1d82f2a2`),
  recorded in `notes/C1311/report--fable-followup.org` `#normalization`. It
  postdates the referee pass and has not been reviewed.
- Novelty. Not claimed separately.
- Open gaps. Independent review of the Plücker replay.

### A3 `lem:balancing` and `lem:principal-minors`

- Statement. Independent rational row scalings make the projected class
  primitive on the fixed product; a matrix with integral principal minors is
  diagonally conjugate to an integral matrix.
- Proof source. `notes/C1311/report--grassmannian-normalization.org`
  `#balancing`.
- Review. Verified.
- v1 proof route. Structural (minimum-mean-cycle argument).
- v2 target route. Same; no compression found by the referee.
- Computational supplement. The examples of A1 exercise it.
- Novelty. Referee: "new in this setting"; kin to weight splitting in valuated
  matroid intersection (Murota, abstract read only). Not audited.
- Open gaps. Literature check on the matrix lemma.

### A4 `lem:free-row`

- Statement. With all rows but one fixed, the class is linear in the free row;
  every primitive vector of the saturated image is algebraic; onto the
  four-slot space for rows (1,0), (0,1), (1,1); onto the rank-three kernel for
  five Veronese rows.
- Proof source. `notes/C1311/report--grassmannian-normalization.org` `#four`;
  `notes/C1311/report--free-row-generation.org` `#realization`. Unified form:
  `notes/C1311/report--fable-review.org` `#compress-main`.
- Review. Both cases verified. The unified statement is the referee's
  proposal and is not written out.
- v1 proof route. Structural, two cases as in the reports.
- v2 target route. One statement for arbitrary fixed rows; Veronese rows only
  to identify the image with an evaluation kernel.
- Computational supplement. As A1.
- Novelty. Part of A1.
- Open gaps. Write the unified statement.

### A5 `lem:separation` and `thm:six-slots`

- Statement. Kernels from three probe directions per slot span the rank-five
  six-slot lattice at every prime; hence every class there is algebraic.
- Proof source. `notes/C1311/report--free-row-generation.org` `#separation`.
- Review. Verified, and tested independently on nine random sextets (index
  one each time; scratch only, not committed).
- v1 proof route. Structural, as written (free slot among the first five).
- v2 target route. All six free slots: constant ratios, one-line
  contradiction.
- Computational supplement. Three sextets in
  `notes/C1311/free-row-generation.json`, final index one in each.
- Novelty. Part of A1.
- Open gaps. State the two distinctness hypotheses separately.

### A6 `prop:kunneth-reduction`

- Statement. Blocks have at most 2 min(r, n-r) singletons; Hodge groups and
  integral invariants factor over isogeny classes.
- Proof source. `notes/C1311/report--free-row-generation.org` `#products`.
- Review. Verified given Imai's product theorem, which was read in part.
- v1 and v2 proof route. Structural, with the citation.
- Computational supplement. None.
- Novelty. Standard.
- Open gaps. Full bibliographic data and a full read of Imai.

### A7 `lem:cm-slots` and `lem:leading-words`

- Statement. For one CM isogeny class divisor products generate in every
  degree, including unequal conductors and ramified primes.
- Proof source. `notes/C1311/report--integral-hodge-matchings.org` `#cm`.
- Review. Verified.
- v1 proof route. Structural, as in the report.
- v2 target route. The shared unit-leading-word and ballot-parse lemma
  (`report--fable-review.org` `#compress-leading`), one page serving A7, A8
  and the split case of C4.
- Computational supplement. None.
- Novelty. Referee: unequal CM conductors "looks new"; equal CM orders claimed
  earlier by Liu and rStation 136.
- Open gaps. Write the shared lemma.

### A8 `thm:three-leaf` with `prop:apartment`

- Statement. Under a local direct sum of slots, divisor products generate in
  every degree on every power exactly when the hull in the Bruhat–Tits tree
  has at most three leaves.
- Proof source. `notes/C1311/report--integral-hodge-matchings.org`
  `#apartment`, `#tree`.
- Review. Verified at reading level; necessity argument checked.
- v1 proof route. Structural.
- v2 target route. Shared leading-word lemma.
- Computational supplement. `notes/C1311/quartet-transfer.json` for the
  trivalent example.
- Novelty. Referee: "looks new". Self-power case (one vertex) claimed earlier
  by Liu and rStation 136.
- Open gaps. Audit.

### A9 `prop:four-branch`, `ex:trivalent`

- Statement. Four distinct first edges at depths d_i give quotient
  O/p^(min d_i); explicit example at two with quotient of order two.
- Proof source. `notes/C1311/report--integral-hodge-matchings.org`
  `#four-branches`.
- Review. Verified at reading level (as the exact distinct-branch quotient).
- v1 and v2 proof route. Structural.
- Computational supplement. `notes/C1311/quartet-transfer.json`.
- Novelty. An index-three four-curve example and its algebraicity are in
  rStation 136, Propositions 5.1–5.2.
- Open gaps. None beyond the audit.

### A10 `thm:depth-gap`, A11 `cor:unbounded-order`

- Statement. Depth gaps exceeding the total contact give a basis of algebraic
  classes at one prime on every support; the middle quotient by lower-degree
  products is cyclic of order at least p^e.
- Proof source. `notes/C1311/report--octet-depth.org` `#gaps`.
- Review. Verified, including the cyclic quotient. The exact exponent
  ("eventually s + a_2") is plausible with gaps and is not claimed; the report
  has since added a row expansion that no reviewer has checked.
- v1 proof route. Structural.
- v2 target route. Selector count by an injection from plane trees only
  (`report--fable-review.org` `#compress-selectors`).
- Computational supplement. Ten-factor control inside
  `notes/C1311/octet-depth.json`; selector count against Catalan numbers
  through twelve slots (referee scratch, not committed).
- Novelty. Referee: "looks new; the phenomenon has no counterpart in the
  sources checked".
- Open gaps. Exact exponent; audit.

### A12 `prop:eightfold-families`

- Statement. For two explicit families of eight lattices at depth N at the
  prime two, every integral Hodge class is algebraic and the middle quotient
  is cyclic of order 2^max(0,N-2).
- Proof source. `notes/C1311/report--octet-depth.org` `#theorem`,
  `#mechanism`.
- Review. Verified as a computer-assisted statement. The congruence
  neighbourhoods are plausible with gaps and are not claimed.
- v1 proof route. Certificate-backed: `notes/C1311/octet-depth.gp` with
  `notes/C1311/octet-depth.json`
  (`1d48e5f12b3f054e104a2221a51abe50e19aa19a3869b014dda7db3786469f6d`),
  manifest `notes/C1311/octet-depth.sha256`. Size: fourteen generators per
  family, all 379 even partitions of eight slots, 262 binary rank jobs.
- v2 target route. Split the certificate: algebraicity needs only the
  full-support ranks (smaller supports fall under A1). The slope in N is
  structural (order of vanishing). The intercept N-2 has no derivation;
  candidate: a piecewise-linear function of the hull's edge lengths.
- Depends on computation. Yes.
- Novelty. Not claimed separately.
- Open gaps. Derive the intercept, or move the statement to examples.

### A13 `prop:eight-separation`

- Statement. For p at least five the two-free-slot contraction kernels span
  the reduction of the rank-fourteen lattice.
- Proof source. `notes/C1311/report--octet-depth.org` `#separation`.
- Review. Verified at reading level.
- v1 and v2 proof route. Structural (Sauer's lemma, interpolation at five
  marks).
- Computational supplement. None.
- Open gaps. Primes two and three; realization of the kernels by cycles.

### A14 `lem:correspondence-closure`, A15 `cor:kernels`, `cor:no-split-source`

- Statement. Any class in the divisor ring of a product of two products of
  curves acts on divisor rings; graphs, Künneth projectors and, on elliptic
  products, Fourier transforms and divided powers are such classes.
- Proof source. `notes/C1311/report--fable-research.org` `#octets`;
  `notes/C1311/report--fourier-priority-audit.org` `#operations`; unified
  form `notes/C1311/report--fable-review.org` `#compress-closure`.
- Review. Pushforward lemma: verified. Divided-power and Fourier deductions:
  read by the referee, not checked line by line. One reformulation ("every
  projected class is a sum of glued-source pushforwards") is plausible with
  gaps and is not claimed.
- v1 proof route. Structural.
- v2 target route. One lemma and one table of kernels.
- Computational supplement. The quartet example (covering degree four).
- Novelty. Referee: "I know of no reference for the integral lemma; it is
  short enough to be folklore. I ran no search for it." Present as a lemma
  with the comparison to Milne's rational theorem.
- Open gaps. Search for the lemma; verify the Milne statement.

### A16 `thm:six-axis-powers`, A17 `prop:cubic-transfer`, `cor:six-axis-cubic-powers`

- Statement. On the six-axis pencil divisor products generate the integral
  Hodge ring of every power of J(X); given an algebraic minimal class and
  algebraicity on powers of J, every integral Hodge class on every power of a
  smooth cubic threefold is algebraic.
- Proof source. `notes/C1311/report--integral-hodge-matchings.org`
  `#six-axis`, `#cubic-powers`; `notes/C1311/report--fourier-priority-audit.org`
  `#bridge`.
- Review. **Not reviewed** by the internal referee beyond the replay of the
  control. The Fourier audit records an excerpt-based internal read and a
  check of Voisin's Theorems 1.6–1.7 against the primary source (partial).
- v1 proof route. Structural, flagged unreviewed; imports the gluing packet
  and minimal-class theorem of the six-axis companion and Voisin's theorems.
- v2 target route. Same, after an independent review.
- Computational supplement. Degree-four control on J(X):
  `notes/C1311/hodge-lattice.gp` with `notes/C1311/hodge-lattice.json`
  (`1bafafb4bb19220ecd4ddc5a44daa70f9aa0c73bce1b16d18cd129522ebcce53`); fifty
  unit Smith factors. Smaller equivalent: ranks modulo two and three only.
- Novelty. Not assessed.
- Open gaps. Independent review; decide whether this is a section here or a
  separate note.

### C1 `prop:permanent-point`, C2 `prop:local-content`, C3 `rem:content-not-factorial`

- Statement. Products of g divisors span the content of the permanent form of
  the real field; p divides the content exactly when some ramification index
  above p is at least p; the content divides the product of the e! and equals
  the stated bound when every e is below 2p.
- **Correction recorded by C1313.** The conjectured exact formula
  "content = product of (p-part of e!)^f" is **false** for e at least 2p
  (x^5 + 2 at p = 2: valuation two against three). Only the statement above
  is proved.
- Proof source. `notes/C1313/report--trace-ideal-threshold.org` `#derivation`,
  `#real-multiplication`, `#local-content`.
- Review. Not reviewed by any independent pass.
- v1 proof route. Structural (hand derivation; the Pfaffian normalization is
  marked routine in the source).
- v2 target route. The local content lemma as written.
- Computational supplement. `notes/C1313/trace-ideal.gp` with
  `notes/C1313/trace-ideal.json`
  (`b171cc53965b88de08d6175365be8bfafa37556f9d072c3eabd79820553dcca7`);
  `notes/C1313/closeout.gp` with `notes/C1313/closeout.json`
  (`bc45a571c6f9530a7b232f72a573b5c592e878ed79298efcfa8ad332d193997c`);
  `notes/C1313/rm-fourfold.gp` with `notes/C1313/rm-fourfold.json`
  (`aa0b5387f410ae4cc103a14f8199f772cc549e6fda27552d11709b325600c38c`).
  Fourteen sextic fields, a list of quartic fields, Eisenstein models.
- Novelty. Quick check only (delegated; partial reads): the quadratic
  intersection form is known (Bauer–Bornträger; Birkenhake–Lange through
  it); no predecessor located for the content of the permanent form "at this
  depth". MathSciNet not covered. No claim authorized.
- Open gaps. Exact valuation for e at least 2p; independent review; audit.

### C4 `thm:quartic-cm`, `ex:zeta5`

- Statement. Simple CM abelian surfaces with maximal order: divisor products
  generate codimension two and three on all powers after inverting two, and
  integrally when the real discriminant is odd; exactly twice the point class
  when it is even.
- Proof source. `notes/C1311/report--quartic-cm-surfaces.org`.
- Review. Not covered by the verified part of the referee pass.
- v1 proof route. Certificate-backed in one step (totally ramified quartic
  completions): `notes/C1311/cyclotomic-surface.gp` with
  `notes/C1311/cyclotomic-surface.json`
  (`a8a3285482b4712c4646b5c3df2d842a055da7f0f877c905befdbc2b108134f2`). Size:
  two graded integer Smith calculations, matrices 256 by 48 and 4096 by 960,
  ranks 36 and 400, eleven binary rank jobs. All other steps structural.
- v2 target route. Dimension of the matching ideal in k[u_i]/(u_i^4), or a
  Gröbner basis over Z with leading coefficients ±1. The referee's naive
  leading-term attempt fails (28 of 36 monomials); open for all r.
- Depends on computation. Yes.
- Novelty. The Fourier audit "makes no priority judgment" for this theorem.
- Open gaps. Structural proof of the rank; real ramified two in higher
  Künneth blocks; audit.

### C5 `thm:sextic-cm`, C6 `lem:unramified-real`

- Statement. Hodge group, point class and codimension-two index on a simple
  sextic CM threefold; divisor generation in all degrees at primes unramified
  in the real cubic field.
- Proof source. `notes/C1313/report--trace-ideal-threshold.org`
  `#hodge-group`, `#derivation`, `#all-powers`.
- Review. Not reviewed. C6 imports the quadratic-slot lemma (A7) and was not
  re-derived in the source.
- v1 proof route. Structural, flagged unreviewed.
- v2 target route. Same, with C6 written out.
- Computational supplement. As C1 to C3.
- Open gaps. Item 4 of the theorem (divided powers) needs a precise
  statement; independent review.

### C7 `prop:sextic-powers`, C8 `cor:zeta7`

- Statement. Computed cokernels on powers for fourteen sextic fields; for the
  Jacobian of y^2 = x^7 - 1 divisor products generate codimension two and
  three on all powers, and the integral Hodge conjecture holds in every
  degree on J and J x J.
- Proof source. `notes/C1313/report--trace-ideal-threshold.org` `#results`,
  `#all-powers`, `#zeta7`.
- Review. Not reviewed.
- v1 proof route. Certificate-backed: `notes/C1313/trace-ideal.json`,
  `notes/C1313/trace-ideal-four-factor.json`
  (`606aeba7c0f2d0d8ca825f05461db649c1cce665557bc7edeae812d9da649619`),
  `notes/C1313/modular-ranks.gp` with `notes/C1313/modular-ranks.json`
  (`3c6a3c9ac1181ea434942333c7ff39ea6abf30d803cdb5a67ab2c851072662b1`),
  manifest `notes/C1313/trace-ideal.sha256`. Size: exact Smith forms on
  fourteen Künneth profiles per field; ranks modulo primes for two profiles
  of Hodge rank 846 and 1860 on three fields.
- v2 target route. Residue-algebra matching bases at odd ramified primes; the
  local Hermitian-module computation at two; an explanation of min(t,2).
- Depends on computation. Yes. No second implementation of the
  exterior-algebra code exists.
- Open gaps. As listed; `notes/C1313/modular-ranks.*` were untracked in git
  when this ledger was written and must be committed by their owning task
  before v1 cites them.

### O1 to O3

- O1 `prob:eight-slots`: first open block; primes two and three open for
  separation.
- O2 `conj:association`: `notes/C1311/report--fable-review.org`
  `#why-programme`; proved for m at most three; implies all degrees.
- O3 `conj:cm-threshold`: `notes/C1313/report--trace-ideal-threshold.org`
  `#all-g`; proved in top degree.
