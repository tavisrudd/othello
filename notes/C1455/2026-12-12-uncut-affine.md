# C1455 · What the boundary adds to the sunset integral

12 December 2026. Private research. No change to `sunset-order` or its deposit. This deduction uses the closed-period theorem and local monodromy information. It has no priority clearance. The related large-momentum expansion and the earlier proposal of an inhomogeneous equation are discussed in `2026-12-12-vanhove-reading.md`. The issue here is minimality, including nonlinear relations over the closed solution field.

## Statement

Work in dimension two with unit powers, $n\ge2$, fixed positive masses and $s$ the external momentum squared. On the Euclidean branch use the normalization
\[
 I(s)=\int_{\mathbb R^{n-1}}\frac{dx_1\cdots dx_{n-1}}{S(x)-s},\qquad
 S(x)=\left(\sum_i m_i e^{x_i}\right)\left(\sum_i m_i e^{-x_i}\right),
 \quad x_n=0.
\]
This is the positive projective simplex integral. Substitute homogeneous coordinates $X_i=e^{x_i}/m_i$ and fix $X_n=1/m_n$. Dividing the projective volume by $\prod X_i$ leaves logarithmic volume up to orientation, taken positive. A nonzero constant normalization does not change the orders.

Let $L$ be the monic minimal closed operator in `sunset-order` and $d$ its order. With mass multiplicities $n_j$ put $B=\prod_j(1+\cdots+z^{n_j})$. Then
\[
 d=B(1)-[z^{\lfloor n/2\rfloor}]B-[z^{\lfloor(n-1)/2\rfloor}]B.
\]
Write $V$ for the closed solution space at an ordinary point and $K$ for the field generated over $\mathbb C(s)$ by a fundamental matrix of the closed equation. Use germs and continuations on a common covering space.

1. $LI=r(s)\in\mathbb C(s)\setminus\{0\}$. The least homogeneous linear order over $\mathbb C(s)$ is **$d+1$**. A monic operator is $(\partial_s-r'/r)L$.
2. On the vector space of branches the complex Zariski closure is the **full affine extension** $V\rtimes G$ in coordinates with origin $I$, where $G$ is the closed algebraic monodromy group. For $n\ge3$ the private C1458 identification gives $G=\mathrm{Sp}_d$ for odd $n$ and $\mathrm O_d$ for even $n$. The translation assertion needs only irreducibility of $G$.
3. $I,I',\ldots,I^{(d-1)}$ are algebraically independent **over $K$**. Even allowing the closed periods, their derivatives and polynomial nonlinearities, the least differential order is **$d$**. The equation in item 1 achieves it. The coefficient field has constant field $\mathbb C$. Independence also persists under algebraic extension.

For four distinct masses the orders are six for the closed problem, seven for the homogeneous uncut problem and six with a rational right hand side or polynomial nonlinearities. For four equal masses they are three, four and three. The result does not list the apparent factors of a polynomial operator, or compute the entire forcing term.

## Inputs from the closed problem

Theorem `th:main` of `papers/sunset-order/sunset-order.tex` supplies projective exactness on the original complement, the simple minimum operator and the order for all positive specializations. The local calculation `2026-12-12-radial-zero-infinity.md` §1 gives regular singularity at infinity, unipotence there and largest block $n-1$. Equivalently, for $n\ge3$ use the geometric closed-period realization and the degeneration in `notes/C1458/sunset/sunset-monodromy.tex`, theorem `th:all` and the proof surrounding `eq:top`. Regular singularity and irreducibility of the closed local system are the needed global inputs. For $n=2$, the closed germ is $1/\sqrt{(s-(m_1+m_2)^2)(s-(m_1-m_2)^2)}$ with its branch at infinity. It has rank one and trivial monodromy at infinity.

## 1. A real integral distinguishes the extra branch

Put $p=n-1$ and $\rho=\max_i x_i-\min_i x_i$, including $x_n=0$. Then
\[
 (\min_i m_i)^2 e^\rho\le S\le(\sum_i m_i)^2e^\rho,\qquad
 |\{x:\rho\le u\}|=n u^p,\quad u\ge0.
\]
For the volume, choose which coordinate is minimal, subtract that coordinate and use the other $p$ differences as coordinates. This is a unimodular change between two choices of the fixed coordinate. Each of the $n$ chambers contributes one cube, with overlaps of measure zero. The bounds imply $\int dx/S<\infty$ and holomorphy on the slit plane with slit $[a,\infty)$, $a=(\sum m_i)^2$.

For either fixed $C>0$, integration against the volume distribution gives
\[
 \int\frac{R}{R+Ce^\rho}\,dx
 =np\int_0^\infty\frac{u^{p-1}}{1+Ce^{u-\log R}}du
 =n(\log R)^p+O((\log R)^{p-1}).
\]
Indeed replacing the weight by the indicator of $u<\log R$ costs an exponentially decaying error in $|u-\log R|$. Squeezing between the two bounds for $S$ proves
\[
 I(-R)=\frac{n(\log R)^{n-1}+O((\log R)^{n-2})}{R}.
 \tag{1}
\]
The closed solutions have expansions in $\log(1/s)$ of degree at most $n-2$ with meromorphic coefficients at infinity. A term at an earlier power of $1/R$ would violate (1). At order $1/R$ the log degree is too small. Thus $I\notin V$. The same argument excludes adding a rational function to a closed solution to obtain $I$.

## 2. Why the source is rational

The pushforward of $dx$ by $S$ has analytic density $h(u)$ for $u>a$. Indeed $\log S$ has positive definite Hessian on the fixed-coordinate slice by the two weighted variance formulas. Its unique minimum is the origin and it is proper. Each regular level is compact. Its coarea integral is the period of the residue on the positive real fibre, or equivalently a tube integral of the projective form divided by $2\pi i$ with consistent orientation. Differentiation along the level family and projective exactness give $Lh=0$ at ordinary values. If coefficients have other poles, clear them first. The identity extends across all interior points as an identity of analytic functions with polynomial coefficients. The positive fibre stays regular there.

To avoid any growth assumption on a continued branch across the slit, compactify the measure. Let $\mu$ be the pushforward of $dx/S$ under $t=1/S$. Then
\[
 J(z)=I(1/z)/z=\int_{[0,1/a]}\frac{d\mu(t)}{z-t},
 \qquad \mu'(t)=h(1/t)/t
\]
on the open interval, where the prime denotes density only in this display. Let $P(z,\partial_z)$ be the rational change of $L$ by inversion and division of the solution by $z$, multiplied by a polynomial clearing all denominators. Then $P(t,\partial_t)\mu$ as a distribution is supported on the two endpoints. No assertion about disappearance of endpoint terms is required.

The Cauchy transform of a compact distribution intertwines differentiation exactly and multiplication by the coordinate modulo a constant. Explicitly $\mathcal C(DT)=\partial_z\mathcal C(T)$ and $\mathcal C(tT)=z\mathcal C(T)-\langle T,1\rangle$. Hence $PJ$ differs from $\mathcal C(P\mu)$ by a polynomial. A finite-order distribution supported at finitely many points is a finite sum of derivatives of point masses, so its transform is rational. Undo the change to get $LI=r(s)$ rational. Equation (1) shows $r\ne0$.

## 3. Why there are all translations

Continue around loops avoiding poles and singularities. Since the right hand side is single valued, every difference $I^\gamma-I$ belongs to $V$. Some difference is nonzero. In fact the rank-$d+1$ system obtained from the closed first-order system by adjoining the constant one and the rational forcing is regular singular. Locally variation of constants uses a moderate fundamental matrix and its moderate inverse, then integrates a meromorphic-times-moderate vector on a bounded sector. The resulting solutions are still moderate on smaller sectors, as is seen on radial paths followed by bounded arcs. A single-valued $I$ would therefore be meromorphic on the sphere, contradicting (1). The same growth argument applies to any single-valued $I+v$ with $v\in V$.

The span of the differences is a monodromy-invariant nonzero subspace of $V$, hence all of $V$. The branches consequently span $V+\mathbb C I$ of dimension $d+1$. This proves the homogeneous lower bound, with the upper operator already given.

Let $H$ be the algebraic closure of the monodromy on this span. Projection onto the closed block maps $H$ onto $G$ since algebraic group images are closed. The kernel is an algebraic subgroup of the additive group of $V$, hence a vector subspace in characteristic zero, invariant under $G$. If zero, $H$ is isomorphic to $G$ and reductive. Indeed the unipotent radical of the faithfully irreducible $G$ has a nonzero fixed space which is $G$-invariant, hence acts trivially. Complete reducibility would supply a fixed lift $I+v$ of the trivial quotient. That lift would be rational by the preceding moderate-growth argument, impossible by (1). Thus the kernel is all of $V$. This proves the affine assertion. It concerns the Zariski closure, without claiming that any specified translation occurs as a discrete loop.

## 4. Why a nonlinear equation cannot save another derivative

Clear denominators in a hypothetical polynomial relation of order below $d$ over $K$. Express its coefficients as polynomials in entries of a closed fundamental matrix over $\mathbb C(s)$. Continue the identity along loops. At each ordinary point in a small disk, it is polynomial in the monodromy matrices and translation columns, so holds on $H$. Restrict to translations. The entire closed fundamental matrix is unchanged, and the first $d$ jet entries of $I$ are translated by its invertible Wronskian matrix times an arbitrary complex vector. The polynomial must vanish identically in those entries. Its coefficients vanish throughout the disk. This contradicts the choice of a nonzero relation.

## 5. An exact check at infinity

There is a direct way to read the closed random walk back from the uncut integral. Let $U$ continue germs counterclockwise around $t=1/s=0$, based on the negative axis, and let $G_0(s)=\mathbb E(1/(s-H))$ be the random walk germ in the paper. Then
\[
 (U-1)^{n-1}I=(-1)^n n!\,(2\pi i)^{n-1}G_0.
 \tag{2}
\]
This is a normalization check and an alternative witness to nonsplitting. The top logarithm is not asserted to be a new expansion result.

First $(U-1)I\in V$. The restriction of $(U-1)^{n-2}$ to $V$ has one-dimensional image by the closed block calculation. For $n=2$ this is all of $V$. For $n\ge3$ the image is the period of the crossing torus by C1458, equation `eq:top`. To check that this period is proportional to $G_0$ as a germ, use the permutation chart there. On the projective torus the successive ratios $t_i$ are monomial coordinates of determinant $\pm1$. Take fixed small radii for all of them. For $|s|$ large the compact deformation from the original angular torus to those radii misses the pole since the Laurent polynomial stays bounded on the deformation. In the crossing chart put $z_1=t_1/(AB_0)$ and $z_i=t_i$ for $i>1$, as in C1458. The unit can be deformed to its value at the origin on a sufficiently small polydisk, keeping the product of the moduli bounded below on the torus. For $|t|$ sufficiently small the resulting product torus therefore still computes the same integral.

Up to sign the form $s\omega_s$ there is a holomorphic unit times $\bigwedge d\log z_i/(t/\prod z_i-1)$. At fixed other coordinates the apparent pole at $z_1=0$ cancels, and the only enclosed pole is $z_1=t/\prod_{i>1} z_i$. The residue theorem gives the crossing period times a constant. For small positive $t$, interpolate the remaining radii logarithmically to $t^{1/(n-1)}$ on the fibre. All coordinates stay small, giving exactly the crossing torus. Dividing both integrals by $s$ proves the claimed proportionality.

Finally $I$ has a regular singular unipotent expansion of log degree at most $n-1$ by the extension above. In the coordinate $t$ the coefficient of $t(\log t)^{n-1}$ is $(-1)^n n$ by (1), as $t=-1/R$. Taking $n-1$ forward differences with step $2\pi i$ and using $G_0=t+O(t^2)$ gives (2). Equivalently, the full coefficient function of $(\log t)^{n-1}$ is $(-1)^n n G_0(s)$. This determines every inverse-momentum coefficient of the highest log from the walk.

## Mystery ledger · ej + tt + Feynman

- The missing logarithm comes from choosing the lowest of $n$ logarithmic coordinates. The leading volume is independent of mass multiplicities. This proves nonsplitting for all positive lists without proving any coefficient formula for a generic operator.
- Endpoint distributions explain rational forcing. No interchange of a projective primitive with a chain meeting the polar boundary was assumed.
- The nonlinear conclusion uses translations after algebraic closure. Irreducibility by itself would not exclude a split extension. Growth supplies that step.
- Still open in this note are a useful explicit forcing polynomial in a chosen normalization, the discrete translation subgroup, and priority against uncut-integral and extension literature. This is a private follow-up, with no assertion that the order proposal or logarithmic behavior was first observed here.
