# The 16-line quotient on the hyperplane x = 0

Enter the pinned shell with `nix develop ~/src/ergodis/nix` before running the commands below. Its Rust compiler matches the cached Ergodis library. A rustup compiler with the same version number can reject that library with E0514.

Native Ergodis verifies, for both marked cubics modulo 23, that the four graph-line equations have a 16-dimensional affine coordinate algebra on the named hyperplane $x=0$. The corresponding hyperplane sections are smooth. Their graph-line algebras are finite étale and give a nonempty finite étale locus in the family of hyperplanes through the base line.

Use the coordinates and the marked parameter $s=(t+6)/t$ of [Paper B, Edge maps](../../../papers/sym5-fano-selmer/sections/02-fano-cycles.tex). At the prime with $s\equiv9$, the two markings $s$ and $27/s$ have residues 9 and 3, respectively. The corresponding values of $t$ are 18 and 3. For the hyperplane $x=0$ the cubic equation becomes
\[
P(a,b)+L_y(a,b)y^2+L_w(a,b)w^2=0,
\quad
P=t(a^3+a^2b-2ab^2-b^3)-3ab(a+b),
\quad
L_y=ta+(t+3)b,\quad L_w=-(t+3)a-3b.
\]
The base line is $a=b=0$ on this hyperplane. A line skew to it is a unique graph $y=y_0a+y_1b$, $w=w_0a+w_1b$. Substitution and coefficient comparison in $a^3,a^2b,ab^2,b^3$ gives four affine quadrics in the graph coefficients.

## Length and reducedness

The leading homogeneous quadrics are the four coefficients of $L_y(y_0a+y_1b)^2+L_w(w_0a+w_1b)^2$. In degrees 2 through 5 the ranks of all their monomial multiples are $4,16,34,56$ in both cases. Full rank in degree five excludes any common nonzero solution over the algebraic closure. Independently, the determinant of $L_y,L_w$ in the table below is nonzero. A nonzero common solution would make $-L_w/L_y$ the square of a ratio of two binary linear forms. This rational function has a simple zero and a simple pole, so that is impossible even over the algebraic closure. The four homogeneous quadrics thus form a regular sequence. Their Hilbert function is $1,4,6,4,1$, also verified by the ranks in these degrees. For the affine quadrics, homogenize with one extra variable. The four homogenizations together with that variable form a homogeneous system of parameters in a polynomial ring, hence a regular sequence. The homogenizing variable is therefore a nonzerodivisor modulo the four equations, so the affine quotient has the same associated graded algebra and length 16.

| Marking $s$ | $\det(L_y,L_w)$ | Discriminant of $P$ | $P(-t-3,t)$ | $P(-3,t+3)$ |
|---|---:|---:|---:|---:|
| 9 | 19 | 18 | 6 | 17 |
| 3 | 4 | 6 | 10 | 13 |

These distinct checks certify smoothness over the algebraic closure. At $a=b=0$, the $a,b$ derivatives cannot both vanish because the coefficient rows of $L_y,L_w$ are independent and $y,w$ are not both zero. Away from the base line, if one of $L_y,L_w$ vanishes, the other derivative in $y,w$ would force the corresponding graph coordinate to vanish at a singular point. The cubic equation would then require $P=0$, which the last two columns exclude. If both linear forms are nonzero, a singularity requires $y=w=0$ and a multiple root of $P$, which its discriminant excludes.

The graph-line equations describe the open Fano scheme of lines skew to the base line on this smooth cubic surface. A line on a smooth cubic surface has self-intersection $-1$, so its normal bundle in the surface is $\mathcal O_{\mathbf P^1}(-1)$ and its Fano tangent space vanishes. Thus all 16 geometric points are reduced. Smoothness of the section and full rank in degree five persist on an open of the parameter space $x=Aa+Bb$. The same regular-sequence and normal-bundle arguments apply on that open. The same calculations also give a characteristic-zero lift of the specialization, since all the certificates used here are nonvanishing conditions for equations defined in characteristic zero and integral at this prime.

## Replay

Run `bash notes/C1339/mixed-sum/line-algebra-replay.sh --check "$ERGODIS_RLIB"` from the repository root. The environment variable names a compiled native Ergodis library compatible with the replay compiler. The certificate was generated using Rust 1.95.0. The source, wrapper and certificate contain 3518, 639 and 332 bytes, respectively. The checker uses native Ergodis canonical row bases over $\mathbf F_{23}$ and replays the exact ranks plus the four modular smoothness quantities. The smoothness proof supplies a separate geometric check of the reduced 16-point fiber. The certificate addresses the line algebras used as input to the elimination.
