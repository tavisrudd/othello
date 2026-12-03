# The Integral Hodge Conjecture in Codimensions Two and Three for Products of Elliptic Curves

**Status: v1 draft, December 2026.** Proofs are written out. The manuscript has received internal referee reads, including a separate review of Section 6.

The paper proves that on a product of complex elliptic curves every integral
Hodge class of codimension two or three, and of dimension two or three, is
algebraic; that the integral Hodge conjecture holds in every degree when each
isogeny class without complex multiplication occurs at most seven times; and
that it holds on every power of a product of four elliptic curves. The classes
beyond products of divisors are Künneth projections of abelian subvarieties; a
balancing lemma makes the primitive generator of each such rational line
algebraic on the fixed product. Further sections give the tree criterion for
generation by divisors, generators of unbounded order at one fixed prime, and
a closure lemma for correspondences between products of curves. An appendix
records two computer-assisted families of products of eight curves, and a
closing remark states a consequence for powers of certain cubic threefolds.

## Build

From this directory, run:

```text
make
```

`make check` additionally fails on LaTeX warnings; the v1 draft passes it.

## Where things are

- `claim-proof-novelty-ledger.md`: one row per claim with proof source,
  review verdict, v1 and v2 proof routes and computational supplement, and the
  novelty rows. It is the only place a novelty statement may live; the
  manuscript quotes it.
- `literature-audit.md`: pointer to the accepted audit
  `notes/C1314/literature-audit-paper-a.md` and the searches still open.
- `verification/README.md`: the certificates the paper cites, with hashes and
  replay commands.
- `sections/09-cm-abelian-varieties.tex`: not part of this paper. The material
  on abelian varieties with complex multiplication moves to a separate note;
  the file is kept here unchanged until that note exists.

## Source task cards

- C1311 (`notes/C1311/`): the elliptic-product results, the internal referee
  report `report--fable-review.org`, and the statements of record in
  `report--fable-followup.org` (anchor `paper-a`).
- C1314 (`notes/C1314/`): scaffold and literature audit.
- C1318 (`notes/C1318/`): this draft.
- Companion: `papers/cubic-stabilization-m1/companions/six-axis-cubic-pencil/`.
