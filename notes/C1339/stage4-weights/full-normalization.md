# Signed three-division sum for the height entries

[Conditional on the geometric wall input] For one pair of markings, the contribution at 11 to each height entry is
\[
 h_{11}(C_i,C_j)=\frac{\log 11}{30720}\sum_{g\in G}\chi(g)M_{ij,g},\qquad (C_z,C_w)=(A,B),
\]
where \(G=\{\pm1\}^5\rtimes S_5\), \(\chi(g)\) is the product of its coordinate signs and permutation sign, and \(M_{ij,g}\) is the mean, in \(v_{11}(11)=1\) units, of the primitive projected equation of the effective cycle \(m_*(Y_i\times g_*Y_j)\), relative to the zero vertex. The formula applies to \(zz,zw,ww\), with their respective source squares and offsets. It does not by itself evaluate any entry.

For this *local* formula choose the one-marking function \(f'_{ij}\) of the [marking report](../stage4-marking/report.org) with valuation zero at the zero vertex. A change of scalar moves a corresponding term between local places, including infinity, and the real term must use that same function. The rational trace representative has four times this valuation mean at 11, as shown below; its global scalar and real mean still require their own comparison.

## Per-term input and arithmetic

For each \(g\), let \(P_g\) be a primitive defining polynomial of the proper pushforward under the five-coordinate abscissa map \(p\), retaining the generic pushforward degree and all component multiplicities. Define \(F_g\) as its valuation relative to the zero vertex on the period-six Tate torus, using \(v_s(s)=1\) for \(s^2=-11\), and let \(d_{g,i}=\deg_{W_i}P_g\). For each rank-four source box in the pullback \(p^*p_*m_*(Y_i\times g_*Y_j)\), including all 32 coordinate-inversion translates with multiplicity, let \(A\) be its five-by-four slope matrix and \(I_A\) the gcd of its maximal minors. Then
\[
 M_{ij,g}=\frac{1}{486}\left[
 \sum_{\varnothing\ne S\subseteq\{1,\ldots,5\}}2^{|S|}F_g(2\mathbf1_S)
 +\frac12\left(54\sum_{i=1}^5d_{g,i}-\sum_A\frac{I_A^2}{48}\right)\right].
\]
The index sum is over source boxes and coordinate-inversion translates, including coincident boxes as separate contributions. The factor \(I_A^2/48\) already includes the wrapping degree \(I_A/16\); do not count those wrapped sheets again. Rank-deficient boxes contribute no hypersurface wall. If an implementation instead enumerates individual sheets, its weights must reproduce the displayed box total. The 32 inversion translates used here are distinct bookkeeping from the 32 sign choices already present in \(G\).

The 31 anchors are continuous valuation values, including at wall intersections, rather than generic chamber gradients. Permutation/sign orbit representatives can replace the full group sum only with their exact signed orbit multiplicities; the published counts of 568, 976, 568 refer to evaluations before sharing anchor queries. For each term the equation and wall sums must describe the same proper cycle. In particular, do not replace the pushforward degree by one when an image is generically covered more than once.

## Sign and factors

The involution \([-1]\) acts trivially after \(p\). Hence the divisor of the coordinate-inversion norm of \(f'_{ij}\) is twice the signed sum of the projected effective cycles. Its zero-vertex valuation is zero under the chosen scalar convention. Haar invariance under the 32 coordinate inversions therefore gives
\[
 \operatorname{mean}v_{11}(f'_{ij})
 =\frac{2}{32}\sum_g\chi(g)M_{ij,g}.
\]
There is one place above 11 in \(K=\mathbb Q(\sqrt{-11})\), with normalized global local weight \([K_v:\mathbb Q_{11}]/[K:\mathbb Q]=1\). Since \(\log|f'|_v=-v_{11}(f')\log 11\), the marking report's coefficient \(-2/3840\) gives the positive coefficient above. No further factor for the conjugate marking is present. The rational trace convention instead uses \(-1/(2\cdot3840)\) with doubled representatives; it cannot be mixed with one-marking functions.

## The rational trace at 11

[Proved from the stated local and transport data] Both \(a_z=\sqrt{-11}\) and \(a_w=27/\sqrt{-11}\) change sign under the nontrivial inertia element of \(K/\mathbb Q_{11}\). The based star, including its base point, is carried to its conjugate, while the transports \(\eta_z=\kappa_0\phi_z\) and \(\eta_w=\kappa_0\kappa_w\) are defined over \(\mathbb Q\). Consequently inertia carries each marked effective cycle to its partner as an actual cycle, with pushforward multiplicities. This does not use their equality in Chow.

The target has multiplicative reduction, and its Tate parameterization splits over an unramified extension at most. Inertia acts trivially on its skeleton. Tropicalization, with multiplicities, is Galois equivariant, and the rational addition, signed permutations and abscissa map commute with inertia. Thus all four pairs of conjugate markings give the same projected tropical cycle in the original target coordinates. Their primitive projected valuation functions agree after setting the zero vertex to zero. The rational trace uses all four pairs, so its normalized function has exactly four times the one-pair valuation mean at 11. This reconciles its coefficient \(-1/(2N)\) with \(-2/N\). This local conclusion does not identify the global functions or their real means.

## Audit and checks

The three-division derivation is consistent for each entry under the following hypotheses, which must be established for the actual inputs, not inferred solely from slope magnitudes:

1. Every box offset \(b\) is even modulo six and every slope column is even, including the actual marked \(w\)-vertices and their signed permutations. Then multiplication by three sends the offset to zero and maps the unit source box onto a full normal torus with wrapping degree \(I_A/16\).
2. The listed boxes, with multiplicity, exhaust the codimension-one tropical divisor of the proper projected cycle. Coordinate-inversion pullback includes coincident sheets; finite quotient branch loci introduce no missing components. Pole orders are \(2d_{g,i}\).
3. The initial-map index is \(I_A\), and the continuous valuation function has precisely these wall weights, with no unaccounted cancellation or vertical component. Primitive normalization ensures \(F_g(0)=0\).

The slope jump after three-division is divided by three, giving \(I_A^2/48\); each pole wall wraps \(3^4\) times and gives \(27\cdot2d_i\). Periodicity removes the remaining affine ambiguity. An inexpensive exact check for every term is
\[
 \sum_A\frac{I_A^2}{48}\,n_A n_A^{\mathsf T}
 =\operatorname{diag}(54d_{g,1},\ldots,54d_{g,5}),
\]
with \(n_A\) primitive normal. It checks full wall accounting and pole degrees but cannot certify offsets, anchors, or signs. The full-period degree and two-sheet controls in the [pilot](pilot.md), plus the one- and two-dimensional controls in the [three-division derivation](three-division.md), test different normalizations. Symmetry under interchange of sources gives an additional check of the mixed total, after applying the corresponding group reindexing and the same scalar convention.
