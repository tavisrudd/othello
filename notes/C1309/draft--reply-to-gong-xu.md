# Draft Reply to Ting Gong and Shitan Xu

**Subject:** Re: First stabilization of cubic threefolds & formal analogue of KKPY Theorem 4.5

---

Dear Ting and Shitan,

Thank you very much for your thoughtful reply and for looking closely at the August 25 revision. I am glad we are aligned on clarifying the relationship between our two approaches, and I would be very happy to compare arguments in detail and explore collaborating.

Your question about whether the faithful center base-change argument establishes a formal analogue of KKPY's Theorem 4.5 in full generality—beyond rank-two residue invariants—is a great one. I worked through the general-rank picture and I believe the answer is yes: I have a draft proof, not yet checked by anyone else, with a clear boundary between what the formal framework captures and what remains analytic.

### 1. Formal analogue of KKPY Theorems 4.5 & 4.11 in arbitrary rank

In short, I claim that every ingredient of the faithful center base-change argument is independent of rank. Over the graded-completed $G$-fixed base ring (for example $G = \mathrm{Hod}$ or $\mathbb{Z}/2$), Iritani's blowup comparison and the Iritani–Koto projective-bundle comparison should induce injective homomorphisms into the external target rings; for blowup centers, a Vandermonde argument along independent divisor coordinates restores injectivity without convergence radii or $u$-rescaling. After passing to the algebraic closure of the common fraction field, formal spectral splitting then transports the whole multiset of formal atomic blocks in any rank, keeping the formal $z$-lattices, regular gauges, Poincaré pairings and $G$-representations. Factoring the reduced Euler characteristic polynomial gives the algebraic counterpart of KKPY's correspondence (5.15), and this should yield additive formal atom invariants on $K_0(\operatorname{Var}_K)$, birational invariants in arbitrary rank, and a formal analogue of KKPY Propositions 5.22–5.23. The details are in the note I mention below.

Three precise boundaries separate the formal framework from the analytic one:
1. **Lost analytic structures:** Stokes matrices, the $\widehat\Gamma$-integral lattice at $z \ne 0$, global interior monodromy (formal Galois orbits refine analytic components, which does not weaken birational obstructions), and direct evaluation at non-cusp rigid points without a persistence argument.
2. **Product ring structure on abstract formal atoms:** Distinct pairs of eigenvalues remain spectrally disjoint at the unmixed locus (by $\mathbb{C}^\times$-scaling homogeneity), but the fraction field of $X \times Y$ is not Henselian in the mixed bulk parameters, so descending Cartesian product to an intrinsic ring structure on abstract formal atoms requires extra care beyond the additive Grothendieck-group homomorphism.
3. **Rational polarization square classes:** Passing to an algebraically closed overfield containing $\mathbb{C}$ erases rational polarization square classes and integral isogeny-degree invariants on intermediate Jacobians with isomorphic rational Hodge structures. Guéré's integral comparison (`arXiv:2610.40811`) is the natural tool here, though its hypotheses seem to fail for $X \times \mathbb{P}^1$.

I have written this up as a self-contained technical note and would be happy to share it with you.

In return, I would be very interested to see your detailed notes on the step you mentioned in the proof of KKPY's Theorem 4.5. Reading KKPY §4.2 alongside your Theorem 3.6, the main issues I saw were: (i) unscaled higher-degree target coordinates landing outside the open unit discs (which your grading symmetry $S_\lambda$ and normal-convergence bound for $R \gg 0$ repair), (ii) absorbing the norm-1 complex divisor shifts $h_j$, (iii) proving Jacobian invertibility and openness on the maximal quotient, and (iv) simultaneous convergence and regularity of $\Psi^{-1}$. Did you encounter anything beyond those four points? Am I reading correctly that your Theorem 3.6 is already rank-independent on $B_X$ (the Hodge-class base), up to finite étale torus covers and $u \mapsto \lambda^2 u$? If so, comparing the analytic and formal foundations side by side could make for a very clean joint foundational paper.

### 2. Pairing horizontality

The pairing-horizontality argument also generalizes cleanly to arbitrary rank: for any centered primary block, $N^T P_0 = P_0 N$ gives $(\ker N^j)^\perp = \operatorname{im} N^j$ and $P_0(A_0 x, y) + P_0(x, A_0 y) = 0$ on $\ker N$. In rank two with $N \ne 0$, $N^T P_0 = P_0 N$ automatically forces $P_0$ to be symmetric (ruling out odd cohomology) and $A_0(\ker N) \subset \ker N$ universally—which may give a uniform route to the logarithmicity ($a_{21} = 0$) of $L^\sharp$. Please tell me if this matches what you do.

### 3. Voisin's recent paper

Thank you for sending Claire Voisin's paper (`arXiv:2611.14417`). The complementarity between her method and the quantum-cohomological approach is striking:

- Her Proposition 1.6 handles *all* stabilization levels $X \times \mathbb{P}^r$ simultaneously assuming no cohomological decomposition of the diagonal (and Theorem 1.3 upgrades this to isomorphism on the very general locus via simplicity of $J^3(X)$ and Torelli up to isogeny), whereas quantum-cohomological Hodge conservation works at level $r = 1$ with *no* decomposition-of-the-diagonal hypothesis.
- In particular, quantum invariants still operate on the universally $CH_0$-trivial and stably rational loci where diagonal decomposition is blind: in my companion note on the nonstandard $A_5$-invariant cubic pencil, I show that the minimal class $\gamma_X$ lies in the lattice generated by integral divisor products, giving universal $CH_0$-triviality by Voisin's 2017 criterion, for *every* smooth member. This holds despite a 2-primary gluing phenomenon that constrains odd-degree product decompositions, while $X \times \mathbb{P}^1$ stays irrational. Similarly, on a subfamily of Tschinkel–Zhang's stably rational cubics, where I show $X_t \times \mathbb{P}^2$ is rational, Hodge conservation after one stabilization gives variation of the birational type of $X_t \times \mathbb{P}^1$ *within a single stable birational class*. This is a finite-level counterpart to Shinder's variation of stable birational type.

### 4. AI workflows and next steps

I would also love to compare notes on our AI research workflows—your loop of distilling mathematical techniques and lessons into evolving, reusable skill files is very close to what I have been experimenting with.

If you are interested, I can send over the formal-KKPY-4.5 technical note right away, and we can discuss both the missing details in Theorem 4.5 and whether a joint note or paper on the general formal/analytic foundation of Hodge atoms makes sense.

Best wishes,

Tavis
