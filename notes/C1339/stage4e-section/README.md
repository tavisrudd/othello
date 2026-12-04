# The actual level-three linear system for both Fano sum divisors

Each actual centered Fano sum divisor has an exact section in
\(\mathcal O(3\Theta)\) given by signed cofactors of an explicit
algebraic evaluation matrix. The correct dyadic gluing sheet
is sheet 2 for both sources. Over \(\mathbf F_{31}\) the
restriction ranks are 14, and adjoining ambient rows gives
rank 15. The other sheet gives rank 15 already on the
line-pair sums and is excluded. The coefficient vectors in the
certificate are reductions of the exact cofactor formulas.
The archimedean means still require a compatible absolute
normalization of the theta ratios.

An explicit degree-one reference makes the sum divisors
invariant. A diagonal elliptic product cover supplies algebraic
coordinates and genuine lifts of the reference shift and skew
sums in characteristic 31.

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
the unique correct splitting. The exact executable construction is described below.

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
an upper bound for unrestricted samples. The section recovery below uses actual theta descent and a
broader sample of line pairs.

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

## Theta descent and algebraic section coefficients

The executable descent works over the displayed field of degree twelve
over \(\mathbf F_{31}\). The initial torsion basis is selected from a
fixed ordered list of points by multiplication into \(E[8]\), with
independence checked on 2-torsion. For both candidate gluing sheets,
the kernel has elementary factors \(8,8,4,4,2,2\), and the checker
verifies its Frobenius and labeled \(A_5\) actions and that its
generators map to zero under \(q\pi_A\). The two label orders must be
converted explicitly. In Paper B coordinates, the last label is 3;
the theta graph instead uses last label 4. The evaluator reorders
the star as \((0,1,2,4,5,3)\) and subtracts the new last component.

On the product with principal pullback degrees \(d_i\), the raw lift
of a kernel element \(k\) translates by \(k\) and multiplies by the
product of Miller functions with divisors \(d_i[-k_i]-d_i[0]\).
The code checks the commuting generators, normalizes their orders,
and corrects their character using the invertible Frobenius
coboundary. This gives the unique Frobenius-invariant splitting.
Cubing the multipliers gives level-three descent. Projection of
the product monomials onto the descended subspace is the sum over
4096 translations with these factors. The field-trace shortcut
agrees with the full sum at the test point of each source and sheet.
For each field-rational evaluation the terms on a Frobenius orbit
sum to its field trace divided by the field degree over that orbit's
subfield.

Let \(\vartheta\) be a nonzero projected principal section. Because
\(A_5\) has no nontrivial characters it supplies an invariant
trivialization by \(\vartheta^3\) on its nonzero locus. In this
trivialization, the invariant sections used for restriction rows are
obtained by averaging the ratios of the descended level-three
sections to \(\vartheta^3\) over the group. The theta-zero samples
are skipped. Distinct group orbits are deduplicated using their
least star representatives. The recorded ambient rows use explicit
multiples of one root-curve point in the star coordinates and have
no asserted incidence with \(D_c\).

The product columns have zero-based indices. The first 31 are
\(1\), the five \(x_i\), the five \(y_i\), the five \(x_i^2\),
the five \(x_i y_i\), and the ten \(x_a x_b\) ordered by \(a>b\).
The remaining 40 are the five \(x_i^3\), the five \(x_i^2y_i\),
the ten \(y_a y_b\) ordered by \(a>b\), and the twenty \(x_a y_b\)
in lexicographic order with \(a\ne b\). These are all sections of
the known split level-three product. The invariant section space
has dimension 15. At three the
six-axis lattice is the direct sum of the two elliptic period
directions, with the three-primary heart enlargement on the first.
Modulo three these directions give two complementary
\(A_5\)-stable Lagrangians for the theta commutator pairing. On the
unextended direction the module is the six-label permutation
module modulo its constant line. The fixed dimensions for elements
of orders two, three and five are respectively three, two and one.
For order three this follows from the two length-three cycles,
whose Jordan blocks become blocks of lengths three and two after
quotienting by the constant line. The symmetric Heisenberg
normalization removes possible character shifts in the action
on Weyl lifts. Indeed the shift is a cubic character and
commutation with inversion makes it equal to its inverse.
The residual scalar on the Schrödinger permutation representation
is a character of \(A_5\), hence trivial. The invariant dimension
is therefore \((243+15\cdot27+20\cdot9+24\cdot3)/60=15\).

A rank-15 matrix that includes ambient rows certifies a
characteristic-zero basis. A rank-14 restriction on actual sums
then certifies the equation by the following construction. Lift the
reduced lines using the first Grassmann chart with an invertible
pivot, solving the four cubic restriction equations by Hensel
lifting the four pivot variables and setting the two free
coordinates to their least-residue integers. The charts can use the
first invertible \(4\) by \(4\) Jacobian minor in their variable
order. The integral Néron-model point on \(A\) is the unique
Hensel lift under \(q\pi_A\) with the indicated reduction.
Lift the torsion basis with its recorded reductions and lift the
normalized Miller splitting, using the same character normalization
over the unramified local extension. These operations specify
algebraic points and arithmetic without approximating a real
period. The minor in good reduction proves the corresponding lifted
minor is nonzero. For fourteen such rows, define \(c_j\) as the
signed maximal minor after deleting column \(j\) in the chosen
15-column basis. The section \(\sum_j c_j S_j\) is the unique
one-dimensional restriction kernel, by the known existence of
the centered Fano sum divisor in this bundle. Its projective
coefficients are specified exactly by these algebraic determinants.
A finite-field coefficient vector alone does not give that formula
unless the algebraic row lifts and the ambient basis are specified.

[Checked exactly] The accepted sheet-2 samples are the first twenty
candidate orbits in the deterministic generic split-chart sweep,
with the theta-zero orbits skipped. Seventeen z orbits and twenty
w orbits remain. The first fourteen accepted rows on each source
give the cofactor formula, with columns
\[
 (0,1,3,4,5,6,8,10,11,16,18,20,36,38,40).
\]
Ergodis verifies those ambient columns are independent and that the
cofactor vector vanishes on all retained divisor rows. The vectors
modulo 31 with last coefficient normalized to one are
\[
\begin{split}
 z&:\ (4,27,30,23,27,23,10,7,10,7,11,14,5,3,1),\\
 w&:\ (28,14,13,27,24,12,13,15,21,0,23,21,26,17,1).
\end{split}
\]
The other sheet's exclusion uses reference-orbit and split-conic
cross pairs, with rank 15 on the 19 retained z rows and 18
retained w rows. A hypothetical nonzero section on that sheet
would specialize to a nonzero kernel after scaling its integral
coordinates to be primitive. This contradicts rank 15. The
actual sheet's cofactor section uses the specified algebraic
lifts in characteristic zero.

For the full certificate from Othello root run

~~~sh
nix develop ~/src/ergodis/nix -c bash notes/C1339/stage4e-section/replay.sh --descent-check
~~~

The replay runs both native samplers, the Frobenius descent and
Reynolds evaluations, and the native rank and kernel checks.
The non-native orchestration uses Python with pinned SymPy and
python-flint. The section-samples.txt trace names the retained
sample indices, and the two sample artifacts carry the reduced
Grassmannian rows, group permutations and star representatives.
Matrix rows and all rank inputs are retained.
