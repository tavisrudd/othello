# C1458 — Arithmeticity from an integral isotropic-line radical

## Criterion for the period lattice

Let `(V,B)` be a nondegenerate rational quadratic space of dimension at least
five, `L` a full lattice, and `G = SO(V,B)`. Write `G_L = G(Q) ∩ GL(L)`.
Assume that `Γ ≤ G_L` is Zariski dense in `G` and that, for some rational
isotropic line `ℓ`, the intersection `Γ ∩ U(Q)` has finite index in
`U_L = U(Q) ∩ G_L`, where `U = R_u(Stab_G(ℓ))`. If the real Witt index is
at least two, then `[G_L : Γ] < ∞`. In particular this holds at rational
Witt index at least two, and also at rational Witt index one for real
signatures (2,4) and (2,3). Use Venkataramana, Theorem 1 [V22], or the
arbitrary-parabolic formulation of Raghunathan–Venkataramana in [BM], Proposition 4.10.

Here are the hypothesis checks and the reduction to two radicals.

1. Over an algebraic closure, `SO(V,B)` is connected and almost simple in
   these dimensions (types B and D, including D3 = A3). It is therefore
   Q-simple in the sense of the theorem. In an integral basis of `L` it
   is a rational subgroup of `SL(V)` with integral points exactly `G_L`.
   The theorem applies directly to SO. A Spin lift, a spinor-norm
   calculation and passage to the adjoint quotient are unnecessary.
   If the original group is dense in O, take its determinant-one
   subgroup. This is dense in SO because SO is an open-and-closed
   algebraic component. Unipotents have determinant one, so the radical
   intersection is identical. Finite index then passes back to O(L),
   whose determinant-one subgroup has index at most two. An ambient
   restriction to the real identity component likewise costs at most
   finite index.
2. The Q-rank is the rational Witt index and the real rank is the real
   Witt index. The rational line gives a proper Q-parabolic. The
   opposing-radicals theorem asks for real rank at least two, with
   rational isotropy supplied by the parabolic. A real signature alone
   cannot supply the required rational line. For (2,4) and (2,3) the real
   rank is two and the rational rank must be checked on the rational
   Gram form. At rational rank two, the residual anisotropic spaces
   after splitting off two hyperbolic planes are respectively a definite
   binary space and a definite line.
3. Choose a nonzero rational `e ∈ ℓ`. The condition
   `B(e,γe) ≠ 0` is nonempty and Zariski open on `G`. Indeed, an
   isotropic companion `f` with `B(e,f)=1` exists over Q, and the
   exchange of `e,f` can be made determinant one by a reflection in
   their nondegenerate perpendicular complement. Density gives
   `γ ∈ Γ` satisfying the condition. The two lines span a hyperbolic
   plane and their stabilizers are opposite Q-parabolics. In the
   decomposition into the two lines and the perpendicular complement,
   they have opposite triangular forms and a common block-diagonal Levi.
   Thus `γ(Γ ∩ U_L)γ⁻¹` has finite index in the integral points of the
   opposite radical. Conjugation by `γ` preserves `G_L`.
4. Each line radical is a vector group of dimension `dim(V)−2`.
   For example, in the order `e,W,f` with `W = (Qe+Qf)^⊥`, the radical
   fixes `e`, takes `w ∈ W` to `w−B(v,w)e` and takes `f` to
   `f+v−B(v,v)e/2`, where `v ∈ W`. Composition adds the parameters.
   In these coordinates the integral subgroup is a full lattice.
   Indeed the matrix and its logarithm are rational polynomials of
   degree at most two, with `log(u) = (u−1)−(u−1)^2/2`. With a
   fixed rational change of basis, clearing denominators supplies a
   full lattice of integral translations, and the logarithm bounds the
   denominators of all integral translations. Consequently a set of
   translations spanning `W` over Q generates a finite-index subgroup
   of `U_L`. For [V22]'s precise congruence formulation, some common
   principal level lies in the two given finite-index subgroups.
   In detail, the inverse coordinate map from the logarithm is rational
   linear, so entrywise congruence to the identity modulo a sufficiently
   divisible integer forces the coordinates into any prescribed
   full-rank sublattice. Proposition 4.10 of [BM] instead takes the two
   finite-index subgroups directly.

## A smaller certificate at rational rank at least two

Sharma–Venkataramana [SV], §3.3, Proposition 17, restates a criterion of
Venkataramana [V87]. It assumes an absolutely almost simple group over a
number field of field-rank at least two, a positive system for its relative
roots, and Zariski density in the integral group. It suffices to contain
congruence-level integral subgroups in the highest root group and in a
second-highest root group (a positive root obtained by subtracting a simple
root from the highest). The conclusion is finite index in the integral
group. The absolute simplicity convention allows a finite center. With
relative root data and the same integral matrix realization, this applies
to the SO group above.

For the torus scaling the rational hyperbolic pairs, write `ε_i` for the
weight of the first vector in pair `i`. Choose the usual positive roots
`ε_i ± ε_j` for `i<j`, and `ε_i` when there is a nonzero anisotropic
remainder. The highest root is `ε₁+ε₂`. In B2 the second-highest root is
`ε₁`. In B or D of relative rank at least three one can use `ε₁+ε₃`,
subtracting `ε₂−ε₃`. These root groups lie in the radical for the
`ε₁` line. The long root groups are one-dimensional. A short root group
has dimension equal to that of the anisotropic remainder, as is visible
in the translations above. Thus at rank two the precise tests are:

| Real signature | Rational rank | Relative roots | Sufficient integral root elements |
|---|---:|---|---|
| (2,3) | 2 | B2 | One nonidentity element in each of `U_(ε₁+ε₂)` and `U_ε₁` |
| (2,4) | 2 | B2 | One nonidentity element in `U_(ε₁+ε₂)` and two rationally independent translation parameters in `U_ε₁` |

Spanning each additive root group gives the levels in Proposition 17
by the same lattice argument. A single nontrivial short-root element in
the six-dimensional case supplies only a rank-one subgroup of that
two-dimensional root group. At rational rank one use the full-radical
criterion above. A real B2 calculation alone gives no rational-root
certificate.

## Signature (2,2)

At rational Witt index two the same assertion fails. Take `V = Mat₂(Q)`
with the determinant form and `L = Mat₂(Z)`. The spin isogeny sends
`(a,b) ∈ SL₂ × SL₂` to `X ↦ aXb⁻¹`, with kernel the diagonal sign.
The stabilizer of the line of the matrix unit `E₁₂` pulls back to the
product of upper triangular Borels, and the product of upper unipotent
groups maps isomorphically onto its radical. On these unipotents the
parameters are integral exactly when the action preserves `L`, as can be
read by applying it to `E₂₂` and `E₁₁`.

Let `A = [[1,2],[0,1]]`, `B = [[1,0],[2,1]]` and
`H = ⟨A²,B⟩ ≤ SL₂(Z)`. The images of `A,B` freely generate the level-two
subgroup of PSL₂(Z). The image of `H` is proper by the exponent of `A`
modulo two. If it had finite index greater than one, the Nielsen–Schreier
formula would give rank greater than two, impossible for a two-generator
group. The powers of `A²` and `B` are Zariski dense in opposite
one-dimensional unipotents, so `H` is Zariski dense in SL₂.
The image of `H × SL₂(Z)` is therefore Zariski dense in SO, contains the
radical parameter lattice `4Z × Z`, and has infinite index even in the
image of `SL₂(Z) × SL₂(Z)` (the central kernel is finite). In this split
case SO has two proper Q-defined normal factors and the real
horospherical lattice is decomposable across them.

At rational Witt index one and real signature (2,2), the dimension-four
form instead has nonsquare discriminant. The two absolute A1 factors
are exchanged over the discriminant extension (they correspond to the
two families of maximal isotropic planes), so SO is Q-simple. The
opposite-radicals argument applies with real rank two. At rational
Witt index zero there is no rational isotropic line.

## Source records

Cache lookups preceded PDF retrieval. The shared cache had no entries
under the arXiv keys or the [V87] DOI below. PDF bytes were streamed for
SHA-256 and checked for PDF magic. URLs identify the editions whose
statements were read. The shared cache was left untouched under the
single-file edit scope.

- **[V22]** T. N. Venkataramana, *Unipotent Generators for Arithmetic
  Groups*, arXiv:2201.00306v1, Theorem 1 and setup, first PDF page
  (printed p. 11). For semisimple Q-simple `G ⊂ SL_n`, a proper rational
  parabolic and an opposite, the level-`k` integral radicals generate
  a finite-index subgroup if real rank is at least two. The statement
  is for arbitrary proper parabolics. SHA-256
  `1c10d17afe55af7f59273a70321794269d13c3c3ca3a8a5c9b8e4da2e7970f5b`.
  [Author preprint](https://arxiv.org/pdf/2201.00306v1#page=1)
- **[BM]** Yves Benoist and Sébastien Miquel, *Arithmeticity of discrete
  subgroups containing horospherical lattices*, Duke Math. J. (2020),
  DOI `10.1215/00127094-2019-0082`, arXiv:1805.00045. In the linked
  author PDF, Proposition 4.10 and its proof (p. 29) give the
  Raghunathan–Venkataramana result for arbitrary opposite rational
  radicals and identify Hee Oh's extension from maximal horospherical
  groups (radicals of minimal parabolics). Definition 2.14, Lemma 2.15
  and Theorem 2.16 (p. 16) give the real-group version. A discrete
  Zariski-dense group of real rank at least two containing an
  indecomposable lattice in a nontrivial horospherical subgroup is a
  noncocompact irreducible arithmetic lattice. Indecomposability is
  automatic for the real-simple groups above. In the given integral
  setting, the lattice conclusion alone gives finite index by the
  covolume-index formula. SHA-256
  `2b52e8d69ede4322fbd47aa0ff7c7b40d585447204c3b89faffe2a9df37fea6d`.
  [Author PDF](https://www.imo.universite-paris-saclay.fr/~yves.benoist/prepubli/18arithmeticity.pdf#page=29)
- **[SV]** Ritumoni Sharma and T. N. Venkataramana, *Generators for
  Arithmetic Groups*, arXiv:math/0409345, §3.3 and Proposition 17,
  pp. 17–18 of the preprint. The authors give the statement and proof
  sketch and attribute the result to [V87]. SHA-256
  `ece84e1e0d0f471f52c97ed6362aa85ab997ee1726241c5db7c44598844a6410`.
  [Author preprint](https://arxiv.org/pdf/math/0409345#page=18)
- **[V87]** T. N. Venkataramana, *Zariski dense subgroups of arithmetic
  groups*, J. Algebra 108 (1987), 325–339, DOI
  `10.1016/0021-8693(87)90106-2`. Bibliographic attribution from [SV].
  The publisher PDF returned HTTP 403, so the original theorem text
  and PDF hash are unverified. Cite [SV], Proposition 17, for the
  verified two-root statement. [Publisher DOI](https://doi.org/10.1016/0021-8693(87)90106-2)

## Mystery ledger

The rank distinction and the split four-dimensional exception are
settled at the source-support level. Applying either certificate to
C1458 still requires Zariski density on the actual period space and
integral monodromy elements spanning the indicated radical or root
groups. For the two-root route the Gram form must also exhibit two
rational hyperbolic pairs.
