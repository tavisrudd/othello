# Green-pairing verification at 176c2

Assuming the three geometric identifications stated below, the replay gives the following enclosures for the two marked Fano traces at $`u=7`$, $`z=-11`$, in the arithmetic frames of the paper. The absolute error in each displayed number is below $`6\cdot10^{-31}`$.

| Pair | Archimedean height | Sum over all places |
| --- | ---: | ---: |
| $`AA`$ | −115676.141048324821109479050292129084 | −115676.141048324821109479050292129084 |
| $`AB`$ | −959.761219723100014688178837902419 | −959.761219723100014688178837902419 |
| $`BB`$ | −1144.579728876105131953396072705621 | −1118.149594313705314401068872379605 |

The absolute determinant $`R`$ lies between $`128422088.586074980635`$ and $`128422088.586074980636`$. The number $`1/(2^{13}11^3)`$ is identified from the computed quotient. With a bracket for $`\kappa=L''(\operatorname{Sym}^5 E,3)/(2\Omega)`$ of relative width below $`10^{-7}`$, `recognition.py` compares the quotient interval with bands about the numbers $`2^k5^j(810/1331)a/b`$ defined there. No band meets it at reduced heights $`10`$ and $`100`$. At height $`1000`$, the quotient interval lies inside exactly one band, centered at $`1/(2^{13}11^3)`$. Exact equality between $`\kappa/R`$ and the center remains open.

## Replay

From the paper directory, with Python 3.11 or later and `uv` on the path, run

```sh
uv run --no-project --with-requirements verification/green/requirements.txt python verification/green/replay.py
```

The default command regenerates the independent 18-by-14 source fit and reciprocal period-matrix check, the complex Green enclosures from the exact source and connection, the $`11`$-adic cup, the degree and cusp exponent bounds, the finite-box cusp separation, the period interval, and the recognition result. The checks are deterministic and run one process at a time. Python-FLINT 0.9.0 supplies outward-rounded Arb and Acb balls and exact integer and rational arithmetic. Each fresh output is compared with its retained certificate. The source fit took about two minutes on the current host. The complex calculations took about four minutes for the mixed term and three minutes for the diagonals on the reference host. `SHA256SUMS` and `FILE-SIZES` identify the code and certificate version. The command runs independently of other checkouts.

Add `--fast` to use the retained source-fit certificate and complex Green balls and rerun the arithmetic and recognition checks. To replay only the variable-source fit, run `uv run --no-project --with-requirements verification/green/requirements.txt python verification/green/source_fit.py` from the paper directory. Add `--pari` to repeat the earlier numerical comparison with PARI/GP 2.17.3 on a 64-bit Linux host. The optional PARI check uses one thread, up to 3 GB of PARI stack and a 300-second timeout for each of the two precisions. Set `GP` if the executable is outside the path.

## Geometric inputs

The source identification and the pairing and frame comparisons are geometric inputs. Their arguments and checks are detailed in the [frame supplement](../frames/README.md). The identified geometric source supplies exact monodromy compatibility independently of the small computed residual. The variable-source 18-by-14 fit compares four independently varying complex coefficients and six real primitive coordinates with the proposed source. The fixed-source six-column solve instead encloses the primitive coordinates and checks the full residual; small residuals alone do not prove exact compatibility. The Green replay takes these identifications and the finite-place inputs below. The full marked traces use $`Q_E(\omega,\eta)=4`$ in elliptic algebraic de Rham cohomology, with Abel–Jacobi lifts scaled by $`(2\pi i)^{-3}`$. The projected full traces are the two generators of the paper, which uses a half-trace on the doubled marked class.

The source identification uses the exact branch derivatives $`75/64`$ at the chordal degeneration and $`-45/64`$ at the five-cusp degeneration, together with Betti reality and a geometric denominator bound. The resulting source in $`X=u^2`$ is


```math
\begin{aligned}
z&=(5X-729)/(X-5),\\
C(z)&=z^5+287z^4+13810z^3+278550z^2+1792125z+1366875,\\
P_*(X)&=11664(X-5)^5 C(z).
\end{aligned}
```


Its leading coefficient is $`223948800000`$, and $`P_*(27)=1346200212461322240`$. The point $`X=27`$ is the type-II cusp $`z=-27`$. At the smooth CM anchor $`z=27`$, one has $`u=i\sqrt{27}`$. The $`B`$ source is the Fricke transport of the $`A`$ source under $`u\mapsto27/u`$.

The height comparison uses the single-path Chen identity. For holomorphic lifts $`v_i`$ and their real Hodge representatives $`\sigma_i`$, the smooth potential is $`-2\pi\operatorname{Im}(L+\int J)`$ with $`L=\operatorname{sym}Q(v_i,\sigma_j)`$ and $`J=\operatorname{sym}Q(v_i,dv_j)`$ for the normalized alternating pairing $`Q`$. Here $`\operatorname{sym}`$ is the mean over the two index orders. In the deck norm-one frame, the mixed function has zero boundary masses and value zero at the smooth CM anchor. The individual $`AA`$ function has mass $`82080`$ at each of $`u=\pm\sqrt5`$ and value zero at $`u=\infty`$. The individual $`BB`$ function is the Fricke pullback of $`AA`$ divided by $`243`$. These frame and pairing conventions determine the residue subtractions and the principal-part gauge cancellations.

## Complex continuation

- `certificates/source-fit.txt` records three period loops at 170 decimal digits and Taylor order 360, the 18-by-14 variable-source fit, its full-rank interval solve, and the candidate residual. Its output reproduces the source-fit portion of the original stage-B certificate; the singular value is a midpoint diagnostic.
- `certificates/reciprocal.txt` isolates the four integer entries of the degree-three pushforward matrix from interval period matrices at 120 decimal digits and Taylor order 255; its determinant is 3.
- `certificates/mixed.txt` uses the exact $`A`$ polynomial and reciprocal $`B`$ source. Elliptic periods start at $`X=0`$ with the three ordered real roots. Three loops recover the integral elliptic monodromy and determine the six real primitive coordinates under Betti reality. The solution uses a nonsingular interval normal matrix and checks the full rectangular residual. The mixed paths run from $`7`$ to $`i\sqrt{27}`$, with a detour through $`7+3i`$ and a continuation to the reflected endpoint $`-7`$. The calculation uses 210 decimal digits and Taylor order 440. The three signed enclosures give the same rounding to 30 decimal places.
- `certificates/diagonal.txt` starts at the type-II cusp in the good coordinate $`u=\sqrt{27}+r^6`$. The regularized primitive starts at zero for the height difference by type-II monodromy and real flat-shift invariance. Equianharmonic complete elliptic integrals give the oriented starting period basis, with determinant $`8\pi i`$ in the chosen frame. The $`AA`$ path goes through $`u=7`$ to $`s=0`$ in the regularized coordinate $`s=1/u`$, via $`s=1/7+i/20`$ and $`i/20`$. The reciprocal endpoint for $`BB`$ is $`s=7/27`$, reached by a detour at the same imaginary height. The calculation uses 240 decimal digits and Taylor order 260. Its cusp enclosure gives $`\left|h_{AA}^{\mathrm{ind}}(-27)+69984\log 3\right|<9.96\cdot10^{-133}`$.

The Taylor recurrences solve the connection by division by the shifted denominator on each disc. Pole distances or direct bounds on the denominator certify the discs. The Cauchy tails have geometric ratio $`1/2`$ for mixed continuation and $`1/4`$ for the direct diagonal paths. The algorithm propagates period errors by the elliptic connection norm, derivative errors by a degree-five tensor bound, and cup errors by the sum of absolute pairing coefficients. The final Hodge projection and log terms operate on balls. The distinct paths test continuation using the same connection, sources and numerical implementation.

## Arithmetic frame conversion

Write $`f_{\mathrm{ind}}|_7=\lambda_{ij}f_7`$ for the comparison with the arithmetic-frame function. Add $`\log|\lambda_{ij}|/7680`$ to the individual Green height.

- For $`AB`$, the common compactification compares the parabolic cup to the arithmetic probe. Its 11-adic contribution to the target-frame correction is $`+144\log 11`$. The normalized rational function has abscissa norm $`G^2`$. The target is a unit at primes outside $`\{2,3,7,11\}`$; the local mixed models give equal contents at 2, 3 and 7 in the arithmetic chart.
- On the type-II fibre, the $`AA`$ function restricts to a nonzero rational constant $`c`$ with $`\log|c|=-7680 h_{AA}^{\mathrm{ind}}(-27)`$. The only possible prime exponents are at $`2,3,5`$, with absolute value below $`2^{184}`$. The monodromy and good-model comparisons give $`v_2(\lambda_{AA})=v_2(\lambda_{BB})=0`$, $`v_3(\lambda_{AA})=0`$, $`v_3(\lambda_{BB})=2v_3(c)/243`$, $`v_5(\lambda_{AA})=v_5(c)`$, and $`v_5(\lambda_{BB})=v_5(c)/243`$. The nodal comparison gives $`v_{11}(\lambda_{AA})=0`$ and $`v_{11}(\lambda_{BB})=-7680(82080/243+496/45)`$. These primes exhaust the contributions.
- The finite height is $`(496/45)\log 11`$ on $`BB`$ and zero on the other two entries.

The exact Laurent recurrence checks $`\mathrm{cup}\equiv144\pmod{11^{90}}`$, with both square roots of $`5`$ and $`27`$ reducing to $`7`$, in the chart $`z=(5+27x)/(1-x)`$, $`x=y^2`$. The $`j`$-th residue term has order at least $`j-v_{11}((2j+5)!)\ge(8j-5)/10`$, giving a cutoff after 114 terms. The opposite sheet gives the negative value. A 25-digit repeat checks overlap, and the $`AA`$ Laurent residue gives the exact normalization check $`67500`$. Rational degree propagation gives $`|m|\le123935208059881234676869421978048318668800`$ from the graph bounds, in which the unique integer satisfying the congruence is $`m=17694720`$. The complete mixed correction is $`144\log 11`$.

The cusp check propagates the degree and coefficient bounds in the incidence graph, then uses the prime support and valuation bound on $`c`$. Rounding scaled $`\log 2,\log 3,\log 5`$ to integers gives an error below $`1/2`$ for each logarithm. The checked unimodular lattice basis and its exact rational right inverse bound every integer coordinate of a possible exponent difference by less than $`1/2`$. This gives $`|c|=3^{537477120}`$. The arithmetic $`BB`$ correction is $`(4423680\log 3-2678784\log 11)/7680`$. The determinant includes the finite $`BB`$ term.

## Leading coefficient and recognition

The analytic input $`40.146790\le L''(\operatorname{Sym}^5 E,3)\le40.146793`$ comes from the central derivative error-budget table in §6 of *Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric Fifth Power of an Elliptic Curve*. For the Dummigan–Watkins representative $`\Omega=u_+^6|u_-|^3/(2\pi)^3`$, the periods are the primitive real and anti-real periods of $`y^2=x^3-x^2-77x+289`$. The fixed-point calculation uses bisection for the real root, the arithmetic–geometric mean for both elliptic periods, and Machin's formula for $`\pi`$. It gives the outward comparator bracket $`11.7780045106<\kappa<11.7780053908`$ from the imported derivative interval.

The earlier PARI/GP calculation differentiates the continuation of the finite-prime Euler product given by `lfunsympow(E,5)` at $`s=3`$. It checks conductor $`2^{12}11^5`$, sign $`+1`$, gamma shifts and the primitive periods of the tilted lattice. Its 128- and 176-bit runs agree on $`\kappa\approx11.77800487273092113792998774925`$ at the 29 fractional places retained in `certificates/pari.txt`. The [analytic replay](../analytic/README.md) supersedes this decimal comparison with certified derivative and ratio intervals. The original recognition bands use the derivative error budget and the fixed-point period enclosure.

The height of $`x=n/m`$ is the maximum of its coprime positive numerator and denominator. At $`H=10,100,1000`$, enumerate all such integers up to $`H`$, retaining $`7\nmid nm`$ and even valuations away from $`2`$ and $`5`$. For each eligible fraction and $`j_5\in\{0,1,2\}`$, fold $`(810/1331)5^{j_5}x`$ into $`[1,2)`$ and retain the earliest eligible height of each center. This accounts for all integer dyadic shifts and gives $`13,29,491`$ centers per octave. The band for $`d`$ is $`[d/(1+4\epsilon),d(1+4\epsilon)]`$ with $`\epsilon=10^{-6}`$ for the first 29 centers and $`10^{-7}`$ for the 462 added at height $`1000`$. The exact comparison enumerates only those dyadic lifts that can intersect the quotient interval. It gives the witness $`x=1/405,\ j_5=0,\ k_2+j_2=-14`$, which leaves the local Tamagawa exponent undetermined.
