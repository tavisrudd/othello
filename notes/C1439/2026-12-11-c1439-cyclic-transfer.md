# C1439 · A conditional transfer for the four-dimensional order-three family

11 December 2026 · Addendum to §5 of `2026-12-11-c1439-dihedral-minimal-class.md`

**Scope.** For a smooth complex cubic threefold whose order-three symmetry acts on the tangent of $J=J(X)$ with multiplicities $(1,2,2)$ for $1,\omega,\bar\omega$, the following argument reduces universal triviality of $CH_0$ to the balanced case of [Hexagon 2612.00468v1](https://hexagonmath.org/2612.00468v1), contributed by Floris Alderliefste on 4 December. The required statement is that $9\theta_A^3/6$ is represented by an effective integral one-cycle on every principally polarized complex abelian fourfold of cyclotomic type $(2,2)$. It follows from that preprint's Theorem 3(a) by intersecting with a general theta translate since $\theta_A W=0$. For algebraicity alone Theorem 1 would suffice. Keep the application conditional pending primary verification of the deformation inputs.

**Transfer.** Write $\Theta$ for the polarization of $J$, $g$ for the symmetry, $E=(J^g)^0$ and $P=(1-g)J=E^\perp$. The norm $1+g+g^2$ acts by three on $E$ and zero on $P$. Thus $E\cap P$ is killed by three. Under the principal polarization this intersection is both restriction kernels. Indeed the kernel of the map to the dual of each subvariety is its connected orthogonal complement by dualizing the quotient sequence. The elliptic restriction has degree $a$ with kernel $E[a]$, so $a=1$ or $3$. Indecomposability excludes $1$, since the smooth cubic intermediate Jacobian has a theta divisor with isolated singularity.

In particular $L=\Theta|_P$ has type $(1,1,1,3)$ and the common kernel is fixed pointwise by $g$. **Every** order-three subgroup of it is maximal isotropic and $g$-stable. The quotient $q:P\to A$ has $q^*\theta_A=L$ with $\theta_A$ principal. The action descends preserving this polarization, satisfies $g^2+g+1=0$ on $A$, and has signature $(2,2)$. This verifies the input absent from the earlier reduction.

For $i:P\hookrightarrow J$ the integral identity is
\[
          3\gamma_J=[E]+i_*(L^3/6),\qquad \gamma_J=\Theta^4/24 .
\]
Indeed pull back by addition $E\times P\to J$ of degree nine. With $\eta$ the elliptic point class, the pullback of the left side is $3L^4/24+9\eta L^3/6$. The terms on the right pull back to nine copies of $E$ times a point and nine copies of a point times $L^3/6$, respectively. These agree since $\int_P L^4/24=3$. Pullback is injective on torsion-free integral cohomology, and divided powers are integral in the exterior lattice.

Hence if $Z$ has the effective class $9\gamma_A$, then
\[
                   27\gamma_J=9[E]+i_*q^*[Z].
\]
Subtract thirteen copies of the Prym class $2\gamma_J$ to get an algebraic primitive class. Voisin's cubic criterion gives universal $CH_0$-triviality under the cited input. There is no stable-rationality implication used here. This does not cover a five-dimensional moving part of type $(4,1)$.

## Mystery ledger

The extra-juice and Tao-style check was to keep effectivity until the final subtraction and to inspect the exact polarizations. The denominator is settled by the displayed integral identity. The Schoen model starts with type $(1,1,3,3)$, whereas the moving fourfold here has type $(1,1,1,3)$. The common target is the principally polarized moduli problem. The residual gate is independent verification of the Schoen semiregularity and Bloch deformation assertions in the original sources, or another verified proof of the balanced input. This additive cycle transfer does not establish the divisor-product statement of the published icosahedral family.

Sources checked 11 December. Hexagon v1, §§1–3 and §6 checked here, one full read by the independent reviewer, cache `hexagon:2612.00468v1`, SHA-256 `23c4b1710eb5e95782dd813ec1243947526d97b65d70aa95a50709993acef30d`. Its §6 explicitly records no human verification and that the original Schoen and Bloch papers were not opened. Secondary corroboration only for those two inputs, via [van Geemen §6.2](https://sigma-journal.com/2022/097/sigma22-097.pdf), [Ciliberto–Mendes Lopes–Roulleau p. 60](https://doi.org/10.4171/CMH/346), and [Dan–Kaur pp. 297–298](https://doi.org/10.1016/j.crma.2016.01.005), partial checks by the independent reviewer. For the other inputs and hashes see the dihedral report, especially [Voisin, Corollary 4.4](https://doi.org/10.4171/JEMS/702).
