# C1439 · Checking the seven proposed connections

11 December 2026 · Research record with Neon's questions and Astra (sol)'s binary-code argument. Proofs by hand. No new computation or priority verdict. The targeted connections belong to this report. No other lane is changed.

1. **Optics.** `2026-12-11-c1439-conference-unitary.md` proves rigidity even without flatness, the sharp suppression cutoff and a direct variance formula for the six oscillator amplitudes. The tangent statement is for the all-odd characteristic.
2. **Statistics.** `2026-12-11-c1439-skewness-period.md` reduces the central ordinate to a Gamma value times a positive algebraic number. The cycle, odd-prime and interval arguments culminating in `2026-12-11-c1439-skewness-bound.md` determine that number as $1/\sqrt{640}$. The analytic class missing from a Picard-rank argument is supplied by an integral tube on a blowup. The density has a cusp at zero.
3. **Matroids.** The Gram relation and critical groups work. There are exactly 15 spanning six-circuit faces. The inverse Gram relation and passage to a face are different operations.
4. **Codes.** The code reconstructs the Segre cubic over the binary field. Its Schur square is the whole ten-dimensional word space. The five-dimensional kernel of the multiplication map is the space of partial derivatives. Its dual gives the phase quotient.
5. **Automorphic forms.** The square of the proposed eta quotient has the expected level-three expression after changing variable. The unsquared function has a multiplier. The proposed identification of divisors requires a different argument.
6. **Categories.** The 56-sheeted monodromy is on geometric labels. No categorical action is constructed here.
7. **Frobenius and dynamics.** Local singularity weights and heat equations are available. Neither a Frobenius-manifold morphism nor a Paley network switching law follows.

## The two Gram matrices

Use $D$ for the ordinary pentagon adjacency matrix and $J$ for the all-ones matrix, both of size five. The ten integral columns in `code/segre_r10_voronoi_chart.py` are $[I\mid D-I]$. Write $Q_A=I+J$ for the column Gram sum of the five axes and their sum, the standard circuit representation of the six-cycle. Write $Q_R$ for the ten-column Gram sum. Since $D^2=I+J-D$ and $DJ=2J$,
\[
 Q_R=I+(D-I)^2=3I+J-3D=3D Q_A^{-1}D,
 \qquad Q_R^{-1}=(4I+2D-J)/6 .
\]
The inverse follows by multiplication. The determinant of $D$ is two by the two oriented cycles in its determinant expansion. Thus the Gram determinants are 6 and 162. These are basis counts by Cauchy–Binet using unimodularity. For the second representation this can also be checked as follows. Minors reduce to minors of $D-I$. Those of size one and two are $0,\pm1$ since overlapping adjacent rows on their two common positions are opposite. The inverse of $D-I$ is $J-2I-D$ by multiplication, itself the complementary pentagon adjacency minus the identity. Its determinant has absolute value one by integrality of both matrices, and the same two-minor check applies. Complementary minors now settle sizes three through five.

The inverse matrices have denominators dividing six, so both cokernels have exponent dividing six. Together with the determinants this gives $\mathbf Z/6$ and $(\mathbf Z/3)^3\oplus\mathbf Z/6$. The mod-three quotient for $Q_R$ is the permutation module on the five indices modulo constants, since $Q_R\equiv J$. The two-primary quotient is measured by the coordinate sum modulo two since $Q_R\equiv J-I-D$, the complementary pentagon adjacency as in `code/portfolio_bridges_resolvent_theta_lattice.py`, and any pentagon adjacency has only the constant vector in its kernel over $\mathbf F_2$. Thus the critical-group calculation in `code/level20_fricke_r10_duality.py` has a short proof directly from the pentagon.

The critical-group comparison concerns the **unweighted sums**. There is also a separate face relation. The code calculation below gives exactly 15 dual words of weight six. Each is a circuit since containment of a weight-four support would leave a weight-two word. Unimodularity preserves these minimal dependences in characteristic zero, and any five of the six columns form an integral basis. In that basis the sixth has all entries $\pm1$ by Cramer's rule, hence gives the six-ray model after sign changes. Independence of the ten ray matrices makes every such subset a face of their simplicial cone. Conversely every six-ray face integrally equivalent to the circuit model has one of these supports. This counts 15 faces and does not derive a particular theta-series truncation or its phase from the inverse Gram identity.

## Binary reconstruction

Let $V=\mathbf F_2^5$ and $C\subset\mathbf F_2^{10}$ be the row code. Identify $C$ with $V^*$ by evaluation at the ten columns. There are five input singletons of output weight four, five adjacent pairs of weight four and five nonadjacent pairs of weight six. Complementing the input complements the output. Thus
\[
 W_C=1+15z^4+15z^6+z^{10}.
\]
Since $D-I$ is symmetric, swapping the halves takes $C$ to $C^\perp$. This is isoduality. The code is not self-orthogonal since the binary Gram matrix is $D$. The Griesmer bound excludes distance five in length ten and dimension five. For an even formally self-dual binary linear code of these parameters the all-ones vector lies in the dual and therefore in the code by weight counts. Complementation and the minimum distance force the displayed enumerator.

Here is Astra (sol)'s uniqueness argument. The generator columns lie in the affine four-space cut out by evaluating the all-ones word at one. There are no repeated columns, since
$\sum_{c\in C}\binom{\mathrm{wt}(c)}2=360=8\binom{10}2$,
and a repeated pair contributes 16 in place of eight. The six omitted points meet every affine hyperplane in two or four points, by the enumerator. They span the affine space and their vector sum is zero. Thus the only affine dependence among them uses all six, and any five form an affine frame. This proves uniqueness up to permutation and gives the full code permutation group $S_6$ on those six omitted points.

Write $r_i$ for generator rows indexed modulo five. The coordinatewise products $r_{i-1}*r_{i+1}$ isolate the individual second-block coordinates. The squares $r_i*r_i=r_i$ finish a basis. Consequently $C^{*2}=\mathbf F_2^{10}$ and
\[
 K=\ker(\operatorname{Sym}^2 C\longrightarrow C^{*2})
 =\langle q_i=x_ix_{i+1}+x_{i-1}x_{i+1}+x_ix_{i+2}\rangle .
\]
Each displayed quadric vanishes on the columns even over the integers with the original signs, and has its own adjacent monomial. In characteristic two the pairing used here is the pairing of monomial coefficients with **upper entries**, without doubling the off-diagonal entries. It identifies $K^*$ with symmetric matrices modulo the ten ray matrices $vv^t$. The five chosen phase directions are representatives of this quotient. Independence of the ten ray matrices also gives the faithful elementary abelian rank-ten group of symplectic shears since their translations add. This is a statement about binary symplectic actions, without any lift to a prescribed logical gate set.

**Recovering the cubic itself.** For the Segre equation in the script take
\[
 F=x_0x_1x_3+x_0x_2x_3+x_0x_2x_4+x_1x_2x_4+x_1x_3x_4.
\]
Then $\partial_{i-2}F=q_i$. In fact this cubic is uniquely specified up to scalar by requiring its gradient to vanish on the generator columns. To see this, the axis conditions eliminate every nonsquarefree monomial in characteristic two. A partial derivative in $x_j$ therefore lies in $K$ and avoids $x_j$. In a combination of the $q_i$, vanishing of the adjacent monomials containing $x_j$ kills coefficients $j-1,j$, and the two distance-two monomials through $j$ then kill $j-2,j+1$. Only $q_{j+2}$ remains. The scalar multiplying each partial must agree for indices occurring in the same triple by comparing the cubic coefficient. The displayed triples connect the five indices. Hence all scalars agree. Euler's identity in odd degree also recovers the cubic from its gradient. All ten marked points are ordinary double points even in characteristic two. At the first axis the tangent quadratic has polar graph the path $1,3,2,4$ with invertible adjacency matrix, and the other axes are cyclic translates. For the remaining orbit one can use the affine-circuit symmetry described below.

This yields a basis-independent isomorphism $V\to K$ by directional derivative and dually $K^*\to C$. In particular every code automorphism preserves the cubic. The six omitted affine points form a circuit, and the remaining ten are sums of complementary triples of its elements. Indeed the twenty triples give ten distinct sums because the only dependence is the full circuit. None is an omitted point. This proves transitivity on the ten columns and finishes the tangent check. The triangle phase $01+03+13$ pairs to one with each partial, so it gives exactly the all-ones word under this isomorphism. The characteristic-two conclusion is intrinsic even though the triangle representative is a choice.

For the integral script convention the same computation explains the Jacobian. The cubic there is $\sum s_w(w\cdot x)^3/24$ over opposite-pair representatives. The coefficient of $x_ax_b$ in $\partial_i$ is $s_w w_i w_a w_b(2-\delta_{ab})/8$ summed over $w$. The raw Jacobian is eight times this matrix on the chosen free entries. The integral evaluation matrix contains the identity on the first five axes in the square columns, and the distance-two monomials isolate the last five columns. Hence evaluation is split surjective over the integers. The partials form an integral basis of its kernel by the adjacent monomials. The lexicographic pivot selection is unimodular. The five square columns are forced by the axes. On the five remaining rows the distance-two columns are unit vectors, and the adjacent columns have minus ones on two consecutive rows. A selected proper subset of those edges is a forest and leaf expansion after deleting the unit columns gives determinants zero or $\pm1$ (expand on a column with at most one surviving end, which must exist for a square forest submatrix). The full odd cycle would give determinant of absolute value two, but the script's lexicographic pivots include the distance-two column $02$ since $01$ and $02$ are independent. Thus for these pivots the dual complementary pairing is unimodular, explaining $8^5=2^{15}$ in the raw convention. Reduce the divided matrix modulo two.

## Other proposed implications

The functions in `code/level1_modular_global.py` and `code/level20_fricke_r10_duality.py` have separate eta factors, theta factors and constants. Writing $z=2\tau$ gives
\[
 T^2=729\,(\eta(3z)/\eta(z))^{12}.
\]
The sixth power of that eta ratio changes sign at $z\mapsto z+1$. In the original variable the putative function on $X_0(3)$ also fails the cusp test. The eta inversion law gives $T(-1/\tau)$ proportional to $(\eta(\tau/6)/\eta(\tau/2))^6$, with leading exponent $-1/12$ in $e^{2\pi i\tau}$. This is order $-1/4$ in the width-three cusp parameter. The proposed Hauptmodul statement as written fails. The cited [Allcock–Freitag work](https://arxiv.org/abs/math/0002066) concerns cubic **surfaces** (abstract/metadata only, arXiv title and abstract). For the threefold application one must exhibit a suitable ball form, the actual map of the pencil with its automorphy factor, and all interior and cusp orders before claiming an eta factorization. A local equality of supports is insufficient.

The contact-label permutation action in `2026-12-11-c1439-double-cusp.md` has no specified functor to a stability space or autoequivalence group. Likewise the theta heat expansion and the coefficients of a miniversal cusp equation specify neither preservation of a flat metric nor compatibility with the multiplication on tangent spaces. The Paley theta calculation by itself supplies no stochastic energy, zero set, or Hessian estimates for a higher-order network. Such conclusions remain proposals.

## Mystery ledger

The ej + tt pass recovers the unique binary cubic, its ten marked ordinary nodes, the intrinsic meaning of the triangle class and the phase quotient. The other open questions are tracking the actual finite theta sum on the individual faces, a specified ball-form comparison, and independent categorical or dynamical constructions. None of those assertions is used in C1439.

## Work attribution correction · 2026-12-16

The work credit to Sol belongs to OpenAI `gpt-6.3-astra`.
The launch prompt used the name.

- Sol, run `01a26815-fe39-7572-b269-eabbc4f66b04`. It started without the parent's conversation.

See [the attribution audit](../2026-12-16-sol-terra-attribution-audit.org).
