# Second-fibre derivative enclosure

From the paper root, run `python3 verification/family-heights/derivative/check.py`.
The Python 3 standard library suffices. The checker matches the request and
local data to the certificate fingerprint, checks the three recorded intervals
and the outward relative radius, and verifies that both second-derivative
expansion margins cover the tail bound in `tail.json`. The numerical
enclosure depends on the recorded local data and the full evaluation of the
truncated sum, kernel bounds, and coefficient tails. The compact checker uses
those recorded bounds as inputs.

For the symmetric fifth power of the curve with Weierstrass coefficients
`[0, 0, 0, -3024, -26136]`, write
$L(s)=\sum_{n\ge 1}a_n n^{-s}$ in motivic normalization,
$\gamma(s)=\prod_\mu\Gamma_{\mathbb R}(s+\mu)$ with
$\Gamma_{\mathbb R}(z)=\pi^{-z/2}\Gamma(z/2)$, and
$\Lambda(s)=N^{s/2}\gamma(s)L(s)$. The conductor $N$, shifts $\mu$, root
number $\varepsilon$, and bad Euler factors are the inputs in `local.txt`.
The method assumes that $\Lambda$ is entire, decays in vertical strips
as needed for the contour shift, and satisfies
$\Lambda(s)=\varepsilon\Lambda(6-s)$.

For a smoothing parameter $t>0$, define
$F(h)=\Lambda(s+h)t^{-h}/N^{s/2}$. Shifting the contour in the integral
with denominator $z-h$ and applying the functional equation gives
the Taylor coefficients
$$
[h^j]F(h)
 =S_j(s,t/\sqrt N)+(-1)^j\varepsilon N^{(6-2s)/2}
   S_j(6-s,1/(t\sqrt N)),\qquad
S_j(v,C)=\sum_{n\ge1}a_n n^{-v}K_{v,j}(nC).
$$
The initial vertical lines lie in the half-plane of absolute convergence,
with $|h|$ smaller than the distance to the contours. The moment kernel
$K_{v,j}(y)$ is the Mellin integral of $\gamma(v+z)y^{-z}/z^{j+1}$
on $\Re z=\sigma>0$, with measure $dz/(2\pi i)$. The inverse Mellin
transform $\phi$ of $\gamma$ is positive by convolution of the real
gamma densities. Thus
$$
0\le K_{v,j}(y)=\int_y^\infty
  \phi(x)x^v\frac{\log(x/y)^j}{j!}\frac{dx}{x}
  \le y^{-\sigma}\frac{\gamma(v+\sigma)}{\sigma^j}.
$$
The coefficient tail uses this inequality and a divisor-sum bound for
the normalized coefficients $a_n/n^{5/2}$. The bound in `tail.json`
records the resulting upper bound for the absolute contribution to the
ordinary second derivative from $n>10^{10}$ at $s=3$ and $t=1$.

To obtain ordinary derivatives of the uncompleted $L$-function, the
evaluation multiplies the Taylor series of $F(h)$ by
$t^h N^{-h/2}/\gamma(s+h)$ and multiplies its coefficient of $h^k$ by
$k!$. At $s=3$ and $t=1$, the two terms for each moment have a common
multiplier $1+(-1)^j\varepsilon$. The positive root number cancels the
odd moment. The second derivative includes the scalar moment from the
reciprocal-factor product.

## Optional full numerical replay

These commands run from the standalone paper root. Set `ERGODIS_TOOLS`
to a compatible `ergodis-tools` executable built with the `flint` feature;
the numerical evaluator is not included in this bundle. The request uses
cutoff $10^{10}$, three mesh bits, derivatives through order two, smoothing
one, and eight threads. These are full numerical jobs, separate from the
compact standard-library checker above.

To regenerate the dense certificate without overwriting the archived file:

```sh
: "${ERGODIS_TOOLS:?set ERGODIS_TOOLS to a FLINT-enabled ergodis-tools executable}"
derivative_work=verification/family-heights/.derivative-replay
mkdir -p "$derivative_work"
"$ERGODIS_TOOLS" symmetric-power-l value \
  --curve 0,0,0,-3024,-26136 \
  --local verification/family-heights/derivative/local.txt \
  --cutoff 10000000000 --twice-s 6 --bits 3 \
  --derivative-order 2 --smoothing 1 --threads 8 \
  --certificate "$derivative_work/recomputed.bin"
cmp verification/family-heights/derivative/certificate.bin \
  "$derivative_work/recomputed.bin"
```

To replay the archived certificate and independently verify every Frobenius
trace below the cutoff, with 64 direct ball kernel spot checks:

```sh
: "${ERGODIS_TOOLS:?set ERGODIS_TOOLS to a FLINT-enabled ergodis-tools executable}"
"$ERGODIS_TOOLS" symmetric-power-l check \
  --curve 0,0,0,-3024,-26136 \
  --local verification/family-heights/derivative/local.txt \
  --cutoff 10000000000 --twice-s 6 --bits 3 \
  --derivative-order 2 --smoothing 1 --threads 8 \
  --certificate verification/family-heights/derivative/certificate.bin \
  --verify-traces --mesh-samples 64
```

A successful full check reports `check=pass` and `replay=identical`.
The optional command flags were checked against the evaluator interface;
these numerical jobs were not executed as part of this packaging check.

The ordinary second-derivative tail can also be recomputed separately from
the standalone paper root:

```sh
"$ERGODIS_TOOLS" symmetric-power-l tail \
  --curve 0,0,0,-3024,-26136 \
  --local verification/family-heights/derivative/local.txt \
  --cutoff 10000000000 --twice-s 6 --bits 3 \
  --derivative-order 2 --smoothing 1 --cutoffs 10000000000
```

The expected row at cutoff $10^{10}$ has upper bound
`7.41777149153911766e-3`. This is the ordinary derivative tail, including
both the scalar and quadratic moments.
