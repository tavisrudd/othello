# Response to Astra Cold Read (Round 1)

**Manuscript:** `notes/C1392/prelim/level3-rszb.tex`
**Referee report:** `notes/C1392/coldread-astra.md`
**Verification bundle:** `notes/C1392/prelim/verification/`

Every major comment (1–4) and every minor comment (all 9) from `coldread-astra.md` has been addressed.

---

## Major Comments

### 1. Row 2 rational-point entry in Table 1
- **Issue:** Under the column `X_{\widetilde H}(Q)`, the entry `j = 0 only` conflicted with the later statement that `9.81.1.1` has no rational points at all.
- **Resolution:** Updated row 2 in Table 1 (`tab:rows`) to list `\emptyset` under `X_{\widetilde H}(Q)` and `none (Lemma~\ref{lem:elkies}: j=0)` under `conclusion`. Updated the table caption to state that rows 2, 3, and 8 record the rational points from Elkies §3 (RSZB §4, item (11)) and RSZB §8.1, §8.3, while noting that the proof of Theorem~\ref{thm:five} in row 2 uses only Lemma~\ref{lem:elkies}, which already forces `j = 0`.

### 2. Branch-value argument and cubic irreducibility
- **Issue:** Corollary~\ref{cor:sigma}'s proof referred to "rational branch values" without excluding `\infty`, and attributed the irrationality of the other three finite branch values solely to Lemma 6.2(3) of the companion paper, which does not explicitly state that the cubic factor is irreducible over `\Q`.
- **Resolution:**
  - Updated the proof of Corollary~\ref{cor:sigma} to specify **finite** rational branch values (`0`, `1728`, `-12288000`).
  - Added check `(5)` to `verification/lettermodel.gp` computing the resultant of `P_8(h)` with the numerator of `J_3(h^3+9h^2+27h) - j`, verifying that it factors over `\Q[j]` as `(j + 12288000)^2` times the square of an irreducible cubic over `\Q` (`polisirreducible` returns `1`), and recording the factorization in `verification/lettermodel.txt`.
  - Cited `lettermodel.txt` in the proof of Corollary~\ref{cor:sigma} and updated the summary table in Section 4 (`lettermodel.txt` now certifies Proposition~\ref{prop:model} and the branch-`j` cubic).

### 3. Sign convention of `\rho`, `F(w, X)`, and the rational point at `w = -729/35`
- **Issue:** PARI/GP's `issquare(N, &rho)` returned `-\rho` (leading coefficient `-125`), while `factor(rho)` dropped the `-1` unit; consequently `lettermodel.txt` and `lettersearch.txt` printed `F(w, -X)` and the rational root `+3650832/35` instead of `-3650832/35` for the manuscript's displayed `\rho`.
- **Resolution:**
  - Normalized `rho` to positive leading coefficient (`if(pollead(rho) < 0, rho = -rho);`) in both `verification/lettermodel.gp` and `verification/lettersearch.gp`.
  - Added an explicit equality check `rho == (w + 243)*(125*w^3 - 488000619*w^2 - 2415399345*w - 9685512225)` and printed both expanded `rho` and `factor(rho)` in `lettermodel.gp` / `lettermodel.txt`.
  - Regenerated `lettermodel.txt` and `lettersearch.txt`: both now match the displayed `\rho`, expanded `F(w, X)` (leading `X w^4` term `-1000 X w^4`), and the rational root `X = -3650832/35` at `w = -729/35`. Updated Section 4 of `level3-rszb.tex` to state `(w, X) = (-729/35, -3650832/35)`.

### 4. Qualify the Chabauty–Coleman conclusion
- **Issue:** The remark in Section 4 stated that a rank bound `<= 2` and Chabauty–Coleman "would settle it", overstating what classical Chabauty guarantees on its own.
- **Resolution:** Replaced that sentence in the final remark with: "if its Jacobian has Mordell--Weil rank at most two, then the Chabauty--Coleman method (potentially combined with a Mordell--Weil sieve) becomes a plausible approach."

---

## Minor Comments

1. **Abstract — complex conjugation wording:** Replaced "contain the class of complex conjugation" with "contain an element in the conjugacy class of complex conjugation".
2. **Abstract — opening & level-nine scope:** Rewrote the opening sentence to foreground the eight-to-three reduction directly ("We reduce the level-three exceptional locus of the symmetric-fifth Griffiths problem for elliptic curves over `\Q` from eight modular-sheet curves to three, of which two map to explicit curves of genus three."), and narrowed "invisible to any information at level nine" to "imposes no constraint on the projective mod-nine Galois image".
3. **Notation (`X_{S_3}`):** Added a parenthetical clarification in Definition~\ref{def:letters} that the subscript `S_3` refers to the point stabilizer in the local `S_4`-action on the four letters over a line, not to the order of `K` in `\Gamma`.
4. **Normalization (sheets):** Defined `Y -> X_0(9)` in Section 1 as the normalized double cover defined generically by `z^2 = D(h)`, with affine model `z^2 = P_8(h)`, and defined the sheets over a point of `X_0(9)` as the points of `Y` in its fibre (generically the two square roots of `D(h)`).
5. **Explicitness (`P_8`):** Printed `P_8(h)` in factored form `(h^2+27)(25h^6+4320h^5+670761h^4+6018624h^3+18110547h^2+3149280h+492075)` in Section 1, and added an exact equality check for this factorization in `verification/lettermodel.gp`.
6. **Rank terminology (rows 5 and 6):** Updated Table 1's caption to state that RSZB records *analytic rank* `0` for the genus-one curve in row 5 (implying `X_{9.36.1.1}(Q)` is finite), that finiteness in row 6 follows from Faltings' theorem, and that neither finiteness statement is used in the proofs.
7. **Exactness (`lettersearch.gp`):** Removed the redundant floating-point sanity check at `w = 7/3` from `verification/lettersearch.gp` (the exact polynomial identity is already verified symbolically in `lettermodel.gp`), making "All computations are exact" literally true across the entire bundle.
8. **Terminology (`s_2`):** Replaced "The power sums `s_1, s_2`" with "The elementary symmetric expressions `s_1, s_2`" in the proof of Proposition~\ref{prop:model}.
9. **Organization (Elkies generator discrepancy & positioning):**
   - Moved the Elkies generator discrepancy note into a standalone `remark` environment in Section 4 so it does not interrupt the main verification narrative.
   - Added a concise positioning paragraph after Corollary~\ref{cor:sigma} distinguishing the imported classifications of RSZB and Elkies from this note's new interface contribution (exact identification of the eight sheet-action avoiders, the eight-to-three reduction, the explicit quartic model of `X_{S_3}`, and the structural separation between the genus-three quotients and the complement `H_1`).

---

## Validation Summary

- `verification/SHA256SUMS`: updated for `lettermodel.gp`, `lettermodel.txt`, `lettersearch.gp`, `lettersearch.txt`; `sha256sum -c SHA256SUMS` passed (17/17 OK).
- `verification/replay.sh`: passed byte-for-byte (`replay: all outputs reproduced`).
- `level3-rszb.tex`: compiled cleanly with `pdflatex` (two passes, `texliveFull`), zero errors, zero warnings, zero undefined references.
- AI assistance disclosure: diffed verbatim against `papers/sym5-griffiths-density/sym5_griffiths_density.tex` with zero diff.
