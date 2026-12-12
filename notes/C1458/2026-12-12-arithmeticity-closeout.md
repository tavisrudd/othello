# C1458 · Arithmeticity of the fixed-mass momentum group

12 December 2026. Private, cubic-threefolds. No export or priority verdict.

## Read first

1. `sunset/sunset-monodromy.pdf`, twenty pages through 60d658159. Includes the C1456 and C1457 proofs. Its internal dependency is `notes/C1455/sunset/sunset-order.pdf`. The final hypotheses are in §§7 and 11. Use the combined version in preference to the earlier, more restrictive sufficient conditions.
2. `sunset/integral-guide.pdf` through e1039d313, cover plus nine proof plates. The guide illustrates the two different indices and the missing direction when winding only once. Private material has no public landing page, so there are no repository links.
3. Rebuild from this checkout with `nix develop ./papers/skewness-distribution#manuscript-pdf --command make -C notes/C1458/sunset -B check`. Two forced builds in this TeX and Poppler environment matched byte for byte. The note SHA-256 is `600dfe97e4c4f585a690f1b2a0bb5ec734bf9c86408b107aa46989954576809e` and the guide SHA-256 is `d3e0da9c92c0fe6af7e2a86568d22376a4ff7bfb1c0efc7b5390d26e54a19129`. Repeated visual inspection covered the diagrams, captions, page numbering and grayscale. There are no machine-assisted mathematical claims in the proof.

## What is proved

At fixed positive masses on $n\ge3$ edges, distinct subset sums suffice for finite index in the integral isometry group of the saturated period lattice. More generally, test all integral relations among distinct values $a_j$ of multiplicities $n_j$ with coefficient bounds $|b_j|\le n_j$. Independent parts are allowed when every relation sums to zero on each part. Odd $n$ requires at least two parts. Even $n$ requires two parts of one edge each, with every other edge put in the remaining part. This includes some additive collisions. The proof gives no value for the group index.

The mass-loop normality argument in bed313e84, revised at 909103ff7 and 8c3a70f18, realizes actual transformations of the momentum group. The earlier three-slot orthogonal construction remains a short direct argument. The two-singleton improvement debaa30d0 gives an independent five-root construction using commutators in a split four-space. The first suggested determinant model used the wrong coefficient, which would falsely make the factors full modular groups. The corrected argument keeps the factor two and only uses independent derived subgroups.

Independent journal-style readings of the first proof, the two-singleton extension and both combined versions checked the transvection word, opposite radicals, dimension enlargement, restrictions to integral lattices and the signs of the reductions. Revisions in 60d658159 spell out the precise imported criteria and the passage to congruence levels. A separate fresh visual review called for substantial local exposition changes. The revised plates now start with the ambient lattice, explain the two indices, give the bounded collision test, and show why the diagonal comparison finishes the five-root argument.

The arithmetic inputs are checked in `2026-12-12-symplectic-sources.md` and `2026-12-12-orthogonal-sources.md`. The comparison `2026-12-12-arithmeticity-comparison.md` records seven additional targeted primary reads plus five reused sources. These are not full readings. Existing elliptic and equal-mass K3 comparisons are credited there. No claim about the relative Feynman integral is made.

## Mystery ledger · ej + tt

- Settled. Two independent singletons suffice, including a generic four-edge double mass. A single winding of the remaining pair gives equal diagonal differences $-6$. Winding twice gives $24,-24$. The congruence argument controls the two signs at every even edge count.
- Settled. The mass actions need not lie in the one-variable group. Normality transfers their conjugates, including at the compatible collisions. It is essential to exhibit a full radical in the orthogonal case and a nonidentity restricted radical element in the symplectic case.
- Open. The missing patterns are odd lists with no nontrivial compatible split and even lists with fewer than two free singleton entries. This describes the limits of the current method, subject to the separately known small cases. There is no thinness implication. Even in the proved cases the exact group index is a separate problem. C1459 treats congruence images with odd edge count and distinct subset sums.
- Concrete open test. For equal masses on five edges the quotient monodromy of AESZ 34 is available in Candelas–de la Ossa–Elmi–van Straten, [arXiv:1912.06146v1](https://arxiv.org/pdf/1912.06146v1#page=33), pp. 33–34, checked against the PDF listed as source 4 in the comparison. In their $\kappa=1$ normalization the three directions are $(0,0,1,0),(1,0,5,1),(2,-3,5,2)$ with coefficients $10,2,4$. They do not by themselves give the mixed-sign argument. The remaining tests are comparison with the rational compact system and an index or thinness proof for the complete matrix group. A result on AESZ 33 would not settle this example.

The additional constructions and limits address the planned arithmeticity question directly. No incidental discovery requires separate promotion.
