# A square circuit for the mixed sum over the first four coordinates

The [circuit](chart-circuit.json) presents the generic mixed fiber over
\(K(E^4)\), with \(K=\mathbb Q(s)\) and \(s^2=-11\). It specifies
13 equations in 13 variables and polynomial lifts of the fifth
coordinate. The [difference control](chart-control.json) uses the
same presentation with both markings set to \(s\) and the right
elliptic point negated. The two base translations cancel.

## Source and target coordinates

For each marking, use a line in the graph chart
\[
 x=Aa+Bb,\qquad y=Ca+Db,\qquad w=Ea+Fb.
\]
The pairs of graph variables have prefixes z_ and w_ for the
markings \(s\) and \(27/s\). Four coefficients of the restricted
cubic vanish for each line. The coefficient field has inputs
\(X_i,Y_i\), \(0\leq i<4\), with \(Y_i^2=X_i^3-X_i^2-77X_i+289\).
The thirteenth variable \(U\) inverts the product of chart factors.

For edge \(i5\), apply the stored permutation to the six coordinates
of each vector on the line, giving \(g^{-1}\ell\) where \(g(4)=i\)
and \(g(5)=5\). The replay checks all five permutations against
the following matrices, in edge order. Each has determinant one
modulo five and acts by \(q\mapsto(a_gq+b_g)/(c_gq+d_g)\).

| Edge | Matrix entries \((a_g,b_g,c_g,d_g)\) | Permutation |
|---|---|---|
| 05 | \((1,1,3,4)\) | \((4,3,2,1,0,5)\) |
| 15 | \((1,3,1,4)\) | \((2,4,0,3,1,5)\) |
| 25 | \((0,2,2,3)\) | \((1,3,0,4,2,5)\) |
| 35 | \((2,2,2,0)\) | \((2,0,4,1,3,5)\) |
| 45 | \((1,0,0,1)\) | Identity |

In the transformed coordinates write
\[
v=L_y,\qquad j=L_w,\qquad q=tx,\qquad h=w.
\]
On the open set on which \(v,j\) are independent, write
\(q=\mu v+\nu j\), \(y=\xi v+\psi j\) and
\(h=\rho v+\sigma j\) by two-by-two linear solves. For the graph
basis use subscripts 0 and 1 to denote evaluation on its two rows.
With \(\Delta=v_0j_1-v_1j_0\), Cramer's rule gives
\[
 \mu=(q_0j_1-q_1j_0)/\Delta,\qquad
 \nu=(v_0q_1-v_1q_0)/\Delta.
\]
The same rule gives the coefficient pairs for \(y\) and \(h\).
With \(j=1\), put
\(u=q=\mu v+\nu\). The incidence conic gives \(v=u^2\), hence
\[
 \mu^2v^2+(2\mu\nu-1)v+\nu^2=0.
\]
The leading coefficient is \(\mu^2\) and the discriminant is
\(1-4\mu\nu\). The root sum is \((1-2\mu\nu)/\mu^2\) and the
root product is \(\nu^2/\mu^2\). In particular, reducing
\(v^2=((1-2\mu\nu)v-\nu^2)/\mu^2\) in the expanded residual
ordinate \(h+uy\) gives
\[
m v+n,\qquad
m=\rho+\mu\psi+\xi(\mu^{-1}-\nu),\qquad
n=\sigma+\nu\psi-\xi\nu^2/\mu.
\]
The branch point coordinates on the root elliptic curve are
\(x=x_{\rm lin}v+x_{\rm const}\) and \(y=y_{\rm lin}(mv+n)\),
where the constants are \(k^2\alpha,k^2\beta/3,k^3\alpha\)
as in [the base calculation](base.md). The chord slope is
\(y_{\rm lin}m/x_{\rm lin}\). The endpoint abscissae sum to
\(x_{\rm lin}(1-2\mu\nu)/\mu^2+2x_{\rm const}\).
Subtract this sum from the squared chord slope to obtain the third
abscissa, then negate the chord ordinate there.
The two raw stars are transported to the minimal elliptic model
before addition. The circuit uses Weierstrass secants to make the
raw sum and subtract
\(((8,11),(8,11),(21/4,11/8),(21/4,11/8),O)\).

## Localization and elimination

Let \(H\) be the product of the distinct polynomial gates listed as
nonzero factors. It contains the operands inverted by the
rational formulas, the conic discriminants, the norms of the
residual ordinates, and the final coordinate denominators. It
also inverts the numerator of each \(y_i+Y_i\) for the first four
output coordinates. After imposing \(x_i=X_i\), the elliptic
equation implies \((y_i-Y_i)(y_i+Y_i)=0\). This localization
recovers \(y_i=Y_i\) scheme-theoretically.
The last equation is \(UH-1=0\). For either coordinate of the
fifth point written \(N/D\), its polynomial lift is
\(NU(H/D)\), where \(H/D\) is the product with that exact
denominator gate removed.

This open chart is dense in the source. In each marking the first
exact line chart in [the base calculation](base.md) has independent
\(a,b\) and \(L_y,L_w\), and the coefficient \(\mu\) is
\(t(2t+3)/(t^2+3t+9)\ne0\). That chart also certifies distinct
conic points with nonzero residual ordinates. Edge equivariance
gives the corresponding nonempty open for each edge, and
geometric irreducibility gives their simultaneous nonemptiness
with the original graph chart. The raw edge maps are nonconstant,
so the Vélu and elliptic secant denominators vanish on proper
subsets. The mixed ordinate selectors on the actual graph
specialize to \(2Y_i\), nonzero at the generic point. Removing
these exceptional loci leaves the whole generic fiber over \(E^4\).
The contraction of the generic graph ideal to the fifth elliptic
factor gives its equation ideal over the first four coordinates.
For the [difference control](control.md) the analogous source has
degree six onto its image. A characteristic-polynomial eliminant
of a separating fifth-coordinate function therefore gives the
sixth power of the defining minimal polynomial in the control.
The contraction of the graph ideal instead gives its reduced
equation ideal.

## Circuit replay

From the Othello root run

~~~sh
uv run --offline --with sympy==1.14.0 python notes/C1339/mixed-sum/chart-circuit.py --check
uv run --offline --with sympy==1.14.0 python notes/C1339/mixed-sum/chart-circuit.py --control --check
~~~

The 2309 gates use only inputs, constants, addition and
multiplication. A constant is stored as rational coefficients in
the basis \(1,s\). Operands of each arithmetic gate are zero-based
gate indices. The output lists the equation gates, the 68
distinct chart factors, the coordinate numerator and denominator
gates, and the two fifth-coordinate lift gates. Its coarse total
degree bounds in the 13 variables are 3 for the first eight
equations, 6724 for the four projected coordinate equations,
and 135179 for the inverse equation and both lifts. They are
bounds from the uncancelled circuit, with coefficient inputs
assigned degree zero. Replay also checks both exact base incidences
at both markings against the independently derived root points.

The control uses 2303 gates and 69 distinct chart factors. Its degree
bounds are 3 for the eight cubic coefficient equations, 1640 for
the four projected coordinate equations, and 34923 for the inverse
equation and both lifts.

| File | Bytes | SHA-256 |
|---|---:|---|
| Generator | 12546 | 6dfa627f47aa36b7450723c18c3dab6c09b66305efd184e5df45c370deffe96a |
| Mixed circuit | 42951 | daae53d76c4e3acdf826fd89acd656e6d5df8f72b3342bf99d972f29eed1e59a |
| Difference control | 42614 | 97c04be65ae31738cd3ea41e441fdb0cbd44ac4dfef8c0fea909ebf2a9b2a615 |
