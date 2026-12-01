# Draft Email to Claire Voisin

**To:** claire.voisin@imj-prg.fr  
**Subject:** First-stabilization birational types and a question on `arXiv:2611.14417`

---

Dear Professor Voisin,

I have one specific question prompted by your Theorem 1.3 and Proposition 1.6 in *On the stable birational type of Fano threefolds* (`arXiv:2611.14417`). It concerns pairs of cubic threefolds that have a Chow decomposition of the diagonal and isomorphic rational $H^3$, but non-isomorphic intermediate Jacobians.

**The pairs.** On the nonstandard $A_5$-invariant cubic pencil (Hartlieb's pencil), I believe I can show the following for every smooth non-CM reciprocal pair $(X_z, X_w)$ with $w = 729/z$ (note in preparation, which I can send):
- $X_z$ and $X_w$ are universally $CH_0$-trivial and have isomorphic rational Chow motives over their common marking field, so in particular $H^3(X_z,\mathbb{Q}) \cong H^3(X_w,\mathbb{Q})$;
- the polarizations pulled back to a common lattice have determinant ratio $3^5$, so every complex isogeny $J(X_z) \to J(X_w)$ has degree $3n^2$, and $J(X_z) \not\cong J(X_w)$ even as unpolarized abelian varieties.

These pairs are outside the reach of your Proposition 1.6, since they admit a Chow decomposition of the diagonal. They are also invisible to rational Hodge conservation, since their rational Hodge structures are isomorphic.

**The question.** Could integral correspondences coming from a birational map $X_z \times \mathbb{P}^1 \dashrightarrow X_w \times \mathbb{P}^1$, or an integral refinement of Hodge atoms, detect this $3n^2$ isogeny-degree obstruction? Or should one expect $X_z \times \mathbb{P}^1$ and $X_w \times \mathbb{P}^1$ to be birational? As far as I can see, Guéré's integral blowup comparison (`arXiv:2610.40811`) does not apply directly here, because $X \times \mathbb{P}^1$ has odd cohomology in degrees 3 and 5 rather than only in the middle degree.

**Background.** Independently of Gong and Xu, I wrote up a quantum $D$-module proof that $X \times \mathbb{P}^1$ is irrational for smooth cubic threefolds $X$. It also proves that a birational map $X \times \mathbb{P}^1 \dashrightarrow Y \times \mathbb{P}^1$ of smooth cubic threefolds forces $H^3(X,\mathbb{Q}) \cong H^3(Y,\mathbb{Q})$ as Hodge structures. Two consequences may interest you:
1. Inside the Tschinkel–Zhang construction there is a one-parameter family $X_t$, defined over $\mathbb{Q}$, with $X_t \times \mathbb{P}^2$ rational for every $t$, while $X_m \times \mathbb{P}^1$ and $X_n \times \mathbb{P}^1$ are not birational over $\mathbb{C}$ for distinct positive squarefree integers $m, n$ prime to 6. This is a finite-level counterpart to Shinder's variation of stable birational type (and your appendix to it). A note in preparation extends it to all but finitely many rational $t$, compared against rational parameters, up to the sign $t \mapsto -t$.
2. Using your 2017 criterion, every smooth member of the $A_5$ pencil above is universally $CH_0$-trivial. This holds despite a 2-primary gluing phenomenon that constrains odd-degree product decompositions $E^5 \to J(X)$. So the pencil is a non-isotrivial family of universally $CH_0$-trivial cubic threefolds whose products with $\mathbb{P}^1$ are all irrational.

The preprints were developed with AI assistance, as each paper discloses:
- One-stabilization irrationality and Hodge conservation: https://github.com/tavisrudd/cubic-stabilization-m1/blob/main/irrationality_after_one_stabilization.pdf
- Level-2 stabilization: https://github.com/tavisrudd/cubic-stabilization-irrationality/blob/main/cubic_stabilization_irrationality.pdf
- The $A_5$-invariant cubic pencil: https://github.com/tavisrudd/cubic-stabilization-m1/blob/main/companions/six-axis-cubic-pencil/six_axis_cubic_pencil.pdf

With best regards,

Tavis Rudd
