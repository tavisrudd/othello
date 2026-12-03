# The integral Hodge conjecture in codimension two and three on products of elliptic curves

**Status: draft scaffold, December 2026.** The section files hold theorem
statements, their source reports and review status, and proof outlines as
comments. No proof is written out yet and no PDF is released.

The paper proves that on a product of complex elliptic curves every integral
Hodge class of codimension two or three, and of dimension two or three, is
algebraic, and that the integral Hodge conjecture holds in every degree when
no isogeny class without complex multiplication occurs more than seven times.
The classes beyond products of divisors are Künneth projections of abelian
subvarieties; a balancing lemma makes the primitive generator of each such
rational line algebraic on the fixed product. Further sections give the
tree criterion for generation by divisors, generators of unbounded order at
one fixed prime, a closure lemma for correspondences between split products,
an application to powers of the six-axis cubic threefolds, and a
self-contained section on simple abelian varieties with complex
multiplication.

## Build

From this directory, run:

```text
make
```

`make check` additionally fails on LaTeX warnings; the scaffold does not pass
it yet because of long source paths in the status markers.

## Where things are

- `claim-proof-novelty-ledger.md`: one row per claim with proof source,
  review verdict, v1 and v2 proof routes, computational supplement and
  novelty status. It is the only place a novelty statement may live.
- `literature-audit.md`: audit skeleton and the searches still required. The
  formal audit has not been run.
- `verification/README.md`: the certificates the paper cites, with hashes and
  replay commands.
- `sections/09-cm-abelian-varieties.tex`: self-contained so that it can be
  split into a separate note.

## Source task cards

- C1311 (`notes/C1311/`): the elliptic-product results, the internal referee
  report `report--fable-review.org` and its brief.
- C1313 (`notes/C1313/report--trace-ideal-threshold.org`): the content
  threshold for abelian threefolds with complex multiplication.
- C1314 (`notes/C1314/`): this scaffold.
- Companion: `papers/cubic-stabilization-m1/companions/six-axis-cubic-pencil/`.
