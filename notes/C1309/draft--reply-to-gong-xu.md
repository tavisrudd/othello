# Draft Reply to Ting Gong and Shitan Xu

**Subject:** Re: First stabilization of cubic threefolds & formal analogue of KKPY Theorem 4.5

---

Dear Ting and Shitan,

Thank you very much for your thoughtful reply and for looking closely at the August 25 revision. I am glad to hear we are aligned on acknowledging and clarifying the relationship between our two approaches, and I would be very happy to compare our arguments in detail and explore collaborating.

Your question about whether the faithful center base-change argument establishes a formal analogue of KKPY's Theorem 4.5 in full generality—beyond rank-two residue invariants—immediately caught my attention. Over the last day I worked through the general-rank picture carefully (and ran it through several rounds of adversarial review), and the answer is **yes**, with a clean and explicit boundary for what the formal framework captures versus what remains genuinely analytic.

### 1. Formal analogue of KKPY Theorems 4.5 & 4.11 in arbitrary rank

Every foundational ingredient of the faithful center base-change argument is completely independent of rank:

- Working over the reduced graded-completed $G$-fixed base ring $R_X^G$ for any $(G,\epsilon_G)$-symmetric Weil cohomology theory whose $G$-action is trivial on geometric Néron–Severi groups (in particular $G = \mathrm{Hod}$ and $G = \mathbb{Z}/2$), Iritani's blowup comparison and the Iritani–Koto projective-bundle comparison induce **injective** continuous homomorphisms from every intrinsic ambient and center base ring into the full graded-completed external target domains $A_{\mathrm{comp}}^{\mathrm{bl}} = \mathbb{C}((q^{-1/s}))[[Q,t,s_0,\dots,s_{r-2}]]_{\mathrm{gr}}$ and $A_{\mathrm{comp}}^{\mathrm{pb}} = \mathbb{C}((q^{-1/r'}))[[Q,s_0,\dots,s_{r-1}]]_{\mathrm{gr}}$. For blowup centers (where $i_* : N_1(Z) \to N_1(X)$ may have a kernel), the target-only Vandermonde argument along independent algebraic divisor coordinates $s_{j,\mathrm{alg}}^{(2)}$ restores injectivity without needing non-Archimedean domains, convergence radii, or $u$-rescaling.
- Over $\overline{K}_{\mathrm{comp}}[[z]]$, independent external unit shifts keep the summands spectrally disjoint, and formal spectral splitting (Sylvester invertibility) transports the **entire multiset of formal $G$-atomic blocks** $(E_\lambda, \nabla^0_{z\partial_z}, P_\lambda, G_{\mathbb{C}})$ in arbitrary rank—retaining full formal $z$-lattices, arbitrary-rank regular gauges, horizontal Poincaré pairings (with zero grading shift), and $G_{\mathbb{C}}$-representations.
- Factoring $\chi_X^{\mathrm{red}}(T)$ into irreducibles over $K_X^G = \operatorname{Frac}(R_X^G)$ yields the exact algebraic counterpart of KKPY's correspondence (5.15). Feeding this into an occurrence-indexed marker ledger produces formal $G$-atoms $\operatorname{FAtoms}_G^K$, an additive Grothendieck-group homomorphism $K_0(\operatorname{Var}_K) \to \mathbb{Z}^{\oplus \operatorname{FAtoms}_G^K}$, weak-factorization birational invariants in arbitrary rank, and—via common-overfield equivalence (transitive by field amalgamation)—a formal analogue of KKPY Propositions 5.22–5.23 ($\operatorname{FAtoms}_G^K \to \operatorname{FAtoms}_G^{K,F}$).

I also isolated three precise boundaries of the formal framework compared with the analytic one:
1. **Lost analytic structures:** Stokes matrices, the $\widehat\Gamma$-integral lattice at $z \ne 0$, global interior monodromy (formal Galois orbits refine analytic components, $\mathcal{O}_G(X) \twoheadrightarrow \pi_0(\widetilde U_X)$, which does not weaken birational obstructions), and direct evaluation at non-cusp rigid points without a persistence argument.
2. **Product ring structure on abstract formal atoms:** While distinct pairs $(\lambda,\mu)$ are spectrally disjoint at $t_{\mathrm{mix}} = 0$ (by $\mathbb{C}^\times$-scaling homogeneity), $K_{X\times Y}^G$ is not $t_{\mathrm{mix}}$-Henselian, so descending Cartesian product to an intrinsic ring structure on abstract $\mathbb{Z}^{\oplus \operatorname{FAtoms}_G^K}$ requires extra care beyond the additive Grothendieck-group homomorphism.
3. **Rational polarization square classes:** Passing to $\overline{K} \supset \mathbb{C}$ erases rational polarization square classes (e.g., on reciprocal cubic pairs where $H^3(X_1,\mathbb{Q}) \cong H^3(X_2,\mathbb{Q})$ as rational Hodge structures but every isogeny $J(X_1) \to J(X_2)$ has degree $3\cdot\square$, the class $[3] \in \mathbb{Q}^\times/(\mathbb{Q}^\times)^2$ collapses in $(\overline{K}^\times)^2$).

I have written this up as a short, self-contained technical note (~10 pages) and would be happy to share it with you.

In return, I would be very interested to see your detailed notes on the gap in KKPY's Theorem 4.5. Reading KKPY §4.2 alongside your Theorem 3.6, the main issues I saw were: (i) unscaled higher-degree target coordinates landing outside $D_{<1}$ (which your grading symmetry $S_\lambda$ and normal-convergence bound for $R \gg 0$ repair), (ii) absorbing the norm-1 complex divisor shifts $h_j$, (iii) proving Jacobian invertibility and openness on the maximal quotient, and (iv) simultaneous convergence/regularity of $\Psi^{-1}$. Did you encounter anything beyond those four points? It also struck me that your Theorem 3.6 already repairs the analytic statement in arbitrary rank on $B_X^{\mathrm{Hdg}}$ (up to finite étale torus covers and $u \mapsto \lambda^2 u$), so comparing the analytic and formal foundations side by side could make for a very clean joint foundational paper.

### 2. Pairing horizontality

The pairing-horizontality argument also generalizes cleanly to arbitrary rank: for any centered primary block, $N^T P_0 = P_0 N$ gives $(\ker N^j)^\perp = \operatorname{im} N^j$ and $P_0(A_0 x, y) + P_0(x, A_0 y) = 0$ on $\ker N$. In rank two with $N \ne 0$, $N^T P_0 = P_0 N$ automatically forces $P_0$ to be symmetric (ruling out odd cohomology) and $A_0(\ker N) \subset \ker N$ universally—which gives logarithmicity ($a_{21} = 0$) of $L^\sharp$ directly without checking it case by case or propagating it via flows.

### 3. Voisin's recent paper and the reciprocal-cubic boundary

Thank you for sending Claire Voisin's paper (`arXiv:2611.14417`). The complementarity between her method and the quantum-cohomological approach is striking:

- Her Theorem 1.3 and Proposition 1.6 handle *all* stabilization levels $X \times \mathbb{P}^r$ simultaneously, provided $X$ has no cohomological decomposition of the diagonal (so on the very general locus), whereas quantum-cohomological Hodge conservation works at level $r = 1$ with *no* decomposition-of-the-diagonal hypothesis.
- In particular, quantum invariants still operate on the universally $CH_0$-trivial and stably rational loci where diagonal decomposition is blind: in my companion note on the nonstandard $A_5$-invariant cubic pencil (`six_axis_cubic_pencil`), all-degree integral graph saturation proves algebraicity of the minimal class $\gamma_X$—and hence universal $CH_0$-triviality by Voisin's 2017 criterion—for *every* smooth member despite an exotic 2-primary gluing obstruction to odd-degree product decompositions, while $X \times \mathbb{P}^1$ stays irrational. Similarly, on the Tschinkel–Zhang family, level-1 Hodge conservation gives variation of birational type of $X_t \times \mathbb{P}^1$ *within a single stable birational class* (where all $X_t \times \mathbb{P}^2$ are rational), a finite-level counterpart to Shinder–Voisin's variation of stable birational type.
- Even more interestingly, smooth non-CM reciprocal pairs $(X_z, X_w)$ on the $A_5$ pencil sit right at the common blind spot of *both* methods: they are universally $CH_0$-trivial and have isomorphic rational Chow motives over their marking field, yet every complex isogeny $J(X_z) \to J(X_w)$ has degree $3n^2$ (so $J(X_z)$ and $J(X_w)$ are non-isomorphic even as unpolarized abelian varieties). Both Voisin's diagonal-decomposition invariants and rational/$\overline{K}$-formal quantum Hodge conservation are blind to this $3n^2$ distinction, leaving birationality of $X_z \times \mathbb{P}^1$ and $X_w \times \mathbb{P}^1$ open. This seems like a sharp test case for whether integral refinements of Hodge atoms can detect polarization-degree obstructions.

### 4. AI workflows and next steps

I would also love to compare notes on our AI research workflows—your loop of distilling mathematical techniques and lessons into evolving, reusable skill files is very close to what I have been experimenting with (alongside automated cold-read referee passes and formalization checks).

If you are interested, I can send over the formal-KKPY-4.5 technical note right away, and we can discuss both the gap in Theorem 4.5 and whether a joint note/paper on the general formal/analytic foundation of Hodge atoms makes sense.

Best wishes,

Tavis
