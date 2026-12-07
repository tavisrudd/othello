# C1394: Clean Cofinite Theorem for $\mathrm{Griff}^1(E^3_{\overline{\mathbf Q}})\otimes\mathbf Q$ (Removing Condition (W))

**Date:** 2026-12-07  
**Lane:** `cubic-threefolds`  
**Card:** C1394  
**Outcome:** **PROVED** — complete, gap-free proof of the clean cofinite theorem for all algebraic $j \in \overline{\mathbf Q}$ of bounded degree $d \ge 1$ (in particular all but finitely many rational $j \in \mathbf Q$), removing both the local sign condition (W) of C1393 and the mod-17 image hypothesis ($\mathrm{SL}_2(\mathbf F_{17}) \subset \bar\rho_{17}$).

---

## 1. Main Theorem

**Theorem (Clean Cofinite Theorem).**
*For every integer $d \ge 1$, there exists a finite set $\Phi_d \subset \overline{\mathbf Q}$ such that for every elliptic curve $E$ over $\overline{\mathbf Q}$ with $[\mathbf Q(j(E)) : \mathbf Q] \le d$ and $j(E) \notin \Phi_d$,*
$$\dim_{\mathbf Q} \mathrm{Griff}^1(E^3_{\overline{\mathbf Q}}) \otimes \mathbf Q = \infty.$$
*In particular, $\dim_{\mathbf Q} \mathrm{Griff}^1(E^3_{\overline{\mathbf Q}}) \otimes \mathbf Q = \infty$ for all but finitely many rational $j$-invariants $j \in \mathbf Q$.*

**Status.** Conditional only on the imported results below (a strict subset of C1393's imports plus Heilbronn's finiteness of CM $j$-invariants of bounded degree for $d > 1$; for $d = 1$ there are 13 rational CM $j$-invariants). The sets $\Phi_d$ are ineffective (via Cadoret's specialization theorem).

---

## 2. Conceptual Comparison with C1393 and Astra's Proposals

1. **Why (W) is completely unnecessary.**
   In C1393, condition (W) at a prime $\mathfrak p'$ had two roles: (i) periodicity of $t_0 \bmod \mathfrak p'$ in $\Gamma_{p'}$, and (ii) the non-square norm condition on $D(t_0) = (4-t_0)(4-3t_0)$ used in Step 5 (Nori's twist lemma) to separate $\kappa_N$ from earlier classes.
   However, periodicity at the Chebotarev prime $\mathfrak P_0$ is already **automatic** for every non-CM curve (by Serre's open image theorem, $\rho_{2^\infty}(G_{L_0}) \supseteq \Gamma(2^k)$ contains the admissible matrix $g_* = \mathrm{diag}(1, 1+2^k)$). Thus (W) was only ever needed for the quadratic-character separation in Step 5.

2. **Character-free sibling comparison (Astra Section 1B & Section 3, simplified).**
   - On the sibling-comparison cover $B \to U_s$ defined by $\alpha^2 = 4-u$ and $\beta^2 = 4-u'$ (where $t = s^2$, $u = f(s) = 4s/(s+1)^2$, $u' = f(-s) = u/(u-1)$), the two transported Abel-Jacobi classes $b_1, b_2 \in H^1(B, T)$ ($T = \mathrm{Sym}^3 T_{17} E'_t(-1)$) lie in **distinct eigenspaces** of $\mathrm{Gal}(B/U_s) = \langle \tau_1, \tau_2 \rangle \cong (\mathbf Z/2\mathbf Z)^2$:
     $$\tau_1^*(b_1) = -b_1, \quad \tau_1^*(b_2) = +b_2; \qquad \tau_2^*(b_1) = +b_1, \quad \tau_2^*(b_2) = -b_2.$$
   - Because $b_1 \ne 0$ and $b_2 \ne 0$ in $H^1(B, T \otimes \mathbf Q_{17})$ (pulled back from $x_u$, which is non-zero at $u = 49$ by Schoen [Prop. 3.1]), this gives a 5-line proof of **generic $\mathbf Q_{17}$-linear independence** of $b_1, b_2$ on $B$, without needing large $\ell$ or residual affine monodromy!
   - **Cadoret (2.6.1.2) at the single prime $\ell = 17$** suffices (Cadoret's residual theorem (2.6.2.2) is not needed): for every $d \ge 1$, outside a finite set $S_{\mathrm{exc}} \subset |B|^{\le 48d}$, the specialized classes $b_1(P_0), b_2(P_0) \in H^1(G_{L_0}, T \otimes \mathbf Q_{17})$ remain $\mathbf Q_{17}$-linearly independent.
   - **Pro-17 pure-translation Chebotarev (eliminating $\mathrm{SL}_2(\mathbf F_{17})$ as well):** For any non-CM $j \notin \Phi_d$, Serre's open image theorem gives $\rho_{17^\infty}(G_{L_0}) \supseteq \Gamma_{17}(17^r) = I + 17^r M_2(\mathbf Z_{17})$. Passing to $L_0' = L_0(E'_{t_0}[17^r])$, the $17$-adic extension $L_{17}/L_0'$ is a $17$-group while $M_2'/L_0' = L_0'(E'_{t_0}[2^{2k+1}])/L_0'$ is a $2$-group, so $L_{17} \cap M_2' = L_0'$ automatically. The central scalar $z = (1 + 17^r)I \in \Gamma_{17}(17^r)$ acts as $1 + 17^r$ on $T$, giving $H^1(\Gamma_{17}(17^r), T \otimes \mathbf Q_{17}) = 0$ (Sah) and a uniform torsion bound $17^r \cdot H^1(L_N, T)_{\mathrm{tors}} = 0$ along the entire $2$-tower $L_N/K_0$ (since $\Gamma_{17}(17^r)$ has no $2$-power quotients). Absolute irreducibility of $T \otimes \mathbf Q_{17}$ under $\mathfrak{gl}_2(\mathbf Q_{17})$ forces the joint translation image $N \subset T \oplus T$ to be open, containing $17^c(T \oplus T)$. Setting $m = c + r + 1$, Chebotarev yields a degree-one prime $\mathfrak P_0'$ of $L_0'$ with linear part $I$ on $T/17^m$, translation $(17^c v_1, 0)$, and $2$-adic Frobenius $g_* = \mathrm{diag}(1, 1+2^k)$.
   - **Exact return and character-free amplification:** Choosing the basis $(v_0, v_1)$ of $T_2 E'_{t_0}$ so that $v_1 \bmod 4 = Q_1 = (1+s_0, s_0(s_0+1))$ ensures the $L'$-tower starts with $t_1 = f(s_0) = u_0$. At every $N$ with $m_{\mathrm{per}} \mid (N-1)$, uniqueness of the $P_1$-eigenline of $\mathrm{Frob}_{p_0}$ on $E'_{r_0}$ forces $s_{N-1} \bmod \mathfrak p_N = s_0 \bmod \mathfrak P_0$, hence $t_N \equiv u_0$ and $t'_N \equiv u'_0 \pmod{\mathfrak p_N}$. Thus $\mathfrak p_N$ splits completely in $L_N = K_N(\sqrt{4-t_N}, \sqrt{4-t'_N})$, and at the matching prime $\mathfrak P_N \mid \mathfrak p_N$ the specialization of $(b_1, b_2)$ is identical to that at $\mathfrak P_0$. For any earlier linearly independent classes $\kappa_{N_1}, \dots, \kappa_{N_{r-1}}$ (defined over a fixed finite extension $F_{N_{r-1}}/K_0$), Serre's open image theorem over $F_{N_{r-1}}$ guarantees $[K_N \cdot F_{N_{r-1}} : K_{N-1} \cdot F_{N_{r-1}}] = 2$ for all sufficiently large $N$. Choosing $\sigma \in G_{F_{N-1}}$ with $\sigma(s_{N-1}) = -s_{N-1}$ reduces any linear relation to $\kappa_N = \pm \kappa'_N$, hence $17^r(b_1(P_{N-1}) \mp b_2(P_{N-1})) = 0$ in $H^1(L_N, T)$, contradicting $17^r \loc_{\mathfrak P_N}(b_1 \bmod 17^m) = 17^{c+r} v_1 \ne 0$ and $17^r \loc_{\mathfrak P_N}(b_2 \bmod 17^m) = 0$.

3. **Status of Astra Section 4 (odd-degree programme).**
   The $3$-isogeny tower programme of Astra Section 4 is not needed for the clean cofinite theorem on $E^3$, since the $2$-isogeny tower with sibling comparison already achieves the full cofinite result for every bounded degree $d \ge 1$.

---

## 3. Exact Verification of Every Step (Audit)

- **Geometric connectedness of $B / \mathbf Q$:** $4 - u = 4(s^2+s+1)/(s+1)^2$, $4 - u' = 4(s^2-s+1)/(1-s)^2$; $\mathrm{Res}_s(s^2+s+1, s^2-s+1) = 4 \ne 0$, $\mathrm{disc} = -3 \ne 0$. Disjoint simple zeros in char $\ne 2, 3$ imply $[\overline{\mathbf Q}(s)(\alpha, \beta) : \overline{\mathbf Q}(s)] = 4$.
- **Excluded $j$-invariants of $B \to \mathbf P^1_j$:** $s \in \{0, \pm 1, \infty\}$ gives $t \in \{0, 1, \infty\}$ ($J = \infty$); $s^2 \pm s + 1 = 0$ gives $t^2 + t + 1 = 0$, where $J(t) = 2048/3$.
- **Smoothness of $C_t$:** Jacobian determinants are $-t(t-4)$ (for $x=0$) and $2(t-1)(t-4)^2$ (for $xyz \ne 0$), so $C_t$ is smooth over $\mathbf Z[1/2, t, (t(t-1)(t-4))^{-1}]$.
- **$4$-torsion point $Q_1$ and Landen equivariance:** $Q_1 = (1+s, s(s+1)) \in E'_t$ satisfies $2Q_1 = P_1 = (1,0)$, $\psi_s(Q_1) = (1,0) = P_1^{(1)}$, $\psi_s(Q_1+P_0) = (1-u, 0) = P_2^{(1)}$, $\psi_{-s}(Q_1) = (1-u', 0)$, $\psi_{-s}(Q_1+P_0) = (1,0)$. Replacing $s \mapsto -s$ swaps $\psi_s \leftrightarrow \psi_{-s}$ and $E'_u \leftrightarrow E'_{u'}$ with no twist.
- **No division-field trap (Astra Section 10):** No division field is adjoined in the independence step; $F_{N_{r-1}}$ is a fixed finite extension of $K_0$, and $L_N / K_0$ is a finite $2$-extension (whose Galois closure is a $2$-group, preserving $\Gamma_{17}(17^r)$).
- **Projector denominator on $E^3$:** The projector onto $\mathrm{Sym}^3 H^1(E) \subset H^3(E^3)$ has denominator dividing $48 = 2^4 \cdot 3$, invertible in $\mathbf Z_{17}$.

---

## 4. Computational Evidence Bundle

- **Bundle directory:** `notes/C1394/bundle/`
- **Tool choice rationale:** Native Ergodis does not support symbolic rational-function / elliptic-curve algebra over $\mathbf Q(s)$; per `AGENTS.md`, Python 3.12 with `sympy==1.13.3` via `uv` is used (matching C1393's bundle).
- **Replay command (from `/home/tavis/src/othello`):**
  ```bash
  bash notes/C1394/bundle/replay.sh
  ```
- **What the bundle certifies:**
  1. Sibling identities $u' = u/(u-1)$, $4-u = 4(s^2+s+1)/(s+1)^2$, $4-u' = 4(s^2-s+1)/(1-s)^2$, resultant $4$, discriminants $-3$, and $J(t) = 2048/3$ on $t^2+t+1=0$.
  2. Smoothness locus $t \notin \{0, 1, 4\}$ of $C_t$ in char $\ne 2$.
  3. Exact $4$-torsion verification $2Q_1 = P_1$, $Q_1 + P_0 = (1-s, -s(1-s))$, and Vélu images under $\psi_s$ and $\psi_{-s}$.
  4. Scalar action $(1+\varepsilon)^3/(1+\varepsilon)^2 = 1+\varepsilon$ on $\mathrm{Sym}^3(-1)$.
  5. Concrete periodic return example at $j = 1727 = 1728 - 1^2$ (where C1393's Corollary `cor:kummer` fails because $\sqrt{-1} \in K_0$): $p_0 = 673 \equiv 1 \pmod 4$, $r_0 = 468$, $s_0 = 567$, $u_0 = 454$, $u'_0 = 53$, $a_{673} = -14$, $\mathrm{disc} = -2496$ (a $2$-adic square), cycle $468 \to 454 \to 166 \to 242 \to 468$ of length $4$.
- **Checksums (`notes/C1394/bundle/SHA256SUMS`):**
  - `c1394_checks.py`: `2425656eb8d16a73806f66a158faa650e3a6f875b2840456327bb3946197cebe`
  - `c1394_checks.json`: `b46fa957cb56fc49c1bb44045f46085e3a86cb5f7110f9f533e17bea5fa513f3`
  - `replay.sh`: `1b6c309d5cf439f4ed0c7cc997983120e0c71025b43f01a8302c7a98c7654e4e`
- **Replay status:** Verified `C1394 replay: OK` on 2026-12-07.

---

## 5. `ej` + `tt` Closeout and Mystery Ledger

### Free upgrades executed during closeout
1. **Eliminated $\mathrm{SL}_2(\mathbf F_{17})$ / Mazur78 / Serre81 / Faltings** via the pro-$17$ open subgroup $\Gamma_{17}(17^r)$ and pure translation $((17^c v_1, 0), I)$.
2. **Upgraded from $j \in \mathbf Q$ to all bounded-degree $j \in \overline{\mathbf Q}$ ($[\mathbf Q(j):\mathbf Q] \le d$)** in the same unified proof (noting Heilbronn's finiteness of CM $j$-invariants of bounded degree).
3. **Verified a concrete $j = 1728 - v^2$ return example ($j = 1727$)** where C1393's square-class criterion fails.

### Mystery ledger
| Item | Status | Exact gap / gate / successor |
|---|---|---|
| Effectiveness of $\Phi_d$ (and whether $\Phi_1$ contains any non-CM $j$) | Open | Ineffective via Cadoret (2.6.1.2) / Mordell-Lang. Making $\Phi_1$ effective would require an effective specialization bound or explicit independence certificates. |
| CM $j$-invariants | Open | Excluded by Serre's open image theorem and irreducibility of $\mathrm{Sym}^3 V_{17} E(-1)$; requires CM-specific methods (Hecke characters). |
| Infinite $\mathrm{CH}^2(E^3_{\overline{\mathbf Q}})/\ell$ | Open | Requires Schoen's coniveau / Bloch-Esnault step and $\ell$-integral cycle normalization (out of scope for rational Griffiths group). |

### Discovery-track check
No incidental out-of-scope discoveries were made (every improvement directly served C1394's goal of removing (W)).

---

## 6. Literature Read Depths

- **Cadoret**, *Representations of étale fundamental groups and specialization of algebraic cycles*, Contemp. Math. 767, doi:10.1090/conm/767/15406 (2017 preprint): `partial` — read §§2.4–2.8, §4.4, §5.2.4 from cache `10.1090/conm/767/15406` (`sha256: 6d772d8d4bef171dcb51510f058310b883f1a50f26a0f7794252032afa0e1af9`). Theorem (2.6.1.2) is the exact statement used.
- **C1393 imports** (Schoen 2000, BST 1997, SS-families, SS-semistable, Nori 1989, Beauville 1986, Zhang 2010, Serre McGill/1972): inherited from `notes/C1393/prelim/c1393-prelim.tex` (unchanged).
