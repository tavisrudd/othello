# C1445 · The integral Boolean lattice of the skewness pencil

11 December 2026 · cubic-threefolds · private research, following 2026-12-11-minimal-differential-order.md (called Orders below). No priority assessment. Proofs here are by hand.

## 1. Two monodromy problems

On $\sum p_i x_i=0$, $\sum p_i x_i^2=1$ consider $T=\sum p_i x_i^3$, where $p_i>0$ and $\sum p_i=1$. Take $n\ge4$, $m=n-3$. Use an upper half-plane basepoint $b$, affine fibre $X$, complex orientations, upper paths, and the vanishing sphere orientations of Orders §3. Write $L=H_m(X,\mathbf Z)$, $\sigma=(-1)^{m(m+1)/2}$ and $[x,y]=\sigma(x\cdot y)$. Use the nonempty proper subsets $A$ of $[n]$ as labels.

**Integral model.** The generators $\delta_A$ of $L$ have just the primitive relation $\sum_A\delta_A=0$. Thus $\operatorname{rk}L=2^n-3$. Their matrix is
\[
 [\delta_A,\delta_B]=
 (-1)^{|B|-|A|}\mathbf1_{A\subseteq B}
 +(-1)^m(-1)^{|A|-|B|}\mathbf1_{B\subseteq A}. \tag{1}
\]
In particular all comparable distinct labels intersect once in absolute value, at *any* separation. The counterclockwise single-node operator is $s_Ax=x-[\delta_A,x]\delta_A$. At a coincidence multiply the commuting factors at that height.

* For equal weights the sign sublattice $\Lambda$ is saturated with generators $\Delta_k=\sum_{|A|=k}\delta_A$ and the single relation $\sum_k\Delta_k=0$. The real level classes are an integral basis. Section 4 gives all matrices on it and an order-three product. Section 5 gives simultaneous congruence images at good odd primes in even sample size.
* For distinct proper subset sums (generic positive weights) all the $s_A$ act separately **on $L$**. They generate a group containing the restricted level-two subgroup in even sample size. In odd sample size they generate the full restricted group with the specified real spinor norm. See §§6–7. These statements are about varying the value of $T$ at one fixed weight vector.
* At six equal weights the rank-four vector image is **thin**, although its rank-two quotient has projective index ten and surjects at every modulus (§8). Four and five are arithmetic (§9). The full lattice discriminant is in §10 and the integral extension at six in §11.

## 2. All separations by a single local calculation

The critical point for $A$ has positive block $A$ and value $(1-2p(A))/\sqrt{p(A)(1-p(A))}$. The compactification and Morse balls of Orders §3 work throughout the positive simplex. Use the leading local period to fix orientations continuously, with phase $i^{|A|-1}$ on the left. The paths can start vertically above the nodes even when some real heights exchange order. Thus the oriented intersection numbers are constant in the weights. Incomparable labels give zero by equalizing their weights in disjoint Morse balls. The diagonal follows from the normal bundle of a vanishing sphere, with self-intersection $2(-1)^{m/2}$ when $m$ is even and zero otherwise.

### Bringing a whole interval of subsets together

Fix $A\subsetneq B$, put $D=B\setminus A$, $d=|D|$ and $l=n-d-2=m+1-d$. Give the $d$ new coordinates $z_i$ weights $\varepsilon c_i$, $c_i>0$, and the remaining coordinates weights $(1-\varepsilon C)q_j$ with $C=\sum c_i$ and $q$ a probability vector with distinct subset sums. Both blocks of the remaining critical point are nonempty. Denote its height by $a$. Set $Z_h=\sum c_i z_i^h$, $w=1-\varepsilon C$, and
\[
 x_j=\mu+\lambda y_j,\quad
 \mu=-\varepsilon Z_1/w,\qquad
 \lambda^2=(1-\varepsilon Z_2)/w-\mu^2
\]
using the branch near one. In the remaining normalized quadric use real analytic Morse coordinates $\sum q_j y_j^3=a+\sum_{j=1}^l\eta_j u_j^2$, $\eta_j=\pm1$. The number of plus signs is $|A|-1$. This includes the zero-dimensional chart. With $v=(w\lambda^3/\varepsilon)^{1/2}u$ the function $(T-a)/\varepsilon$ is exactly
\[
 g_\varepsilon(z)+\sum\eta_j v_j^2,\qquad
 g_\varepsilon=\frac{\varepsilon Z_3+w(\mu^3+3\mu\lambda^2+\lambda^3 a)-a}{\varepsilon}.
\]
On any fixed bounded chart it extends analytically at zero with
\[
 g_0=\sum_{i=1}^d H_i(z_i),\qquad
 H_i(z)=c_i(z^3-\tfrac32az^2-3z+a/2).
\]
The original coordinates contain every fixed compact part of this model for small positive $\varepsilon$. Each cubic has a maximum $M_i$ at its negative critical point and a minimum $N_i$ at its positive one. The two extreme labels are exactly $A,B$. Other labels outside this cluster leave bounded height in the scaled variable. The model has isolated Morse points, with the two extreme critical values separated from every other value.

### Upper-ray joins

For the separated sum choose a common upper value $b'$ and write $\alpha=b'-\sum M_i$, $\beta=b'-\sum N_i$. Thus $0<\arg\beta<\arg\alpha<\pi$. Parameterize each of the two vanishing spheres by $s\in S^m\subset\mathbf R^{d+l}$. For the maximum label lift
\[
 H_i(z_i)=M_i+\alpha s_i^2
\]
from its critical point, using the two branches according to the sign of $s_i$. More precisely, in a real coordinate increasing with $z_i$ in which $H_i=M_i-w_i^2$, set $w_i=\sqrt{-\alpha}\,s_i$ near zero. Use the square root of argument $(\arg\alpha-\pi)/2$. For the minimum label use $N_i+\beta s_i^2$ and $w_i=\sqrt\beta\,s_i$ in $H_i=N_i+w_i^2$. For a positive quadratic coordinate take $\sqrt\alpha\,s_{d+j}$ or $\sqrt\beta\,s_{d+j}$, and for a negative one $\sqrt{-\alpha}\,s_{d+j}$ or $\sqrt{-\beta}\,s_{d+j}$. These are embedded spheres. The lifts extend along the finite rays because the other critical values are real. Scaling all the increments by a common factor decreasing to zero gives the vanishing disks. Since $\sqrt{\alpha}=i\sqrt{-\alpha}$ and likewise for $\beta$, the ordinary sphere orientations have exactly the required relative phases. The real ambient coordinate orientation and division by the differential may give a common sign, immaterial for the pairing.

These compact disks also compute the answer for small positive $\varepsilon$. Indeed truncate the segments just outside small Morse balls at the two ends. Their compact swept spheres have submersive neighbourhoods over the truncated paths. Lift the variation of $\varepsilon$ and of the segments there by a smooth horizontal field, agreeing near the truncated ends with the parameter Morse charts. A cutoff outside a slightly larger compact set allows one common small parameter range. Gluing back the local spheres gives the continued classes. The upper paths never pass through the intermediate real critical values. This argument requires no splitting of the global fibration.

### One intersection and its sign

A common point forces every quadratic coordinate to vanish since the corresponding real lines are different. In each cubic value plane the two rays meet only at
\[
 M_i+\alpha r_i=N_i+\beta r_i,\qquad
 r_i=(M_i-N_i)/\sum_j(M_j-N_j).
\]
The $r_i$ sum to one. Of the two sheets chosen at each end exactly one is common. To see it, continue the meeting value in the upper half-plane toward the real gap. There the first pair consists of the left and middle roots, the second of the middle and right roots. The common root has positive sphere coordinate on the first sphere and negative on the second. Hence the intersection is a single point.

Use $H_1,\ldots,H_{d-1},v_1,\ldots,v_l$ as holomorphic fibre coordinates there, solving for the last cubic. On each sphere eliminate $s_d$. The two oriented chart signs have product $-1$ since the eliminated coordinates have opposite signs. For each of the first $d-1$ coordinates the real tangent pair is a positive multiple in each column of $(\alpha,-\beta)$, with positive planar determinant. Each quadratic pair has negative planar determinant by the half-angle difference. Interleaving the two tangent frames costs $(-1)^{m(m-1)/2}$. Thus the intersection is transverse with sign
\[
 (-1)^{1+l+m(m-1)/2}=\sigma(-1)^d.
\]
This proves (1). For the counterclockwise convention see Ebeling, arXiv:1905.12435v1, pp. 6–7, Theorem 2 (partial, shared PDF SHA-256 `26897dddafe02df6a9c4eda949057802c7bfa1bdf4847b8bb81947ca15e03642`). Moving the vanishing cycle to the first slot contributes $(-1)^m$. Only the local formula is needed, as in Orders §3.

## 3. The primitive relation

First take equal weights. Write $Q$ for the affine quadric. The real sphere is an equivariant deformation retract of $Q$ (scale the imaginary part to zero, rescaling the perpendicular real part to keep the equation). Use $|T-b|^2$ over a large closed disk centred at $b$. The compactified family is smooth along the divisor at infinity, submersive there and on that divisor by Orders §3. Over the disk one can excise a small open tubular neighbourhood of this divisor with submersive boundary, without changing the homotopy type of the affine pair. Outside the disk lift radial contraction in the proper smooth family preserving the divisor. Thus there are no extra handles at infinity.

A small initial tube retracts to $X$. At each node the quadratic part of $|T-b|^2$ is the real part of a nonsingular complex quadratic form, of real index $m+1$. Disjoint balls give separate handles at coincidences. Relative Morse theory therefore gives
\[
 H_{m+1}(Q,X;\mathbf Z)=\bigoplus_A\mathbf Z e_A,\qquad \partial e_A=\delta_A.
\]
Indeed the straight thimbles from the nodes toward $b$ lie below their attaching heights, project with local degree one up to sign in their own handle, and miss the other handles of that height. Their change from a handle basis is triangular with unit diagonal. These paths are precisely upper paths. Orient the disks by their boundaries.

The exact sequence gives $H_{m+1}(Q)=\mathbf Z\to\bigoplus_A\mathbf Ze_A\to L\to0$, since $H_m(Q)=0$. The first map has a unit entry. Take $\Re b>0$, so the last critical height in the handle order is the bottom value of $T$. On the real sphere the height function has negative definite Hessian at each of these maxima. The sphere projects with local degree $\pm1$ on the descending disk in each last handle, giving the claimed coefficient. No adjustment by earlier handles alters it.

Permutations act by sign times permutation on both thimbles and cycles, by the period orientation in Orders §3. Since the sphere transforms by sign, its coefficients depend only on cardinality. Taking boundary and period gives a relation among $V_k$. Orders §2 forces all coefficients equal. The unit just proved fixes the common absolute value to one. This proves the claimed integral presentation, and transport in the positive simplex gives it for arbitrary weights.

After twisting by sign the invariant classes lift to invariant integral vectors. For a lift $x$, the multiples of the all-ones relation in $gx-x$ define a homomorphism $S_n\to\mathbf Z$, necessarily zero. Thus the sign lattice has exactly the presentation claimed in §1. It is saturated as a simultaneous kernel on a free lattice. Orders §§2–3 now identify its complexification with the vector system by periods. Real levels transform by sign, so the period equalities imply actual integral identities
\[
 [X(\mathbf R)]_j=\sum_{k=1}^j\Delta_k,\qquad 1\le j\le n-2
\]
in the common upper determination. Consecutive differences give the basis assertion.

## 4. The Boolean product and its fixed part

On the sign lattice put $v_k=\Delta_k$, $b_k=\binom nk$ and $T_k=\prod_{|A|=k}s_A$. Equation (1) gives
\[
 (T_k-I)v_j=
 \begin{cases}
 (-1)^{j-k+1}\binom{n-k}{j-k}v_k& j>k,\\
 ((-1)^n-1)v_k&j=k,\\
 (-1)^{n+k-j}\binom{k}{j}v_k&j<k.
 \end{cases} \tag{2}
\]
Equivalently $T_k x=x-[v_k,x]v_k/b_k$. The divisions are integral on $\Lambda$.

Here is a tensor explanation of the product $P=T_1\cdots T_{n-1}$, right factor acting first. On all labels, including the empty and full sets, let
\[
 U=\begin{pmatrix}1&-1\\0&1\end{pmatrix}^{\otimes n},\quad
 G=(-1)^n U^{-1}U^t=
 \begin{pmatrix}0&-1\\1&-1\end{pmatrix}^{\otimes n}.
\]
Use subscript $i$ for the interior principal block. The normalized pairing there is $U_i-(-1)^n U_i^t$. Applying all the operators in descending size updates a coordinate with supersets already changed, subsets still unchanged. Thus for input $x$ and output $y$ before taking the relation,
\[
 U_i y=(-1)^n U_i^t x. \tag{3}
\]
For the sign lattice this uses size-constant arrays. For the full product on $L$ at equal weights it uses arbitrary arrays. For generic weights the same computation applies to the ordered product by height, since inclusion orders the heights and incomparable factors commute.

Extend $x$ by zero on both ends. The interior rows of $UGx=(-1)^n U^t x$ give $y=(Gx)_i-(Gx)_{[n]}\mathbf1_i$, since the full row sums of $U$ off its last row vanish. Therefore $P$ is induced by $G$ modulo the two extreme basis vectors and $\mathbf1$. Those three vectors are independent and cycled up to signs, with product of signs one. In particular
\[
 P^3=I. \tag{4}
\]
The invariant tensor submodule of size-constant arrays gives the same model for $\Lambda$, without dividing by any factorial. The two end vectors and $\mathbf1$ span a primitive sublattice there too.

For even $n$ the fixed space of $P$ is exactly the intersection radical on $L$ over any field, and on $\Lambda$ over fields in which all $b_k$ are units. In fact a fixed class has $Gx=x+a e_\varnothing+b e_{[n]}+c\mathbf1$. Since $G$ cycles those three vectors with positive signs, summing the three iterates gives $a+b+c=0$. Also $(Gx)_\varnothing=x_{[n]}=0$, so $a+c=0$ and $b=0$. The update formula then gives $y=x$ before quotient. By (3) this says precisely that the matrix of the form kills $x$. On size-constant arrays use the individual rows here, since the sign-lattice form multiplies each by $b_k$. Thus for $\Lambda$ the assertion in positive characteristic requires $b_k$ invertible for all $k$, an assumption made below. For instance at six the sign pairing is zero modulo three although the product still moves the first generator.

## 5. Simultaneous congruence images for even sample size

Let $n$ be even and $S$ the odd primes dividing none of $\binom n1,\ldots,\binom n{n-1}$. This includes every prime $p>n$. At any finite collection of primes in $S$, with arbitrary positive exponents, the equal-weight sign image surjects **simultaneously** onto the product of the groups preserving the form and fixing the radical pointwise over the corresponding residue rings.

**No extra radical.** For $p\ne3$, $(1+P+P^2)/3$ splits the fixed space integrally over $\mathbf Z_p$. At $p=3$ in $S$, we must have $n\equiv2\bmod3$ since $n\ge4$ and the first two binomials are units. Write $n=3q+2$. On the size-constant module before removing the three directions, $G$ is the divided symmetric power, dual to a symmetric power up to the standard alternating identification in dimension two. In characteristic zero its fixed dimension is $q+1$, by counting the monomials of weight zero modulo three in an eigenbasis. In characteristic three the two-dimensional operator is a nontrivial unipotent. The dual action on homogeneous polynomials becomes translation $z\mapsto z+1$ on polynomials of degree at most $n$. The invariants are polynomials in $z^3-z$, by division or by subtracting leading powers (a nonconstant invariant has degree divisible by three). Thus the dimension is again $q+1$, also for the dual by equality of ranks. The removed three-dimensional module is regular cyclic and splits equivariantly over either field. Indeed take a functional extending the first coordinate in an orbit basis of that submodule and take its three translates as a retraction. Hence the fixed dimension still agrees after quotient. By §4 and Smith reduction at each good prime, the radical is a direct summand with unimodular symplectic complement, and reduces exactly at every power.

**First power.** Powers of (2) give every transvection parameter on each direction $v_k$ over $\mathbf F_p$. The nonorthogonality graph is connected. Each $k>1$ prime to $p$ connects to $1$ by the lower coefficient $k$. A multiple of $p$ connects to $k+1$ by $k+1$ if that vertex exists. If $k=n-1$ were such a multiple, $\binom n2$ would vanish. The vectors span and are outside the radical. Brown–Humphries, *Orbits Under Symplectic Transvections I*, Thms 6.4–6.5 and 7.1, pp. 527–529 (full text access and scan verification in audit-orders-groups.md B), give the whole strict group and transitivity off the radical.

**Lifting.** In the layer from $p^a$ to $p^{a+1}$, $a\ge1$, a kernel element has form $1+p^a X$ where $X$ lies in the symplectic Lie algebra on the complement together with arbitrary maps from it to the radical. Powers $T_k^{p^a}$ and conjugation supply all multiples of $x\mapsto[v,x]v$ for every nonradical $v$ modulo $p$. These span the indicated space. On the complement polarize squares to obtain all symmetric tensors. Replacing $v$ by $v+r$ for radical $r$ and subtracting gives all shears. Multiplication adds classes in this layer. Induction proves surjectivity. Finally each generator is unipotent with square-zero difference. The Chinese remainder theorem on its exponent isolates one prime power at a time. This proves the product assertion.

## 6. Separate critical values and even sample size

Return to $L$ with distinct subset sums. Let $\Gamma$ be generated by all $s_A$. Use the restricted isometry group $\operatorname{Aut}^{\#}(L)$ acting trivially on $\operatorname{coker}(L\to L^\vee)$ by transpose. This matters in the presence of a radical.

For both parities the orbit of a single generator vector under $\Gamma$ contains all generator vectors. Indeed on a pair with pairing a unit, the two operations on their plane are the elementary symplectic generators in the alternating case and the two simple reflections of $A_2$ after a possible sign change in the symmetric case. In either case one vector can be taken to the other with either sign. The comparable-pair graph is connected by singletons and pairs. Consequently the orbit generates $L$, its associated transformations generate $\Gamma$ by conjugation, and the pairing takes value one. These are exactly the vanishing lattice hypotheses in Ebeling, arXiv:1905.12435v1 §7 (partial, pp. 31–34 through Remark 35, same access as §2). We use the statements there, including the definitions for degenerate lattices.

When $n$ is even all nonzero elementary divisors of the alternating pairing on $L$ are odd. Indeed §4 identifies its radical with $\ker(P-I)$ over $\mathbf Q$ and $\mathbf F_2$. The averaging idempotent at 2 shows the two ranks agree. Thus the parameter $\eta_2$ of Ebeling's Theorem 31 is zero. By that theorem (Janssen, **secondary only** here through Ebeling, p. 33)
\[
 \Gamma\ \supseteq\ \ker\big(\operatorname{Aut}^{\#}(L)\to\mathrm{GL}(L/2L)\big).
\]
In particular the generic weighted image has finite index and is exactly the preimage in the restricted group of the finite group generated by the displayed mod-two operations. The same averaging argument at every prime other than three shows that the only possible prime in the nonzero elementary divisors is three.

## 7. Separate critical values and odd sample size

For odd $n\ge5$ our normalized form is even symmetric with generator norms two. We prove
\[
 \Gamma=\operatorname{Aut}^{\#}(L)\cap\ker\nu_+,
\]
where $\nu_+$ counts negative-norm reflections modulo two on the real nondegenerate quotient. This is Ebeling's Theorem 33, p. 34 of the same partial source, once a copy of $U\perp U\perp A_2$ with **every** norm-two vector in the orbit has been supplied. Here $U$ denotes a unimodular hyperbolic plane. We give that verification explicitly.

Use the cube on letters $1,2,3$ with $4$ always in and $5$ always out. All other letters stay out. Write $x_S=\delta_{S\cup\{4\}}$, with $x_0$ denoting the bottom of this cube. In the cube span the following two vectors are in the radical, directly by (1):
\[
 r=x_1+x_2+x_3+x_{12}+x_{13}+x_{23},\qquad
 t=x_0+x_1+x_2+x_3-x_{123}.
\]
Their independence is also clear from their dual pairings below. Call a norm-two vector in the generating orbit a root for this argument.

The six summands of $r$ form an affine hexagon with edges $-1$. Removing one gives a path whose sum is a root by successive reflections. Thus $r-x_1$ is a root. Also $x_0-t=x_{123}-x_1-x_2-x_3$ is obtained by reflecting $x_{123}$ in the three singletons. The connected cube group moves each signed generator to each other, fixing $r,t$. Hence for every cube generator $a$ and $e=r,t$, both $a$ and $a-e$ are roots. Their two reflections supply the transformation or its inverse
\[
 E_{e,a}(z)=z+[z,e]a-[z,a]e-\tfrac12[a,a][z,e]e .
\]
For fixed null $e$ these add in the second argument perpendicular to $e$, by substitution. Thus we have $E_{e,a}$ for every $a$ in the cube span, including $E_{r,t}$.

Put $p=-\delta_{45}$ and $q=-\delta_{145}$, writing strings of digits for sets. Then
\[
 [p,t]=[q,r]=1,\quad [p,r]=[q,t]=0,\quad [p,q]=-1.
\]
Consequently $q'=E_{r,t}q=q+t$ is a root perpendicular to $p$. The pair $a=x_2,b=x_{23}$ spans an $A_2$ perpendicular to $p,q,r,t$. We have our sublattice with hyperbolic bases
\[
 (e_1,f_1)=(t,p-t),\qquad(e_2,f_2)=(r,q'-r).
\]
Indeed each pair consists of null vectors with pairing one and the two planes are orthogonal. Reflections in $p=e_1+f_1$ and $q'=e_2+f_2$ exchange the two axes of their respective planes up to common negation. Conjugating the transformations just constructed gives $E_{u,a'}$ for any of the four axes $u$, with $a'$ in $A_2$ or the other plane, hence also for sums of these arguments.

Here are details that ensure the hypothesis on *all* roots of this model. Start with any norm-two vector $z$ in the model. Among nonzero absolute pairings with the four axes after allowed transformations take the smallest, $h$. Such a pairing exists after a transformation even if $z$ starts in $A_2$, by nondegeneracy. Denote the chosen axis by $e_1$ and arrange $[z,e_1]=h$ by allowing a sign for $z$ (the orbit is sign-stable). The operations with first argument $e_1$ shift either pairing on the other plane by arbitrary multiples of $h$. By minimality both are divisible by $h$, so kill both. Now $E_{e_2,c}$ changes the $f_2$ pairing from zero to $-[z,c]$ for $c=f_1,a,b$. The same division argument shows that $h$ divides each of these pairings too. Hence $h\mid[z,z]=2$. The Gram determinant of the model has absolute value three, so even pairings would make $z$ twice a lattice vector, impossible. Thus $h=1$. A final operation $E_{e_1,c}$ kills the $A_2$ component and the norm forces $z=e_1+f_1$ in the chosen plane. Both such sums are roots. This verifies Theorem 33 for all the asserted sizes, including five.

## 8. Six equal weights give a thin integral group

The contrast is already sharp for the original six-observation law. On $\Lambda$ let $\Gamma_6$ denote its integral **vector** monodromy and $R$ its intersection radical. The following statements refer to the actual sign lattice and its free quotient, without any choice of an integral structure on scalar germs.

1. $\Gamma_6\simeq\mathbf Z*\mathbf Z*C_3$. It maps **injectively** to the projective automorphism group of $\Lambda/R$.
2. The image has index 10 in $\mathrm{PSL}_2(\mathbf Z)$ and index 20 before projectivizing in $\mathrm{SL}_2(\mathbf Z)$. Its linear reduction is all of $\mathrm{SL}_2(\mathbf Z/N)$ for every $N$.
3. On $\Lambda$ the group is Zariski dense in the strict isometry group and of infinite index in its integral points. It contains no nonidentity pure shear, yet modulo every $N$ coprime to 30 it gives the whole strict group, including the shears.

### Integral matrices and lifting the presentation

Write $a,b,c,d,e$ for the five generators $v_k$ and $A,B,C,D,E$ for their operators. Put $P=ABCDE$. The upper triangle of the alternating form in this generating list is, by rows,
\[
 (-30,60,-60,30),\quad(-60,90,-60),\quad(-60,60),\quad(-30).
\]
It is the pullback of the plane form with $[a,b]=-30$ under the assignment
\[
 a=(1,0),\quad b=(0,1),\quad c=(-2,-2),\quad d=(3,2),\quad e=(-2,-1).
\]
This verifies rank, saturation of the kernel, and the quotient basis at once. By (2) and §4,
\[
 \bar A=\begin{pmatrix}1&5\\0&1\end{pmatrix},\qquad
 \bar B=\begin{pmatrix}1&0\\-2&1\end{pmatrix},\qquad
 \bar P=\begin{pmatrix}2&-7\\1&-3\end{pmatrix}.
\]
In the actual lattice $Pa=-e$ and $Pb=d+5e$, directly from the last two interior rows of the tensor action. Thus $PAb=d$. Conjugation respects the transvection parameters since opposite sizes have equal binomials. Consequently
\[
 E=PAP^{-1},\quad D=(PA)B(PA)^{-1},\quad DE=PABP^{-1},\quad
 C=(PAB)^{-2},
\]
the last identity using $P=ABCDE$ and $P^3=1$. In particular the three generators $A,B,P$ suffice upstairs.

### A fundamental region with three cusps

Act on the upper half-plane by fractional linear transformations. Use the strip $-1<\Re z<4$ outside the four closed disks with the following real centres and radii:
\[
 (-1/2,1/2),\quad(1/2,1/2),\quad(2,1),\quad(3,1).
\]
The three forbidden sets are the exterior of the strip, the first pair of disk interiors, and the last pair of disk interiors. They are disjoint between factors. Every nontrivial power of $\bar A$ carries the strip outside. In the coordinate $-1/z$, $\bar B$ is translation by two and the exterior of the first pair is the strip between $-1$ and $1$ in that coordinate. The isometric circles of $\bar P,\bar P^{-1}$ have centres 3 and 2, radius one. Each maps the exterior of its circle to the interior of the other. The overlap *within* this pair causes no problem because these are exactly the two nonidentity elements of the order-three factor.

Every reduced nonempty word sends the open region into the forbidden set of its first factor, by induction from the right. This proves freeness of the product and disjointness of translates of the region. For coverage, translate into the closed strip and, if strictly inside one of the disks, apply the corresponding circle map to increase imaginary height. Repeat. The orbit heights above a given positive height form a finite set, since they are $\Im z/|cz+d|^2$ for integral bottom rows. Thus the closed translates cover. The boundary has measure zero.

Integrating $dx\,dy/y^2$ above the arcs gives $\pi$ per small semicircle and $2\pi/3$ per exposed large arc. The area is $10\pi/3$, giving projective index 10 by the usual modular area $\pi/3$. The free product presentation downstairs lifts because its sole relation $P^3=1$ holds upstairs. Hence projection is injective even projectively. In particular the linear image misses $-I$ and has index 20.

### Congruence images and the missing translations

The two quotient transvections $\bar A,\bar E$ have width five on the primitive directions $a,e$, whose determinant is $-1$. At every prime other than five their powers supply both elementary families in this basis. At five use $\bar B,\bar D$, of width two on $b,d$, whose determinant is $-3$. Changing to a basis with determinant a unit modulo the prime power merely multiplies the two parameters by units. Elementary operations generate $\mathrm{SL}_2$ over a local residue ring by pivoting on a unit in the first column and eliminating (a determinant-one diagonal is a product of elementary matrices). Isolate prime powers by taking powers of the transvections as in §5. This proves the assertion for every $N$. The quotient is therefore a proper finite-index subgroup with no loss visible in **any** congruence reduction.

The integral strict group in a splitting is $\operatorname{Hom}(\Lambda/R,R)\rtimes\mathrm{SL}_2(\mathbf Z)$. Its pure shear lattice has rank four, and the injectivity just proved gives trivial intersection with it. Thus $\Gamma_6$ has infinite index. Its complex Zariski closure is the full corresponding algebraic group by Orders §7, now on an identified integral lattice. Alternatively §5 gives all good prime-power images and already forces density. This is thinness in the sense of infinite index in the integral points of the Zariski closure. The rank-two quotient describes the order-two derivative by Orders §§6–8. The original order-three scalar density and the full order-four vector system have different kernels of observation.

## 9. Two smaller equal-weight checks

**Four.** In the quotient basis $a,b$ with $c=-a-b$, $A$ translates by three and $P=ABC$ has rows $(1,-3),(1,-2)$. Again $Pa=-c$, so $C=PAP^{-1}$ and $A,P$ generate. Repeat the preceding strip proof with $0<\Re z<3$ and just the two unit circles at 1 and 2. The area is $4\pi/3$ and the projective index is four. The same lifting argument gives linear index eight.

**Five.** Divide the Gram matrix of $a,b,c$ by five. Its rows are $(2,-4,6),(-4,4,-6),(6,-6,4)$. The signature is $(1,2)$ by the successive minors $2,-8,40$. Projectively the four generating reflections in positive vectors act as orientation-preserving half-turns of the hyperbolic plane (use minus the reflection on the chosen positive sheet). The projective group is discrete by integrality. Their product has order three by (4) and $Pa=-v_4$.

Here is a short compactness argument. In a noncompact orientable hyperbolic two-orbifold without mirrors a loop about an order-three cone point has nonzero image in some cyclic quotient of order three of the orbifold group. For the needed finite relation one can argue locally. If the product of the four half-turns were that elliptic element, realize the relation in the punctured surface modulo the cone power relations. The loops, conjugating paths, finitely many relations and homotopies involved fit in a compact orientable subsurface with nonempty boundary. Its orbifold presentation allows the chosen cone loop to map to a generator modulo three, the other cone loops to zero and one boundary loop to balance the sum (cut the surface along the usual handle and boundary arcs). An elliptic of order three could be a power of a stabilizer of higher order. In that case map instead to the full cyclic stabilizer, sending the chosen cone generator to its generator. The order-three element still has order three, while a sum of images of involutions has order at most two. This is impossible. The quotient is compact, hence the projective group has finite index in the discrete integral overgroup by area. The finite central kernel does not affect arithmeticity.

## 10. Discriminant of the full affine lattice

A further consequence is
\[
 \left|\operatorname{disc}(L/\operatorname{rad} L)\right|=
 \begin{cases}1& n\text{ even},\\ 6& n\text{ odd}.\end{cases}
\]
This statement concerns all labels. For example the six-sample sign quotient in §8 instead has alternating elementary divisor 30.

Use the *full* tensor lattice $M$ on all $2^n$ labels with form $U(I-G)$. The torsion in its cokernel is the torsion of the coinvariants under $G$ since $U$ is unimodular. Let $J$ be the standard rank-two module in §4, with generator $g$ taking $e_0$ to $e_1$ and $e_1$ to $-e_0-e_1$. Under the diagonal cyclic action
\[
 J\otimes J\simeq\mathbf Z[C_3]\oplus\mathbf Z .
\]
Indeed the orbit of $e_{00}$ consists of $e_{00},e_{11},\sum e_{ij}$, and $e_{00}+e_{01}+e_{11}$ is an invariant completing the integral basis. Tensoring a regular module with $J$ gives two regular modules, by using translates of a basis in the identity slot. Thus $M$ is a sum of regular modules and one trivial module for even $n$, or regular modules and one $J$ for odd $n$. Coinvariants of $J$ are cyclic of order three. Consequently the absolute discriminant of the full tensor modulo its radical is one or three, respectively. Here we use that the radical is primitive, so the torsion order is exactly the absolute determinant of the nondegenerate quotient.

Put $u=e_\varnothing,v=e_{[n]}$ and let $I$ be the interior coordinate lattice. Passing from $I$ to $L$ removes a primitive radical vector, hence leaves the quotient by the radical unchanged. For even $n$ the two end vectors form a unimodular alternating plane. The two rows of their pairings with $I$ are negatives of each other. Orthogonal projection off that plane is integral and preserves the interior pairing since all corrections lie on the same line. This proves the even assertion.

For odd $n$, $u,v$ have Gram matrix with diagonal two and off-diagonal minus one. Again their rows against $I$ are opposite. For any interior basis vector $x=e_A$, the radical vector $(1+G+G^2)x$ has endpoints $(\pm1,\mp1)$ by the tensor formula. Thus $u-v$ is represented by an element of $I$ modulo the full radical. The vector $u+v$ is perpendicular to $I$ and has norm two. In particular the image of $I$ has codimension one in the nondegenerate quotient, and its kernel there equals its own radical. Indeed a vector of $I$ perpendicular to $I$ is perpendicular also to $u-v$ and $u+v$. The full quotient is generated integrally by that interior image and $u$. Orthogonal projection of $u$ off the interior image is $(u+v)/2$, of norm $1/2$. The determinant of the full quotient is therefore half the interior determinant in absolute value, giving six.

As a rank check set $f=(2^n+2(-1)^n)/3$, the fixed rank on $M$ by the same decomposition. The rank of the radical on $L$ is $f-1$ in even size and $f-2$ in odd size. At four and five the nondegenerate ranks are respectively 8 and 21.

## 11. Why there are precisely two extension coordinates at six

Here is a stronger integral description of §8. Write $G_6=\langle A,B,P\mid P^3=1\rangle$ for the group there and $H=\Lambda/R$ for its rank-two integral representation. The three cusp classes are represented by $A,B,W=PAB$. Indeed the ideal vertices at infinity and zero are stabilized by $A,B$. The other ideal vertices $-1,1,4$ are identified successively by the circle and strip pairings, with $1$ sent to $-1$ by $B$, then to $4$ by $A$, then to $1$ by $P$. The cycle has matrix
\[
 \bar W=\begin{pmatrix}-4&3\\-3&2\end{pmatrix}
\]
of trace $-2$. Its projective width is three (conjugate the primitive fixed vector $(1,1)$ to infinity). The other widths are five and two. The strip has a single pair of vertical sides, a pair of small arcs and a pair of exposed large arcs, so these are the primitive cycles.

**Universal property.** Let $D$ be any free abelian group of finite rank with trivial action. Consider extensions of $H$ by $D$ as integral $G_6$-modules, up to isomorphisms inducing the identity on both ends. Require a splitting over each of the cyclic groups generated by $A,B$ separately. Then every such extension is the pushout of
\[
 0\longrightarrow R\longrightarrow\Lambda\longrightarrow H\longrightarrow0
\]
by a **unique** homomorphism $R\to D$.

To prove it, split as abelian groups. Write the action in coordinates $(h,d)$ as $(\bar g h,d+c_g h)$, so $c_{gk}=c_g\bar k+c_k$. A splitting change adds a row map times $\bar g-I$ up to sign. For $A$ this changes just the second column by five times the first column of the row map. For $B$ it changes just the first column by minus twice the second. The two local splitting conditions therefore give a **unique simultaneous normalization** $c_A=c_B=0$. The remaining datum is arbitrary $c_P:H\to D$, since $I+\bar P+\bar P^2=0$ and there is no further relation.

In $\Lambda$ the lifts $a,b$ already give this normalization. The two columns of $c_P$ are
\[
 -e-2a-b=-a+c+d,\qquad
 d+5e+7a+3b=2a-2b-5c-4d .
\]
Projection to the last two coordinates in the basis $a,b,c,d$ identifies $R$ integrally with $\mathbf Z^2$, because $a,b$ lift the quotient basis. The columns $(1,1),(-5,-4)$ have determinant one. This proves the universal property.

Over $\mathbf Q$ the third restriction always splits because $\bar W-I$ is invertible. Thus the two rows form a basis of the **parabolic cohomology** $H^1_{\rm par}(G_6,H^\vee_{\mathbf Q})$, meaning extension classes trivial on all cusp subgroups. Over $\mathbf Z$ the third condition is genuine. For $D=\mathbf Z$, $c_W=c_P\bar A\bar B$ ranges over all rows. The row lattice of $\bar W-I$ has Smith factors $1,4$. Thus integral splitting at all three cuts out a sublattice of index four in the two-cusp group. There is no assertion of integral splitting at the third cusp for the original extension.

## 12. Mystery ledger · ej + tt

1. **Settled.** Every separation has the same absolute intersection as a cover. The upper-ray construction gives its sign and the factor of one without importing a possibly incompatible convention from a Fermat basis. The last handle supplies primitivity before sign projection. The tensor cube explains the order-three constraint and the discriminant calculation in §10.
2. **Settled.** The radical does not imply actual pure translations at six. The presentation of the modular quotient lifts, leaving none. Nevertheless all good congruence images contain their full translation subgroups. The two independent extension rows have a determinant-one description and rationally exhaust the cusp-split extensions. The third integral restriction costs exactly four.
3. **Open.** Determine which complex linear combination of those two classes gives the first scalar observation, and its relation to the period in `skewness-k3`. The rank calculation does not give a rational structure on the invisible line. A concrete test is the comparison of the normalized period integrals on two independent radical cycles with the two columns in §11.
4. **Open.** Determine the equal-weight vector index for $n\ge7$, and the full rank-four congruence images at 2, 3 and 5 for six. The generic-weight theorems do not transfer through collisions. The sign quotient surjectivity at every modulus in §8 concerns rank two.
5. **Checks and gates.** Independent targeted arguments for the relative handles and the small-rank presentations, plus a further targeted check of the simultaneous degeneration, signs, tensor product and lifting. The latter exposed the binomial-unit qualification in §4, now explicit. The geometric proof, group reductions, discriminant and extension calculation need a fresh integrated review. No numerical experiment is used. The order audit predates these results. The integral and arithmetic statements have no priority verdict.
