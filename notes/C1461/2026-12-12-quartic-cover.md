# C1461 · The four classes are a rational quartic cover

12 December 2026. Private corollary of the last section of `2026-12-12-five-edge-kernel.md`, with its five-edge hypotheses and marking. Let $a=(\sum_i m_i)^2$. Track the shift of the physical integral modulo the lattice $K$ of shifts obtained while fixing all closed periods. Use a base point and a chosen germ as in the meridian note.

**The four sheets of this continuation problem are the inverse branches of**
\[
                \boxed{\quad s=a\,z^2(2-z^2).\quad}
\]
This identifies covers, up to choice of a sheet marking. It does not express the Feynman integral as an algebraic function. Actual shifts within a sheet still form an infinite lattice.

Indeed the four-element orbit is the affine plane over $\mathbb F_2$ with coordinate classes $u,Uu$. All nonphysical nonzero finite threshold meridians act trivially on it. The physical meridian translates by the first basis vector, hence is a product of two disjoint transpositions. The infinity loop exchanges the two coordinates and adds the second basis vector, hence is a four-cycle. The remaining monodromy at zero is a single transposition. To see this, after filling the trivial punctures use the physical upper stem and the large circle as the usual two generators. The product of the translation and the affine swap, in either order and with either orientation of the large circle, is the linear swap or the swap plus $(1,1)$, each with two fixed points. The sphere relation gives the claimed type.

The displayed polynomial has the same branching. At infinity it has one pole of order four. The fibre over $a$ has two double points at $\pm1$. The fibre over zero has a double point at zero and simple points at $\pm\sqrt2$. There is no other branching by differentiation. For a fixed four-cycle, among the three double transpositions one is its square, which would leave a four-cycle at zero. The two other choices are conjugate by that four-cycle. Thus this branch data gives a unique transitive permutation triple up to simultaneous conjugacy. Classification of covers of the punctured sphere proves the assertion, and the identification extends over the branch points after compactification.

**Minimality.** A connected based finite cover on which every loop preserves the chosen shift class has degree divisible by four, since its fundamental group lies in the stabilizer of that class. The quartic attains four. To fix all four classes on every sheet requires the kernel of the permutation action, of index eight. The normal closure is also rational. In a parameter $w$ put
\[
       z=\frac{w+w^{-1}}{\sqrt2},\qquad
       \frac{s}{a}=-\frac{(w^2-w^{-2})^2}{4}.
\]
The second map has degree eight and is invariant under $w\mapsto iw$ and $w\mapsto 1/w$, generating the dihedral group of order eight. The first map has degree two and identifies the quotient by the reflection $w\mapsto 1/w$. Substitution recovers the quartic. In particular this finite part of the continuation depends on the masses only through the physical threshold, while the underlying closed local system still sees the other signed sums.
