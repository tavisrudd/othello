# C1322 release drafts: papers index and portfolio summary (Paper B)

Drafts only. Apply after the third cold read, the mirror commit and the
author's DOI. DOI-bearing links are marked `<DOI>` (concept DOI, all
versions; never a version DOI). Nothing here is committed to
`papers/papers-index.md` or `papers/summary/`.

## 1. `papers/papers-index.md`

Insert after the `elliptic-integral-hodge` entry (same block of
cubic-threefolds papers):

```markdown
**sym5-fano-selmer** — *Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric Fifth Power of an Elliptic Curve*
- [Manuscript and verification](sym5-fano-selmer/README.md). For the curve 176c2, two cycles from the Fano surfaces of two icosahedral cubic threefolds give a `Z_7`-basis of the integral Bloch–Kato Selmer lattice of `Sym⁵T_7(E)(−2)`, of rank two; the central order of `L(Sym⁵E, s)` is zero or two.
- *Scope:* computer-assisted; no Riemann hypothesis. Lower bound from graph-of-Frobenius functionals at 23, 97, 653; upper bound from a seven-descent in a field of degree 48 closed by a certified octic Hecke `L`-value. Four controls give second routes to the decisive numbers.
- *Boundary:* exact analytic order two is only a conditional remark; the mirror-field descent, the Fricke-seed family and the Heegner-point computations are not in the paper. Novelty wording lives only in the paper's claim–proof–novelty ledger.
- *Status:* released by the author. [Standalone paper](https://github.com/tavisrudd/sym5-fano-selmer) · [DOI](https://doi.org/<DOI>).
```

## 2. `papers/summary/README.md`

### Manuscript count (line 3)

```markdown
*25 manuscripts · 4 areas · 1 exact Rust solver · claim-level verification*
```

### Portfolio map: node and edge (inside `subgraph AG`)

Node, after `RT`:

```text
    SB["Sym⁵ Selmer Basis from Fano Surfaces<br/>(rank 2 · curve 176c2 · computer-assisted)"]
```

Edge, after `IH -. integral divisor lattices .-> RT`:

```text
    IH -. related icosahedral pencil .-> SB
```

The edge is dotted on purpose: the manuscript cites the integral-Hodge paper
in one context remark (`rem:paper-a`) and its proofs do not use it. No edge to
`A5` is proposed; the manuscript calls the integral-Hodge pencil "a related
pencil" and does not cite the six-axis pencil paper.

### Highlight bullet (Algebraic Geometry and Rationality, after the integral-Hodge bullet)

```markdown
- **Fano surfaces of cubic threefolds give a cycle basis of a rank-two Selmer group.** For the elliptic curve 176c2, the Fano surfaces of two cubic threefolds with icosahedral symmetry give two homologically trivial cycles on `E⁵` whose Abel–Jacobi classes form a `Z_7`-basis of the integral Bloch–Kato Selmer lattice of `Sym⁵T_7(E)(−2)`. The lower bound pairs reductions of the cycles with graphs of Frobenius, evaluated through lines fixed by twisted Frobenius maps; the upper bound is a seven-descent closed by a certified octic Hecke `L`-value. Computer-assisted, with no Riemann hypothesis; the central order of `L(Sym⁵E, s)` is proved to be zero or two. ([PDF](https://github.com/tavisrudd/sym5-fano-selmer/blob/main/sym5_fano_selmer.pdf) · [repo](https://github.com/tavisrudd/sym5-fano-selmer))
```

### Catalogue row (after the integral-Hodge row)

```markdown
| **Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric Fifth Power of an Elliptic Curve** | Two Fano-surface cycles give a `Z_7`-basis of the integral Bloch–Kato Selmer lattice of `Sym⁵T_7(E)(−2)` (rank 2); central order of `L(Sym⁵E, s)` is 0 or 2. | Elliptic curve 176c2; computer-assisted, no Riemann hypothesis; exact order 2 only conditional. | [PDF](https://github.com/tavisrudd/sym5-fano-selmer/blob/main/sym5_fano_selmer.pdf) · [repo](https://github.com/tavisrudd/sym5-fano-selmer) · [abstract](ABSTRACTS.md#fano-surfaces-of-cubic-threefolds-and-a-rank-two-selmer-group-for-the-symmetric-fifth-power-of-an-elliptic-curve) |
```

## 3. `papers/summary/ABSTRACTS.md`

Insert after the integral-Hodge entry:

```markdown
---

### Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric Fifth Power of an Elliptic Curve

[PDF](https://github.com/tavisrudd/sym5-fano-selmer/blob/main/sym5_fano_selmer.pdf) · [Repository](https://github.com/tavisrudd/sym5-fano-selmer) · [![DOI](https://img.shields.io/badge/DOI-<DOI-badge-escaped>-blue.svg)](https://doi.org/<DOI>)

Algebraic cycles from the Fano surfaces of two icosahedral cubic threefolds span the whole Bloch–Kato Selmer group of the symmetric fifth power of one elliptic curve, a group of rank two, with a proved upper bound.

> **Abstract.** Let E be the elliptic curve y² = x³ − x² − 77x + 289 over Q, of conductor 176. The Fano surfaces of lines on two cubic threefolds with icosahedral symmetry, whose intermediate Jacobians are isogenous to E⁵, give two homologically trivial cycles of codimension three on E⁵ over Q. We prove that their classes form a basis over Z₇ of the integral Bloch–Kato Selmer lattice of Sym⁵T₇(E)(−2). Independence is measured by intersecting the reductions of the cycles at three primes with graphs of Frobenius, and the intersection is computed from the lines fixed by twisted Frobenius maps. The upper bound is a seven-descent in a field of degree 48 that ends in a certified value of the L-function of a Hecke character of an octic field. The proof is computer-assisted and assumes no Riemann hypothesis. We also show that the order of vanishing of L(Sym⁵E, s) at the central point is zero or two.

**Priority boundary.** The paper's claim ledger records: “Within a literature search recorded on 3 December 2026 that did not cover MathSciNet, we did not find an earlier basis of a Bloch–Kato Selmer group of rank greater than one of a symmetric power of an elliptic curve given by algebraic cycles [...].” and “Within a literature search recorded on 3 December 2026 that did not cover MathSciNet, we did not find [...] an earlier use of Fano surfaces of cubic threefolds to produce cycles on powers of an elliptic curve.” It also records: “The lower-bound half is partially anticipated in method and in rank (two) for Sym^3 by Buhler–Schoen–Top.”
```

Sources of the quotations: ledger rows N2 (permissible sentence and
verdict) and N1 (permissible sentence), `claim-proof-novelty-ledger.md`
§ Novelty, as committed at the release commit. Recheck them verbatim against
the ledger if it changes after the third cold read.
