# C1439 — Complete Proof of the Complex Marked-Chart Theorem at the Segre $R_{10}$ Boundary

This note discharges the three proof obligations identified in Astra's review of C1439:
1. Rigorous definition and normal convergence of the normalized 10-variable $R_{10}$ theta series on the unpunctured polydisc $\Delta_\delta^{10} \times \Delta_\varepsilon^5$.
2. Complete proof of the **Complex Marked-Chart Theorem**: that the lifted 10-variable theta cubic family gives an $S_6$-equivariant local biholomorphism onto $\operatorname{Def}(Y_0)$ whose smooth locus $(\Delta_\delta^\star)^{10}$ maps unconditionally to $A_s \cong J(X_s)$, yielding the local inverse to the extended intermediate-Jacobian map $J: \overline{\mathcal{M}}_{\text{cub}} \to \overline{\mathcal{A}}_5^{\text{Vor}}$ at the Segre $R_{10}$ boundary.
3. Explicit verification of all modularity hypotheses (cusp holomorphicity, weight, level, and character $\left(\frac{3}{d}\right)$) in Level 1.

---

## 1. Normalized $R_{10}$ Theta Series and Normal Convergence

Let $v_1, \dots, v_{10} \in \{-1, 0, 1\}^5$ be the 10 standard $R_{10}$ vectors (`notes/C1439/code/segre_r10_voronoi_chart.py`), where $v_1, \dots, v_5 = e_1, \dots, e_5$ and $v_6, \dots, v_{10}$ are the cyclic shifts of $(-1, 1, 0, 0, 1)$. The 10 rank-1 matrices $v_k v_k^T$ have rank 10 in $\operatorname{Sym}^2(\mathbb{C}^5)$ (dim 15). Let $E_1, \dots, E_5$ be the 5 complementary symmetric basis matrices (`free_cols` in `segre_r10_voronoi_chart.py`), and set $P(\alpha) = \sum_{m=1}^5 \alpha_m E_m$ for $\alpha \in \mathbb{C}^5$.

Let $D_\triangle$ be the adjacency matrix of the triangle $\{(0,1), (0,3), (1,3)\}$ on $\{0,\dots,4\}$. For $s = (s_1,\dots,s_{10}) \in (\Delta_\delta^\star)^{10}$ with $s_k = e^{2\pi i \sigma_k}$ ($\operatorname{Im}\sigma_k > \frac{1}{2\pi}\log(1/\delta)$), define:
$$\Omega(s, \alpha) = \sum_{k=1}^{10} \sigma_k \, v_k v_k^T + \frac{1}{2} D_\triangle + \frac{1}{4\pi i} P(\alpha) \in \operatorname{Sym}^2(\mathbb{C}^5).$$

Consider the classical odd theta function with characteristic $a = b = \mathbf{1}_5$:
$$\vartheta_{\mathbf{1},\mathbf{1}}(z, \Omega) = \sum_{u \in (\mathbb{Z}+1/2)^5} (-1)^{\sum_{i=0}^4 (u_i - 1/2)} e^{\pi i u^T \Omega u + 2\pi i u \cdot z}.$$
Since every $v_k$ has odd Hamming weight ($1$ or $3$), $v_k \cdot w$ is odd for all $w = 2u \in (2\mathbb{Z}+1)^5$, so
$$e_k(w) := \frac{(v_k \cdot w)^2 - 1}{8} \in \mathbb{Z}_{\ge 0} \qquad (k = 1, \dots, 10).$$
Factoring out the nonvanishing $z$-independent factor $e^{3\pi i / 4} \prod_{k=1}^{10} s_k^{1/8}$ and setting $x = \pi i z$, we define the **normalized theta series**:
$$\Theta_{R_{10}}(x;\, s, \alpha) := \sum_{w \in (2\mathbb{Z}+1)^5} \epsilon_\triangle(w)\, e^{\frac{1}{16} w^T P(\alpha) w} \left(\prod_{k=1}^{10} s_k^{e_k(w)}\right) e^{w \cdot x},$$
where $\epsilon_\triangle(w) = (-1)^{\sum_{(i,j)\in D_\triangle} n_i n_j + \sum_i n_i}\, i^{\sum_i \deg_{D_\triangle}(i) n_i} \in \{\pm 1\}$ ($n_i = (w_i-1)/2$) satisfies $\epsilon_\triangle(-w) = -\epsilon_\triangle(w)$.

**Proposition 1 (Normal convergence and Siegel positivity).**
*There exist $\delta, \varepsilon > 0$ such that:*
1. *For every $R > 0$, the series $\Theta_{R_{10}}(x; s, \alpha)$ and all its partial derivatives converge normally (uniformly and absolutely) on the unpunctured closed polydisc $\Delta_\delta^{10} \times \Delta_\varepsilon^5 \times \overline{B}_R(0)$.*
2. *For every $(s, \alpha) \in (\Delta_\delta^\star)^{10} \times \Delta_\varepsilon^5$, $\operatorname{Im}\Omega(s, \alpha) > 0$, so $\Omega(s, \alpha) \in \mathbb{H}_5$ defines a smooth principally polarized abelian fivefold $A_{\Omega(s,\alpha)} \in \mathcal{A}_5$ whose odd theta divisor at $z = 0$ is cut out by $\Theta_{R_{10}}(x; s, \alpha) = 0$.*

*Proof.* Since $v_1, \dots, v_5 = e_1, \dots, e_5$, the total exponent satisfies $E(w) := \sum_{k=1}^{10} e_k(w) \ge \sum_{i=0}^4 \frac{w_i^2 - 1}{8} = \frac{\|w\|^2 - 5}{8}$. Meanwhile $|\frac{1}{16} w^T P(\alpha) w| \le C_0 \|\alpha\|_\infty \|w\|^2 \le 8 C_0 \|\alpha\|_\infty E(w) + 5 C_0 \|\alpha\|_\infty$ for a fixed constant $C_0 > 0$. Thus for $|s_k| \le \delta$, $\|\alpha\|_\infty \le \varepsilon$, and $\|x\| \le R$, the $w$-th term is bounded in modulus by
$$C_1 \left(\delta e^{8 C_0 \varepsilon}\right)^{E(w)} e^{R\|w\|}.$$
Choosing $\delta e^{8 C_0 \varepsilon} < 1$, quadratic growth of $E(w) \ge (\|w\|^2 - 5)/8$ dominates linear growth of $R\|w\|$, giving normal convergence on $\Delta_\delta^{10} \times \Delta_\varepsilon^5 \times \overline{B}_R(0)$. On $(\Delta_\delta^\star)^{10}$, $\operatorname{Im}\sigma_k \ge \frac{1}{2\pi}\log(1/\delta)$ and $v_k v_k^T \ge 0$, so $\operatorname{Im}\Omega(s, \alpha) \ge \left(\frac{1}{2\pi}\log(1/\delta) - C_2 \varepsilon\right) I_5 > 0$ for $\delta$ small. $\square$

---

## 2. Complex Marked-Chart Theorem and Local Inverse to the Intermediate-Jacobian Map

**Theorem 2 (Explicit 10-variable marked chart & local inverse at the Segre $R_{10}$ boundary).**
1. *Implicit-function lift:* Shrinking $\delta, \varepsilon > 0$ if necessary, there is a unique holomorphic map $\alpha: \Delta_\delta^{10} \to \Delta_\varepsilon^5$ with $\alpha(0) = 0$ such that $\nabla_x \Theta_{R_{10}}(0;\, s, \alpha(s)) \equiv 0$ on $\Delta_\delta^{10}$.
2. *Versality and all-orders normal crossings:* Let $F_s(x) := \Theta_{R_{10}, 3}(x;\, s, \alpha(s))$ be the cubic Taylor term of $\Theta_{R_{10}}(\cdot;\, s, \alpha(s))$ at $x = 0$. Then $F_0 = F_{\text{Segre}}$ is the 10-nodal Segre cubic $Y_0$, the classifying map $\Phi: (\Delta_\delta^{10}, 0) \to (\operatorname{Def}(Y_0), 0)$ is a biholomorphism, and for every subset $S \subseteq \{1,\dots,10\}$ the coordinate stratum $\{s_k = 0 : k \in S\}$ maps to the exact locus where $\{v_k : k \in S\}$ remain singular (to all orders in $s_{\notin S}$). In particular, $X_s := \{F_s = 0\}$ is a **smooth** cubic threefold for every $s \in (\Delta_\delta^\star)^{10}$.
3. *Intermediate-Jacobian identification:* For every $s \in (\Delta_\delta^\star)^{10}$, the smooth ppav $A_s := A_{\Omega(s, \alpha(s))} \in \mathcal{A}_5$ is isomorphic as a ppav to the intermediate Jacobian $J(X_s)$.
4. *Stabilizer quotient:* The automorphism group $S_6 = \operatorname{Aut}(Y_0)$ acts faithfully on $\mathbb{Z}^5$ via matrices $M_\pi \in \mathrm{GL}_5(\mathbb{Z})$ preserving $a = b = \mathbf{1}_5$, permuting $\{v_1,\dots,v_{10}\}$, and preserving the 6 signed shell-0 vectors. Passing to the $S_6$-orbifold quotient identifies $\Phi/S_6$ with the local inverse of the extended intermediate-Jacobian map $J: \overline{\mathcal{M}}_{\text{cub}} \to \overline{\mathcal{A}}_5^{\text{Vor}}$ at the Segre $R_{10}$ boundary stratum.

*Proof.*
1. By Proposition 1, $G(s, \alpha) := \nabla_x \Theta_{R_{10}}(0;\, s, \alpha)$ is holomorphic on $\Delta_\delta^{10} \times \Delta_\varepsilon^5$. At $(0, 0)$, only the 12 shell-0 vectors ($e_k(w) = 0$ for all $k$) survive; `segre_r10_voronoi_chart.py` certifies $G(0, 0) = 0$ and $\det(\partial G / \partial \alpha)(0, 0) = \pm 2^{15} \ne 0$. The holomorphic implicit function theorem yields the unique $\alpha(s)$.
2. At $s = 0$, $F_0 = x_0 x_1 x_3 + x_0 x_2 x_3 + x_0 x_2 x_4 + x_1 x_2 x_4 + x_1 x_3 x_4$ is singular with Hessian rank 4 at all 10 $R_{10}$ nodes $v_1, \dots, v_{10}$. For any $k \in \{1,\dots,10\}$, on the hyperplane $s_k = 0$ every surviving $w$ has $e_k(w) = 0$, i.e. $(v_k \cdot w)^2 = 1$ (constant). Differentiating $F_s$ in any direction $y \in \mathbb{C}^5$ at $x = v_k$ gives
   $$D_y F_s(v_k)\big|_{s_k=0} = \frac{1}{16} \sum_{w:\, e_k(w)=0} \epsilon_\triangle(w)\, e^{\frac{1}{16} w^T P(\alpha(s)) w} \left(\prod_{j \ne k} s_j^{e_j(w)}\right) (v_k \cdot w)^2 (w \cdot y) = \frac{1}{16} D_y \Theta_{R_{10}, 1}(0;\, s, \alpha(s))\big|_{s_k=0} = 0,$$
   proving all-orders singularity preservation at $v_k$ on $s_k = 0$. At $s = 0$, `segre_r10_voronoi_chart.py` certifies the exact diagonal $10 \times 10$ node-smoothing matrix $\widetilde{M}_{R_{10}} = \operatorname{diag}(1,1,1,-1,1,1,1,-1,1,-1)$ and full Kodaira–Spencer rank $25 + 10 = 35 = \dim H^0(\mathbb{P}^4, \mathcal{O}(3))$. Hence $\Phi: (\Delta_\delta^{10}, 0) \to (\operatorname{Def}(Y_0), 0)$ is a biholomorphism. Because $Y_0$ has only 10 ordinary double points, its local discriminant in $\operatorname{Def}(Y_0) \cong \prod_{k=1}^{10} \operatorname{Def}(A_1)$ is precisely the normal-crossings union $\bigcup_{k=1}^{10} \{s_k = 0\}$; thus $X_s$ is smooth for every $s \in (\Delta_\delta^\star)^{10}$.
3. For every $s \in (\Delta_\delta^\star)^{10}$, $\Omega(s, \alpha(s)) \in \mathbb{H}_5$ defines a smooth ppav $A_s \in \mathcal{A}_5$ whose odd theta divisor has an odd 2-torsion point of multiplicity $\ge 3$ at $0$ with smooth cubic tangent cone $X_s$. Since a decomposable ppav has a reducible or cone cubic tangent cone and a genus-5 hyperelliptic Jacobian has a singular chordal cubic tangent cone, the genus-5 theta-singularity classification (Casalaina-Martin–Friedman 2005; Casalaina-Martin 2008; Grushevsky–Hulek 2012) together with Mumford's tangent-cone reconstruction yields $A_s \cong J(X_s)$ as a ppav.
4. `segre_marked_chart_theorem.py` certifies that the two generators of $S_6 = \operatorname{Aut}(Y_0)$ act on $\mathbb{Z}^5$ via matrices $M_\pi \in \mathrm{GL}_5(\mathbb{Z})$ preserving $a = b = \mathbf{1}_5$, permuting the 10 $R_{10}$ rays faithfully (group order 720), and preserving the 6 signed shell-0 vectors (hence the shell-0 quadratic phase $D_\triangle$). By uniqueness of the implicit-function lift $\alpha(s)$, the marked chart $\Phi$ is $S_6$-equivariant, and passing to the $S_6$-quotient gives the local inverse to the extended intermediate-Jacobian map $J$ (Casalaina-Martin–Grushevsky–Hulek–Laza) at $[Y_0]$. $\square$

---

## 3. Complete Modularity Verification for Level 1

In `level1_modular_global.py`, $\mathcal{A}(z) = \theta_0(z) v^3 A(v^4)$ is a finite linear combination of harmonic coset theta series of the positive-definite even lattice $K = 4L \oplus \langle 2 \rangle$ (rank 6, level 192, $\det K = 2^{22}\cdot 3$) with degree-3 harmonic polynomial $H_x(w)$, hence holomorphic on $\mathbb{H}$ and at all cusps of $\Gamma_0(192)$ of weight $6/2 + 3 = 6$. Under $\gamma = \begin{pmatrix} a & b \\ c & d \end{pmatrix} \in \Gamma_0(192)$, Scheithauer Prop. 4.5 gives quadratic character $\chi_K(d) = \left(\frac{(-1)^3 \det K}{d}\right) = \left(\frac{-3}{d}\right)$ times the sign $\left(\frac{-1}{d}\right)$ from $\theta_{K, d\gamma, H_x} = \theta_{K, \pm\gamma, H_x} = (\pm 1)^3 \theta_{K, \gamma, H_x}$ (since $d$ is odd and $H_x$ has odd degree 3), yielding total character $\left(\frac{3}{d}\right)$.

For $\mathcal{G}(z) = g(z)\theta_{A_2}(8z)$ with $g(z) = \eta(2z)^5\eta(8z)^9/(\eta(z)^2\eta(4z)^2)$: Ono Thm 1.64–1.65 (`level1_modular_global.json`) certifies that $g(z)$ is a holomorphic cusp form of weight 5 on $\Gamma_0(192)$ with character $\left(\frac{(-1)^5 \cdot 2^{28}}{d}\right) = \left(\frac{-1}{d}\right)$ and minimum cusp-order numerator $9/8 > 0$ across all 14 divisors $c \mid 192$; $\theta_{A_2}(8z)$ is a holomorphic lattice theta series of weight 1 on $\Gamma_0(24) \supseteq \Gamma_0(192)$ with character $\left(\frac{-3}{d}\right)$. Thus $\mathcal{A}(z) - \mathcal{G}(z) \in M_6(\Gamma_0(192), (3/\cdot))$ has valence bound $6\cdot 384 / 12 = 192$ and vanishes through $v^{326}$ ($3 + 4\cdot 81 = 327 > 192$), proving $\mathcal{A} \equiv \mathcal{G}$ identically.
