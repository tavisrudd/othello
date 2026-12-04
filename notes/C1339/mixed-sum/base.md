# The raw bases and the mixed target translation

**Proved by exact calculation.** Write \(O\) for the elliptic origin.
For a marking \(s\) equal to either \(\sqrt{-11}\) or \(27/\sqrt{-11}\),
the raw star at the universal base line is
\[
(f_{05},f_{15},f_{25},f_{35},f_{45})(\ell_0)=(A_s,A_s,B_s,B_s,O),
\]
where
\[
\begin{aligned}
 A_s={}&\big(3(s^4+22s^2+96s+153),
             -108(s^4+8s^3+30s^2+88s+81)\big),\\
 B_s={}&\big(3(s^2+3)(s^2+19),108(s^4+22s^2-7)\big).
\end{aligned}
\]
These use Paper B's positive convention for the second coordinate
in its map from the incidence curve to the root curve.

## Reduction to two edge values

The minimal model of \(E\) is \(y^2=x^3-x^2-77x+289\). Its
two-division polynomial is irreducible over \(\mathbb Q\) by the
rational root test, since none of \(\pm1,\pm17,\pm289\) is a root.
Its roots still have degree three over the quadratic field
\(K=\mathbb Q(\sqrt{-11})\). The odd-degree isogeny on the \(z\)
side and the isomorphism on the \(w\) side identify the corresponding
two-torsion with \(E[2]\), so neither root curve has a nonzero
\(K\)-rational two-torsion point. Paper B's triangle constants
are therefore zero, and \(f_{ij}=f_{i5}-f_{j5}\) on these marked
surfaces. The involution \(q\mapsto -q\) fixes \(\ell_0\), exchanges
labels 4 and 5 and exchanges labels 2 and 3. Thus \(f_{45}(\ell_0)=O\)
and \(f_{25}(\ell_0)=f_{35}(\ell_0)\). The involution
\(q\mapsto 1/q\) fixes \(\ell_0\) and exchanges labels 0 and 1
and labels 4 and 5, so \(f_{05}(\ell_0)=f_{15}(\ell_0)\).
[Paper B, proposition on edge maps](../../../papers/sym5-fano-selmer/sections/02-fano-cycles.tex).

## Incidence charts

To evaluate \(f_{i5}\), apply \(g^{-1}\) to the base line and use
the residual conic for \(f_{45}\). The label order is
\((\infty,0,1,4,2,3)\). The two chosen matrices have determinant
one in \(\mathbb F_5\) and send the ordered pair \((4,5)\) to
\((i,5)\). Here \((a,b,x,y,w)\) are Paper B's pencil
coordinates, with the last \(w\) standing for a coordinate on the
cubic.

| \(i\) | Matrix entries \((a_g,b_g,c_g,d_g)\) | \((a,b,x,y,w)\) on \(g^{-1}\ell_0\) |
|---|---|---|
| 0 | \((1,1,3,4)\) | \((1-n,n,n+1,n,1)\) |
| 2 | \((0,2,2,3)\) | \((-n,1,n,-1,n+1)\) |

The linear forms \(a,b\) are independent on each line, so both
lines are disjoint from the base line of the residual-conic projection.
Put \(t=6/(s-1)\). Substitution into \(q(n)=L_yL_w-t^2x^2\) gives
\[
\begin{aligned}
q_A(n) &= -t(t-3)n^2-(t^2+3t+9)n-t(2t+3),\\
q_B(n) &= -(nt-3)((2t+3)n-t-3).
\end{aligned}
\]
Both leading coefficients and discriminants are nonzero at the
two markings, so both incidence points lie on the given affine
charts and are distinct. The resultants of \(q\) with \(L_w\) and
with \(wL_w+txy\) are nonzero, so normalization is defined and
the chosen point over each conic parameter lies on a unique
residual line.

Specifically, work modulo \(q\) and set
\[
 u=\frac{tx}{L_w},\qquad r=\frac{w+uy}{L_w},\qquad
 X=\alpha u^2+\frac{\beta}{3},\qquad Y=\alpha r.
\]
Here \(\alpha,\beta\) are the leading coefficients of Paper B's
cubic \(f(v)=\alpha v^3+\beta v^2+\gamma v+\delta\). Multiplication
of \(X,Y\) by \(k^2,k^3\), respectively, gives the root-curve
coordinates, where \(k=18(s^2+3)/(s-1)\).
Write \(X=X_0+X_1n\) and \(Y=Y_0+Y_1n\) after reduction.
The replay checks \(X_1\ne0\) at both markings, so the two endpoints
have distinct chord abscissae. The slope in the unscaled coordinates
is \(M=Y_1/X_1\), and the unscaled sum is
\[
 x_{\rm sum}=M^2-2X_0+X_1\frac{[n]q}{[n^2]q},\qquad
 y_{\rm sum}=M(X_0-x_{\rm sum})-Y_0.
\]
Rescaling and substituting \(t=6/(s-1)\) yields \(A_s,B_s\)
above. The incidence formulas are Paper B's, including the sign of
the ordinate. [Paper B, residual conic and edge maps](../../../papers/sym5-fano-selmer/sections/02-fano-cycles.tex).

## Minimal target coordinates

Now fix \(s=\sqrt{-11}\) and write \(r=27/s\). The transports
\(\eta_z=\kappa_0\phi_z\) and \(\eta_w=\kappa_0\kappa_w\) give the
following points on the minimal model.

| Point | \(x\) | \(y\) |
|---|---|---|
| \(\eta_z(A_s)\) | \((281-7s)/50\) | \((-123+56s)/125\) |
| \(\eta_z(B_s)\) | \(0\) | \(-17\) |
| \(\eta_w(A_r)\) | \((465-33s)/98\) | \((957+418s)/343\) |
| \(\eta_w(B_r)\) | \(2032/441\) | \(-30437/9261\) |

The mixed based sum is the raw sum minus the rational tuple
\[
 \big((8,11),(8,11),(21/4,11/8),(21/4,11/8),O\big).
\]
This translation is nonzero in the standard Weierstrass chart.
A chart in coordinates centered at the tuple absorbs the
translation and moves the omitted polar locus in each factor
to the corresponding translated origin. The bases cancel in the
same-marking difference control.

## Replay

Run from the Othello root with SymPy 1.14.0.

```sh
uv run --offline --with sympy==1.14.0 python notes/C1339/mixed-sum/base-replay.py --check
sha256sum -c notes/C1339/mixed-sum/base.sha256
```

The replay verifies the transported lines on the cubic, reduces the
incidence points by exact rational polynomial arithmetic, and checks
the generic endpoints and their sum independently against the
root-curve equation. It checks nonvanishing of the chart factors
at both markings and verifies the raw, transported, and summed
points in the specialized field. In the numerical-field portions of
the output, a coordinate is stored as its two rational coefficients
in the basis \((1,s)\), with \(s^2=-11\).
The replay script has 7109 bytes and the output has 2532 bytes.
[Exact output](base-output.json).
