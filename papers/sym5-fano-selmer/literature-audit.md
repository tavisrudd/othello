# Literature audit

**Status: skeleton, updated for the v1 draft (December 2026). The formal audit has not been run.** This file follows
`notes/literature-audit-conventions.md`. Until it is complete, no manuscript,
README or summary may carry a novelty, priority or "to our knowledge"
sentence for this paper. The ledger currently holds no novelty statement.

Sources read at full text so far for this paper: **none**.

## What the deliverable needs

A statement that the construction or the theorem is new would depend on the
absence of prior work in three places:

1. cycles on a power of an elliptic curve built from the Fano surface of a
   cubic threefold, with Abel–Jacobi class in a symmetric power;
2. an explicit basis of a Bloch–Kato Selmer group of a symmetric power of an
   elliptic curve of rank greater than one, given by algebraic cycles;
3. the method of the lower bound (Frobenius-graph functionals computed
   through an arithmetic diagonal on the Fano surface).

The paper also imports results whose statements must be verified against the
sources at theorem level, whether or not a novelty claim is made.

## Sources cited by the v1 draft

None of these has a read-depth record for this paper, and the drafting
session read none of them. Depths below describe what the source tasks and
their referee reports say they used. "Cache" is the shared literature cache
`/tmp/persistent/tavis/lit-search`; hashes are the first sixteen hex digits of
the SHA-256 in its manifest. Every `refs.bib` entry whose note begins
UNVERIFIED must be completed and checked here before release.

| Key in `refs.bib`       | Used for                                                  | Read depth recorded in the source tasks                    | Access                                       |
|-------------------------|-----------------------------------------------------------|------------------------------------------------------------|----------------------------------------------|
| `Hartlieb`              | the pencil; H^1 of the Fano surface as W tensor a plane   | partial (Proposition 5.7, Remark 5.8)                      | cache `arXiv:2304.03214`, `3e6e55c0277b44fa` |
| `AltmanKleiman`         | smoothness of the Fano scheme in every characteristic     | none; not named in the source notes                        | not identified                               |
| `RoulleauTate`          | class theta^3/3! of the Fano surface                      | cited by link in `notes/C1307`                             | personal web page; not cached                |
| `BeauvillePi1`          | H_1 torsion-free; index two of the exterior square in H^2 | cited by link (Section 3, Proposition 2, Corollary 3)      | personal web page; not cached                |
| `BLR`                   | Néron mapping property                                    | cited by link (Section 1.2)                                | not cached                                   |
| `Jannsen`               | continuous étale cohomology and cycle classes             | none; not named in the source notes                        | not identified                               |
| `Niziol`                | Abel–Jacobi classes at good reduction lie in H^1_f        | cited by link (Theorem 3.2)                                | personal web page; not cached                |
| `BlochKato`             | definition and dimension of H^1_f                         | named without data                                         | not identified                               |
| `TrefethenWeideman`     | error of the trapezoidal rule in a strip                  | cited by link (Section 5)                                  | personal web page; not cached                |
| `NewtonThorne`          | cuspidality of the symmetric fifth power                  | cited by DOI in `notes/C1308`; theorem number not recorded | not cached                                   |
| `Peng`                  | conditional remark only                                   | partial (Theorems 4.2.1, 5.1.8, Section 5.1)               | cache `arXiv:2509.18615`, `795c10380efbcf92` |
| `Lee`                   | conditional remark only                                   | partial (Section 2, Theorem 2.0.1)                         | personal web page; not cached                |
| `YangZhu`               | conditional remark only                                   | secondary only                                             | cache `arXiv:2505.04329`, `16020a25c17633ba` |
| `LTXZZ`                 | conditional remark only                                   | partial (Section 3.2, Proposition C.3.1)                   | cache `arXiv:1912.11942`; hash not copied    |
| `KMSW`                  | conditional remark only                                   | cited by theorem number (1.6.1, 1.7.1)                     | not cached                                   |
| `EllipticIntegralHodge` | one remark, for context                                   | companion manuscript of this repository                    | `papers/elliptic-integral-hodge`             |

Named in the source notes or by the internal referee and not cited in the
draft; each needs a read before the related-work paragraph is written:
Collino–Naranjo–Pirola (Fano normal function); Fassina (`refs.bib` entry
`Fassina`, cache `arXiv:2611.12276`, `08cafb8f754064e9`); Buhler–Schoen–Top
(symmetric cube); Martin–Watkins (cache `arXiv:math/0604095`,
`516f84e2eb35a29e`); Ellenberg–Logan–Srinivasan (arXiv:2412.02015);
Schaefer–Stoll (descent through induced modules); González-Avilés
(arXiv:math/0605586, capitulation and unit cohomology); Watkins (Hecke root
numbers); Dokchitser (arXiv:math/0207280).

Statements used as standard without any citation in the draft, to be sourced
by the audit: compatibility of l-adic cycle classes with specialization on a
smooth proper scheme over a discrete valuation ring; the analytic class-number
formula and the conductor–discriminant formula; the classification of the
five common transversals of two skew lines on a smooth cubic surface.

Only the conditional remark on exact order two uses Peng, Lee, Yang–Zhu,
Liu–Tian–Xiao–Zhang–Zhu and Kaletha–Mínguez–Shin–White.

## Searches still required

1. Identify and read at full text every imported result used by the two
   theorems: automorphy and functional equation of the symmetric fifth power
   L-function; the p-adic comparison theorem at seven; Bloch–Kato local
   conditions; the relative class-number formula in the form used.
2. Prior cycle constructions: Ceresa-type and Fano-surface cycles on
   Jacobians and intermediate Jacobians; Collino–Naranjo–Pirola and its
   forward citations; Griffiths-group results for cubic threefolds.
3. Prior arithmetic results: Buhler–Schoen–Top and its forward citations;
   Bloch–Kato and Beilinson–Bloch results for symmetric powers of elliptic
   curves; explicit Selmer bases from cycles in rank at least two.
4. Citation counts from OpenAlex, Crossref and Semantic Scholar for each
   seed, recorded separately, seeds by pinned identifier.
5. zbMATH Open and arXiv listing searches on: Fano surface, cubic threefold,
   Abel–Jacobi, symmetric power, Selmer group; verbatim queries recorded.
6. Cache and hash Peng's preprint version used, Lee's paper and the
   analytic-number-theory references of the Hecke-value estimate (the cold
   referee notes that literature inputs are URLs).

## Coverage statement

- MathSciNet: NOT COVERED. Google Scholar: not covered.
- Searched and found nothing: nothing at audit standard.
- Could not access: none attempted yet.

## Closing checklist (to fill when a verdict changes)

Surfaces that would repeat a novelty statement: the manuscript introduction,
`claim-proof-novelty-ledger.md`, `README.md`, `papers/papers-index.md`,
`papers/papers-planning.md`, `notes/C1308/2026-12-01-research-summary.md`,
`notes/cubic-threefolds/findings.org`. The v1 draft, its README and the ledger
carry none; the introduction has a marked placeholder for the related-work
paragraph.
