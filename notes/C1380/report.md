# C1380 Report — Certificate `(53, 2)` in `sym5-griffiths-density`

Date: 2026-12-17
Card: `notes/C1380/index.org` (`cubic-threefolds`)

## Summary

Added the third explicit certificate `(53, 2)` (conjugate markings $\pm\bar s \in \mathbf F_{53^2}$, $\bar s^2 = 2$) to `papers/sym5-griffiths-density/`, extending Theorem `thm:explicit` and the full verification suite to a third prime.

- **New statements and proofs:**
  - `appendix-certificate.tex`: Theorem `thm:cert53`, Proposition `prop:cert-computation-53` (and proofs), Table `tab:cert-value` row for `(53, 2)` ($N = 6$, $\ell = (1,6,2)$), and updated convention/error-control summaries.
  - `applications.tex`: Proposition `prop:certificate-53` (cycle $2 \to 23 \to 35 \to 14 \to 2$, period 4, predecessor 14, siblings $5 \pm 2\alpha$ with $\alpha^2 = 2$ and 2848 points over $\mathbf F_{53^2}$, traces $12, -12, 12, 12$, all non-squares), extended Remark `rem:coefficient-primes` ($N_{(53,2)} = 2^3 \cdot 3^4 \cdot 7^2 \cdot 13^2 \cdot 23 \cdot 53^9 \cdot 199$, allowed $\ell \in \{7, 13, 23, 199\}$), extended proof of Theorem `thm:explicit`, and updated Remark `rem:square-class`.
  - `sym5_griffiths_density.tex`, `machinery.tex`, `README.md`: Extended Theorem `thm:explicit` ($\delta_{53} = 208 \cdot 53^8 / (53^{10} - 1) = 0.07404\ldots$, union curve density $1 - (1-\delta_{23})(1-\delta_{47})(1-\delta_{53}) = 0.2908\ldots$, $j$-invariant density $4/54 = 2/27$ and union density $503/1728$, eight classes $v \equiv \pm 4, \pm 7, \pm 20, \pm 26 \pmod{53}$ for $j = 1728 - 3v^2$), abstract, introduction, proof map, Figure `fig:proof-map`, Section `sec:trust` / Table `tab:dependencies`, Section `sec:limits`, Appendix `app:evidence` / Table `tab:inventory`, and `README.md` (with verbatim AI assistance disclosure preserved).
- **Verification bundle (`verification/conjugate-53/`):**
  - Two independent implementations for every finite statement:
    - Smoothness: `smooth53.sing` (Singular) and `smooth53.py` (SymPy), both with positive and negative controls.
    - Arithmetic/cycle/siblings: `arith53.py` (Python stdlib, $\mathbf F_{53^2} = \mathbf F_{53}[\sqrt{2}]$) and `conditions.gp` (PARI/GP).
    - Fixed lines & $\mathbf F_7$ linear algebra: `conjcert.gp` (PARI/GP, 3511 / 2139 / 2253 fixed lines, 39,489 swap checks, 0 failures) + `la.py`/`solve53.py` vs. `conj.py` + `la_odd.py` (Python/NumPy), compared by `compare53.py` (`agree: true`, $N = 6$ in both, unit $1$).
    - Published fixed-line data: `fixed-lines-53-2-data.txt.gz` (7,903 lines with edge values), regenerated and compared byte-for-byte by `replay53.sh`.
  - Third independent linear-algebra check from the printed vectors in `verification/value-table/value_table.py` ($N = 6$, and $N \in \{5, 6\}$ under all eight convention variants).
  - Integrated into `verification/replay.sh`, `verification/evidence.json`, `verification/claim-map.json`, `verification/check-claims.py`, and `verification/README.md`.

## Gates & Verification

- `make manuscript` + `make release-check`: passed (exit 0; 66 mathematical statements, 19 imports, 14 evidence entries, matching ledes and verbatim AI disclosure, zero overfull hboxes, byte-identical deterministic PDF).
- `make detector-check`: passed (exit 0, 8m 26s; full byte-for-byte regeneration of `detector-23`, `cross-check-23`, `propagation-47`, `conjugate-47`, and `conjugate-53`).
- **Cold referee read (local, non-Fable):**
  - Run ID: `83da9d00-a62c-4441-9449-5bb0c66ddf5b`
  - Verified model from run record: `gemini-4-neon-medium`
  - Verdict: **Accept with minor revisions** (0 major/blocking defects; 12 minor consistency/polish comments, all 12 addressed and revalidated).
  - **Open model-specific gate:** C1380's gate originally specified a fresh **Fable** cold read; Tavis authorized export and follow-up extension on the `gemini-4-neon-medium` cold read (`83da9d00-a62c-4441-9449-5bb0c66ddf5b`).

## Follow-up Extension & Mirror Export (2026-12-17)

- **Mirror export (initial C1380 milestone):** Synced to `~/src/math-papers/sym5-griffiths-density` (`37962c5`, `make release-check` passed in mirror).
- **Thin-family extension (`(53, 2)` via `prop:propagation`, lift `t_0 = 2`):**
  - Extended `thm:relative-intro` to `(53, 37)` (`J_3(2) \equiv 37 \pmod{53}`).
  - Extended `thm:quadratic-family` to every `d \in \mathbf Q^\times` with `2d` a square in `\mathbf Q_{53}` (e.g., newly covering `d = -21, -14, 23, 26`, raising coverage of squarefree `d` from 75% to 87.5%; `d = -7` remains open).
  - Verified `(G0)`–`(G2)` and the residue criteria for every unit `d \bmod 53` in both `verification/propagation-47/propagation47.py` (Python stdlib) and `verification/propagation-47/propagation47.gp` (PARI/GP).
  - Rebuilt PDF (`3f0a09fb43afd95b8e7cfc8f8af3c3010d41c06b88e08ba266ee173e5adb8a96`), passed `make release-check`, and synced forward commit to `~/src/math-papers/sym5-griffiths-density`.

## Closeout (`ej` + `tt`) & Mystery Ledger

- **Cheap upgrades already completed:** Extended `value_table.py` (third independent linear-algebra check + 8 convention variants) and `coefficient.py` / `rem:coefficient-primes` to `(53, 2)`, and published `fixed-lines-53-2-data.txt.gz`.
- **Observation (`ej`/`tt`):** `(53, 2)` is the first exhibited certificate with $p \equiv 1 \pmod 4$ and even trace ($a_{53} = 12$). It also satisfies all three propagation conditions $(\mathrm G0)$–$(\mathrm G2)$ of Proposition `prop:propagation` ($a^2 - 4p \equiv 2 \pmod 7$ is a nonzero square and $J_1(2) \equiv 44 \ne 13 \equiv J_1(5) \pmod{53}$). If desired in a future task, it could also extend `thm:relative-intro` to $(53, 37)$ and `thm:quadratic-family` to every $d$ that is a non-square modulo 53 without any new Fano computation. Kept out of scope here per C1380's contract.
- **Mystery ledger:**
  - *Nonzero `g_6` row `(3,0,3,0,3)` at `(53, 2)` vs. `(0,0,0,0,0)` at `(47, 40)`:* Settled — `g_6`'s stabilizer symmetry allows any vector of shape $(r, 0, r, 0, r)$; $r = 0$ at 47 was accidental, not forced.
  - No genuine open mystery remains.
