# The actual level-three linear system for both Fano sum divisors

An explicit degree-one reference cycle makes each Fano sum divisor
\(A_5\)-invariant. For this reference the actual line bundle is
\(\mathcal O(3\Theta)\) on both sources. Its invariant section space has
dimension at most 21. A diagonal elliptic product cover gives algebraic
coordinates for evaluating it, and the native replay lifts actual skew
line sums and the reference shift to that cover over \(\mathbf F_{31}\).
It computes restriction ranks before theta descent. The descended theta
evaluations and the section coefficients remain open.

## An equivariant reference cycle

[Proved] Use labels in the order \((\infty,0,1,4,3,2)\), with the last
two interchanged from Paper B. Let \(c\) be a root of
\[
Q_s(c)=(s-1)c^3-6c^2+6c+(s+1),
\qquad \operatorname{disc}(Q_s)=-27(s^2+27)(s^2-5).
\]
The line \(\ell_c\) has rows
\[
 (2,-1,-1,-c,2c,-c),\qquad (0,1,-1,-c,0,c).
\]

To see this, use \(g(q)=1/(1-q)\) and \(h(q)=1-q\) over
\(\mathbf P^1(\mathbf F_5)\). The permutations are a pair of 3-cycles
and an involution with \(hgh=g^{-1}\). For a primitive cube root \(\zeta\),
write an eigenvector of \(g\) as \(a(1,\zeta,\zeta^2)\) and
\(b(1,\zeta,\zeta^2)\) in the two cycle blocks. Among the ten monomials
in the orbit of \(\{\infty,0,1\}\), one is wholly in the first block.
Three have two labels in the first block and exponent sum one modulo
three. The remaining six have two labels in the second block, three
each with exponent sums zero and one. The cubic restriction is therefore
\[
 (s+1)a^3+6\zeta a^2b+6(1+\zeta)ab^2+(s-1)b^3
\]
after normalization. Substitute \(a=1,\ b=\zeta^2 c\). The resulting
vector \(v\) and \(hv\) are cubic zeros in distinct eigenspaces.
The mixed cubic terms along their span vanish by their nontrivial
character under \(g\). The displayed rows are \(v+hv\) and
\((v-hv)/(\zeta-\zeta^2)\). Thus the line is defined over \(K(c)\)
without adjoining \(\zeta\).

The stabilizer contains the order-six subgroup \(\langle g,h\rangle\).
A larger stabilizer would have order 12, 30 or 60. Order-12 subgroups
are \(A_4\), which have no subgroup of order six. Simplicity excludes
an index-two subgroup, and irreducibility of the five-dimensional
representation excludes an invariant two-plane. The orbit has ten
lines. With \(H\) the cubic's hyperplane class, use the invariant
degree-one cycle
\[
 B_c=\sum_{\ell\in A_5\ell_c}\ell-3H^2.
\]
The map \(\ell\mapsto\operatorname{AJ}(\ell-B_c)\) is equivariant.
Its sum divisor \(D_c\) differs from the based-star sum by translation
by \(T=2\operatorname{AJ}(\ell_0-B_c)\). The working height
normalization uses the base-line marking, so that translation must
be carried into the ratio of sections.

## The centered bundle is exactly level three

[Proved] The canonical symmetric theta divisor with triple point at zero
is \(A_5\)-invariant. Stage 4a gives the reduced irreducible divisor
\(D_c\) class \(3[\Theta]\). Thus the degree-zero difference
\(P=\mathcal O(D_c-3\Theta)\) is invariant. An \(A_4\) subgroup acts
transitively on the six labels, since the order-ten point stabilizer
intersects it in order at most two and the orbit has at most six
points. Its norm acts as zero on the five-dimensional augmentation
representation and hence on \(J\) and its dual. This gives \(12P=0\).

For an order-five \(k\) fixing label \(q\), set \(N=\sum_{i=0}^4 k^i\).
On the augmentation representation \(N/5\) projects onto the line
spanned by \(v_q=6e_q-\mathbf1\). If \(b\) moves \(q\), then
\(v_q\cdot bv_q=-(v_q\cdot v_q)/5\). Hence \(NbN=-N\), including on the
abelian variety and dual by their tangent representations. Applying
the identity to \(P\) gives \(25P=-5P\), hence \(6P=0\).

On each source select the characteristic-zero reference root lifting
the corresponding simple root in the replay at 31. The field \(K(c)\)
has a place with residue field \(\mathbf F_{31}\), and \(P\) is rational
over \(K(c)\). The cubic has good reduction there. Each root elliptic
curve has 37 rational points over \(\mathbf F_{31}\), so the star isogeny
gives \(37^5\) for the intermediate Jacobian and its dual. The reduction
of \(P\) is zero and specialization on prime-to-31 torsion is injective.
Thus \(P=0\) on both chosen references.

## The invariant space has at most 21 dimensions

[Proved] Write \(V=H^0(J,\mathcal O(D_c))\), of dimension \(243\).
The invariant divisor canonically linearizes this space and fixes
the defining section. By the nondegenerate theta-group commutator,
the Weyl operators span the distinct one-dimensional weight spaces
of \(\operatorname{End}(V)\) indexed by \(J[3]\). The action of an
element \(a\in A_5\) permutes the Weyl lines according to its action on
\(J[3]\); each stable line contributes a scalar of absolute value one.
Consequently
\[
  |\operatorname{Tr}(a\mid V)|^2\leq |J[3]^a|.
\]
For orders two and five the fixed dimensions are six and two because
averaging commutes with reduction modulo three. For order three the
3-adic Tate module has a saturated rank-two fixed lattice. On its
rank-eight quotient the characteristic polynomial is
\((X^2+X+1)^4\); the determinant of \(a-1\) has 3-adic valuation four.
Thus at least four Smith factors are units and the rank modulo
three on \(J[3]\) is at least four. The trace average gives
\[
 \dim V^{A_5}\leq (243+15\cdot27+20\cdot27+24\cdot3)/60=21 .
\]
For the actual section space, vanishing on the sum divisor cuts the
dimension to one. Evaluations at actual line-pair sums collectively
see that full kernel by density, so it suffices to find a rank witness
of size at most 20 after descending to the invariant basis.

## A diagonal algebraic product cover

[Proved from the six-axis gluing and the normalized edge comparison
in the [Fricke report](../stage4e-fricke.md)] Return to the standard
gluing order of the six labels. Use the five orthogonal directions
\[
\begin{split}
 d_1&=e_0-e_1,\quad d_2=e_2-e_3,\quad d_3=e_4-e_5,\\
 d_4&=(1,1,-1,-1,0,0),\quad d_5=(1,1,1,1,0,0).
\end{split}
\]
The last direction agrees modulo the diagonal with
\((1,1,1,1,-2,-2)/3\). Let \(W_{\mathrm{col}}\) contain the five
columns in the quotient basis where the omitted component is
subtracted from all others. Its determinant is \(-16\) and it
diagonalizes \(6I-\mathbf1\mathbf1^t\) to \(12,12,12,24,8\).
The first four directions lie in the three-primary heart, so
gluing divides their degrees by three. This gives
\(\pi_A:A=R^4\times E\to J\) with pullback polarization degrees
\(4,4,4,8,8\), of total isogeny degree 4096. The pullback of the
canonical symmetric principal bundle equals the centered product
of these degrees. Their difference would be a rational 2-torsion
line bundle on \(A\), and the same good reduction at 31, of odd
rational group order, rules it out.

The \(x\)- and \(y\)-projections of the Jacobian lattice in the
[gluing basis](../stage4e-pilot/README.md) are
\(\mathbf Z^5+H/6\) and \(\mathbf Z^5+H/2\), with \(H\) the four
heart generators. The corresponding product lattice determinants
are \(16/3^4\) and 16. Hence each coordinate projection of
\(\ker\pi_A\) has order \(256\). In the theta representation for the
pullback of \(\mathcal O(3\Theta)\), the 4096-dimensional dyadic space
splits off from the 243-dimensional level-three space. The chosen
descent linearization fixes a unique dyadic vector. The subgroup
acting by characters alone has size 16, so the vector is supported
on a coset of size \(4096/16=256\), on which the translation
projection acts transitively. Each level-three coordinate then
requires a sum of at most 256 products of univariate evaluations.
There are only \(12+12+12+24+24=84\) univariate basis values per point.

An algebraic construction starts from the Riemann–Roch basis on each
elliptic curve and diagonalizes the translation operators. Over
\(\mathbf F_{31}\) there is a unique Frobenius-invariant splitting of
the theta group over \(\ker\pi_A\). Splittings differ by a character;
a rational character would lie in the dual isogeny kernel on
\(J^\vee(\mathbf F_{31})\), which has odd order. From any splitting
over the appropriate finite extension one can solve the Frobenius
coboundary equation on the 4096-element character group to obtain
the unique correct splitting. This construction was not executed.

## Actual product lifts and native restrictions

[Proved from the edge comparison] Let \(q:J\to R^5\) be the based star.
The \(i\)-th polarized dual is
\(\operatorname{axis}(e_i-e_5)\circ\phi/3\), where \(\phi:R\to E\)
is the elliptic isogeny. Pairing the root with an axis vector gives
\(6x_i\), and applying \(\phi^\dagger/3\) gives
\(2\phi^\dagger(x_i)\). On the new diagonal product,
\[
 q\pi_A=2W_{\mathrm{col}}\,
   \operatorname{diag}(\mathrm{id}_R,\mathrm{id}_R,\mathrm{id}_R,
                      \mathrm{id}_R,\phi^\dagger).
\]
Both maps \(A\to J\) and \(J\to R^5\) are bijections on rational
points over \(\mathbf F_{31}\). Their kernels are supported at two
and three, and the respective rational group orders are \(37^5\).
Thus the product lifts of actual line sums, and of the reference
shift \(T\), are unambiguous there. Hensel lifting at such a residue
selects the genuine branch for a characteristic-zero sample with
that good reduction. Over the completion the Fano surface has smooth
local charts. Any nonempty analytic chart is Zariski dense after
base change to the completion. For compatible characteristic-zero
coordinates with known upper rank from vanishing, a nonzero minor
of the expected size in a good reduction or at higher certified
local precision determines the kernel dimension.

[Checked exactly] For \(s=12,c=7\) and \(s=10,c=13\) at 31, the
replay checks the marked cubics by gradient rank, enumerates the ten
reference lines, and checks their incidence and stabilizers by
Ergodis ranks and cubic evaluations. To compute the projected
translation \(q(T)\), it represents \(H^2\) by \(\ell_0\) and the
two lines of a split residual conic. The 20 and 21 covered split
planes respectively give identical projected translations, and
alternative available incidence charts agree on the based stars.
It computes each genuine lift on \(R^4\times E\) using Ergodis
matrix inversion modulo 37 and uses Vélu evaluation of
\(\phi([25]P)\) to invert the last elliptic dual isogeny. The
normalization is \(3\cdot25=1\bmod37\). A forward group calculation
checks the matrix inverse, and the elliptic images are checked on
the quotient equation. The certificate records the shift and a
skew-pair lift on each source.

[Checked exactly] For the eight affine centered skew sums from each
reference orbit the restriction of the eleven actual product sections
\(1,x_i,y_i\) has rank five over \(\mathbf F_{31}\). These columns
belong to the pullback linear system before theta descent. Their
rank supplies neither a certificate for the descended section nor
an upper bound for unrestricted samples. The remaining work is to
compute the actual descended basis and obtain an exact kernel from
more broadly sampled pairs. Recovering characteristic-zero
coefficients requires exact field arithmetic or independently
certified reconstruction after this rank check.

## Replay

From the Othello root, use the pinned compiler and the Ergodis library
from Stage 4a.

~~~sh
nix develop ~/src/ergodis/nix -c bash notes/C1339/stage4e-section/replay.sh --check
~~~

Set the ERGODIS_RLIB environment variable to a different compatible
library if needed. The script checks its hash inputs and compares
the regenerated output byte for byte with the tracked certificate.
The native checker uses exact arithmetic, no SageMath or floating
point. The group and polynomial arguments provide independent
checks of the reference orbit and the predicted lift equations.
