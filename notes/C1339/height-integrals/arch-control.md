# Complex control for the W diagonal

The pointwise archimedean Poincaré Green value is
`0.265724747903323300` on a pair of lines of the W-marked surface.
This evaluates a kernel appearing in the W-diagonal intersection. The
integrated diagonal height remains open.

## Fano chart and elliptic points

Use \(s=\sqrt{-11}\) with positive imaginary part and the W marking
\(w=27/s\). Write \(t=6/(w-1)\). In the Stage 3b graph chart a line of
the pencil has
\[
x=Aa+Bb,qquad y=Ca+Db,qquad w_{\mathrm{coord}}=Ua+Vb.
\]
The four coefficients of the restriction of the pencil cubic vanish.
The graph \((A,B,C,D,U,V)=(1,2,0,1,1,1)\) is the inverse image of the
base line under the Stage 3b permutation for edge 05. Substituting
verifies the four equations identically in \(t\). Differentiating their
coefficients in increasing degree of \(b/a\), the minor in \(B,C,D,U\)
is
\[
\begin{pmatrix}
0&2t&0&-2t-6\
6&8t&2t&-12\
12&6t+6&8t&4t-6\
-2t&0&6t+6&0
\end{pmatrix}.
\]
Its determinant is \(11t^4+42t^3+45t^2-54t-81\). Modulo the irreducible
quadratic \(185t^2+33t+99\), its remainder is
\(- (513676512t+621190296)/6331625\). Thus the holomorphic
implicit function theorem parametrizes a neighborhood with the two
independent complex parameters \(A,V\), with \(B,C,D,U\) the unique
nearby zero of the four explicit equations.

The second sample line is the inverse image of the base line under the
permutation for edge 25. For either line the second coordinate of the
based W star is \(Q=B_w-A_w\), where \(A_w,B_w\) here are the two
*transported* raw values at the base in the Stage 3b table. In fact the
permutations of the two chosen lines send the second label to label 3
and fix label 5. Edge equivariance gives the unbased coordinate \(B_w\)
and subtracting the base coordinate gives \(Q\). Both lines belong to
the same complex marking. The pair tests one of the factors in the
Poincaré intersection before integrating over the product or summing
over permutations, conjugates and signs.
[Stage 3b graph chart and permutations](../mixed-sum/chart.md).
[Stage 3b transported bases and exact replay](../mixed-sum/base.md).

## Green normalization and numerical control

The period basis of \(dx/(2y)\) on the minimal elliptic equation is
\(\Omega(1,\tau)\), with
\[
\Omega=3.054069720935874910,qquad
\tau=\tfrac12+0.131733450952141295i .
\]
Use the normalized coordinates \(z\in\mathbf{C}/(\mathbf{Z}+\tau\mathbf{Z})\). A period matrix
of the product polarization on \(E^5\) is
\((I_5,\tau I_5)\) in these coordinates. This is the matrix of the
common target.

For \(z=u+v\tau\) and \(0\le v<1\), put \(r=e^{2\pi i z}\),
\(q=e^{2\pi i\tau}\), and set
\[
\lambda(z)=\pi\operatorname{Im}(\tau)(v^2-v+1/6)
 -\log|1-r|-\sum_{k\ge1}\left(\log|1-q^k r|+\log|1-q^k/r|\right).
\]
This is the log Green function with a positive logarithmic pole and zero
Haar mean. The mean follows from the average of \(\log|1-ae^{2\pi i u}|\)
being zero for \(|a|\le1\), and the integral of \(v^2-v+1/6\) over
\([0,1]\) being zero. The rigidified Poincaré Green function in the
addition convention is \(\lambda(P+R)-\lambda(P)-\lambda(R)\), with
the sections given by the sum theta divisor and the two coordinate theta
divisors. A common factor of two applies if a Green convention uses
negative log of squared norm.

Using the elliptic logarithm of \(Q\) and reducing to this strip gives
\[
\lambda(Q)=-0.317151106446090331,qquad
\lambda(2Q)=-0.368577464988857362.
\]
Writing \(\rho=|q|\), the omitted terms past \(N\) are bounded by
\(2\rho^N/(1-\rho)^2\). This follows by integrating the geometric series
for the logarithm and using \(\rho\le |r|\le1\). At \(N=128\), this
bound is below \(10^{-44}\). The replay compares the product at 128 and
192 terms and independently checks it with the Fourier series for the
odd theta function divided by the Dedekind eta factor. The errors for
periods, elliptic logarithms and roundoff are empirical. The two
evaluations of both kernel inputs agree within \(10^{-40}\).

## Missing divisor integrals and cost

A local-height computation can use arithmetic induction directly on a
smooth fourfold \(S_a\times S_b\). Choose five proper-intersection
rational sections of the five pullback bundles. For example, compute the
five identical factors on the addition image using sections of the
basepoint-free \(L^2\) and divide by \(2^5\). Pulling the sections back
by the addition map, the integral at each step pairs the Green function
of the last section with the curvature forms of the earlier bundles on
the cycle cut out by the later sections. Recursing gives integrals over
the fourfold, threefold, surface, curve and zero-cycle. The terminal
fivefold intersection of the divisors is empty by a generic choice of
sections. The four restricted integrals are needed even if the
fourfold term is available. The sections must be algebraically
normalized across places before calling their local values contributions
to the same adelic height.

An ambient alternative chooses one algebraic anchor \(P_0\) outside the
support of the signed principal divisor of Stage 3a. With an additive
constant chosen so that \(f(P_0)=1\), the Haar mean of \(\log|f|\) is
\(-G(P_0)\), where \(G\) is the zero-mean solution of the scalar
Laplacian equation obtained by tracing the Poincaré–Lelong equation
against the flat metric. This evaluates a convolution against the
signed integration current. The latter pairs a test function against
the pullback of the fourth power of the ambient polarization over the
parametrizing surfaces, including all signed terms. The pointwise
elliptic Green number does not estimate this convolution. Translation
of the anchor changes the finite contributions by the corresponding
product-formula correction. If the anchor is defined over an extension,
use all its archimedean embeddings and the matching normalized finite
weights.

One mixed unsigned slice over the first four elliptic coordinates
already has 4,320 source branches. For context, a hypothetical
solver costing one millisecond per branch would cost (4.32) seconds
per slice before branch initialization, precision control or sign
summation. Plain Monte Carlo with standard deviation (0.1) to (1)
in the final normalized observable needs about \(10^{18}\) to
\(10^{20}\) independent samples for an absolute standard error of
\(10^{-10}\). Those deviations are scenario inputs, since the experiment
measures no integrated variance. Smooth high-order integration or
validated analytic continuation would need demonstrated chart
coverage, branch conditioning and singular-region estimates to replace
that scenario with a credible budget. The present computation supplies
no such budget for all three entries.

## Replay

From the Othello root, use PARI/GP 2.17.3. The byte comparison makes
a script error or unexpected output a failure even when the GP driver
returns status zero.

```sh
sha256sum -c notes/C1339/height-integrals/arch-control.sha256
gp -fq notes/C1339/height-integrals/arch-control.gp |
  diff -u notes/C1339/height-integrals/arch-control.stdout -
```
