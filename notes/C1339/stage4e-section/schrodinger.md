# The 243 symmetric Schrödinger coordinates

The two signed-cofactor sections have exact coordinate formulas
in a common type of level-three theta frame. Each 243-entry vector
is specified by 15 scalar formulas and an explicit \(A_5\) orbit
table. This is a symbolic change of basis. The reduced vectors in
the section certificate use the invariant product-section basis,
and their entries have not been evaluated in the Schrödinger frame.

## Frame and conversion

For either centered source put \(L=\mathcal O(3\Theta)\) and
\(V=H^0(J,L)\). Fix the two \(A_5\)-stable three-primary period
Lagrangians from the six-axis lattice. Take the unextended period
direction as the translation group \(M\), and the heart-extended
direction as the character group \(N\). Thus
\[
 M=(\mathbf F_3)^6/\mathbf F_3(1,1,1,1,1,1)
\]
with labels ordered \((\infty,0,1,2,3,4)\). Use its unique
representatives with last coordinate zero, ordered lexicographically
by the other five coordinates. The Weil pairing identifies \(N\)
with the dual of \(M\) after choosing a primitive cube root. Work
over a field containing these labeled torsion points and the cube
root, together with the algebraic cofactor data.

Write \(\rho(t)\) for the theta-group lift of \(t\) on either
Lagrangian that has order dividing three and is sent to its inverse
by symmetric inversion. Such a lift is unique. Start with an
order-three lift for \(t\ne0\), then adjust it by a cube root of
unity. The inversion condition determines its square, and squaring
is bijective on the cube roots of unity. On either isotropic group
these lifts commute, so their products satisfy the same two
conditions and give a splitting. Uniqueness makes the splittings
\(A_5\)-equivariant.

Define the idempotent
\[
 P_0=\frac{1}{243}\sum_{b\in N}\rho(b).
\]
Its image is the one-dimensional trivial-character space for \(N\).
The translates by \(M\) give all 243 distinct character spaces,
by the nondegeneracy of the pairing. Let \(\vartheta\) be the
principal section used to trivialize the Reynolds evaluations,
and choose the first \(a_*\in M\) with
\(v_0=P_0\rho(a_*)\vartheta^3\ne0\). Such an \(a_*\) exists
because \(\vartheta^3\ne0\) and translation moves each character
space to the trivial-character space. Use the frame
\(v_a=\rho(a)v_0\). Its normalization is common to all coordinates.
Since \(A_5\) acts on the line spanned by \(v_0\) by a character
and has no nontrivial characters, it permutes the \(v_a\) without
factors.

If \(S_j\) are the 15 verified invariant product sections and
\(m_j\) the signed cofactors defining \(\sigma=\sum_j m_jS_j\),
the coefficient of \(v_a\) is
\[
 C_a=\frac{\displaystyle\sum_j m_j\,P_0\rho(-a)S_j}
            {\displaystyle P_0\rho(a_*)\vartheta^3}.
\]
Both numerator and denominator are in the same one-dimensional
space. The ratio is a scalar, and it can be evaluated at any
algebraic point where the denominator does not vanish.
Indeed \(P_0\rho(-a)v_b\) is zero unless \(b=a\), when it is
\(v_0\). Hence the formula specifies every entry in the
expansion and is independent of the input basis for the same
projectively normalized section.

The operations in this formula can also be expressed on the
diagonal product cover. Its isogeny to \(J\) has dyadic degree,
so each point of \(J[3]\) has a unique lift in the product's
3-torsion. On the product pullback with elliptic degrees
\(12,12,12,24,24\), take the translation operators given by
products of Miller functions and apply the same symmetric
order-three normalization. These normalized lifts commute
with the dyadic kernel splitting. In fact the commutator has
order dividing both its three-primary and its two-primary
arguments, so it is trivial. Thus the lifts descend and agree
with the uniquely normalized operators on \(V\).

## Coordinate repetition

The same orbit labels apply to both divisors. For each row below,
all coordinates in the \(A_5\)-orbit of the representative have
the scalar \(C_a\) given by the formula at that representative.
Different orbits can have equal values. The table specifies the
repetition forced by symmetry. See the independent exact orbit
replay in ../stage4e-center/README.md and its certificate.

| Representative (last coordinate omitted) | Multiplicity |
|---|---:|
| 00000 | 1 |
| 00001 | 6 |
| 00002 | 6 |
| 00011 | 15 |
| 00012 | 30 |
| 00022 | 15 |
| 00111 | 10 |
| 00112 | 30 |
| 00122 | 30 |
| 00222 | 10 |
| 01012 | 30 |
| 01022 | 30 |
| 01122 | 20 |
| 01221 | 5 |
| 02112 | 5 |
