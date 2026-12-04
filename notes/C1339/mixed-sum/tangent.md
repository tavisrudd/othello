# The mixed addition has a rank-four differential

Enter the pinned shell with `nix develop ~/src/ergodis/nix` before running the commands below. Its Rust compiler matches the cached Ergodis library. A rustup compiler with the same version number can reject that library with E0514.

**Proved from the imported results below.** Set $K=\mathbb Q(s)$ with
$s^2=-11$, and take the marked cubics $X_s$ and $X_{27/s}$.
In the label order $(\infty,0,1,4,2,3)$, let $e_i$ denote the coordinate
vectors and take the following two $K$-points of the respective Fano surfaces.

| Marking | Line as a two-dimensional vector subspace |
|---|---|
| $s$ | $\langle e_2-e_3, e_4-e_5\rangle$ |
| $27/s$ | $\langle e_4-e_1, e_5-e_3\rangle$ |

The first is Paper B's base line, the projectivized negative eigenspace
of $q\mapsto-q$. The second is its translate by $q\mapsto q+1$ in
$\operatorname{PSL}_2(\mathbb F_5)$, which preserves each marked
cubic. These lines are defined even over $\mathbb Q$ as subspaces of
the coordinate space. Both cubics are smooth by Paper B's smoothness
lemma (the marking residues at the prime with $s\equiv 9$ are $9$
and $3$ modulo $23$). Their Fano surfaces are therefore smooth.
[Paper B, Fano cycles](../../../papers/sym5-fano-selmer/sections/02-fano-cycles.tex)
and [smoothness lemma](../../../papers/sym5-fano-selmer/sections/03-independence.tex).

Clemens and Griffiths' Tangent Bundle Theorem identifies the
projectivized translated Albanese tangent at a Fano point with its line
in the cubic. The projective identification is equivariant. Indeed,
conjugating it by a cubic automorphism gives another identification
with the same property on every line. Two such identifications agree
on a general cubic point, since it is the intersection of two of the
six lines through it. They then agree on the whole projective space,
since the cubic is irreducible and spans that space. For $A_5$, the
scalar ambiguities in the lifted commutation relations form a
character, which is trivial because $A_5$ is perfect. This gives an
$A_5$-equivariant linear identification with the sum-zero
representation $W$, over $\mathbb C$. [Clemens and Griffiths,
Theorem 12.37 and Corollary 12.38](https://mathweb.ucsd.edu/~eizadi/207A-2016/ClemensGriffiths.pdf#page=67).

With invariant elliptic differentials fixed in the five target factors,
the differential of each based star on the Albanese is a scalar
multiple of
\[
v\longmapsto (v_i-v_5)_{i=0}^4.
\]
In fact, the $45$ edge pulls back to the common negative
eigenspace of $q\mapsto -q$ and $q\mapsto 1/q$, spanned in
$W^*$ by $v\mapsto v_4-v_5$. Edge equivariance gives the other
functionals with the same scalar. Paper B's calibration proves the
edge map is nonconstant, so its scalar is nonzero in characteristic
zero. Basing subtracts only a constant. The factorwise isogeny or
isomorphism to the common elliptic curve scales each block by another
nonzero scalar. [Paper B, edge maps and the transported cycles](../../../papers/sym5-fano-selmer/sections/02-fano-cycles.tex).

The differential of addition sums the translated differentials.
Using the displayed line bases via the tangent theorem and removing
the nonzero scalar from each two-column block gives the matrix
\[
\begin{pmatrix}
 0&1&0&-1\\
 0&1&-1&-1\\
 1&1&0&-1\\
 -1&1&0&-2\\
 0&2&1&-1
\end{pmatrix}.
\]
In the top four rows, subtract the first row from the next three and
add the resulting third row to the fourth. The determinant is $1$.
Consequently the differential has rank four after extension to
$\mathbb C$ and hence over $K$. The four columns can also be
checked directly in $W$. The corresponding four differences are
edges of a path on five labels, so a linear relation vanishes
successively at its endpoints and makes every coefficient zero.

The product of the Fano surfaces is geometrically integral and
projective. Its image is closed and geometrically irreducible, and
the rank at this pair forces dimension four. Thus the reduced mixed
sum image is a divisor on $E^5$, with a generically finite map from
the source.

## Degree of the projection onto the first four coordinates

For the projection onto coordinates \(0,1,2,3\), the Gram matrix
\(G=I_4+J_4\) is the dot product matrix of the four star roots. Here
\(J_4\) has all entries equal to one. Paper B's calibration gives an
alternating pairing with mixed block \(2G\), choosing the positive
square root of the squared scale since only two pairings on each
surface contribute. The coordinatewise degree-three isogeny
multiplies the pairing by three on the \(s\) surface. The isomorphism
on the \(27/s\) surface preserves it. Thus the transported scales are
\(c_z=6\) and \(c_w=2\).
[Paper B, Step 3 of the independence argument](../../../papers/sym5-fano-selmer/sections/03-independence.tex).

Pull back the product of four point classes from \(E^4\). For each
coordinate the addition map pulls a degree-one invariant class back
to the sum from the two surfaces. The only terms surviving integration
use four degree-one classes on each surface. Paper B's four-class
pairing formula sums them as the coefficient of \(u^2v^2\) in
\(\det((u c_z+v c_w)G)\). Each factor of \(u\) or \(v\)
accounts for a contracted pair on its corresponding surface. For
the difference map, the two negations in each pair cancel.
Since \(\det(G)=5\), this gives
\(6 \cdot c_z^2 c_w^2 \cdot 5=4320\) for the mixed
projection and \(6 \cdot c_z^4 \cdot 5=38880\) for the transported
\(z,z\) difference projection. The projected tangent minor also has
rank four. For the difference control, take both displayed lines
on the same marked cubic and negate the last two columns. Thus
these intersection numbers are degrees of the maps
from the surface products to \(E^4\). They factor as the generic
degree onto the divisor times the degree of the divisor projection.

## Replay

From the Othello root, run the following with Python 3 and Rust 1.95.0
using the prebuilt Ergodis debug library. Its SHA-256 is
`145f994bfd9b1ca0053f3c382377ef8c871df06e123c9ad2c216c29c50d9e149`.

```sh
python3 notes/C1339/mixed-sum/tangent-replay.py --check
sha256sum -c notes/C1339/mixed-sum/tangent.sha256
```

The native Ergodis matrix runner verifies rank four modulo 23 for
the normalized tangent, its projected minor, the Gram matrix, and
the six row allocations for each determinant coefficient. This is
a replay of the normalized matrices after reduction. The geometric
rank in characteristic zero follows from the proof above. The
integer replay enumerates exterior products independently of the
closed determinant formula and verifies the two coefficients.
[Tangent inputs](tangent-input.json) and [replay output](tangent-output.json).

The input has 212 bytes, the native runner has 591 bytes, the
output has 1292 bytes, and the Python replay has 5355 bytes.
