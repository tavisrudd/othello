# C1394 Round-2 Revision Log (Response to `coldread2-astra.md`)

Date: 2026-12-07
Target manuscript: `notes/C1394/prelim/c1394-clean-cofinite.tex`
Verification bundle: `notes/C1394/bundle/` (`c1394_checks.py`, `c1394_checks.json`, `replay.sh`, `SHA256SUMS`)

## Primary sources inspected directly (rendered PDF pages)

- **Buhler--Schoen--Top (1997)** (`10.1515/CRLL.1997.492.93`, SHA-256 `7c507e928c427a9466d4923845c676cddec08de19f10f408ed6f7dc303cd21d8`): read rendered pages 96--100, 101--104 (Lemma 2.2, Example 2.3, Lemma 2.4, Prop. 3.1), 105--108 (Section 4, (4.1)--(4.6), Thm. 4.8), and 109--114 (Section 5, (5.5), Section 6).
- **Schoen (2000)** (`10.4310/AJM.2000.v4.n4.a15`, SHA-256 `bb30f877742d799abf55d016b32dcb5faf89cb01fcd984c9abab76e3dff82f45`): read rendered pages 987--996 (full text; equations (1.1)--(1.5), Prop. 3.1).
- **Shnidman--Sweeting (2026)** (`arXiv:2612.00336`): verified Theorem 13.2 hypotheses (local valuation conditions + full $2$-adic image $\rho_{E,2}(G_\Q)=\Gamma(2)$).
- **Cadoret (2017 preprint)** (`10.1090/conm/767/15406`, SHA-256 `6d772d8d4bef171dcb51510f058310b883f1a50f26a0f7794252032afa0e1af9`): verified 2017 preprint numbering for Fact 2.5.2.1 and Thm. 2.6.1.2.

## Item-by-item disposition

1. **Major item — Standalone Seed Comparison Lemma (`lem:seed-comparison`)**:
   - Separated the cycle and projector comparison from `lem:global-cycles` into standalone **Lemma~\ref{lem:seed-comparison}**.
   - Verified directly against BST (5.5) that the quotient morphism used in BST's Section 5 intersection computations (underlying BST Table 9.2 and Schoen Prop. 3.1) is $p([x:y:z]) = [y^2 z : y(2x^2 + ay^2 + az^2) : z^3]$ and $\varrho^{\mathrm{BST}}_t = (p, p\circ\sigma, p\circ\sigma^2)$. Noted neutrally in the proof that BST (4.3)--(4.4) interchanges the coordinate labels $v,w$ and Schoen (1.4) has a misprint in its first coordinate.
   - Proved explicitly that with the involution $\delta([x:y:z])=[y:x:z]\in\Aut(C_t)$, we have $\pi_t = p\circ\delta$ and $\delta\circ\sigma = \sigma^2\circ\delta$, so $\varrho_t = \sigma_{23}\circ\varrho^{\mathrm{BST}}_t\circ\delta$ where $\sigma_{23}$ swaps the second and third elliptic factors.
   - Established the exact pushforward-cycle multiplicity: since $\delta$ is an automorphism of $C_t$, $\delta_*[C_t] = [C_t]$ with multiplicity $+1$, so $(\varrho_t)_*[C_t] = (\sigma_{23})_*(\varrho^{\mathrm{BST}}_t)_*[C_t]$ and $\Xi_t = (\sigma_{23})_*\Xi^{\mathrm{BST}}_t$ in the cycle group.
   - Proved explicitly that on $H^3(E^3_{\bar s}, \Z_{17}(2))$, our order-$48$ projector $P$ and the BST/Schoen idempotent $P^{\mathrm{Sch}} = \tfrac13 T\circ Q$ (BST Example 2.3; Schoen §3) induce the **exact same** endomorphism (scalar $+1$): both $\tfrac18\sum_\epsilon \epsilon_1\epsilon_2\epsilon_3\epsilon_*$ and $Q_*$ project onto $H^1(E)^{\otimes 3}(2)$, and on $H^1(E)^{\otimes 3}$ (where $\Lambda^3 H^1(E) = 0$ since $\operatorname{rank} H^1 = 2$) both $\tfrac13(\mathrm{Id}+\tau_*+\tau_*^2)$ and $\tfrac16\sum_{\pi\in S_3}\mathrm{sgn}(\pi)\pi_*$ act as the identity on $\Sym^3 H^1(E)\otimes\mathrm{sgn}$ and vanish on the $2$-dimensional irreducible summands.
   - Proved $P_*\circ(\sigma_{23})_* = -P_*$, yielding $P_*\AJ_{17}(\Xi_{49}) = -P^{\mathrm{Sch}}_*\AJ_{17}(\Xi^{\mathrm{BST}}_{47}) \ne 0$ in $H^1(G_\Q, V_{47})$.
   - Added exact SymPy checks to `c1394_checks.py` for $p$, $\delta$, $\pi_t = p\circ\delta$, $\delta\circ\sigma = \sigma^2\circ\delta$, $\varrho_t = \sigma_{23}\circ\varrho^{\mathrm{BST}}_t\circ\delta$, BST (5.5) formula match, and the $8\times 8$ matrix equalities $P_* = P^{\mathrm{Sch}}_*$ and $P_*\circ(\sigma_{23})_* = -P_*$ on $H^1(E)^{\otimes 3}$.

2. **§2 — Arithmetic base for $17$-adic sheaf and specialisation**:
   - Kept smooth properness of the seven families over $B_{\Z[1/6]}$ in `lem:cover-connected` and restricted the lisse $17$-adic sheaf $T$ and étale specialisation formalism to $B_{\Z[1/102]}$ (excluding residue characteristic $17$ as well as $2, 3$) in `lem:cover-connected`, `lem:seed-comparison`, `lem:global-cycles`, and `lem:permutation-return`.

3. **§3 — Legendre monodromy Lie algebra, Cadoret preprint version, $\Phi_d$ conjugates, CM finiteness reference**:
   - In `lem:specialization`, bridged Legendre monodromy to $\Lie(\overline\Pi_V) \cong \mathfrak{sl}_2(\Q_{17})$ via the topological monodromy $\Gamma(2) \subset \SL_2(\Z)$, its $17$-adic closure $\SL_2(\Z_{17})$, openness under passage to $B \to U_t^\circ \subset U_t$, and pushforward along $\Sym^3$.
   - Specified the 2017 preprint version of Cadoret at first use in `lem:specialization`.
   - In the definition of $\Phi_d$, explicitly took all geometric conjugates in $\Qbar$ of $J(s(P)^2)$ for closed points $P \in S_{\mathrm{exc}}$.
   - Added verified citations for bounded-degree CM finiteness and the ring-class number bound: Heilbronn (1934), Cox (1989, Thm. 7.24), and Silverman (1994, Ch. II).

4. **§4 — Affine Galois group inclusion in `lem:chebotarev`**:
   - Replaced the unjustified equality $\Gal(L_{17}/M'_m) = \Psi_m(G_{M'_\infty})$ with $\Gal(L_{17}/M'_m) = \Psi_m(G_{M'_m}) \subseteq (T/17^m \oplus T/17^m)\times\{I\}$ (finite $17$-group) and the inclusion $\Gal(L_{17}/M'_m) \supseteq \Psi_m(G_{M'_\infty}) = (N \bmod 17^m) \supseteq 17^c(T/17^m \oplus T/17^m)$.

5. **§5 — Finite-field branch-point ratio, $L'$ wording, common reduced fibre (`lem:permutation-return`)**:
   - Replaced the overly strong "unique Legendre model" claim with the unique normalised branch-point ratio $\lambda \in \F_p \setminus \{0,1\}$ (from $(T_0, T_1, O) \mapsto (0, 1, \infty)$ under $E \to \Pone$) determining $r = 1 - \lambda$.
   - Replaced "stabilises $L'$ identically" with "preserves $L'$ exactly".
   - Stated explicitly that $P_0 \bmod \mathfrak P_0$ and $P_{N-1} \bmod \mathfrak P_N$ give the same reduced point $\bar P_0 \in B_{\Z[1/102]}(\F_{p_0})$ and that the two localisations in \eqref{eq:return-loc} are identified through the common reduced fibre $T_{\bar P_0}/17^m$.

6. **§6 — Finite-extension descent over $\Qbar$ and transport of $17^r$-scalar bound**:
   - Stated explicitly for both $q = 1$ ($\kappa_1 \ne 0$) and $q \ge 2$ ($\kappa_N = \epsilon\kappa'_N$) that a relation in $\Griff^1(E'^3_{t_0,\Qbar})\otimes\Q$ is witnessed over a finite extension $M/L_0$ (resp. $M/L_N$), vanishes under $P_*\AJ_{17}\otimes\Q_{17}$ in $H^1(M, V_{t_0})$, and descends to $H^1(L_0, V_{t_0})$ (resp. $H^1(L_N, V_{t_0})$) by corestriction injectivity.
   - Distinguished $T_{t_0}, V_{t_0}$ from $T_{t_{N-1}}, V_{t_{N-1}}$ explicitly and transported the $17^r$-scalar bound from $E'_{t_0}$ to $E'_{t_{N-1}}$ via the $G_{L_N}$-equivariant integral $17$-adic isomorphism $T_{t_0} \xrightarrow{\sim} T_{t_{N-1}}$ induced by the $2^{N-1}$-isogeny $\phi_{N-1}$.

7. **§1 & §5 (Imports/Computations) & Bundle**:
   - In the abstract and introduction, distinguished Shnidman--Sweeting's local valuation conditions and full $2$-adic image hypothesis $\rho_{E,2}(G_\Q)=\Gamma(2)$ from residual $\SL_2$-image hypotheses.
   - In `sec:imports` and `c1394_checks.py`/`c1394_checks.json`, separated what symbolic checks verify (algebraic identities) from geometric conclusions (basepoint-freeness, smoothness, isogeny degree, pushforward-cycle multiplicity), and renamed `eta_t_2isogeny_ok` to `eta_t_target_equation_ok`.

## Validation

- `UV_OFFLINE=1 bash notes/C1394/bundle/replay.sh`: **OK** (all 3 SHA-256 checksums match; regenerated JSON matches `c1394_checks.json` byte for byte).
- `pdflatex` clean double pass on `notes/C1394/prelim/c1394-clean-cofinite.tex`: **0 errors, 0 warnings, 0 undefined references, 0 overfull hboxes**.
- AI assistance disclosure diff against `papers/sym5-griffiths-density/sym5_griffiths_density.tex`: **zero diff**.
