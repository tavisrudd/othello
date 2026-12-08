# Cold Referee Report 3 — `conference-noise-metastability` (C1395)

- **Date:** 2026-12-08
- **Target:** `papers/conference-noise-metastability/main.tex` (revision `d9f31651a`, including new Section 8 `thm:poincare` + `thm:markov` and repaired Appendix A)
- **Isolation:** Fresh subagent (`research`, conversation `b7ffef11-caf1-4eb7-a7fd-b56386b40e2f`) given ONLY `main.tex` and `verification/EVIDENCE.md`.

## Verdict
- **Editorial recommendation:** **Minor Revision.**
- **No fatal mathematical errors found anywhere in the 16-page manuscript.**
- **Appendix A (`thm:six-census`):** Verified completely (including $(2,2)$ boundary, properness, 2D invariant torus, sum-of-squares identity, boundary traps, and both minimum coordinates).
- **Section 8 (`thm:poincare`, `thm:markov`):** Architecture and all scaling exponents verified; 4 localized technical completions requested:
  1. **M1 (Theorem 8.2):** Define $\bar f_e(r)$ explicitly, state maximum-principle $L^\infty$ bound $\|f_{\varepsilon,\delta}\|_\infty \le \|g\|_\infty/\lambda$, and prove $\lim_{\varepsilon\downarrow 0} \bar f_e(\delta) = F_e(\delta)$ using $[\delta/2, L-\delta/2]$, $s=\delta+O(\varepsilon R^2/\delta)$ on $\{|\hat Y|<R\}$, trace compactness, and Gaussian tail.
  2. **M2 (Theorem 8.2):** Prove $|\bar f_e(r_0) - a_i^{\varepsilon,\delta}| \to 0$ via the overlap-collar average $m_{e,0}$ on $[r_0, 2r_0]$ and 1D Cauchy–Schwarz ($O(\varepsilon)$).
  3. **M3 (Theorem 8.2):** Replace bare varying-Hilbert-space Trotter–Kato citation with the self-contained Stone–Weierstrass + Spectral Theorem semigroup proof and induction to finite-dimensional distributions.
  4. **M4 (Theorem 8.1, Step 2):** Spell out the off-horn Muckenhoupt derivative check ($\partial_r U_{\rm eff}/\varepsilon \ge 2(d+2)/r$ for large $R_0$) and collar anchoring $\int_{r_0}^\delta w_\omega \le C \int_{r_0}^{2r_0} w_\omega$.
- **Minor comments (6):** Intrinsic $\operatorname{Hess}_{S^{d-1}}$ + $\operatorname{Ric}_{S^{d-1}}=(d-2)g_{S^{d-1}}>0$ in Theorem 8.1; clarify $\tilde\phi_\eta$ and $|Y|\ge R$ tail in Theorem 8.2; remark on general-$d>2$ extension of Theorem 8.2; forward pointer in Section 6; $\ell^\top dF(p)=0$ phrase in Appendix A.
