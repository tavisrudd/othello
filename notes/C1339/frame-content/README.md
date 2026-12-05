# Target cubic smoothness at good primes

The retained maximal-minor gcds and independent modular ranks give
smoothness of both marked target cubics over every residue field outside
\(\{2,3,7,11\}\). This verifies a geometric input to G2.3. The unresolved
rational section and the full mixed resultant are outside the calculation.

Put \(b=(1+\sqrt{-11})/2\), so \(b^2=b-3\). The homogeneous parameter
pairs \((n,d)\) are \((-b,1)\) and \((6b-3,14-b)\). The respective pairs
of norms are \((3,1)\) and \((99,185)\), and
\(114\cdot 99-61\cdot 185=1\). Thus neither pair has a common zero over
any finite residue field. In particular \(d=0\) represents the valid
point at infinity in the reciprocal chart.

The integer certificate retained in
`papers/sym5-fano-heights/verification/frames/target-smoothness.txt`
records the factorizations of the gcds of six maximal minors per
marking.

| Marking | Retained gcd | Good primes requiring direct rank |
| --- | --- | --- |
| A | \(2^{413}3^{264}5\,11^6\) | 5 |
| B | \(2^{422}3^{654}5^2 7^{100}11^{19}37\) | 5, 37 |

The transcript provides decimal lengths and gcd factors. The replay
uses these retained gcd factorizations as inputs. The checked determinant
outputs themselves would require running the source checker separately.
At a prime outside the gcd support, one of the maximal minors is a unit.
At the listed exceptions, native Ergodis returns rank 420 for the
restriction-of-scalars matrix, and the independent sparse elimination
returns rank 210 at each root of \(b^2-b+3\). In the reciprocal marking,
the denominator vanishes at \(b=4\) modulo 5 and \(b=14\) modulo 37.
The homogeneous rows have full rank in both of those branches. The
columns span every sextic when the matrix has full rank, so the
partials cannot have a projective common zero over the algebraic
closure. Restriction of scalars over the quadratic order checks both
conjugates simultaneously, including when the prime is inert.

## Finite holdout

The native modular check generated 26 labels at the two parameters and
13 sample primes. Ergodis-Evolve learned on 17 rows with the prime and
reciprocal-marking indicator as features. The resulting predicate
matched all nine held-out rows, six of which had full rank. The
holdout includes variation between the two markings and primes absent
from training. The all-prime statement follows from the retained gcds
and direct ranks above. The learned rule is evaluated only on the
sampled rows.

## Dyadic coordinate

The rational three-kernel abscissa at the target is \(13/3\).
In the good chart \(x=3+\pi^4 Y\), with \(\pi^3=2\), it becomes
\((4/3)/\pi^4\), of valuation \(2/3\) when \(v_2(2)=1\).
The linear factor \(x-13/3\) has coefficient Gauss order zero in
\(x\) and order \(4/3\) after recentering and scaling. More generally,
if a polynomial is expanded as \(\sum_i c_i(x-3)^i\), its Gauss order
in that chart is \(\min_i(v_2(c_i)+4i/3)\). Any dyadic resultant
content comparison in the good model needs those shifted coefficients
and weights. The linear-factor calculation determines the change
for this kernel factor.

The scaled abscissa used by the polynomial is \(X=24^2x-192\).
Write \(W_j=x_j-3\), so \(W_j=\pi^4 Y_j\) in the good chart. For a
polynomial \(P(u,X_1,\ldots,X_m)\) the required expansion at each
mark is
\[
Q_\pm(W)=P\bigl(\pm7,24^2(W_1+3)-192,\ldots,24^2(W_m+3)-192\bigr)
         =\sum_\alpha c_{\pm,\alpha} W^\alpha .
\]
For nonzero \(Q_\pm\), its coefficient Gauss order in the good model
is \(\min_{c_{\pm,\alpha}\ne0}\bigl(v_2(c_{\pm,\alpha})+4|\alpha|/3\bigr)\).
For a quotient, subtract the two weighted orders. Collect like
monomials before taking the minimum, since their coefficients can
cancel at two.

The exact control \(X_1+X_2-3072\) has zero constant term after
the centered substitution, leaving \(576(W_1+W_2)\) of order
\(22/3\). Omitting the recentering gives constant \(-3456\) of
order 7, even though the individual constant contributions have
minimum order 6. The control detects both the omitted shift and
taking the minimum before collecting coefficients. The actual
coefficient lists of \(P(7,X)\) and \(P(-7,X)\) are missing, so
the control supplies no order for the mixed resultant.

## Chordal inputs at seven

At the mixed target modulo seven, the direct parameter is \(z=3\)
and the reciprocal parameter \(w=729/z\) is \(5\). The native rank
of the direct Macaulay matrix is 420 there. In the reciprocal marked
chart, \(t=(6b-3)/(14-b)\) reduces to \(2-b\). Thus both conjugates
are roots of \(t^2-3t-9\) over \(\mathbf F_{49}\). The branch
polynomial vanishes simply at both roots and \(dw/dt\) is a unit.
The exact relation \(w-5=-u^2(z-5)/z\) gives order two at \(u=0\)
with unit coefficient. For \(\epsilon_w^2=w-5\) and \(c=3u/z\),
the ratios \(\epsilon_w^2/u^2\) and \(c^2/\epsilon_w^2\) reduce to
3 and 5.

For both roots the native binary quartic frame has rank five and
the catalectic scale \(16(t-6)/27\) is a unit. The actual
degree-twelve smoothing has coefficients
\[
G_{12}(p)=(3-2t)(p^{12}+1)-66(p^{10}+p^2)
          +(66t-99)(p^8+p^4)+132p^6.
\]
It has unit leading coefficient and its Sylvester matrix with its
derivative has rank 23. Evolve learned the support predicate on
the first conjugate and matched all 13 coefficients of the other
conjugate, seven of which are nonzero. The independent symbolic
check differentiates the marked cubic in the moving parameter
and recovers the displayed \(G_{12}\) up to the unit \(-3(t+1)\)
in the chosen quartic frame. The rank proof uses the actual
coefficients.

The normalized incidence cubic \(f/(w-5)\) has unit leading and
constant coefficients, Sylvester rank five and discriminant
\(-1\) at both conjugates. In the monic model of its elliptic
quotient the Weierstrass discriminant is \(3t-1\), a unit.
The target discriminant in the untwisted chart reduces to 3
at \(z=3\) and 5 at \(w=5\). These checks supply numerical-free
unit and squarefreeness inputs for a chordal gluing proof, including
the normalization of the reciprocal twist. They give no order
for the mixed rational section.

The formulas are from `sections/marked-source-proof.tex`,
`sections/diagonal-frame-proof.tex`,
`verification/frames/check-chordal-secant.py` and
`verification/frames/limits.org` in the heights manuscript.
The independent derivative and discriminant check uses
SymPy 1.14.0 through `uv`.

## Replay

Run from the Othello checkout root.

```sh
nix develop "path:$HOME/src/ergodis/nix" -c bash notes/C1339/frame-content/replay.sh
```

The verified native Nix shell uses Rust 1.95.0 (commit
`59807616e1fa2540724bfbac14d7976d7e4a3860`). The replay verifies
SHA-256 for the source transcript, source checker and external binaries.
Set `ERGODIS_RLIB` and `EVOLVE_RUNNER` to locate the pinned artifacts
when their cached paths differ. The replay regenerates the native ranks,
Evolve holdout and Python checks, and compares each with the tracked
output. The independent sparse elimination only uses the Python
standard library.
