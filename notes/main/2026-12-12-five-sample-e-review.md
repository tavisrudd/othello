# C1446 · Five-sample period comparison from the returned report

12 December 2026 · Private handoff to the C1446 team. No edit to the team's proof or release scope.

## Which argument was reviewed

Read `~/Downloads/E-five-sample-C1446-referee-report.md` in full, SHA-256 `2d2d3b06e7dacddc26a223eb4a1130c7976935fb8db08aa29ac958e6f157f41c`. Both supplied files in the original E packet agree with the manifest and source at `0a2fadbfb4e7`. The referee recommends declining that proof and inviting a new submission. The exhibited pencil lacks the required torsion, and a scale inferred from the target does not prove it.

The returned appendix supplies a **different proof candidate**. Preserve its provenance. It uses the two embeddings of the model and a denominator bound for a squared ratio. It would eliminate the need to find equations for the isomorphism. Review this route before spending more time on the fibration search. Keep the original geometric fallback. No independent public priority or imported-source verdict here.

## Inputs missing from the packet

**Statistical normalization.** Use $m_j=5^{-1}\sum_i(Z_i-\bar Z)^j$ for independent standard normals, $G=m_3/m_2^{3/2}$ and $d_5=f_G(0)$. The residual direction $U$ is uniform on the unit three-sphere in $\sum x_i=0$. Thus $G=\sqrt5\,p_3(U)$ for $p_j=\sum x_i^j$. Zero is regular. At a critical point $3x_i^2=\lambda+2\mu x_i$ gives at most two values. Zero mean and zero third moment would then require equal multiplicities for two nonzero opposite values, impossible for five.

The mass of $\delta(p_1)\delta(p_2-1)\,dx$ is $2\pi^2/(2\sqrt5)$ by radial integration. The factor $1/\sqrt5$ from the density of $\sqrt5\,p_3$ cancels the remaining $\sqrt5$ in the normalization. In each ordered chamber $|\det De|=|V|$ for the elementary symmetric functions and Vandermonde. Newton's identities give the three diagonal derivatives $1,-2,3$ from $(e_1,e_2,e_3)$ to $(p_1,p_2,p_3)$. Hence
\[
 d_5=\pi^{-2}\int\delta(p_1)\delta(p_2-1)\delta(p_3)\,dx
     =\frac{120}{6\pi^2}\int_{\mathcal P}\frac{db\,dc}{\sqrt{\Delta}}
     =\frac{20T}{\pi^2}.
\]
Here $b=e_4,c=e_5$, and the real-root polynomial is $X^5-X^3/2+bX-c$. At a tie $x_i=x_j$ the tangent direction $e_i^{\rm std}-e_j^{\rm std}$ lies in the slice and is transverse to that equality, so the chamber walls are null. This checks the match to comment 1 directly. See `notes/C1446/2026-12-11-c1446-d5-closed-form.md` §2.1.

**The modular normalization without a numerical root number.** Put
\[
 f(\tau)=\eta(\tau)^2\eta(2\tau)\eta(4\tau)\eta(8\tau)^2,\quad
 P_0=\int_0^\infty f(iy)\,dy,\quad H=\Gamma(1/8)\Gamma(3/8).
\]
The positive imaginary-axis transformation $\eta(i/x)=\sqrt{x}\eta(ix)$ gives $f(i/(8y))=(\sqrt8\,y)^3 f(iy)$. The substitution $y\mapsto1/(8y)$ and Mellin continuation give
\[
 P_0=\sqrt8\int_0^\infty y f(iy)\,dy=\frac{\sqrt8}{4\pi^2}L(f,2)
     =\frac{H^2}{192\sqrt2\,\pi^3}.
\]
The last step uses the Rogers–Wan–Zucker value $L(f,2)=H^2/(192\pi)$ identified in the same note §2.2. In the modulus convention put $k=\sqrt2-1$. With the imported value $K(k)^2=(2+\sqrt2)H^2/(128\pi)$, this is $kK(k)^2/(3\pi^2)$. These are the two external special values to check against their exact source conventions. The density evaluation in terms of $K$ only needs the statistical factor and the chamber identity. If $T=4kK(k)^2/15$, the two expressions give $d_5=16P_0$ and Euler reflection gives $d_5=H/(6\pi\Gamma(5/8)\Gamma(7/8))$.

## Checks for the new route

1. **Real marking.** Use the twisted action preserving $db\wedge dc/V$. The graph pushes the real class to one with real period $240T$. This selects the $2T$ axis over the $2\sqrt2T$ axis. The determinant alone would leave ambiguous binary lattices. The 3-primary discriminant group is essential.
2. **Torus.** Use $y^2+txy+\beta t^2(t-1)^2y=x^3$ and $\Omega=dt\wedge dx/(2y+tx+\beta t^2(t-1)^2)$. Displace the radius from one. The vanishing sphere avoids persistent components and the section. Continue along a simple loop about $z=1$ avoiding zero. One transverse intersection identifies the primitive hyperbolic plane and fixes the two CM markings. A separate local check of Appendices A–B found no blocking defect under the stated imports.
3. **Conjugates.** The two real multipliers have different normalization factors. Conjugate the algebraic isomorphism and scalar, never a transcendental period. The norm-12 axis is unique up to sign. Thus the two algebraic values $\rho_\pm^2/b_\pm$ coincide with one positive number $R=(T/T_*)^2$, which is rational. Here $T_*=4kK(k)^2/15$.
4. **Arithmetic.** At the chosen place above five the difference $463-182\sqrt6$ has valuation six, cancelling the denominator of $\beta_-$. The corresponding $b_-$ has valuation $-2$. A lower bound $v_5(R)\ge-1/2$ implies integrality by rationality. At two the source contributes valuation one and the target lower bound is $-3/2$, giving $v_2(R)\ge-3$. These implications require the local differential estimate in Appendix C.
5. **Endgame.** Once $8R$ is integral, $7/8<R<9/8$ forces $R=1$. No high-precision recognition or choice between nearby unrestricted indices is needed. Independently check the low-precision AGM inequalities of Appendix D or replace them with a replayed certified interval. No numerical outputs have been rerun for this handoff.

## A shorter local estimate

The independent Appendix C check found the proposed $8R\in\mathbb Z$ argument sound assuming Appendix B. It also supplied this way to avoid Hensel lifting in the difficult case. These refinements postdate the returned report.

Use the source valuation and the normalized target equation $Y^2=F(X)=X(X^2+AX+B)$ in Appendix C. Thus $A,B$ are integral functions of the base variable $s$ at this valuation, at least one a unit. The scale of valuation $-h/2$ has already been extracted. Let $v(ds)\ge d$, $e=v(2)$, $y=v(Y)$. Two identities suffice,
\[
 F_X=Y^2/X+X(2X+A),\qquad
 F_X\,ds\wedge dX=2Y\,ds\wedge dY .
\]
The second holds because coefficient differentials wedge to zero with $ds$. We need $v(ds\wedge dX/Y)\ge d-e/2$. For $v(X)<0$, $y=3v(X)/2$, and for integral $X$ with $y=0$ the direct derivative bound suffices. Now let $y>0$.

* If $v(X)>0$ and $B$ is a unit, $F_X$ is a unit. Otherwise $A$ is a unit. If $v(X)\ge y$ the direct estimate works. If $0<v(X)<y$, the two terms for $F_X$ have valuations $2y-v(X)$ and $v(X)$, so differentiation gives at least $d+e+y-v(X)$.
* For $X$ a unit put $Q=X+A/2$. Then $ds\wedge dQ=ds\wedge dX$. If $e+v(Q)<2y$ the differentiated estimate is at least $d+y-v(Q)$. This suffices when $v(Q)\le y$. For $v(Q)>y$ the direct bound using $dQ$ suffices. In the other case $v(Q)\ge2y-e$ gives at least $d+\max(-y,y-e)\ge d-e/2$ using both expressions.

The direct bound using $dQ$ in the first branch is worth making explicit. The inequality $e+v(Q)<2y$ alone does not imply $v(Q)\le y$.

**Optional stronger separation.** Equality $v_2(R)=-3$ in the appendix estimates requires $v(s)=v(s-4)=2$, $h=5$ and an actual loss in the unit-$X$ case. Set $s=4w$ and normalize with $\kappa^2=2^5$. At infinity the coefficients before normalization are $-s^2(500-225s+27s^2)$ and $3125s^3(4-s)^2$. After division by $\kappa^2,\kappa^4$ they reduce to $0,\bar w^3(1-\bar w)^2$. Since $Y$ reduces to zero, $\bar X^2=\bar w^3(1-\bar w)^2$. Both $\bar w$ and $1-\bar w$ are units, so $\bar w$ is a square. Lifting a square root and differentiating shows $v(dw)>0$, hence $v(ds)>2$, excluding equality. Rationality would then give $4R\in\mathbb Z$. The weaker bound is already sufficient.

## Appendix D · enclosure check

A separate hand check found the derivative estimates sufficient for $H'>0$ and $3(H')^2-2HH''>0$. Thus $J$ decreases and is convex, so the midpoint rule gives a lower bound and the trapezoidal rule gives an upper bound. The tail estimates with coefficient $0.356$ and upper bound $0.0135$ also pass.

On the right, spell out $q^2-s^2=4B\ge0$ and $q>0$, which justify $H\le q+s$. Integrate $(q+s)''\le875$ using $(q+s)'(0)<16$ and $h\le1/80$ to obtain $q+s\le1/4+25h$.

The weighted sums allow the stated $0.003$ errors. This checks the implication from the table. The AGM entries and $T_*$ still need independent certification. Conditional on those bounds and the ratio identity, $8R\in\mathbb Z$ already forces $R=1$. There is no need to depend on the optional stronger separation.

## Mystery ledger · ej + tt

The lost scale has a proposed independent determination. The statistical normalization matches exactly, and eta inversion removes reliance on a numerical functional-equation sign. Pending are an independent check of the full argument and numerical certification of the enclosure inputs, a check of the stated geometric and special-value imports, and the owning team's Lawford comparison. The old two-step fibration remains an obstruction for that pencil alone. Nothing here authorizes releasing a density formula.
