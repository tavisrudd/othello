# Certified uncompleted derivative for 176c2

For the arithmetic Euler product $L(s)=L(\operatorname{Sym}^5 E,s)$, the
224-bit control gives the following enclosure of $L''(3)/2$.

\[
\begin{aligned}
20.0733956171427784040111834213332074428179890944314797
&\le L''(3)/2 \\
&\le20.0733956171427784040111834213332074428179892983160264 .
\end{aligned}
\]

The absolute radius is less than $1.020\cdot10^{-43}$ and the relative
radius is less than $5.079\cdot10^{-45}$. The 192-bit primary run has
absolute radius less than $5.813\cdot10^{-40}$. The control changes the
working precision, coefficient cutoff, contour for the coefficient tail,
quadrature step, grid width, and Taylor order. It uses the same implementation.

## Normalization and exact coefficients

The model is $y^2=x^3-x^2-77x+289$. The local-factor and
continuation lemmas give conductor $N=2^{12}11^5$, functional-equation sign
$+1$, local factors $1$ and $(1-11^{-s})^{-1}$ at $2$ and $11$, and the
gamma factor $\prod_{j=0}^2\Gamma_{\mathbb C}(s-j)$, with
$\Gamma_{\mathbb C}(s)=2(2\pi)^{-s}\Gamma(s)$. They give the entire continuation
and vertical-strip boundedness of the completed product. The replay takes
these theorems as inputs. [Paper B, Section 6](../../../papers/sym5-fano-selmer/sections/06-analytic-order.tex)

For a good prime $p$, let $t_p=p+1-\#E(\mathbf F_p)$,
$S_0=2$, $S_1=t_p$, and $S_j=t_p S_{j-1}-pS_{j-2}$. Pairing the
roots $\alpha^{5-j}\beta^j$ and $\alpha^j\beta^{5-j}$ of the symmetric
power, where $\alpha\beta=p$, gives the reciprocal polynomial
$\prod_{j=0}^2(1-p^j S_{5-2j}X+p^5X^2)$. The program uses PARI's
exact elliptic trace routine and checks it against direct enumeration
through $47$ at good primes. Ergodis handles exact matrix structure in the
height calculation. The coefficient stream requires elliptic point counting
over finite fields, which is outside Ergodis's implemented domain. FLINT inverts the
local polynomials in exact integer arithmetic. The sieve multiplies the
prime-power coefficients for coprime factors. It skips all even indices
and sets all powers of $11$ to coefficient $1$.

With $Q=\sqrt N/(2\pi)^3$, use the rescaled completion
\[
  \Phi(z)=G(z)L(3+z),\qquad
  G(z)=Q^z\Gamma(1+z)\Gamma(2+z)\Gamma(3+z).
\]
Set $\beta=\log Q+5/2-3\gamma$ and $\beta'=\pi^2/2-9/4$.
The completion is even, and $G(0)=2$. Eliminating $L'(3)$ gives
\[
  \frac{L''(3)}{2}
  =\frac{[z^2]\Phi+(\beta^2-\beta')\Phi(0)/2}{2}.
\]
Enclosing both terms on the right gives the derivative independently of
central vanishing.

## Error bounds

For odd $k=1,3$, the residue theorem gives
$[z^{k-1}]\Phi=\pi^{-1}\int_{\mathbb R}\Phi(2+it)/(2+it)^k\,dt$.
The Hasse bound at good primes and the two proved bad factors give
$|a_n|\le d_6(n)n^{5/2}$, where $d_6$ is the sixfold divisor function.
On $\Re z=c$, the rotation of the three gamma integrals by an angle
$\vartheta\in(0,\pi/2)$ gives
\[
  \left|G(c+it)/(c+it)^k\right|
  \le B(c,k,\vartheta)e^{-3\vartheta |t|},\qquad
  B(c,k,\vartheta)=
  \frac{Q^c\Gamma(c+1)\Gamma(c+2)\Gamma(c+3)}
       {c^k\cos(\vartheta)^{3c+6}}.
\]
The product $D(c,k,\vartheta)=B(c,k,\vartheta)(1+1/(c-1/2))^6$ combines
the gamma bound and the zeta bound for the Dirichlet series.

- For the omitted coefficients $n>m$, shift the tail to
  the line $c=43$ or $46$. With $\vartheta=\pi/20$,
  its bound is $2B(c,k,\vartheta)m^{1-c}3^6/(3\pi\vartheta)$.
- At step $h$, apply the exponentially convergent trapezoid
  bound of Paper B on the strip $1\le\Re z\le3$.
  With $\vartheta=\pi/6$, its error is at most
  $2(D(1,k,\vartheta)+D(3,k,\vartheta))/(3\pi\vartheta(\exp(2\pi/h)-1))$.
- For nodes $|j|>J$, use $\vartheta=\pi/3$ and sum the
  geometric series with first term at $J+1$.
  This gives $2hD(2,k,\vartheta)e^{-3\vartheta h(J+1)}/(\pi(1-e^{-3\vartheta h}))$.
- To evaluate the finite Dirichlet series, each bin of integers has a center
  $b$ such that $|x|\le1$ for $x=32\log(n/b)$.
  For a bin of width at least two, its width is at most one sixteenth of
  its left endpoint $\ell$, so $b/\ell\le1+1/32$ and
  $(\ell+\mathrm{width})/b\le1+1/32$. Otherwise the center is the
  lone integer. We compute the real moments of $a_n n^{-5}x^r/r!$
  once for all nodes. The Taylor polynomial of degree $K-1$ for
  $\exp(-itx/32)$ has error at most $(|t|/32)^K/K!$, by the integral
  remainder along the imaginary axis. Summing this bound over coefficients
  gives at most $(5/3)^6(Jh/32)^K/K!$ at any node. We multiply it by
  $h/\pi$ times the sum of absolute gamma weights, including the
  doubled positive nodes.

Arb encloses every rounded calculation and widens the two completed
coefficients by these four errors before the final product and sum.
Each JSON output contains exact integer endpoints with denominator
$10^{52}$. The completed intervals use the displayed normalization of
$\Phi$, and `uncompleted_quadratic` encloses $L''(3)/2$. The four
entries per Taylor coefficient in `absolute_error_upper` are
nonnegative rational upper bounds on the separately derived errors.

## Replay

From the Othello repository root, with a C11 compiler, Python 3,
PARI 2.17.3, FLINT 3.6.0, and GNU coreutils, use

```sh
bash notes/C1345/analytic/replay.sh --check
```

Set `PARI_PREFIX` to the PARI installation prefix and expose FLINT's
`flint.pc` to `pkg-config`. On the recorded NixOS host GCC 15.3.0 was
used with the following paths.

```sh
export PARI_PREFIX=/nix/store/3zjg4rmw71l431zv6s4z5jpvlikqjg5h-pari-2.17.3
export PKG_CONFIG_PATH=/nix/store/163bhc7ifqvqmyc6l7fgn540xv8yz53l-flint-3.6.0/lib/pkgconfig:/nix/store/wjfai7nny77igkc51xj1izpz2gz6j366-gmp-with-cxx-6.3.0-dev/lib/pkgconfig:/nix/store/3x84h5a14zhnr2gvk0vmbp5671dixky8-mpfr-4.2.2-dev/lib/pkgconfig
```

The runner applies a 14-minute timeout and 3,800,000 KiB virtual-memory
limit to each single-threaded run. The recorded primary and control runs
took 23 and 30 seconds and peaked below 75 MiB each. Use
`--stdout primary` and `--stdout control` to regenerate the individual
certificates. The byte comparison replays both certificates. The
Python checker separately verifies overlap and the relative-radius
target using exact integer arithmetic, and checks containment in Paper B's
two published intervals for $L''(3)/2$.

The trusted boundary includes Paper B's local and analytic theorems, the
proof of the error bounds, the C program's implementation of them, PARI's
elliptic traces, FLINT's exact integer operations, and Arb's ball arithmetic.
`SHA256SUMS` pins the C source, replay and checker, and both certificates.

| File | Bytes |
| --- | ---: |
| `central_derivative.c` | 18,059 |
| `replay.sh` | 1,323 |
| `check.py` | 2,149 |
| `primary.json` | 882 |
| `control.json` | 855 |
