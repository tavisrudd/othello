---
title: "The real-place obstruction and a redesigned symmetric-seventh search"
author: "Research follow-up to the Sym7 audited packet"
date: "8 December 2026"
geometry: margin=0.92in
fontsize: 11pt
colorlinks: true
header-includes:
  - \usepackage{amsmath,amssymb}
---

# Executive result

The original rational root family has a stronger obstruction than the previously computed finite-prime Tate bound: its two middle Hodge directions are both anti-real. For odd symmetric weight $m\equiv3\pmod4$, this is the **wrong sign for an algebraic class defined over a real constant field**. In particular, the compatible rational half-trace approach to Sym7 cannot work on this particular family. This is a proof candidate with an explicit Hodge calculation, not a general nonexistence theorem for Sym7 classes, nor a proof of an $\ell$-adic Tate conjecture.

A modification of the quadratic twist removes the obstruction while keeping the original elliptic curve at the root, and preserving the endpoint valuation witnesses used in the original tower. A concrete negative rational twist branch passes three good-prime Frobenius screens, at 5, 7 and 11. There is still no constructed characteristic-zero primitive cycle. The practical recommendation is to abandon the original rational spread search, retain its arithmetic tower, and search over the redesigned family or over a suitable imaginary constant field.

This document supersedes the tentative Hodge route in section 6 of the prior addendum. Its numerical certificates are separate from its theoretical derivations and from the imported hypotheses in the earlier papers. The accompanying ledger states the status of each claim.

# 1. Root family, Hodge lattice and real involution

Let $S_t$ be the elliptic curve with coefficients
$$A=-27(t+3)(t+27),\qquad B=54(t+27)(t^2+18t-27),$$
and put $R_t^{(a)}=S_t^{(t-a)}$, using the convention that a twist by $d$ multiplies $A,B$ by $d^2,d^3$. The original branch is $a=5$; the root parameter is $w=-729/11$. Assume $a\ne0,-27,\infty$. The family has $j=(t+27)(t+3)^3/t$. Its minimal rational elliptic surface has fibres $I_1$ at 0, $I_3$ at infinity, $II$ at $-27$, and $I_0^*$ at $a$. The discriminant is $2^{12}3^{12}t(t+27)^2(t-a)^6$. The twist at $a$ is at a smooth point of $S_t$.

For odd $m\ge1$, let $\mathcal V=R^1f_*\mathbb Q$ on the four-punctured base and
$$M_m=H^1(\mathbb P^1,j_*\operatorname{Sym}^m\mathcal V).$$
We use Betti cohomology for Hodge computations and geometric Frobenius for étale computations. $M_m$ is pure of weight $m+1$. The geometric monodromy is Zariski dense in $\mathrm{SL}_2$ (nonconstant map to the elliptic moduli stack, generically finite; passing to a level cover makes this the usual modular monodromy). In particular there are no global invariants. Also the local $-I$ at $a$ alone excludes invariants for odd $m$. At the two cusps, the symmetric power of the rank-two unipotent Jordan block has one invariant. At $II$ the eigenvalues on $\mathcal V$ are primitive sixth roots with exponents $\pm1$, and at $I_0^*$ they are both $-1$; neither additive puncture has eigenvalue 1 in odd weight. The Euler characteristic formula therefore gives $\dim M_m=2(m+1)-2=2m$.

## 1.1 Canonical Hodge degrees

Use the Deligne extension with residue eigenvalues in $[0,1)$. The minimal Weierstrass Hodge line has degree one. At type $II$ with local parameter $z$, take the cover $z=u^6$ and change $x=u^2X,y=u^3Y$. The minimal differential is $u^{-1}dX/Y$. The invariant regular generator of the extended Hodge line is $u^5dX/Y=z\,dx/y$; its residue weight is $5/6$. At $I_0^*$, the cover is $z=u^2$ with the same $x,y$ scaling. The invariant regular generator is $u\,dX/Y=z\,dx/y$, of weight $1/2$. Thus the canonical Hodge line has degree $1-2=-1$. The other Hodge quotient has weights $1/6$ and $1/2$ at these points. The residue trace of the full extension is one at each additive point and zero at both cusps; its determinant has degree $-2$, so the quotient also has degree $-1$.

The tensor power of the extended Hodge lines need not be the canonical extension of the tensor local system. For the symmetric power Hodge piece $(p,m-p)$ the local weights prior to reduction modulo integers are $(m+4p)/6$ and $m/2$. Multiplying the corresponding local lattice by the inverse integral powers of the parameter changes degree by the two floor terms. Consequently
$$d_p=\deg E^{p,m-p}=-m+\left\lfloor\frac m2\right\rfloor+\left\lfloor\frac{m+4p}{6}\right\rfloor,\quad 0\le p\le m.$$
This is an assertion about the Hodge-graded Deligne lattice, not about the degree of a tensor product of minimal Weierstrass Hodge bundles.

## 1.2 Filtered intersection cohomology

The logarithmic filtered de Rham complex computes middle extension cohomology by imposing the image-of-residue condition at unipotent punctures. At the additive punctures all odd-weight residue eigenspaces are nontrivial, so both permit the logarithmic target. At each cusp, the limiting monodromy has one length-$(m+1)$ block and its image contains the target Hodge graded line of index $p-1$ for $1\le p\le m$, but not the highest grade $m$. Thus in interior total Hodge grade $p$ the two terms on the base are a line of degree $d_p$ and a line of degree $d_{p-1}+2$ (the logarithmic differential bundle has degree 2 on the four-punctured projective line). Hodge-to-de Rham degeneration for the polarized middle extension and absence of $H^0,H^2$ imply that minus the Euler characteristic of this two-term complex is the Hodge number. Equivalently, apply Dettweiler--Sabbah's parabolic Hodge formula, Proposition 2.3.3, to the same local weights and primitive unipotent block. Hence
$$h^{p,m+1-p}=2+d_{p-1}-d_p\quad(1\le p\le m).$$
The edge $p=0$ has only the degree-zero term, giving $-1-d_0$; the other edge is equal by symmetry. The dimension sum is $2m$. At $m=7$ the degrees are $(-3,-3,-2,-1,-1,0,1,1)$ and the Hodge vector in increasing $p$ is
$$(2,2,1,1,2,1,1,2,2).$$
For every odd $m$, at $k=(m+1)/2$, the floor terms for $p=k-1,k$ are equal. Thus **$h^{k,k}=2$**. The formula is independent of the location of the distinct twist branch. The script checks the dimension, symmetry and middle-number identities through weight 31; the displayed floor identities establish the general formula. No claim is made that every complex Hodge direction is a rational Hodge class.

## 1.3 Real trace and wrong Tate parity

Let $c$ be the real involution acting on Betti cohomology, extended complex linearly. It sends a Hodge summand $(p,q)$ to $(q,p)$; nonmiddle pairs contribute zero to its trace. The constructible-sheaf fixed-point trace can be evaluated on the real base by a real-equivariant triangulation. At smooth real fibres, $c$ on $H^1(E)$ has eigenvalues $+1,-1$, so its odd symmetric-power trace is zero. Additive punctures have zero invariant stalk. At a nodal fibre the invariant line is the cohomology of its dual graph: conjugation acts by $+1$ for a split real node and $-1$ for a nonsplit one. The same sign holds in odd symmetric weight. Because $H^0,H^2$ vanish, the trace on $M_m$ is the negative of the sum of the two cusp signs.

The tangent squareclass at the node at $t=0$ is $81a$: the double root on $R_0^{(a)}$ is $27a$, so the squared tangent slope is $3\cdot27a$. At infinity, in the minimal coordinates $x/t^2,y/t^3$, the cubic is $X^3-27X+54$ with double root 3 and tangent squareclass 9. Hence
$$\operatorname{tr}(c\mid M_m)=-1-\operatorname{sgn}(a).$$
For positive $a$ both middle Hodge dimensions are negative eigenvectors of $c$. For negative $a$ the two-dimensional middle summand has one $+$ and one $-$ direction. A real algebraic cycle class in degree $2k$ satisfies $c(z)=(-1)^kz$ in untwisted Betti cohomology (equivalently the class in the Tate twist is fixed). For $m\equiv3\pmod4$, $k$ is even and the required sign is positive. For positive $a$ the middle Hodge piece contains no such direction. For $m\equiv1\pmod4$ this obstruction does not apply, in agreement with the existing Sym5 program. In particular, it is not just an obstruction caused by the coefficient prime or detector.

# 2. Consequence for a spread cycle; exact scope

Suppose a codimension-$k$ algebraic cycle over $\mathbb Q(t)$ on $(R_t^{(a)})^m$ is projected to the primitive symmetric-power component, or is obtained by a trace from the marked cover and is defined over $\mathbb Q(t)$. Shrink the base to spread the cycle. The fibre projector leaves cohomological degree $m$; its projected total cohomology in degree $m+1$ lands in $H^1(U',\operatorname{Sym}^m\mathcal V)$. Boundary weights in this open cohomology are strictly greater than $m+1$, so the algebraic cycle class is in the parabolic weight piece $M_m$ (via the canonical injection). For added smooth punctures the boundary weight is $m+2$; at the unipotent cusps the coinvariant with the boundary twist has weight $2m+2$; the additive punctures contribute no odd-weight invariants. This is the same Leray and weight argument used in the prior packet.

For positive $a$ and $m\equiv3\pmod4$, the real trace proof forces this projected class to vanish. The argument works over any number field with a real embedding, for a family defined over that field. Comparison with the étale cycle class and Hochschild--Serre then kill the rational generic Abel--Jacobi class: the potential constant arithmetic term is $H^1(G_K,H^0(U'_{\overline K},\operatorname{Sym}^m\mathcal V(k)))=0$. The same reasoning applies to the projected Leray class of an integral spread after inverting the projector denominators. At odd coefficient primes for which the projector is integral, the relevant integral $H^1$ is torsion-free at that prime, since the geometric inertia $-I$ acts by $-1$ on odd symmetric tensors and the residual $H^0$ is zero. The coefficient exact sequence shows that a rationally zero integral class cannot supply a nonzero specialization via a compatible integral spread. This last statement requires the usual specialization compatibility and a spread on which the detector is defined; it is not a general theorem about arbitrary reduction of cycles.

**Scope:** this excludes the stated compatible rational half-trace strategy on the original base, not an isolated primitive class on $176c2^7$, not a family on a different base, not every cycle on a marked cover with a nontrivial descent character, and not a cycle defined over a totally imaginary constant field. It excludes algebraic-cycle classes with the specified descent, without invoking the Hodge or Tate conjecture. It does *not* assert that the full $\ell$-adic invariant space vanishes: inferring a real Hodge sign for arbitrary étale invariant vectors would require additional theorems. No characteristic-zero seed has been found.

# 3. Good-prime test at 11: exact correspondence method

The earlier exact polynomial at 7 had normalized roots of unity $+1$ and $-1$, each simple. A second prime is valuable even after the real obstruction because an anti-real potential Tate class could still exist.

At 11 the original branch satisfies $5^2=729$ in the residue field, giving a useful self-correspondence. Write $b(t)=729/t$. The rational 3-isogeny has kernel abscissa $r=3(t-5)(t+27)$. For the quotient, normalized Vélu coefficients are
$$A'=A-10(3r^2+A),\quad B'=B-14(5r^3+3Ar+2B).$$
Here $A,B$ denote the *twisted* coefficients of $R^{(5)}$. Symbolic substitution in characteristic zero gives $A'=D^2 A(b(t)), B'=D^3 B(b(t))$, where $D=t^2(t-5)/(9(5t-729))$. In characteristic 11 this becomes $D=t^2$. The quotient map followed by scaling $(x,y)\mapsto(x/t^2,y/t^3)$ therefore defines an isogeny $\phi_t:R_t\to R_{b(t)}$. The composite $\phi_{b(t)}\phi_t$ is $[3]$: the generic elliptic curve is nonisotrivial with endomorphism ring $\mathbb Z$, the composite has degree 9, and its differential is $t b(t)=3$ in characteristic 11, fixing the sign. The induced correspondence $W$ on $M_7$ commutes with Frobenius and satisfies $W^2=3^7$. Its similitude multiplier is $3^7$. Thus the two $\pm27\sqrt3$ spaces are orthogonal, nondegenerate and of dimension 7 each (one may take coefficient field $\mathbb Q_{17}$, where 3 is nonsquare). This enables reconstruction from three correspondence traces and four ordinary traces instead of counting over $\mathbb F_{11^7}$ or $\mathbb F_{11^8}$.

For $q=11^d$, define $h_0=1,h_1=u,h_n=uh_{n-1}-vh_{n-2}$. The ordinary trace is $A_d=-\sum h_7(a_t,q)-2$, with sum over good parameters in $\mathbb F_q$ and both split cusp contributions included. The twisted trace is
$$B_d=-\sum_{t^{q+1}=729,\ t\ne\pm27}h_7(b_t,3q).$$
Here $b_t$ is the trace of the degree-$3q$ endomorphism $C_t=\operatorname{Frob}^q_{b(t)}\circ\phi_t$ on $R_t$ over $\mathbb F_{q^2}$. The isogeny identity implies $C_t^2=[3]\operatorname{Frob}^{2q}$, so $b_t^2=3(a_{t,q^2}+2q)$. The sign is certified by the group identity
$$[b_t]C_t(P)=[3(q+1)]P\quad(P\in R_t(\mathbb F_{q^2})).$$
The code tests both signs on actual points, rejecting unresolved cases, and checks $C_t^2(P)=[3]P$ and membership in the curve. At fixed additive punctures the odd-weight invariant stalk is zero; the two cusps are interchanged by $b$ and do not contribute to $B_d$. These tests fix the sign without floating-point approximation except integer square-root bounds corrected or checked exactly.

| $d$ | $A_d$ | $B_d$ |
|---:|---:|---:|
|1|3658|621108|
|2|-53510146|-1924490016|
|3|-4748119405814|142989462473364|
|4|98096850755350478|not needed|
|5|639781510106537143498|not needed|

The first three traces in each sector are $(A_d\pm B_d/(27\sqrt3))/2$. Newton identities give the first four descending coefficients for the plus sector:
$$1,\;-1829-3834\sqrt3,\;37099491+12952170\sqrt3,$$
$$657218351625-390962216700\sqrt3.$$
Poincaré reciprocity in dimension 7 gives $c_{7-i}=\epsilon(11^4)^{7-2i}c_i$. The two sectors have the same reciprocity sign by local coefficient-field conjugation. The fourth ordinary trace uniquely selects $\epsilon=-1$ (normalized determinant $+1$ in each sector, not $-1$). A separately counted fifth ordinary trace, not used in reconstruction, agrees exactly. The full polynomial is the product of the two conjugate sector polynomials. Exact cyclotomic division of $11^{-56}P_{11}(11^4X)$ gives $(X-1)^2$ and a remaining factor of degree 12 with no root of unity. The code checks all possible cyclotomic factors: $\varphi(n)^2\ge n/2$ gives $n\le392$ for degree at most 14. The coefficients are in `results11.json`.

The original family therefore has a two-dimensional potential Tate space at 11, both signs positive before a finite residue extension. In conjunction with 7 this is consistent with one rational candidate and two potential candidates after constant-field extension. It does not identify global vectors or prove that the Frobenius directions at different primes coincide.

# 4. Collision at 5: a further conditional sieve

At 5 the branch $a=5$ collides with the cusp 0. The main limiting surface is the twist by $t$, with singular fibres $I_1^*$ at 0, $II$ at $-27$, $I_3$ at infinity. Its odd-weight-seven parabolic rank is 7. Exact point counts over $\mathbb F_{5^d}$ for $1\le d\le4$ give traces $293,595939,80418437,299822585671$. Rank-seven reciprocity and these traces give
\begin{align*}
P_{\mathrm{main}}(X)=(X-625)(&X^6+332X^5-47545X^4\\
 &+26591000X^3-18572265625X^2\\
 &+50659179687500X+59604644775390625).
\end{align*}
After normalization there is exactly one root of unity, $+1$.

There is a natural topological nearby-cycle argument. In a disk containing the two colliding punctures the monodromies are $T=J(1,8)$ on the cusp and $S=-I$ on the twist puncture. Boundary monodromy $-T$ has no invariants or coinvariants; cutting the sphere along this boundary separates the parabolic cohomology into two summands of rank 7. On the two-puncture disk use cocycles with the twist-puncture value gauged to zero (possible since $S-I$ is invertible). The remaining value lies in $\operatorname{im}(T-I)$, dimension 7. The pure braid acts on this quotient by $-T$ or its inverse, giving a single block with eigenvalue $-1$ of size 7. The outside summand is the main limiting parabolic cohomology.

**Remaining arithmetic lemma:** the topological decomposition and braid calculation need to be transferred to the local Weil--Deligne representation at 5 for this exact collision. One possible approach is the blowup of the marked base at $(t,5)$, with sections separating on the exceptional component in coordinate $t/5$, followed by tame nearby cycles for the symmetric-power local system. For $\ell=17$ the finite residual monodromy group has order prime to 5, and higher 17-power congruence kernels are also prime to 5, which helps with tame specialization. This does not by itself prove the requisite arithmetic comparison, Frobenius action on the main block, or polarization of the other block. Do not use the following conclusions without this lemma.

If the comparison gives the two blocks above, with a nondegenerate weight-eight pairing on the seven-dimensional collision block, its monodromy invariants after finite extension have dimension one. The relation $FNF^{-1}=5^{\pm1}N$ and the weight-eight similitude imply that eigenvalues in the single monodromy chain have absolute values $5^1,5^2,\ldots,5^7$. The invariant extremal line cannot have Tate magnitude $5^4$. Therefore only the main block can supply a potential Tate vector, of dimension at most one over all constant fields. Its local Frobenius sign at 5 is positive. Combined with 11, it yields a possible **quadratic character sieve**: for the finite Galois span of an actual algebraic cycle class, the one-dimensional space is orthogonal after twisting and thus has character of order at most two. Good reduction away from 2,3,5 gives unramified characters there, using compatible cycle realizations at auxiliary coefficient primes; the main-block comparison would give unramifiedness and positive sign at 5, and the good polynomial at 11 gives positive sign there. Among squareclasses $\pm1,\pm2,\pm3,\pm6$ only 1 and $-6$ split at both 5 and 11. Real parity excludes 1. This singles out $\mathbb Q(\sqrt{-6})$ as a conditional candidate for the original family, not a proven field of definition and not proof a cycle exists.

# 5. Redesign: keep the root and arithmetic witnesses

Rather than pursue the impossible real direction of the original family, move the twist branch to a negative rational parameter. A useful construction is
$$a=w-(w-5)\kappa^2,\quad w=-729/11,$$
so that $(w-a)/(w-5)=\kappa^2$ and the root elliptic curve is unchanged up to rational isomorphism. To keep the exact endpoint valuation witnesses at 17,43,107, impose $a\equiv5\pmod{p^2}$ at these primes. The following explicit choice has these properties:
$$A=17^2 43^2,\quad B=2\cdot107^2\cdot11^2,\quad \kappa=(B-A)/(B+A),$$
$$\kappa=\frac{2236297}{3305019},\qquad a=-\frac{367470340996483}{10923150590361}.$$
All named primes have unit denominators. The exact identities are verified in `verify_followup.py`. In addition $a\equiv5\pmod7$ and $\pmod{11}$, but $a\equiv2\pmod5$, so the collision is avoided at 5. The real trace is zero and the middle Hodge space has one positive direction. This is a necessary archimedean condition for a rational algebraic class, not a rational Hodge class construction.

At the curve level the two families differ by twisting at each endpoint by $(t-a)/(t-5)$. For a chain of isogenies, the comparison of the old and new accumulated twist classes is the product of these endpoint factors modulo squares; the intermediate factors cancel. This follows by comparing both transports over a common quadratic extension and keeping track of the two endpoint descent characters. The initial factor is a square by construction. At the original local witnesses where the valuation of $t_n-5$ is exactly one (respectively zero), and the other transport factors are units as in the original certificate, the corresponding valuation of $t_n-a$ is exactly one (respectively zero). Indeed $a-5$ has valuation at least two at each witness prime, also after extension when using normalized valuations on the unramified witness branches. Thus the one/absent witness pattern is unchanged. The original squareclass and Kummer argument can be reused to the extent that it depends solely on these exact endpoint witnesses and the same imported path hypotheses. This is not a proof that every squareclass at every place is unchanged or that the existing geometric Fano-cycle identities survive. In particular the coefficient representation at the root is literally the same after the chosen root isomorphism.

At 43 the whole reduced curve family and its isogeny transport constants agree with the old family; the root scaling is by a unit. The known period-one arithmetic path therefore remains available, along with the local graph-contraction target. This does not assert nonvanishing of a new geometric cycle, nor does it transfer the Sym5 seed.

## 5.1 New good-prime certificate at 5

For $a=2$ in $\mathbb F_5$, the four punctures remain distinct, and the cusp at 0 is nonsplit (the squareclass $81a=2$ is nonsquare), while infinity is split. In the trace over $\mathbb F_{5^d}$ the boundary correction is consequently $-1-(-1)^d$. Counting the smooth fibres by Frobenius orbits gives the exact traces through degree eight in `redesign_traces5.csv`. All odd traces vanish. The even traces are
$$(-1254970,\ 626104887950,\ -214698365917368250,\ 16354566993546144788750).$$
Newton identities and rank-14 reciprocity (sign selected by the eighth trace) give $P_5(X)=(X-625)(X+625)Q_{12}(X)$, with
\begin{align*}
Q_{12}(X)={}&X^{12}+1018110X^{10}+438041709375X^8\\
&+149852635351562500X^6+66839860439300537109375X^4\\
&+23704720661044120788574218750X^2\\
&+3552713678800500929355621337890625.
\end{align*}
No further normalized root of unity exists. At 7 and 11 the redesigned model reduces to the original, so those exact polynomials carry over unchanged. The candidate passes the three finite-prime screens and has the required real sign. Each positive eigenline is only a local necessary condition. Distinct Frobenius elements need not share a fixed vector. A next good prime at which $a$ differs from 5 is particularly informative; the present data do not settle existence of the global rational Tate direction.

A superficially simpler redesign, twisting the old family by $t/w$, also changes the cusp signs and preserves the root. However its constant factor has squareclass $-11$. The remaining $t$-twisted local system has good tame parabolic reduction at 11, so tensoring by this ramified quadratic character rules out local invariant vectors there. This alternative is not equivalent to moving the branch as above.

# 6. Red-team and next decisions

The pivotal points requiring independent review are the Deligne lattice conventions, the residue-image Hodge grades at the two cusps, the real trace on constructible intersection cohomology, and the comparison of the projected geometric and arithmetic cycle classes. The Hodge calculation explicitly uses $[0,1)$ rather than $(-1,0]$ residues; the inverse powers in the symmetric extension raise degrees. The middle Hodge number is computed, not inferred from the dimension of the Frobenius Tate subspace. The trace is that of pullback by a real involution on Betti cohomology, not complex conjugation of coefficients. Real split nodes give positive graph action, so the sign agrees with the Tate twist for Sym5 but not Sym7. This is the main theoretical upgrade. Its application to cycles is restricted to the indicated rational spread/half-trace and integral compatibility.

Numerical safeguards: the point count method uses the Hasse interval and actual point annihilation; the true group order is never removed from the candidate set, so a unique remaining candidate is exact. Ambiguous counts fall back to the quadratic character sum. Small fields are cross-checked by direct counting. Field tables require a full primitive cycle. The correspondence sign test at 11 rejects ambiguity, and the independent fifth trace validates the reconstruction. Reciprocity signs are explicitly determined, including the even-rank case where a zero middle coefficient does not distinguish signs. Root-of-unity division is exact. These are reproducible computations, not a proof of global Tate or Hodge algebraicity.

The proposed local arithmetic comparison at the collision remains the most delicate outstanding step; the imaginary quadratic candidate is therefore conditional. The negative branch is a concrete candidate, not a uniquely optimized choice. There are other admissible rational branches, and it may be preferable to search the one-parameter set of negative $a$ with the same root and valuation constraints rather than invest in a single candidate. Exact finite-prime tests can eliminate a branch if its positive Tate eigenvalue fails at one good prime. Even surviving many tests cannot establish a global Tate class. A more structural route is to study the variation of the parabolic motive as $a$ varies, look for special algebraic parameters, and compute its monodromy and Hodge locus. Then investigate actual codimension-four cycles, including classes on a different base or over imaginary constants with an explicit descent character. The positive analytic sign result for the isolated root from the prior packet is unchanged by this family obstruction.

# References and literature positioning

The literature search in this follow-up focused on parabolic Hodge formulas, variations of parabolic local systems, and elliptic surfaces. The earlier literature audit is retained verbatim in the nested archive. The relevant general tools are established; the application to the displayed family, real parity calculation, finite-field polynomials and branch redesign are the new material here. No claim of exhaustive priority is made.

- M. Dettweiler and C. Sabbah, *Hodge theory of the middle convolution*, Publ. RIMS **49** (2013), 761--800, [doi:10.4171/PRIMS/119](https://doi.org/10.4171/PRIMS/119), [arXiv:1209.4185v4](https://arxiv.org/abs/1209.4185v4). Proposition 2.3.3 and its proof, especially pp. 19--20 of the arXiv version, give the parabolic Hodge-number formula in terms of degrees and local Hodge data. The later erratum concerns a different theorem (3.2.3); check the precise version and conventions. This provides the substantive external verification of the Hodge calculation, not an existing result about this specific family.
- C. Doran, A. Harder and A. Thompson, *Hodge Numbers from Picard--Fuchs Equations*, SIGMA **13** (2017), 045, [doi:10.3842/SIGMA.2017.045](https://doi.org/10.3842/SIGMA.2017.045). Related computational framework for parabolic Hodge data. The method is standard; the full numerical and real-place application is family-specific.
- C. Doran and J. Kostiuk, *Geometric Variations of Local Systems and Elliptic Surfaces*, [arXiv:1911.00402](https://arxiv.org/abs/1911.00402). Relevant to varying the twist branch and studying resulting parabolic motives and monodromy; a particularly relevant direction for the proposed redesigned parameter search.
- M. Dettweiler and S. Wewers, *Variation of local systems and parabolic cohomology*, Israel J. Math. **156** (2006), [doi:10.1007/BF02773830](https://doi.org/10.1007/BF02773830). Provides the cocycle and braid viewpoint; not a substitute for the arithmetic nearby-cycle comparison at the specific 5-adic collision.
- T. Rudd, [All-depth Griffiths classes](https://github.com/tavisrudd/sym5-griffiths-all-depth), and [Optimal Selmer Fields](https://github.com/tavisrudd/optimal-selmer-fields). The original family, path, Kummer witnesses and optimization theorem are imported from these and the previous packets; no independent verification of the full original arithmetic hypotheses or characteristic-zero geometric claims is asserted.

