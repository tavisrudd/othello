# Draft Email to Claire Voisin

**To:** claire.voisin@imj-prg.fr  
**Subject:** First-stabilization birational types, the $A_5$ cubic pencil, and a question on reciprocal cubics (`arXiv:2611.14417`)

---

Dear Professor Voisin,

I read your recent preprint *On the stable birational type of Fano threefolds* (`arXiv:2611.14417`) with great interest. I am an independent researcher working (with AI assistance, in the same general vein as the recent papers you mention) on first-stabilization rationality and Hodge/cycle invariants of cubic threefolds. In August I wrote up a formal quantum $D$-module proof of irrationality of $X \times \mathbb{P}^1$ for all smooth cubic threefolds (independent of Gong and Xu's analytic proof) together with a Hodge-conservation refinement, and three concrete connections to your paper—and one sharp open question—came up that I thought might interest you:

1. **Variation of level-1 birational type within a single stable birational class.**
   Building on Tschinkel–Zhang's stably rational cubic threefolds, we obtain a family of smooth cubic threefolds $X_t$ whose second stabilizations $X_t \times \mathbb{P}^2$ are all rational, yet whose first stabilizations $X_t \times \mathbb{P}^1$ have varying birational type (recovering $t$ outside finitely many exceptions via level-1 Hodge conservation $X \times \mathbb{P}^1 \simeq_{\mathrm{bir}} Y \times \mathbb{P}^1 \Rightarrow H^3(X,\mathbb{Q}) \cong H^3(Y,\mathbb{Q})$). This gives a finite-level counterpart to the Shinder–Voisin variation of stable birational type, occurring entirely inside the stably rational locus where decomposition of the diagonal cannot distinguish fibers.

2. **Universal $CH_0$-triviality of the nonstandard $A_5$-invariant cubic pencil.**
   Applying your 2017 criterion ($\gamma_X = \theta_X^4/4!$ algebraic $\Leftrightarrow$ universal $CH_0$-triviality), an all-degree integral graph-saturation argument proves that $\gamma_X$ is an integral divisor product for *every* smooth member of the nonstandard $A_5$-invariant cubic pencil (Hartlieb's pencil)—despite an exotic 2-primary gluing packet that obstructs odd-degree product decompositions $E^5 \to J(X)$. Combined with one-stabilization irrationality, this gives a non-isotrivial family of universally $CH_0$-trivial cubic threefolds whose products with $\mathbb{P}^1$ are all irrational.

3. **A question on reciprocal cubics outside the hypotheses of your Theorem 1.3.**
   On the same $A_5$ pencil, every smooth non-CM reciprocal pair $(X_z, X_w)$ ($w = 729/z$) satisfies:
   - both $X_z$ and $X_w$ are universally $CH_0$-trivial, and they have isomorphic rational Chow motives over their common marking field (in particular $H^3(X_z,\mathbb{Q}) \cong H^3(X_w,\mathbb{Q})$);
   - yet their pulled-back polarizations have determinant ratio $3^5$, forcing every complex isogeny $J(X_z) \to J(X_w)$ to have degree $3n^2$—so $J(X_z)$ and $J(X_w)$ are non-isomorphic even as *unpolarized* abelian varieties.

   Because these pairs lie outside the hypotheses of both your Theorem 1.3 (they have a Chow decomposition of the diagonal and non-simple $J(X) \sim E^5$) and rational Hodge conservation (their rational Hodge structures are isomorphic), birationality of $X_z \times \mathbb{P}^1$ and $X_w \times \mathbb{P}^1$ remains open. I would be very curious for your intuition on whether integral correspondences arising from a birational map $X_z \times \mathbb{P}^1 \dashrightarrow X_w \times \mathbb{P}^1$ (or integral refinements of Hodge atoms) could retain enough information to detect this $3n^2$ isogeny-degree obstruction, or whether one should expect $X_z \times \mathbb{P}^1$ and $X_w \times \mathbb{P}^1$ to be birational.

(As an aside connected to your work on Griffiths groups and Abel–Jacobi maps: projecting the Fano cycles of these reciprocal cubics onto $\operatorname{Sym}^5 H^1(E)$ on $E^5$ yields two independent rational classes in $\operatorname{Griff}^3(E^5_{\overline{\mathbb{Q}}})_{\mathbb{Q}}$ for density-one positive integral parameters, and on `176c2` they form an unconditional $\mathbb{Z}_7$-basis of the 7-adic Bloch–Kato Selmer group.)

I would be happy to share the manuscripts if any of these points are of interest.

With best regards,

Tavis Rudd
