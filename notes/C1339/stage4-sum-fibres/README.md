# Two ordered pairs in six finite-field sum fibres

For each of the two marked cubic threefolds, a smooth hyperplane
section at 23, 47, and 53 has a rational based-star sum with exactly
two ordered representations by rational lines of that section.
The two representations exchange the same skew lines. At each pair
the differential of the sum to the elliptic fivefold has rank four.

| Prime | Source | Rational lines | Ordered pairs checked | Ordered skew pairs | Matching ordered pairs |
|---:|---|---:|---:|---:|---:|
| 23 | z | 3 | 9 | 6 | 2 |
| 23 | w | 3 | 9 | 6 | 2 |
| 47 | z | 3 | 9 | 6 | 2 |
| 47 | w | 3 | 9 | 6 | 2 |
| 53 | z | 3 | 9 | 6 | 2 |
| 53 | w | 5 | 25 | 8 | 2 |

The count is complete for the rational lines in each specified
hyperplane. Rank four proves the map to the ambient fivefold is
unramified at the pair. It gives étaleness to the sum divisor if
the target point is smooth on that divisor. The computation
does not test image smoothness or count preimages from other
hyperplanes or extension fields. The separate geometric
argument in [Stage 4 theta](../stage4-theta/) determines the
generic degree over an algebraic closure.

## Exact enumeration and checks

The input is a prime and one of the two roots used by the marking
bundle. The script checks cubic-threefold smoothness by the ambient
gradient rank and uses the specified short Weierstrass source
curve. For each trial the hyperplane row \(H\) in the certificate
acts on Paper B's \((a,b,x,y,w)\) coordinates. Its last coefficient
is one. The replay checks that the four partial derivatives of the
restricted cubic, multiplied by all degree-three monomials, span
the 56 degree-five monomials. Full rank certifies smoothness over
the algebraic closure.

Each line in the hyperplane has a unique reduced row-echelon basis
with two rows and four columns. The replay enumerates all six
pivot patterns and all free entries. It restricts the cubic to
each row and to their sum and difference. These four distinct
projective zeros force the binary cubic to vanish identically.
Ergodis tests whether the four rows of each pair span dimension
four. A separate intersection check compares the two enumerated
sets of projective points.

The incidence evaluator is the one from the marking bundle. When
a direct star chart fails, the replay finds five incidence charts
forming a tree on the six labels. The exact edge identities give
each raw star value by summing the edge points back to label 5.
The replay checks every additional defined edge against that star
and subtracts the ordinary base point. At the chosen target it
checks every pair, including the intersecting and equal pairs,
by both addition and subtraction from the target.

The tangent check solves the four linearized cubic restrictions
in an affine Grassmannian chart using the Ergodis null-space
operation. It differentiates the chosen edge charts over the
dual numbers, checks the differentiated Weierstrass equation
and compares the degree-zero parts with the reused incidence
evaluator. The invariant differential transports the two
surface tangent bases to the Lie algebra of the elliptic
fivefold. The combined four columns have rank four by Ergodis.
Interchanging the two lines just permutes the columns.

## Replay

From the Othello root, use the compiler from the pinned Nix shell.

~~~sh
nix develop ~/src/ergodis/nix -c bash notes/C1339/stage4-sum-fibres/replay.sh --check
~~~

The script links the same compatible Ergodis rlib as the marking
replay. Set the ERGODIS_RLIB environment variable to
use a different compatible copy. The generator uses the
lexicographically least positive root of the marking equation and
a fixed seed of 20261204 to order at most 256 hyperplanes for each
prime and source. It stops on the first section and target that
pass the certificate checks. The resulting certificate records
the hyperplane, complete rational line list, each based star,
target, and matching ordered pairs. For generation use
the same command with the final flag changed to the generate mode
and capture stdout. The check mode verifies the SHA-256 manifest
and compares the regenerated certificate byte for byte.

This bounded adapter uses native Ergodis matrix kernels for
ranks, kernels, and edge evaluations and ordinary exact field
arithmetic to construct and verify their inputs. No generic
Gröbner computation, extension-field line enumeration, or
asymptotic performance claim enters the certificate.
