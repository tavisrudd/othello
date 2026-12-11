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

---

## 4. Signed $S_6$ & $A_5$-Fixed-Line Theorem inside the 10-Variable Segre Chart

Replacing the base phase $D_\triangle$ (stabilizer order 36) by the pentagon adjacency matrix $D_5 = \{(0,1),(0,4),(1,2),(2,3),(3,4)\}$ leaves all 6 shell-0 signs unchanged ($\varepsilon_{D_5}(u_j) = \varepsilon_{D_\triangle}(u_j)$ for $j=0,\dots,5$), hence preserves the Segre cubic $F_0 = F_{\text{Segre}}$ and the $5\times 5$ phase-lift Jacobian $|\det J_{5\times 5}| = 2^{15}$ identically, while enlarging the exact stabilizer to the full icosahedral group $A_5 \subset S_6$.

**Theorem 3 (Intrinsic recovery of the $X_0(3)$ pencil from $A_5$-symmetry inside $\operatorname{Def}(Y_0)$).**
*Certified by `a5_fricke_overlap_theorems.py` (`theorem_a_a5_fixed_line`):*
1. *Signed $S_6$ and $A_5$ actions:* Under the signed node-smoothing action $(M \cdot c)_k = \operatorname{sgn}(M v_k)\, c_{\pi(k)}$ of $S_6 = \operatorname{Aut}(Y_0) \subset \mathrm{GL}_5(\mathbb{Z})$ on $\operatorname{Def}(Y_0) \cong \mathbb{C}^{10}$,
   $$\dim \operatorname{Def}(Y_0)^{S_6} = 0, \qquad \dim \operatorname{Def}(Y_0)^{A_5} = 1,$$
   where $A_5 = \operatorname{Stab}_{S_6}(D_5 \bmod 2)$ has order 60, acts transitively on all 6 signed shell-0 linear forms $U_6$ (outer $A_5 \cong \mathrm{PSL}_2(\mathbb{F}_5) \subset S_6$), has $\det(M) = +1$, preserves $Q_{R_{10}} = \sum_{k=1}^{10} v_k v_k^T$ and $a = b = \mathbf{1}_5$, and preserves the exact theta phase $\varepsilon_{D_5}(w M) = +\varepsilon_{D_5}(w)$ for all odd $w \in \mathbb{Z}^5$. The unique $A_5$-fixed tangent line in $\operatorname{Def}(Y_0)$ is spanned by
   $$c = (-1,-1,-1,-1,-1,+1,+1,+1,+1,+1).$$
2. *All-orders vanishing of gradient and transverse phase lift:* On the period and gradient representations,
   $$\dim (\mathbb{C}^5)^{A_5} = 0, \qquad \dim (\operatorname{Sym}^2 \mathbb{C}^5)^{A_5} = 1 \quad (\text{spanned uniquely by } Q_{R_{10}}).$$
   In particular, the 5-dimensional complementary phase space $W_{\text{comp}} \subset \operatorname{Sym}^2(\mathbb{C}^5)$ has $(W_{\text{comp}})^{A_5} = 0$. Therefore, along the equal-smoothing $A_5$-fixed line $s_1 = \dots = s_{10} = s$ ($\Omega_{R_{10}}(\sigma) = \sigma Q_{R_{10}} + \frac{1}{2} D_5$), the theta gradient $\nabla_z \vartheta_{\mathbf{1},\mathbf{1}}(0, \Omega_{R_{10}}(\sigma))$ vanishes identically to all orders with **zero phase lift** $P_{\text{lift}}(s) \equiv 0$.
3. *Identification with the $X_0(3)$ modular pencil:* On the $D_5$ chart, the first-order node-smoothing diagonal is $\widetilde{M}_{D_5} = 24 \operatorname{diag}(-1,-1,-1,-1,-1,+1,+1,+1,+1,+1)$, so the equal-smoothing line $s_1 = \dots = s_{10} = s$ has first-order smoothing vector proportional to $c$. Moreover $\dim (\operatorname{Sym}^3 (\mathbb{C}^5)^*)^{A_5} = 2$ (spanned by $F_{R_{10},0} = F_{\text{Segre}}$ and $F_{R_{10},1}$), so the unique $A_5$-fixed analytic germ inside the 10-variable Segre chart is locally biholomorphic to the $h = \infty$ cusp germ of the $X_0(3)$ modular pencil (C1422).
4. *Clebsch sheet involution ($N_{S_6}(A_5) \setminus A_5 = \mathrm{PGL}_2(\mathbb{F}_5) \setminus \mathrm{PSL}_2(\mathbb{F}_5)$):* The 60 odd elements of the normalizer $N_{S_6}(A_5) \cong \mathrm{PGL}_2(\mathbb{F}_5)$ ($\det = -1$) satisfy $M D_5 M^T - D_5 \equiv Q_{R_{10}} \pmod 2$, send $c \mapsto -c$ (reversing all 10 smoothing signs together), send $F_{R_{10},1} \mapsto -F_{R_{10},1}$, and act on the equal-smoothing line by $\sigma \mapsto \sigma + \frac{1}{2}$ ($s \mapsto -s$, multiplying $\varepsilon_{D_5}(w)$ by $(-1)^{\text{shell}(w)}$). This is the exact $R_{10}$ realization of the `clebsch-passages` sheet flip $(C, Z) \mapsto (-C, -Z)$ ($t \mapsto -t$ in $s + t\,c$) and explains both the parity of $\widetilde{A}(s)$ (even) / $\widetilde{B}(s)$ (odd) and why the $A_5$-breaking phase $D_\triangle$ produced a node-dependent $(7+, 3-)$ sign pattern while $D_5$ matches $c$ up to the single global sheet sign. $\square$

---

## 5. Explicit Marked Fricke $\mathrm{Sp}_{10}(\mathbb{Z})$ Duality & All-Orders Proof of All 4 Eta–Theta Identities

**Theorem 4 (Marked Fricke involution unifying both cusps of $X_0(3)$).**
*Let $Q_{A_5^*} = I_5 + J_5$, $Q_{R_{10}} = \sum_{k=1}^{10} v_k v_k^T$, and $D_5$ be the pentagon adjacency matrix. Define*
$$\gamma_{W_3} := \begin{pmatrix} I_5 & -D_5 \\ 2 D_5^{-1} & -I_5 \end{pmatrix}.$$
*Then (certified by `a5_fricke_overlap_theorems.py`, `theorem_b_fricke_duality`):*
1. $\gamma_{W_3} \in \mathrm{Sp}_{10}(\mathbb{Z})$ has all entries in $\{-1, 0, +1\}$, satisfies $\gamma_{W_3}^2 = -I_{10}$, preserves the odd theta characteristic $a = b = \mathbf{1}_5 \pmod 2$, and satisfies the exact identity
   $$\gamma_{W_3} \cdot \left(\tau Q_{A_5^*} + \frac{1}{2} D_5\right) = \left(-\frac{1}{12\tau}\right) Q_{R_{10}} + \frac{1}{2} D_5 \qquad (\forall \tau \in \mathbb{H}),$$
   arising from the single lattice identity $D_5 Q_{A_5^*}^{-1} D_5 = \frac{1}{3} Q_{R_{10}}$.
2. Let $M_1 := \tau^{-1}(C \Omega_{A_5^*}(\tau) + D)^T = 2 Q_{A_5^*} D_5^{-1}$ ($\det M_1 = 96$). Pulling back the $A_5^*$ cubic basis $(F_1, F_2)$ of `theta.py` by $y \mapsto M_1 y$ satisfies the exact polynomial identities
   $$F_1(M_1 y) = \frac{1}{3} F_{R_{10},1}(y), \qquad F_2(M_1 y) = -F_{R_{10},0}(y).$$
3. Since $\vartheta_{\mathbf{1},\mathbf{1}}(0, \Omega) = 0$ and $\nabla_z \vartheta_{\mathbf{1},\mathbf{1}}(0, \Omega) = 0$ identically along both families, Igusa's theta transformation law gives
   $$\Theta_{3, R_{10}}\!\left(y;\, \Omega_{R_{10}}\!\left(-\frac{1}{12\tau}\right)\right) = \det\!\big(-i(C \Omega_{A_5^*}(\tau) + D)\big)^{1/2} (-i\tau)^3\, \Theta_{3, A_5^*}\!\left(M_1 y;\, \Omega_{A_5^*}(\tau)\right).$$
   Combining $\det(M_1)^{1/2} = 4\sqrt{6}$, Level 1's proved identities $f_A(\tau) = \eta(2\tau)^9 \theta_{A_2}(2\tau)$ and $f_B(\tau) = -9\eta(2\tau)^3\eta(6\tau)^6\theta_{A_2}(2\tau)$, and the classical Fricke laws $\eta(-1/(6\tau)) = \sqrt{-6i\tau}\,\eta(6\tau)$, $\eta(-1/(2\tau)) = \sqrt{-2i\tau}\,\eta(2\tau)$, $\theta_{A_2}(-1/(6\tau)) = (-2\sqrt{3}i\tau)\theta_{A_2}(2\tau)$ yields, with exact scalar constant $1$,
   $$s^{5/4}\widetilde{A}(s) = \eta(2\sigma)^6\eta(6\sigma)^3\theta_{A_2}(2\sigma), \qquad s^{5/4}\widetilde{B}(s) = \eta(6\sigma)^9\theta_{A_2}(2\sigma) \qquad (\sigma = -1/(12\tau))$$
   **to all orders**, completing the unconditional all-orders proof of the entire 4-term geometric progression $\eta(2\tau)^{9-3k}\eta(6\tau)^{3k}\theta_{A_2}(2\tau)$ ($k=0,1,2,3$). $\square$

---

## 6. Explicit 6-Ray Face Overlap Transition Formula ($R_{10}$ Chart $\leftrightarrow$ $A_5^*$ Chart)

**Theorem 5 (Closed-form overlap transition along the 6-ray face).**
*Consider the 6-ray face $F_6 = \{v_1, v_2, v_3, v_4, v_6, v_9\}$ (1-based numbering) with primitive relation $(-1,1,-1,1,-1,1)$ and complementary smoothed rays $S_4 = \{v_5, v_7, v_8, v_{10}\}$. Certified by `a5_fricke_overlap_theorems.py` (`theorem_c_six_ray_overlap`):*
1. The unimodular basis change $F_{\text{mat}} \in \mathrm{GL}_5(\mathbb{Z})$ ($\det = -1$) with rows $(-v_1, v_2, -v_3, v_4, -v_6)$ preserves $a = \mathbf{1}_5$ and transforms $\sum_{k \in F_6} v_k v_k^T$ identically to $Q_{A_5^*} = I_5 + J_5$.
2. On the 6-nodal boundary stratum $\{s_k = 0 : k \in F_6\}$, every odd vector $w \in (2\mathbb{Z}+1)^5$ outside the 10 $A_5^*$ shell-0 pairs has $|v_k \cdot w| \ge 3$ for at least one $k \in F_6$, so the entire infinite $R_{10}$ theta series **truncates identically to the 10 $A_5^*$ shell-0 terms**: 6 Segre pairs (with $|v_r \cdot w| = 1$ for all $r \in S_4$) and 4 uniquely paired smoothed terms (each $r \in S_4$ hits $|v_r \cdot w^{(r)}| = 3$ on exactly one pair and $1$ on all other 9).
3. Consequently, on $\{s_k = 0 : k \in F_6\}$, the lifted cubic $F_s$ coincides identically with the 6-nodal $A_5^*$ cubic $F_W$ with 10 weights
   $$W_j = \varepsilon_{D_5}(w^{(j)}) e^{\frac{1}{16} (w^{(j)})^T P(\alpha(s)) w^{(j)}} \quad (j \in \text{Segre}_6), \qquad W_r = \varepsilon_{D_5}(w^{(r)})\, s_r\, e^{\frac{1}{16} (w^{(r)})^T P(\alpha(s)) w^{(r)}} \quad (r \in S_4),$$
   where $\alpha(s_5, s_7, s_8, s_{10})$ is uniquely determined by the 5 linear gradient equations $\sum_{m=1}^{10} W_m w^{(m)} = 0$. Since the 6 Segre vectors have rank 5, the affine projection $(s_5, s_7, s_8, s_{10}) \mapsto (W_5/W_1, W_7/W_1, W_8/W_1, W_{10}/W_1)$ onto the 4-dimensional projective moduli space $\mathbb{P}(\ker G) \cong \mathbb{P}^4$ of 6-nodal cubics has first-order Jacobian $\operatorname{diag}(-1,+1,+1,+1)$ at $s = 0$, giving an explicit all-orders local biholomorphism gluing the 10-node $R_{10}$ chart to the 6-node $A_5^*$ chart. $\square$

---

## 7. Portfolio Bridges: `cubic-gluing-resolvent` and `blown-up-theta-lattice`

Certified by `portfolio_bridges_resolvent_theta_lattice.py`:

**Theorem 6 ($\mathbb{F}_4$-packet identification for $\gamma_{W_3}$ and faithful Segre Picard–Lefschetz monodromy on the $(\mathbb{Z}/2)^{10}$ Lefschetz saturation quotient).**
1. *`cubic-gluing-resolvent` bridge:* Modulo 2, $\gamma_{W_3} = \bigl(\begin{smallmatrix} I_5 & D_5 \\ J_5 & I_5 \end{smallmatrix}\bigr)$ commutes with all 60 elements of $A_5 \subset \mathrm{Sp}_{10}(\mathbb{F}_2)$ and fixes the unique $A_5$-invariant 2-torsion point $e_0 = (0, \mathbf{1}_5) \in A[2]$. On the 8-dimensional symplectic quotient $W_8 = e_0^\perp / \mathbb{F}_2 e_0 \cong W_4 \otimes_{\mathbb{F}_2} E[2]$, the three $A_5$-invariant symmetric matrices $Q_{A_5^*} \bmod 2 = K_5$, $D_5 \bmod 2$, and $Q_{R_{10}} \bmod 2 = \overline{D}_5$ are invertible maps $(\mathbb{F}_2^5/\mathbb{F}_2\mathbf{1}_5) \to W_4$ generating $\operatorname{End}_{A_5}(W_4) \cong \mathbb{F}_4 = \{0, 1, \omega, \omega^2\}$ via $\phi := K_5^{-1} D_5$ ($\phi^2 + \phi + I_4 = 0$):
   $$Q_{A_5^*} \bmod 2 \longleftrightarrow 1, \qquad D_5 \bmod 2 \longleftrightarrow \omega, \qquad Q_{R_{10}} \bmod 2 \longleftrightarrow \omega^2 = \omega + 1,$$
   so the cusp monodromies and Fricke involution act on $W_8$ as unipotents $\bigl(\begin{smallmatrix} 1 & 1 \\ 0 & 1 \end{smallmatrix}\bigr), \bigl(\begin{smallmatrix} 1 & \omega \\ 0 & 1 \end{smallmatrix}\bigr), \bigl(\begin{smallmatrix} 1 & \omega^2 \\ 0 & 1 \end{smallmatrix}\bigr)$ satisfying $T_{A_5^*} \cdot \gamma_{W_3} \cdot T_{R_{10}} = I_8$.
2. *`blown-up-theta-lattice` bridge:* By symplectic naturality of $\tau: \Lambda/2\Lambda \xrightarrow{\sim} \operatorname{Sat}(\operatorname{im} L_3)/\operatorname{im} L_3 \cong (\mathbb{Z}/2)^{10}$ (`blown-up-theta-lattice` Theorem 3.1), the $k$-th Segre node loop $s_k \mapsto e^{2\pi i} s_k$ ($\sigma_k \mapsto \sigma_k + 1$) acts on the $(\mathbb{Z}/2)^{10}$ saturation quotient as the rank-1 symplectic transvection $T_k = \bigl(\begin{smallmatrix} I_5 & v_k v_k^T \\ 0 & I_5 \end{smallmatrix}\bigr) \bmod 2$. Because $\{v_k v_k^T \bmod 2 : k = 1, \dots, 10\}$ has **full $\mathbb{F}_2$-rank 10** in $\operatorname{Sym}^2(\mathbb{F}_2^5)$, the local Picard–Lefschetz monodromy group $\Gamma_{R_{10}} = \langle T_1, \dots, T_{10} \rangle$ injects modulo 2 as an elementary abelian 2-group of order **$2^{10} = 1024$** (splitting as $2^6 \times 2^4$ along the 6-ray face $F_6$). Moreover, evaluating $(T_k - I_{10})$ on the single $A_5$-invariant class $e_0 = (0, \mathbf{1}_5)$ yields $(v_k \bmod 2, 0)$ — **10 distinct odd-weight vectors** in the 5-dimensional Lagrangian vanishing subspace $L_{\text{van}} = \mathbb{F}_2^5 \oplus \{0\} \subset (\mathbb{Z}/2)^{10}$. Thus the $(\mathbb{Z}/2)^{10}$ Lefschetz saturation quotient faithfully remembers all 10 individual Segre node degenerations. $\square$
