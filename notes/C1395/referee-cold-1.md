# Cold Referee Report 1 — `conference-noise-metastability` (C1395)

- **Date:** 2026-12-08
- **Target:** `papers/conference-noise-metastability/main.tex` (initial intake revision `f6296f036`)
- **Isolation:** Fresh subagent (`research`, conversation `b2430225-b93a-48ac-9e68-21812269f701`) given ONLY `main.tex` and `certificates/check_constants.py`; no access to `README.md`, `literature_audit.md`, `DISPOSITION.md`, or `notes/`.

---

# Referee Report: "Noise chooses six states: Barrierless metastability in a conference network"

## 1. Summary and Contribution

The manuscript studies the low-noise reversible diffusion $L_{\varepsilon,V} = \varepsilon\Delta - \nabla(U+\varepsilon V)\cdot\nabla$ on the phase-quotient torus $\mathbb T^n/S^1$ for the frustrated phase-oscillator energy $E(\theta) = -\frac12 z^* C z$ associated with a real symmetric conference matrix $C$ of order $n$. The central focus is $n=10$, where the ground-state locus $\mathcal M = \{E=-15\}$ is not discrete but forms a connected 1-complex: the doubled complete graph $K_6$ consisting of 15 circles (30 geodesic arcs) meeting at 6 binary configurations (Theorem 2.1).

The main contributions are:
1. **Optical–dynamical transverse spectrum (Theorem 3.1):** Along any binary-to-binary quadrature circle, the full Hessian eigenvalues are expressed explicitly in terms of the singular values (transmission eigenvalues) $h_j$ of the off-diagonal cut block $R$. At $n=10$, all 30 arcs have $k=3$ and $h_j=8/9$, yielding a transverse Gaussian volume $w(\tau) \propto \sin^{-3}(2\tau)$ that diverges non-integrably at the binary junctions.
2. **Quartic junction normal form and entropic selection (Lemma 4.1, Theorem 4.2):** At each binary vertex, eliminating the 5 fast modes yields an explicit nonnegative homogeneous quartic $\mathcal Q(u) = \frac{13(\sum u_i^2)^2 - 20\sum u_i^4}{8}$ vanishing precisely on the 5 incident ground-state lines. A uniform quartic comparison (Lemma 4.1) justifies the singular Laplace asymptotics: $Z_{\varepsilon,V} \sim K\varepsilon^{7/2}\sum_{i=1}^6 e^{-V(s_i)}$, so the invariant measure concentrates on the six binary vertices despite the zero-energy arcs, with $U/\varepsilon \Rightarrow \operatorname{Gamma}(7/2,1)$.
3. **Two-sided Dirichlet-energy / capacity limit (Theorem 5.1):** For fixed small vertex balls $A_i^\delta$, $\varepsilon^{-5}\mathcal C_{\varepsilon,V}^\delta(a)$ converges to a resistor-network energy on the doubled $K_6$, with sequential $\delta\downarrow 0$ unbiased arc conductance $g = \sqrt{30}\pi^4/96$ and a general optical-resistance formula `\eqref{eq:opticalresistance}`.
4. **Polynomial mean hitting time and spectral upper bound (Theorem 6.1, `\eqref{eq:gapupper}`):** Potential theory gives $\lim_{\varepsilon\downarrow 0} \varepsilon^{3/2}\mathbb E_{\nu_{A,B}}\tau_B = K e^{-V(s_i)}/\sum_{e\ni i} g_{e,\delta,V}$ for the capacitary boundary law $\nu_{A,B}$, and min–max yields $\limsup_{\varepsilon\downarrow 0}\lambda_j/\varepsilon^{3/2} \le 12g/K$ ($j=1,\dots,5$).
5. **General quartic-junction theorem (Theorem 7.1):** Abstracts the mechanism to compact flat $N$-tori with geodesic zero-set graphs and $d>2$ quartic soft modes at vertices, deriving the transition-time exponent $(d+2)/4$ and showing $d=2$ is marginal.
6. **Order-six contrast (Section 7):** Applies Michel's Eyring–Kramers theorem to the Morse dodecahedral landscape at $n=6$, contrasting exponential Arrhenius scaling with the polynomial entropic bottleneck at $n=10$.

---

## 2. Significance and Scope

This is an appealing, sharply solved mathematical model of **entropic (barrierless) metastability** and **order by disorder**. While entropic selection at singular loci of degenerate ground states is well known in statistical physics, rigorous quantitative results in the metastability/potential-theory literature—providing exact sharp mass constants, two-sided Dirichlet-form convergence across singular junctions, and exact polynomial hitting-time prefactors for an explicit multi-dimensional diffusion—are genuinely rare. The connection between the stochastic edge resistance and the cut transmission eigenvalues is a striking and clean structural identity.

The scope is honestly delimited: the paper proves the mass law, two-sided capacities, capacitary hitting times, and spectral upper bounds, while explicitly leaving the full Markov-chain convergence (trace process / tightness / local Poincaré inequality at junctions) and global exclusion of higher-energy traps as open problems. The paper is well suited for a strong probability, mathematical physics, or applied analysis journal once the mathematical defect in Theorem 7.1, the unproved external dependencies in Section 7, and the extensive draft/process residue are addressed.

---

## 3. Correctness (Line-by-Line Analytic Verification)

### Section 1–2 (Setup and Order-Ten Ground-State Graph)
- **Verified.** The spectral defect identity $E + n\ell/2 = \ell\|P_- z\|^2$, the quotient metric on $\mathbf 1^\perp$, the generator $L_{\varepsilon,V}$ and its reversibility with respect to $e^{-U/\varepsilon-V}\mathrm{d}V$, and the $K_6$-simplex algebra $B^\top B = 12I_6 - 2J_6$, $P_+ = BB^\top/12$ are all exact.
- **Theorem 2.1 (Ground-state graph):** The case split (one-directional vs. two-directional dependence in $f_{ij}=a_i+b_j$), the identity $(u+v+w)(1/u+1/v+1/w)-1 = (u+v)(v+w)(w+u)/(uvw)$, the mixed second-difference orthogonality, the rectangle argument, the apex constraint, and the distinct-pair intersection count ($30-6+1=25$) are all complete and rigorous.

### Section 3 (Optical–Dynamical Bridge)
- **Theorem 3.1:** The switched Hessian $\operatorname{diag}(s)H\operatorname{diag}(s) = \ell I - W$, the block identities $A^2+RR^\top = \ell^2 I$ and $AR = -RB$, the eigenvalues $\lambda_j^\pm = \ell(1\pm\sqrt{1-h_j\sin^2(2\tau)})$, the multiplicities of $0$ and $2\ell$, and the normal Gaussian weight `\eqref{eq:wgeneral}` are all exact. (Two minor one-sentence justifications—why $A$ and $RR^\top$ commute, and why $W$ acts as $\pm\ell$ on $\ker R^\top \oplus \ker R$—should be added for completeness.)
- **Order-ten specialization:** The $4+6$ cut, $A = J_4-I_4$ with spectrum $3,-1,-1,-1$, $h_j=8/9$ ($k=3$), quotient arc speed $v = 2\sqrt{|S||T|/n} = \sqrt{48/5}$, $\sqrt{\det H_\perp(\tau)} = 96\sqrt{2}\sin^3(2\tau)$, and $w(\tau) = (2\pi)^4/(96\sqrt{2}\sin^3(2\tau))$ are all verified.

### Section 4 (Quartic Junction, Uniform Comparison, and Gibbs Limit)
- **$K_5$ incidence coordinates and $\mathcal Q(u)$:** $M^\top M = 3I_5+J_5$, $(3I_5+J_5)^{-1} = \frac13(I_5 - \frac18 J_5)$, fast Hessian $6I$, $y(x) = O(|x|^3)$ by evenness, $U_{\rm eff}(Mu) = \frac34\|P_-(Mu)^{\circ 2}\|^2 + O(\|u\|^6) = \mathcal Q(u) + O(\|u\|^6)$ with $\mathcal Q(u) = (13p_2^2 - 20p_4)/8$, and the zero-set classification (5 lines generated by permutations of $(4,-1,-1,-1,-1)$) are all exact.
- **Lemma 4.1 (Uniform quartic comparison):** Rigorous. The transverse Hessian of $\mathcal Q$ at $(4,-1,-1,-1,-1)$ on $u_1=0, \sum_{i>1}u_i=0$ is indeed $100I$; evenness and analyticity give $D^2 R(x) = O(|x|^4)$; the ground-state arcs are straight lines in the $x$-subspace with $y=0$, so $R$ and $\nabla R$ vanish on $\mathcal L$; and since the nearest point $x_0\in\mathcal L$ to $x$ satisfies $|x_0 + t(x-x_0)| \le |x|$ for $t\in[0,1]$, Taylor expansion from $x_0$ gives $|R(x)| \le C|x|^4 d^2 \le C'|x|^2 q(x)$. The lower bound $U(x+y(x)+Y) \ge c'(q(x)+|Y|^2)$ follows cleanly from uniform positivity of $D^2_{yy} U$.
- **Finiteness of $K$ and Theorem 4.2:** The Jacobian $9 = (\sqrt{3})^4$, fast integral $(\pi/3)^{5/2}$, polar-coordinate formula `\eqref{eq:K}` and line 237, integrability of $1/\mathcal Q(\omega)$ on $S^3$ (singularities $\sim \theta^{-2}$ against $\theta^2 \mathrm{d}\theta$), dominated convergence, $O(\varepsilon^4)$ arc-tube remainder, weak limit of $\mu_{\varepsilon,V}$, and Laplace-transform proof of the $\operatorname{Gamma}(7/2,1)$ limit are all completely sound.

### Section 5 (Two-Sided Capacity Limit)
- **Theorem 5.1:** Both bounds are rigorous and well executed.
  - *Upper bound:* Extending longitudinal profiles constantly in transverse directions on thin tubes over $[\delta+\eta, L-\delta-\eta]$, patching smoothly away from $\mathcal M$ where $U \ge c_0 > 0$, using dominated convergence on the $\sqrt\varepsilon$-scale normal integral, and letting $\eta\downarrow 0$ is solid.
  - *Lower bound:* Clipping to $[\min a_i, \max a_i]$ gives uniform $L^\infty$ (hence $L^2$) control; using collars inside $A_i^\delta$ on $[\delta-\eta, L-\delta+\eta]$ where arc distance equals ambient distance ensures the weak $H^1$ limit $F(s)$ (independent of $Y$ since $\nabla_Y F_\varepsilon \to 0$ in $L^2$) attains the boundary traces $a_i, a_j$; diagonalizing over nested cylinders $R\in\mathbb N$ (and all 30 disjoint tubes), applying weak lower semicontinuity with uniform convergence of the Gaussian weight on each bounded cylinder, then taking $R\to\infty$ by monotone convergence and $\eta\downarrow 0$ is airtight.
  - *Conductance constant:* $g^{-1} = \sqrt{48/5}\cdot \frac{96\sqrt{2}}{(2\pi)^4} \cdot \frac23 = \frac{16\sqrt{30}}{5\pi^4}$, hence $g = \frac{\sqrt{30}\pi^4}{96} \approx 5.55762$. Exact. The general optical resistance `\eqref{eq:opticalresistance}` is also exact.

### Section 6 (Mean First-Passage Time and Spectral Upper Bound)
- **Theorem 6.1:** Rigorous. The equilibrium measure $e_{A,B}$ is positive by the maximum principle; since $-L_{\varepsilon,V} u = 1$ on all of $B^c$ (including $A$) and $h\in H^1$ vanishes on $B$, Green's identity $\int u\,\mathrm{d}e_{A,B} = \mathcal D_{\varepsilon,V}(h,u) = \int h e^{-U/\varepsilon-V}\mathrm{d}V$ has no spurious boundary term on $\partial A$. Dividing the $\varepsilon^{7/2}$ numerator by the $\varepsilon^5$ capacity gives the $\varepsilon^{-3/2}$ scaling and exact constant; the qualifiers (capacitary boundary law $\nu_{A,B}$, fixed $\delta$ first then $\delta\downarrow 0$) are stated with admirable precision.
- **Spectral upper bound `\eqref{eq:gapupper}`:** Rigorous. Polarization in $\mathbb R^6$ gives uniform convergence of both quadratic forms on the unit sphere; min–max on the 6-dimensional harmonic-extension subspace and $\delta\downarrow 0$ give $\limsup_{\varepsilon\downarrow 0} \lambda_j/\varepsilon^{3/2} \le 12g/K$ ($12$ being the nonzero Laplacian eigenvalue of doubled $K_6$).

### Section 7 (General Quartic-Junction Theorem — Theorem 7.1)
- **MAJOR LOGICAL DEFECT (lines 243, 250):** The theorem assumes $q$ is a nonnegative homogeneous quartic whose zero set is the finite union of incident tangent lines, and then adds parenthetically: *"(Thus the incident arcs occupy whole line germs at the vertex.)"* This is **false as a deduction**. By homogeneity of degree 4, $q(tv)=0 \implies q(-tv)=0$ automatically, so $q$'s zero set is always a union of full lines even if an incident geodesic arc only occupies a single half-line $\{tv : t \ge 0\}$. However, the proof (line 250) crucially relies on $U_{\rm eff}$ and $\nabla U_{\rm eff}$ vanishing on the **entire** zero lines $\mathcal L$ to bound $|R(x)| \le C|x|^3\operatorname{dist}(x,\mathcal L)^2 \le C'|x|q(x)$. Without assuming whole line germs, a smooth nonnegative $U_{\rm eff}$ vanishing only on $\{x_1 \ge 0, x_\perp = 0\}$ can fail the lower bound $U_{\rm eff}(x) \ge c'q(x)$ near the missing ray. **Whole line germs must be an explicit hypothesis, not a parenthetical consequence.**
- **Missing notation in statement:** Theorem 7.1 uses $V$, $e^{-V(i)}$, and $g_{e,V}$ in conclusions (1)–(2) without introducing $V$ or $L_{\varepsilon,V}$ in the hypotheses, and refers to $q_i, H_{f,i}$ without indexing $q$ by vertex in the hypotheses.
- **Otherwise correct:** Once whole line germs and $V$ are added to the hypotheses, the exponents $f/2+d/4$, $(N+1)/2$, $(d+2)/4$, the angular integrability threshold $d>2$, and the boundedness/integrability of $1/w$ at the endpoints are all correct.

### Section 7 (Six Oscillators: Energetic Counterpart)
- **Eyring–Kramers prefactor and unitary equivalence:** Verified. Conjugating $-L_{\varepsilon,0}$ by $e^{-E/(2\varepsilon)}$ gives $\varepsilon(-L_{\varepsilon,0}) \simeq \Delta_{\phi,h}^{(0)}$ with $\phi=E/2$ and $h=\varepsilon$. Both Michel's Theorem 7.1 and direct potential-theoretic computation yield the exact edge rate $\kappa e^{-\Delta/\varepsilon}$ with $\kappa = \frac{|\lambda_-(H_s)|}{2\pi}\sqrt{\frac{\det H_m}{|\det H_s|}}$. The dodecahedral Laplacian characteristic polynomial $\lambda(\lambda-5)^4(\lambda-3)^4(\lambda-2)^5(\lambda^2-6\lambda+4)^3$ and smallest nonzero eigenvalue $3-\sqrt{5}$ are verified.
- **Unproved external dependencies:** The claims that the $n=6$ landscape has 132 Morse critical points, 20 minima, 30 index-one saddles, no other local minima, dodecahedral descending connections, and the exact saddle Hessian determinant (lines 258, 272–275) are not proved in this manuscript and are only attributed to *"the earlier exact degree proof (included in the archive)"* and *"the audited Hessian polynomials"*. Because Michel's Theorem 7.1 requires global exclusion of extra local minima, Section 7 is currently unrefereeable as a standalone claim without either a self-contained proof/appendix or a proper citable reference.

---

## 4. Exposition and Organization

The mathematical writing in Sections 1–6 is remarkably crisp, direct, and honest about what is and is not proved. There is no overclaiming regarding the Markov-chain limit or the spectral lower bound.

However, the manuscript is **not yet in journal-submission form** due to extensive internal draft/process residue:
- Running headers (`RESEARCH DRAFT`), title-page banners (`FOCUSED RESEARCH DRAFT`, `Prepared for Tavis Rudd. Working mathematical manuscript; authorship and priority not assigned.`).
- Internal workflow references (`preceding research packets`, `included in the archive`, `audited Hessian polynomials`, `included exact symbolic script, with its execution log`, `autumn AI-assisted conjecture announcements`, `accompanying ledger`).
- Section 8 concludes with two internal meta-paragraphs (`Editorial recommendation` and `Evidence and scope`, lines 288–290) that belong in a cover letter or internal memo, not in a mathematical paper.

---

## 5. Major Comments

1. **[Theorem 7.1, lines 243 & 250 — Logical error in "whole line germs" deduction]:** Make the whole-line-germ condition an explicit hypothesis of Theorem 7.1 rather than a parenthetical deduction from quartic homogeneity.
2. **[Theorem 7.1, lines 242–247 — Incomplete statement of hypotheses]:** Introduce $V$, $L_{\varepsilon,V}$, $\mathcal D_{\varepsilon,V}$, vertex indices $q_i, H_{f,i}$, and disjoint small-ball regime explicitly in Theorem 7.1.
3. **[Section 7, lines 257–280 — Unproved external landscape claims]:** Either include a self-contained proof/appendix (or citable publicly archived paper) for the order-six global critical-point census and saddle Hessian, or frame Section 7 as conditional on a properly cited companion work.
4. **[Title page, lines 7, 14, 18, 42, 258, 272, 288–290 — Draft and internal process residue]:** Strip all draft banners, internal planning notes (`Editorial recommendation`, `Evidence and scope`), and references to unreferenced "research packets", "archives", and "ledgers".

---

## 6. Minor Comments

1. **[Line 131]:** Replace undefined $\ker L_{\rm vertex}$ with $\ker D^2 U(s_i)$ or $\ker H_{\rm vertex}$ (on $\mathbf 1^\perp$).
2. **[Line 38 & throughout]:** Resolve $V$ vs. $\mathrm{d}V$ clash by using $\mathrm{d}\operatorname{vol}$ or $\mathrm{d}\theta$ for volume.
3. **[Line 141 vs. Lemma 4.1 & line 144]:** Unify $Y$ vs. $Z$ for unrescaled vs. rescaled fast variables in Theorem 4.2.
4. **[Theorem 3.1 proof, line 88]:** Add one sentence noting $A$ and $RR^\top = \ell^2 I - A^2$ commute, and that $W$ acts as $A \oplus B$ on $\ker R^\top \oplus \ker R$ with $A^2 = \ell^2 I$, $B^2 = \ell^2 I$.
5. **[Theorem 5.1 proof, line 188]:** State explicitly that the diagonal subsequence over $R\in\mathbb N$ is taken simultaneously across all 30 disjoint tubes.
6. **[Theorem 7.1, line 245]:** Replace *"weights proportional to these masses' constants"* with *"weights proportional to $m_i e^{-V(i)}$"*.
7. **[Theorem 7.1, line 243]:** Note that $U_{\rm eff} = q + O(|x|^5)$ for smooth $U$ already implies $D^2(U_{\rm eff}-q) = O(|x|^3)$, or state $C^5$ regularity explicitly.
8. **[Section 2, line 90]:** For two row signs $r_1, r_2$, switching by $r_1$ leaves the $4\times 4$ agreement block literally $J_4 - I_4$ (unswitched $K_4$), not merely a switched $K_4$.
9. **[Bibliography, line 292]:** Cite `conference-cut-spectra` by its permanent Zenodo DOI (`10.5281/zenodo.21766747`) rather than an unversioned GitHub URL.

---

## 7. Editorial Recommendation

**Recommendation: Minor Revision** (bordering on Major Revision only regarding the standalone status of Section 7).
