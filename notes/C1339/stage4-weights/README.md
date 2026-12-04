# A mixed Fano image at the fivefold node over 11

**Certified pilot.** For the identity signed permutation of the positive marked mixed image, the primitive proper abscissa equation has multiplicity **259,200** at the node. Its valuation relative to the zero vertex at \((10^{-6},\ldots,10^{-6})\) is **162/625** per marking, with \(v_{11}(11)=1\). Two independent native counters give 172,800 local intersections, and a whole-period control recovers the degree 691,200. The separate two-sheet cancellation fixture also passes. The [theorem and its proof](pilot.md) include the coordinate and norm conventions.

| What to verify | Record |
|---|---|
| Source charts, the 15 and 45 squares, slopes six and two | [Local Fano geometry](fano-squares.md) |
| Offsets at 11 and incidence of the Segre components | [Fixed Hensel inputs](segre_offsets.rs) |
| The local multiplicity and its independent period and gcd counts | [Degree and multiplicity](pilot.md) |
| Exact reduction of a whole folded mean to 31 nonzero weights and an index sum | [Three-division formula](three-division.md) |
| Timed computational scope for the three height entries | [Cost estimate](cost.md) |
| Deterministic replay and input hashes | [Certificate](certificate.txt) and [SHA-256 manifest](SHA256SUMS) |

## Hensel certificates for the actual image

**Proved by exact computation.** Put \(u^2=s\). Use chart coordinates \((A,B,C,D,E,F)\) for a line on one of the two cubics. In each row below the other surface is at its based line, so its star contributes the elliptic origin. The input is the residue \(r\) and the first direction \(h\) in \(r+uh+O(u^2)\). Orders have \(v_u(u)=1\); residues are the leading units in \(\mathbb F_{11}\).

| Moving source | \(r\) | \(h\) | Orders of the five \(W_i\) | Leading units |
|---|---|---|---|---|
| Reciprocal, \(27/s\) | 0,1,1,0,0,0 | 8,6,3,5,1,0 | 4,2,4,2,4 | 7,8,7,7,8 |
| First, \(s\) | 8,3,8,3,3,0 | 10,1,4,2,1,0 | 6,6,6,6,6 | 1,7,7,9,9 |
| First | 8,3,8,3,3,0 | 7,2,10,4,1,0 | 6,6,6,6,6 | 9,7,9,7,1 |
| First | 8,3,8,3,3,0 | 9,10,10,9,3,0 | 6,6,6,6,6 | 7,1,9,9,7 |

The four equations are the coefficients of the restricted cubic on a line. Row-reduce their special Jacobian while tracking row operations. All four constant terms at \(r\) are divisible by \(u^2\). Substituting \(r+uV\) makes the independent rows divisible by \(u\) and the remaining rows divisible by \(u^2\), coefficientwise. After dividing, the residual system vanishes at \(h\) and four pivot columns are invertible. They are \(A,B,C,D\) in the first three rows and \(A,B,C,E\) in the fourth. Fix the two free direction coordinates at their listed integers. Multivariate Hensel gives an exact point in that slice. The replay encloses the direction coordinates modulo \(u^{29}\), checks the chart denominators, and propagates the precision through each based edge map. All quoted leading digits survive. The based translations and signs use the [recorded raw bases](../mixed-sum/base.md) and [charted edge maps](../mixed-sum/chart.md).

Let \((a,b,c,d,e)\) be the residual linear coefficients of \(P\). Every coordinate of every point reduces to zero, so \(\bar P(0)=0\). At any of the last three points the constant term is divisible by \(u^6\). Write \(k=P(0)/u^6\bmod u\). Divide the polynomial identity at the first point by \(u^2\), and at the other points by \(u^6\), then reduce. Every quadratic or higher term vanishes. The first row gives \(8b+7d=0\), and a midpoint with leading vector \(v\) gives \(k+v\cdot(a,b,c,d,e)=0\).

The product of the two base-line symmetries \(q\mapsto-q\) and \(q\mapsto1/q\) acts by \((0\,1)(2\,3)\), fixing label 5. Both raw bases and the based sum are equivariant for this permutation. Its first row gives \(8a+7c=0\), whence \(c=2a\), \(d=2b\) in \(\mathbb F_{11}\). Subtract the permuted first midpoint equation from its original to get \(10(b-a)=0\). The three midpoint equations reduce to \(k+40a+9e=k+48a+e=k+44a+7e=0\). Their differences imply \(e=a\) and \(4a-2e=0\), so all six unknowns vanish. This checks the native rank-six certificate independently and proves \(m\ge2\). It also improves the divisibility of the lifted constant to \(v_u(P(0))\ge8\), since its order over \(K\) is even in \(u\)-units.

An independent base-orbit calculation tests the role of the based translation. It computes the five abscissae of the translated reciprocal base line under \(q\mapsto q-1\). Their \(s\)-orders are \((2,2,2,-2,2)\); one misses the node. Across the 60 permutations, 48 have one zero Tate coordinate and 12 have five. This prevents recovering the all-nodal witness by permuting only the two base lines.

## Why the generic determinant alone was insufficient

The [existing circuit](../mixed-sum/equation.json) describes a fibre over the function field of four elliptic coordinates. Normalization to a monic polynomial in the fifth coordinate discards its leading coefficient over that field. A factor depending on the first four coordinates can disappear from the monic presentation and change the requested weight. The pure-power deformation has 18,120,139,108,167,168,000,000,000 standard monomials. The local square calculation instead computes the multiplicities of the proper pushforward and includes the polar divisor.

## Replay and independent checks

From the Othello root use the pinned compiler matching the Ergodis library.

```sh
nix develop ~/src/ergodis/nix -c bash notes/C1339/stage4-weights/replay.sh --check
nix develop ~/src/ergodis/nix -c bash notes/C1339/stage4-weights/profile.sh
```

If the pinned library is available under a different hash, set `ERGODIS_RLIB` to that native rlib. The first command verifies the [manifest](SHA256SUMS), compares the newly generated output byte for byte with the [certificate](certificate.txt), and rejects a deliberately altered elliptic certificate. The second command repeats the internal single-thread measurements on the retained controls. Set `PILOT_CPU` to an available CPU for pinning.

The solver accepts the white-space separated header `matrix_size variable_count weight_denominator term_count`, followed by the weight numerators, then one record `row column signed_coefficient exponents...` per term. Indices start at zero, valuations are 11-adic and duplicate terms combine before valuation. The result is zero, or a scaled weight, denominator, least attaining exponent in lexicographic order, and its integer coefficient. Subset minors give the polynomial exactly within the published work limits in the source. Native Ergodis computes the rank of the assignment initial matrix at residual units equal to one. When that rank drops, explicit coefficients decide whether cancellation occurs. The independent checker uses signed permutation expansion. Both decline unsupported inputs explicitly.

The kernel accepts integer polynomial determinants with at most six rows and five variables. It returns an explicit refusal on overflow or traversal limits. The two-sheet elliptic norm has assignment lower bound 1 at weight \(1/2\), tight initial rank one and exact valuation \(3/2\). A second fixture tests integral carry, \(121-110=11\); a third enforces full cancellation. A generated degree-142,848 univariate control exercises the size of one supplied slice. The reported coefficient of 1 in this last control belongs to its supplied polynomial.
