# C1459 — Congruence subgroup theorem for the integral symplectic group

For every integer \(g\ge 2\) and every finite-index subgroup \(H\leq\mathrm{Sp}_{2g}(\mathbb Z)\), there exists an integer \(m\geq 2\) such that
\[
\Gamma(m)=\ker\!\left(\mathrm{Sp}_{2g}(\mathbb Z)
   \longrightarrow \mathrm{Sp}_{2g}(\mathbb Z/m\mathbb Z)\right)\subseteq H.
\]
The finite-index hypothesis does not require normality.

## Primary source and checks

H. Bass, J. Milnor and J.-P. Serre, *Solution of the congruence subgroup problem for* \(\mathrm{SL}_n\) (\(n\ge3\)) *and* \(\mathrm{Sp}_{2n}\) (\(n\ge2\)), *Publ. Math. IHÉS* **33** (1967), 59–137, **Theorem 14.1, printed p. 129, proof pp. 129–130**. [DOI](https://doi.org/10.1007/BF02684586) · [Numdam bibliographic record](https://www.numdam.org/item/PMIHES_1967__33__59_0/) · [Primary PDF at Theorem 14.1](https://www.numdam.org/item/PMIHES_1967__33__59_0.pdf#page=72).

- **Definition and specialization (printed pp. 128–129, PDF pp. 71–72).** Section 14 takes \(S\) to contain every archimedean place, defines an \(S\)-congruence subgroup by containment of a principal subgroup for a nonzero ideal of the \(S\)-integer ring, and identifies the congruence kernel \(C^S(G_k)\) with the kernel of the map from the profinite completion of the integral group to its congruence completion. Take \(k=\mathbb Q\), \(S=\{\infty\}\), \(\mathcal O_S=\mathbb Z\), and \(G=\mathrm{Sp}_{2g}\) in its standard representation. The ideals are \(m\mathbb Z\) with \(m>0\). A level can be replaced by a multiple to ensure \(m\ge2\). [Section 14](https://www.numdam.org/item/PMIHES_1967__33__59_0.pdf#page=71)
- **Kernel (printed p. 129, PDF p. 72).** Theorem 14.1 affirms the conjecture as formulated immediately above it for \(\mathrm{Sp}_{2n}\) with \(n\ge2\), including \(\mathrm{Sp}_4\). That formulation gives \(C^S(G_k)\cong\mu_k\) when all places of \(S\) are complex and \(C^S(G_k)=1\) otherwise. The real place of \(\mathbb Q\) puts this application in the trivial-kernel case. In particular, the roots of unity \(\{\pm1\}\) in \(\mathbb Q\) contribute no residual congruence kernel. The profinite and congruence topologies coincide, so the finite-index subgroup \(H\) is open for the congruence topology and contains some \(\Gamma(m)\). [Theorem and kernel formula](https://www.numdam.org/item/PMIHES_1967__33__59_0.pdf#page=72)
- **Symplectic proof (printed pp. 123–124 and 130, PDF pp. 66–67 and 73).** Theorem 12.4 identifies the quotient \(\mathrm{Sp}_{2n}(A,\mathfrak q)/\mathrm{Ep}_{2n}(A,\mathfrak q)\) via the universal Mennicke symbol. Corollary 12.5 evaluates the inverse limit of these finite quotients. Proposition 13.2(c) supplies cofinality of the elementary subgroups in finite-index subgroups. The symplectic paragraph of the proof of Theorem 14.1 explicitly invokes Corollary 12.5 and Proposition 13.2(c). [Theorem 12.4 and Corollary 12.5](https://www.numdam.org/item/PMIHES_1967__33__59_0.pdf#page=66) · [Proposition 13.2](https://www.numdam.org/item/PMIHES_1967__33__59_0.pdf#page=67) · [Proof of Theorem 14.1](https://www.numdam.org/item/PMIHES_1967__33__59_0.pdf#page=73)

Checked the targeted passages in the Numdam primary full text and cross-checked the theorem's rank bound and kernel cases against the Collège de France copy. The literature-cache README was read and the DOI lookup returned a cache miss before fetching the primary PDF. The Numdam PDF fetched directly was 7,481,949 bytes, SHA-256 `b455790cdaeba5e3a313f1bd4dddfe2892e8a2035067bcdef434ef717edfb996`. [Collège de France primary PDF](https://www.college-de-france.fr/media/jean-pierre-serre/UPL5461805512086878285_Bass_Milnor_Serre.pdf#page=72)

## Application to a unimodular alternating lattice

Let \(L\) be free of rank \(2g\) with a unimodular integral alternating pairing \(b\). For primitive \(e\in L\), the covector \(b(e,-)\) is primitive by unimodularity, so there is \(f\in L\) with \(b(e,f)=1\). The plane \(\mathbb Ze+\mathbb Zf\) splits off integrally by orthogonal projection, and its orthogonal complement is again unimodular. Iterating gives an integral symplectic basis. In this basis the isometry group \(\mathrm{Sp}(L,b)\) identifies with \(\mathrm{Sp}_{2g}(\mathbb Z)\), and the principal subgroup corresponds to the intrinsic kernel
\[
\ker\!\left(\mathrm{Sp}(L,b)\longrightarrow
          \mathrm{Sp}(L/mL,b\bmod m)\right).
\]
Thus every finite-index subgroup of \(\mathrm{Sp}(L,b)\) contains this kernel for some \(m\). At such a level, writing \(\rho_m\) for reduction, \(H=\rho_m^{-1}(\rho_m(H))\). Equivalently \(H\) is the intersection of its congruence closure with the integral group. To use this for C1459, establish finite index in the integral symplectic group of the unimodular lattice separately. A congruence-closure computation alone does not supply that hypothesis. The integral basis argument uses unimodularity of the chosen ambient pairing.
