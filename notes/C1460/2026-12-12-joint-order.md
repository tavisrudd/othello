# C1460 · Several uncut integrals in one momentum variable

12 December 2026. Private. A consequence of `../C1455/2026-12-12-uncut-affine.md` and the geometry in `../C1458/sunset/sunset-monodromy.tex`. The abstract calculation of the unipotent radical is standard (Hardouin, Theorem 2.1, see the C1460 audit). This note spells out which sunset systems can be combined and which extra coefficients are harmless.

## Claim

Consider a finite collection of positive lists, each with $n_i\ge3$ edges. All functions are germs in the **same** momentum variable $s$. Use the notation $I_i,V_i,d_i$ of C1455 for each respective list. Assume the closed complex local systems $V_i$ are pairwise nonisomorphic on the common punctured line.

Then the $\sum d_i$ functions
\[
             I_i^{(j)},\qquad 0\le j<d_i,
\]
are jointly algebraically independent over the compositum of all the closed solution fields. We can further adjoin

1. fundamental matrices of any finite family of systems with reductive algebraic monodromy, and
2. fundamental matrices of systems with virtually solvable algebraic monodromy,

all on a common punctured line, and then take an algebraic extension. Here the systems have rational coefficients in $s$. In particular ordinary logarithms of rational functions and iterated integrals of rational one-forms are allowed. For the latter take the finite triangular system of subwords, with diagonal entries zero in the connection. A single relation always involves only finitely many such functions.

Consequently every $I_i$ still has least polynomial differential order $d_i$ even after adjoining **the other uncut integrals and all their derivatives** to these fields. Indeed the higher jets reduce by the monic inhomogeneous equations. This concerns functions, without any claim of transcendence at a specified number. Arbitrary primitives over the closed period field are excluded. Variation of constants itself uses such primitives.

## Proof

Remove all relevant punctures. The closed algebraic monodromy $G$ of the combined closed systems and the extra reductive systems is reductive. Its connected unipotent radical projects trivially to every factor by normality and surjectivity. Similarly each projection of the joint algebraic monodromy $H$ including the uncut solutions (before adjoining the solvable systems) is onto its individual affine group. Removing extra points has no effect on these projections.

The kernel $N$ of $H\to G$ is a vector subgroup of $\bigoplus V_i$. Its projection to each $V_i$ is all of $V_i$. Otherwise that projection is zero by irreducibility, and the individual affine group would be a quotient of a reductive group, contrary to its nontrivial unipotent radical. As the summands are pairwise inequivalent simple $G$-modules, $N=\bigoplus V_i$. No direct-product assertion about the closed groups is needed.

Now form the joint closure $J$ including the solvable systems. The identity component $J^\circ$ surjects onto $H^\circ$ (its image is closed and has finite index in the connected target). Its projection into the auxiliary solvable block is solvable. Each iterated derived group of $H^\circ$ contains $N$. Indeed $H^\circ$ surjects onto each individual connected affine group, which is perfect since its linear part is $\mathrm{Sp}_{d_i}$ or $\mathrm{SO}_{d_i}$ with $d_i\ge3$ in the orthogonal case, and the connected linear action is irreducible and nontrivial. Inductively the commutators with each translation summand span that summand. One can take Zariski closures of derived groups throughout. For sufficiently many iterations the derived group of $J^\circ$ therefore projects onto a group containing $N$ while acting trivially on every solvable system. This gives all joint pure translations with every coefficient matrix fixed.

Clear denominators of a relation and continue on the common cover. At each ordinary point its polynomial identity extends from loops to the algebraic closure. The translations act on the jet coordinates by the invertible block diagonal Wronskian. All coefficients vanish identically, as in C1455 §4. Algebraic extension of the coefficient field preserves the transcendence degree.

The exclusion of two edges in the solvable enlargement is necessary. For $n=2$ put $b=m_1m_2$, $q=m_1^2+m_2^2-s$ and $\Delta=\sqrt{q^2-4b^2}$. Integrating $dy/(by^2+qy+b)$ from zero to infinity gives
\[
                 I=\Delta^{-1}\log\frac{q+\Delta}{q-\Delta}
\]
on the Euclidean ray. This has virtually solvable monodromy.

## When the inequivalence is automatic

Test this on the original punctured line before enlarging the field. A ramified cover can kill a reflection. We only use algebraic base change after proving independence.

Different edge counts give different longest unipotent blocks at infinity. Different physical thresholds also suffice. At the larger threshold the corresponding pencil has nontrivial local monodromy, while the pencil with smaller threshold is smooth there. Both tests allow repeated masses.

**For lists with distinct subset sums within each list, any two different mass multisets suffice, even at the same threshold.** Here is the extra argument.

With $n$ fixed, the nonzero finite points of nontrivial closed local monodromy are exactly
\[
                 \left(\sum \epsilon_j m_j\right)^2,\qquad \epsilon_j=\pm1
\]
with simultaneous reversal identified. Away from these points and zero use the smooth resolution in C1458 §1. At each such value there is a single torus critical point. In logarithmic coordinates the critical equations force the two vectors of summands in the two factors of $S$ to be proportional. Their common normalization gives the signs. Write $b_j=\epsilon_jm_j$ and $B=\sum b_j\ne0$. The quadratic part in the slice $x_n=0$ is
\[
             B\sum b_j x_j^2-(\sum b_jx_j)^2 .
\]
Its determinant on the slice is $B^{n-2}\prod b_j$ by the rank-one determinant formula. The boundary is regular there by the same nonzero-$s$ check as C1458 §2. The local residue period of the vanishing sphere has a nonzero leading coefficient times $(s-B^2)^{(n-3)/2}$ by Morse coordinates and scaling the sphere. The numerator is a unit at the critical point. Thus the vanishing cycle pairs nontrivially with the period summand. Picard–Lefschetz on that summand is nontrivial by nondegeneracy of its pairing and invariance under transport.

An isomorphism of the closed systems would therefore identify these sets. Taking both signed square roots gives **all** signed sums, once each. If $M$ is their maximum, replacing $u$ by $(M-u)/2$ gives the subset sums. Their smallest positive element is the smallest mass $b$. Recover the subset sums omitting that mass by repeatedly keeping the smallest remaining $y$ and removing $y,y+b$. This works since the list is the disjoint union of the desired set and its translate by $b>0$. Induction recovers the unordered list. This proof uses only singular points of a local system. No numerical recovery or fast moment algorithm enters.

For a pair where only one list has distinct subset sums the other has strictly fewer possible nonzero finite monodromy points at the same edge count, which also separates them. For two colliding lists at the same threshold the argument leaves the inequivalence test open in general.
