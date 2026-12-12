# C1456 · Algebraic monodromy from one isolated threshold

12 December 2026 · Private. Input is C1455 `sunset/sunset-order.tex` at 63e1d1a7a, especially Theorem 1.1, Proposition 5.1 and Lemma 6.1. The argument below is independent of the C1455 local Jordan tables and of the Hodge numbers computed separately. No assertion of priority or finite index.

## 1. Statement

Let $n\ge2$, $h=n-2$ and fix arbitrary positive masses. Use C1455 notation
\[
 B(z)=\prod_j(1+\cdots+z^{n_j}),\quad d=B(1)-[z^{\lfloor n/2\rfloor}]B-[z^{\lfloor(n-1)/2\rfloor}]B .
\]
Let $G(s)=\mathbb E(s-H)^{-1}$ for the squared length $H$ of the planar walk with these steps. The associated projective sunset period equation has order $d$.

**Theorem.** For $n\ge3$ the complex monodromy representation of the minimal equation remains irreducible on every finite cover of the smooth parameter curve. It is the period representation of a rank-$d$ rational summand of $H^h$ of the resolved projective hypersurface. Explicitly the solution representation is $T^\vee$, identified with $T$ by the nondegenerate middle pairing. The complex Zariski closure in the period representation is the full group preserving the middle pairing,
\[
 \begin{cases}
 \operatorname{Sp}_d(\mathbb C)& n\text{ odd},\\
 \operatorname O_d(\mathbb C)& n\text{ even}.
 \end{cases}
\]
This includes repeated masses and accidental coincidences of thresholds. At $n=2$ the rank-one monodromy is $\{\pm1\}$ by the explicit square root, giving the same orthogonal formula. We distinguish the actual integral monodromy subgroup from its Zariski closure throughout.

## 2. Irreducible after every finite pullback

Let $n\ge3$ and $X_s$ be the family of C1455 Proposition 5.1 over a smooth connected open curve $C$ on which the scalar equation is ordinary and the horizontal Gysin restriction of C1455 is defined. Further puncturing preserves monodromy images by surjectivity on fundamental groups. Write $\mathcal H=R^h f_*\mathbb C$ for its middle cohomology. The family has $h^{h,0}=1$. Lemma 6.1 of that proof gives a simple complex subsystem $T\subset\mathcal H$ containing this moving line, generated fibrewise on the line by the residue $\eta_s$. A simple subsystem containing the line is unique, since any two intersect in a nonzero subsystem. The line itself can move inside this flat bundle.

The restriction of the torus functional gives a nonzero period of $T$ by the Gysin argument in that note. The map from $T^*$ to germs of multivalued functions given by evaluating flat functionals on $\eta$ is injective. Its kernel is invariant by continuation and cannot be the entire simple dual. Every such function solves the equation of $G$, because the orbit of the torus functional spans $T^*$. Thus $\dim T\le d$. For the converse inequality we do not need an algebraic projector onto $T$. Analytically the vectors
\[
                 \eta,\ \nabla\eta,\ \dots,\ \nabla^{d-1}\eta
\]
all lie in the flat bundle of $T$. They are generically linearly independent already in the ambient de Rham bundle. Indeed a dependence over the function field would give an equation for $G$ of order $<d$, by the horizontal restriction through residue. Since these sections are algebraic, nonvanishing of their wedge over the function field implies nonvanishing on a dense open. Therefore $\dim T\ge d$. In particular the solution representation is the dual of $T$ (up to the harmless Tate twist).

Take any connected finite étale cover $C'\to C$. The same geometric argument gives a simple subsystem $T'$ through the pulled-back top line. Its intersection with the pullback of $T$ contains the line and hence equals $T'$. Passing first to a connected Galois cover, every deck translate of $T'$ contains the very same line, so uniqueness gives equality. Therefore $T'$ descends to a nonzero subsystem of $T$, hence to all of it. Explicitly, its fibre is invariant under the normal subgroup and under representatives of the deck group. This proves irreducibility for every finite-index subgroup by taking the normal core and using the correspondence between finite topological covers of a smooth complex algebraic curve and finite étale covers. Branch points of a finite cover may be removed without affecting the image of the fundamental group of the original open curve. In particular the identity component of the algebraic monodromy group acts irreducibly, since its inverse image has finite index.

## 3. One rational vanishing line

Write $s_*=(\sum m_i)^2$. Among signed sums up to overall reversal this threshold has a single realization. In the projective torus all the $y_i=m_i x_i$ are equal there at the unique singular point, by the critical point calculation in C1455. The boundary charts remain smooth at this nonzero value by the local calculation in the proof of C1455 Proposition 5.1, which needs only $s\ne0$ at the boundary. In real angle coordinates near the aligned point with $\theta_n=0$,
\[
 H=s_*-\sum_{i<j}m_i m_j(\theta_i-\theta_j)^2+O(|\theta|^4).
\]
The form being subtracted is positive definite on these coordinates. The expression for $H$ on the real torus is the restriction of the complex product in the pencil in the same logarithmic coordinates. Thus the complex Hessian too is nonsingular. The derivative of the defining equation in $s$ is a unit here. There is one ordinary double point in a transverse smoothing.

Let $M$ be the local monodromy on the full middle cohomology. Then $\operatorname{rank}(M-I)\le1$ over $\mathbb Q$. For clarity, excise a small ball at the point. The complement of its interior is a proper submersion with boundary over the whole small disk, also a submersion on the boundary, so its monodromy is trivial. The variation is therefore in the image of the relative cohomology supported on the local piece. That group in degree $h$ is $H^h(F,\partial F;\mathbb Q)\simeq H_h(F;\mathbb Q)$ by excision and duality. In Morse coordinates the local fibre $F$ of $\sum_{\nu=1}^{h+1}z_\nu^2=\epsilon>0$ in a ball retracts onto the real $h$-sphere. Indeed the real and imaginary parts are orthogonal, the real squared norm is $\epsilon$ plus the imaginary squared norm, and one can contract the imaginary part while rescaling the real part. Small nonzero parameters give transverse sphere boundaries. This proves the rank bound.

The variation on $T$ is nonzero. Here is a direct test that also deals with a unipotent singularity invisible to the value of $G$ itself. In real Morse coordinates $u$ near the unique maximum, $H=s_*-|u|^2$ and the angle measure has positive analytic density at zero. On a small ball angular averaging and $x=|u|^2$ give the singular part of $G(s_*+z)$ as
\[
       \int_0^\delta \frac{x^{(n-3)/2}\,g(x)}{x+z}\,dx,
       \qquad g\text{ analytic},\quad g(0)>0 .
\]
The remainder is holomorphic at $z=0$ by compactness. Replace $g(x)$ by $g(-z)$ at the cost of another holomorphic function, by the divided difference. For an integral exponent $k\ge0$ one gets $-(-z)^k g(-z)\log z$ modulo holomorphic terms. For $k+1/2$ with $k\ge0$, division reduces to the integral of $x^{-1/2}/(x+z)$, whose nonholomorphic term is $\pi z^{-1/2}$ by elementary integration. The resulting term is $\pi(-z)^{k+1}z^{-1/2}g(-z)$. Neither is single valued. Consequently $M$ restricts nontrivially to $T$.

Its image line $\ell=\im(M-I)$ is rational in the ambient cohomology, and is contained in $T$ after complexification. All monodromy translates of this rational line span $T$ over $\mathbb C$ by simplicity. Their rational span thus supplies a rational structure $T_\mathbb Q\subset R^h f_*\mathbb Q$ on the summand. It is a subvariation by the flat type-$(0,0)$ construction in C1455, now also stable under conjugation. The middle pairing is nonzero there, because $\eta$ and $\bar\eta$ pair nontrivially by the volume integral. Its radical is invariant, hence zero by simplicity. The orthogonal projector for this pairing is rational and of type $(0,0)$. No descent of a chosen complex primitive idempotent is needed.

## 4. The algebraic group

Let $V$ be a fibre of $T$, $B_V$ the middle pairing, $\Gamma$ its monodromy, $G_0$ the identity component of the complex Zariski closure and $\mathfrak g$ its Lie algebra. The rank-one isometry $M$ satisfies
$\ker(M-I)=\ell^\perp$, since a fixed vector pairs trivially with every difference $My-y$ and dimensions agree. For a generator $v$ of $\ell$ we therefore have
\[
                  Mx=x+\alpha B_V(v,x)v,\qquad \alpha\ne0.
\]
For a symmetric form, preservation forces $2+\alpha B_V(v,v)=0$. This is the reflection in a nonisotropic line. For an alternating form the map is a transvection.

**Alternating case.** The integer powers of the transvection are Zariski dense in its one-parameter group. Under $\mathfrak{sp}(V)\simeq\operatorname{Sym}^2 V$, therefore, $\mathfrak g$ contains $v^2$ and all $w^2$ for $w$ in the $G_0$-orbit of $v$. The orbit spans $V$ by §2. Its subset with $B_V(v,w)\ne0$ is nonempty and dense since $G_0$ is connected, hence irreducible as a complex algebraic group. On this subset the bracket of the two squares is a nonzero multiple of $v\odot w$. These $w$ still span $V$, giving $v\odot V$ in $\mathfrak g$. Translating by $G_0$ gives the whole symmetric square. Connectedness of the symplectic group finishes the argument.

**Symmetric case.** Normalize $B_V(v,v)=1$. Identify $\mathfrak{so}(V)$ with $\bigwedge^2V$ via
$(v\wedge w)x=B_V(v,x)w-B_V(w,x)v$. Since the reflection normalizes $G_0$, for $X\in\mathfrak g$ the negative component
\[
                (X-MXM^{-1})/2=v\wedge Xv
\]
also belongs to $\mathfrak g$. Set $U=\mathfrak g v\subset v^\perp$. The subalgebra in $\mathfrak g$ killing $v$ preserves $U$ by the bracket formula. Every $X$ is a sum of an element of this subalgebra and $v\wedge w$ with $w\in U$. Thus $\mathbb C v+U$ is $\mathfrak g$-stable and hence $G_0$-stable by connectedness. It equals $V$ by §2. All $v\wedge v^\perp$ belong to $\mathfrak g$ and their brackets span $\bigwedge^2v^\perp$. This gives $\mathfrak{so}(V)$. The reflection itself has determinant $-1$, so the full closure is orthogonal.

Dualizing gives the groups in §1. The proof requires neither that the finite local monodromies be simultaneously in a prescribed basis nor that their other singular values be simple.
