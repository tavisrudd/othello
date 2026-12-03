# Ramification and Integral Products of Divisors on Abelian Varieties

## Current claim map

| ID | Manuscript statement | Proof and scope |
|---|---|---|
| C1 | `prop:permanent-point` | Local trace-dual determinant pairing and the top exterior power of multiplication. Full RM or nondegenerate CM, maximal order. |
| C2 | `prop:local-content` | Polarization of the determinant of multiplication modulo the base uniformizer. Two valuation bounds in top degree. R1 gives the support in every degree. |
| C3 | `rem:content-not-factorial` | Explicit fifth-root permanent and power-basis lower bound give valuation exactly two. |
| C4 | `thm:quartic-cm`, `ex:zeta5` | Local invariant tensors, two graded integral Smith matrices, odd-prime exterior projection and the unramified-real lemma. |
| C5 | `thm:sextic-cm` | Norm, adjugate and local span on one threefold. The Jacobian assertion uses the Abel curve and a point. |
| C6 | `lem:unramified-real` | Integral determinant and quadratic tensors with unit leading words. Applies on powers in all degrees under the stated hypotheses. |
| C7 | `prop:sextic-powers` | Odd-prime rank losses on all sextic CM fields via six residue models. Fourteen specified integral field computations support the supplementary field-specific claims. |
| C8 | `cor:zeta7` | CM type, independent graded matching matrices in four and six tensor slots at seven, integral alternation, C6 elsewhere, and Fourier duality for products of Jacobians. R5 handles the additional profile on the cube. |
| O3 | `conj:cm-threshold` | Prime support on all powers in every degree is conjectural. The very general quartic real-multiplication minimal class is an open question. |

The [cold referee report](../../notes/C1319/cold-referee-report.md) verifies the threshold and independently reconstructs the seventh-cyclotomic matching ranks. The revised proof of C8 includes that short route and the supplement supplies the complete C7 field data.

## Attribution boundary

**N1.** The divisor intersection form for real multiplication on principally polarized abelian surfaces and the norm formula for divisor self-intersections are classical. This note computes the content of the polarized norm and the resulting ramification threshold. No claim of priority is made for that computation.

The source comparison and access limits are in [the literature audit](../../notes/C1319/literature-audit.md). The published portfolio quotes N1. The abstract and README describe results without priority claims.

### v0.3.0 claim and priority record

These claims use descriptive wording throughout. The [priority audit addendum](../../notes/C1325/report--literature-audit-v030.org) records the sources, read depth and access limits for each row. The [release report](../../notes/C1325/report--release.org) records the proof and computational checks.

| ID | Candidate | Priority boundary and check |
|---|---|---|
| R1 | `thm:all-degree-threshold` | Laksov–Thorup supply the cyclic exterior-power module over the factorization algebra. Here it identifies the single-variety Hodge multiplier ring, proves divided-power generation, and gives the ordinary-product prime support for \(1\le k\le g\). |
| R2 | `eq:tate-quotient` and `prop:permanent-point` | Tate invariants modulo transfer and Ferrand’s determinant norm character give the quotient after scalar extension. The residual stabilizer test is the analogue of Shank–Wehlau’s theorem on modular invariants. |
| R3 | `prop:sextic-powers` | Standard local algebra reduces the rank test to six residue models. The exact integer matrices give odd prime support and the number of factors. The exponent in profile (3,3) is recorded only on the field list in the supplement. |
| R4 | Exact polarized-norm content certificate | The multinomial coefficient identity computes the existing quartic and Eisenstein examples with integer determinants. The high-ramification valuation beyond the proved bounds remains open here. |
| R5 | `thm:zeta7-cube` | Emory–Goodson cite Shioda for rational divisor generation on every power. Beckmann–de Gaay Fortman give integral Fourier transport. The integral computation at seven has two independent constructions of the rank-288 image. |
| N2 | Kahn and Engel–de Gaay Fortman–Schreieder | Kahn’s Question 1.11 specializes to the algebraicity question for divided cubes on the real-multiplication fourfold locus. Engel–de Gaay Fortman–Schreieder determine the integral cycle-class image for the very general principally polarized fourfold in the full moduli space. |

## Transferred proof-development record

The following is the historical handoff. Its review status and proposed work refer to the scaffold before the standalone draft. The current statements are recorded above.

#### C1 `prop:permanent-point`, C2 `prop:local-content`, C3 `rem:content-not-factorial`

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

#### C4 `thm:quartic-cm`, `ex:zeta5`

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

#### C5 `thm:sextic-cm`, C6 `lem:unramified-real`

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

#### C7 `prop:sextic-powers`, C8 `cor:zeta7`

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

#### O3 `conj:cm-threshold`

- `notes/C1313/report--trace-ideal-threshold.org` `#all-g`; proved in top
  degree.
