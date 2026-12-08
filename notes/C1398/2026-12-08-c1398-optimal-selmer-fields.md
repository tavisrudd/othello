# C1398 — `optimal-selmer-fields`: Replay, Literature Audit, Style Polish, and Cold Referee Review

**Date:** 2026-12-08
**Lane:** `cubic-threefolds`
**Card:** `notes/C1398/index.org`

## 1. Summary

Packet 04 (`papers/optimal-selmer-fields/`) was replayed byte-for-byte, audited against the literature (`notes/C1398/2026-12-08-c1398-literature-audit.md`), polished into a standalone publication-ready manuscript per `papers/style-guide.md` with verbatim mandatory blocks (`AI assistance disclosure`, `LICENSE`) and explicit R3 scope qualifiers, registered in `papers/papers-index.md`, subjected to a fresh cold journal-style referee read, revised to resolve every referee comment, and revalidated with zero warnings and byte-identical computational replay.

## 2. Computational Replay (Gate 1)

- Script: `papers/optimal-selmer-fields/verify_optimal.py` (Python 3 standard library only), driven by `papers/optimal-selmer-fields/replay.sh` and `Makefile` (`make check`).
- Verified `SHA256SUMS` and byte-identical reproduction of `results/minima_through_n6.csv` and `results/certificate.json`:
  - Direct permutation-stabilizer enumeration (without valuation formulas) across all $120$ nonzero ranks for $n = 1, 2, 3, 4$ (stabilizers fixing $0$: $2, 5, 12, 33$), plus distinctness assertion `len(set(stabilizer)) == len(stabilizer)`.
  - Exhaustive subset checks for $n = 1, 2$.
  - Exhaustive enumeration of all $98$ subgroups of $C_2^{\mathbf Z/3\mathbf Z} \rtimes H_1$ (order $48$) via character averages: minima `[1, 6, 24, 48]`, invariant-dimension histogram `{0: 53, 1: 35, 2: 9, 3: 1}`.
  - Independent capacity minimization across $300$ transition-size cases through $n = 10$.
- Rebuilt `papers/optimal-selmer-fields/manuscript.pdf` with `pdflatex` (`make manuscript`): zero LaTeX warnings, zero overfull hboxes.

## 3. Literature Audit and Cold Referee Review (Gates 2 & 3)

- **Literature audit:** Recorded in `notes/C1398/2026-12-08-c1398-literature-audit.md` (4 sources with explicit read depths; arXiv exact queries AX1, AX3–AX7 returned 0 hits, AX2 returned 1 unrelated hit; MathSciNet and zbMATH API marked NOT COVERED; no priority claim made for the general permutation-group problem).
- **R3 scope qualifier:** Explicitly maintained in the abstract, `README.md`, Corollary 4.1 (`cor:rank`), Remark 4.2 (`rem:scope`), and Section 6 (`sec:verification`): minimality is for realizing $r$ invariant dimensions inside the *specified* signed-permutation representation $U_n$, not for the least extension degree achieving a given rank in the entire Bloch–Kato Selmer group.
- **Cold referee report:** Verdict *Accept after minor revision* (2 moderate comments, 9 minor comments). All 11 resolved:
  1. Fixed Section 2 faithfulness slip ($f(x) - c = d'x/(1+3bx)$ with $d' = d - 3bc$, recovering $d', 3b, d$ from $x = \pm 1$ using $2 \in (\mathbf Z/3^n\mathbf Z)^\times$) and added closure under composition/inversion via $\mathrm{PGL}_2(\mathbf Z/3^n\mathbf Z)$.
  2. Made the full Galois-group surjectivity hypothesis $\Gal(P/\mathbf Q) \cong C_2^{\mathbf Z/3^n\mathbf Z} \rtimes H_n$ explicit in Corollary 4.1.
  3. Replaced "solvable non-Galois extensions" with "finite extensions with solvable normal closure" in the abstract and `README.md` (avoiding contradiction when $r = 3^{3k}$ gives $L_X = P$ Galois).
  4. Fixed `README.md` numbering ("Corollaries 4.1 and 4.3"), quantified $X$ in Theorem 1.1 attainment, made Lemma 2.1 self-contained, clarified $K_v = P^{C_2^\Omega \rtimes (H_n)_v}$, stated faithfulness of $\widehat H$ in Theorem 5.1 and mixed-characteristic-zero applicability in Remark 5.2, removed unused `\Griff`, renamed `\label{rem:r3}` to `\label{rem:scope}`, and added the distinctness assertion to `verify_optimal.py`.

## 4. Closeout Pass (`ej` + `tt`) and Mystery Ledger

- **Cheap upgrades completed:** Added `Makefile`, `replay.sh`, `LICENSE`, `papers/papers-index.md` entry, and the distinctness assertion in `verify_optimal.py`; removed internal `AUDIT.md` with process wording from the paper root.
- **Discovery-track review:** No incidental discovery outside scope.
- **Mystery ledger:**
  1. **Multi-depth (cumulative) signed-permutation optimization:** *Open.* Theorem 3.2 optimizes within a single depth-$n$ layer $U_n$. Optimizing over mixed-depth subsets when cumulative full sign independence holds (e.g. depths $3, 6, 9, 12$ in the companion tower) is a natural next optimization problem; not needed for the single-layer theorem.
  2. **Geometric realization of the conditional corollaries:** *Open (external to this standalone paper).* Corollaries 4.1 and 4.3 depend on the companion tower's geometric detector and specialization hypotheses (tracked in `C1399`).
