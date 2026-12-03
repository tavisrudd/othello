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

## Verification

The Appendix A certificate and supplementary checks have replay instructions in `verification/README.md`.
