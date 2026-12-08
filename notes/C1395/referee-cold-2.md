# Cold Referee Report 2 — `conference-noise-metastability` (C1395)

- **Date:** 2026-12-08
- **Target:** `papers/conference-noise-metastability/main.tex` (revision `4fa9a3f82`, prior to Section 8 local Poincaré / Markov addition)
- **Isolation:** Fresh subagent (`research`, conversation `1b74b899-74af-4ba3-92d7-cd7598ce949a`) given ONLY `main.tex` and `verification/EVIDENCE.md`.

## Verdict
- **Editorial recommendation:** **Minor Revision.**
- **Sections 1–7 (including repaired Theorem 7.1):** Verified line-by-line; mathematically sound and complete.
- **Major findings (all 3 in newly added Appendix A):**
  1. **M1 (line 346 — typo in second minimum coordinates):** `(0,4,6,-2,0,2)*pi/6` has nonzero apex torque $\sqrt3/2$; actual second minimum is `(0,4,8,-2,0,2)*pi/6` (i.e. `(-1,3,7,-3,-1,1)*pi/6` shifted by `+1`).
  2. **M2 (line 346 — incomplete proof of 2D invariant subspace descending connections):** Specify the exact 2D invariant subspace and prove why the descending branches converge to those two specific minima.
  3. **M3 (line 338 — properness wording):** State explicitly that each of the 30 boundary points is *isolated in the full projective scheme* (not merely in the boundary), so no positive-dimensional irreducible component can meet the boundary.
- **Minor findings (7):**
  1. Add "nonempty" in Theorem 7.1 and state sequential $\delta\downarrow 0$ replacement of $g_{e,\delta,V}$ by $g_{e,V}$.
  2. Avoid $\Delta$ clash between energy barrier and Witten Laplacian ($\Delta E$ for barrier).
  3. Add $A\mathbf 1_S = \ell\mathbf 1_S$, $B\mathbf 1_T = \ell\mathbf 1_T$, $R\mathbf 1_T = 0$, $R^\top\mathbf 1_S = 0$ one-liner in Theorem 3.1 proof.
  4. Clarify $G$ ($|G|=60$) is modulo $\{\pm I_6\}$, and clarify four $G$-orbits of size 30 + $x^2+b^2=1\pmod{f(x)}$ in Appendix A.
  5. Define $G(10,2)$ as the generalized Petersen graph on first use.
  6. Add brief parenthetical in Computational verification clarifying that the $n=6$ stdlib replay covers the rational/combinatorial subset while SymPy certifies the algebraic/Jacobian claims.
  7. Reference Figure 1 in the body text.
