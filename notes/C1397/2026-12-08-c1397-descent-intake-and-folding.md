# C1397 — Replay and Folding of Packets 06–08 into `sym5-griffiths-exceptional` and `sym5-griffiths-level3`

**Date:** 2026-12-08
**Lane:** `cubic-threefolds`
**Card:** `notes/C1397/index.org`

## 1. Summary

All Python and C++17 computational checks in the imported Packets 06–08 (`notes/C1397/intake/{exceptional_descent_packet,level3_descent_packet,cubic_cover_packet}`) and `research_redteam_audit/redteam_checks.py` were independently replayed in a disposable copy (`/tmp/c1397_replay`) and reproduced every archived JSON certificate and the C++17 enumeration output (`branch_cpp.txt`) byte for byte.

The verified results were folded into `papers/sym5-griffiths-exceptional/` and `papers/sym5-griffiths-level3/` with exact qualifiers (respecting red-team findings R4–R6; no global closure claimed for $H_1$, $H_4$, or $H_7$), shipped with self-contained verification bundles and SHA-256 manifests, subjected to fresh cold journal-style referee reads, revised to address every major and minor referee comment, and revalidated cleanly.

## 2. Independent Replay Record (Gate 1)

All intake manifests passed `sha256sum -c SHA256SUMS --quiet` prior to replay:
- `notes/C1397/intake/exceptional_descent_packet/SHA256SUMS`: OK
- `notes/C1397/intake/level3_descent_packet/SHA256SUMS`: OK
- `notes/C1397/intake/cubic_cover_packet/SHA256SUMS`: OK

Replay commands (run in `/tmp/c1397_replay` with Python 3, SymPy via `uv run --with sympy`, and `g++ -O3 -std=c++17`):
- **Packet 06:** `verify_descent.py`, `verify_parity.py` — PASS (`H <= 500` residue+parity survivors `[[0, 1]]`; all split determinant fibres `7 <= ell < 300`, det-1 failures `[17, 23, 29, ..., 293]`).
- **Packet 07:** `verify_twists.py`, `rank_obstructions.py`, `verify_mw.py`, `branch_sieve.py`, `verify_branch.cpp`, `compare_branch.py`, plus optional `rank_descent.py` — PASS (mod-256 twist filter excludes even $d$; $\gcd(7,10)=1$ torsion bound; $E_0$ 2-descent rows `[[1,1,1],[0,1,1]]`; mod-2 witnesses for $\operatorname{rank}\mathrm{Jac}(D_1)(\mathbf Q)\ge 2$ and $\operatorname{rank}\mathrm{Jac}(C_2)(\mathbf Q)\ge 3$; 17-prime sieve globally excludes $d=31,93$; 23-prime sieve leaves 6 residues mod $90\,552\,000$ for $d=1$; Python and C++17 enumerations agree on all $7\,652\,570$ permitted pairs, $153$ residue survivors, and final CM survivors `j = 0, 1728` through $H \le 5\times 10^6$).
- **Packet 08:** `rank_bounds.py`, `dyadic.py`, `cover_descent.py` — PASS (symbolic cover/norm/prime identities pass; conservative 2-isogeny descent at odd, real, and dyadic $N=9$ places over $-6 \le v_\alpha(x) \le v_\alpha(b)+6$ gives survivor counts `(2,8)` for $F_1$ and `(2,16)` for $F_\delta$, hence $\operatorname{rank} F_1(K) \le 2$ and $\operatorname{rank} F_\delta(K) \le 3$).
- **Red-team checks:** `research_redteam_audit/redteam_checks.py` — PASS (confirms $\ell=23$ singleton $\{1\}$ failure without the 6-smooth index hypothesis and cyclic-subgroup count formula for $N=1\dots 100$).

Every generated JSON certificate and `branch_cpp.txt` matched the archived files in `notes/C1397/intake/` with zero byte diffs.

## 3. Manuscript Integration and Verification (Gate 2)

### `papers/sym5-griffiths-exceptional/`
- `criterion.tex`: Added Subsection *Separating the coefficient prime from CM exclusion* with R4-corrected `lem:split-det` (distinguishing the arbitrary-coset criterion $3,5\nmid(\ell-1)$, including $\ell=23$, from the 6-smooth-index refinement where only $\ell-1=2^k$ fails) and `prop:aux-prime` (auxiliary prime $q\ge 7$, $q\equiv 3\pmod 4$ decoupling $j=1728$ CM exclusion from the coefficient prime $\ell$).
- `gonality.tex`: Added `prop:resolvent` (fixed-field resolvent reduction of degree-$d$ torsor points with field equality over $V\subset\mathbf P^1_j$ to $\mathbf Q$-rational points on relative configuration covers $C_d$ of degree $\binom{4}{d}N^d$, every geometric component of genus $\ge 2$).
- `verification/prime/checks.py`: Extended with `split_det_fibres()` (`D` check for all primes $7\le\ell<300$); regenerated `verification/prime/checks.json` and `verification/prime/SHA256SUMS`; updated `verification/evidence.json`, `verification/README.md`, `trust.tex`, `README.md`, and `verification/claim-map.json` (48 mathematical statements, 21 imports, 12 evidence entries, matching ledes and disclosures, clean vocabulary).
- Validated with `make manuscript && make release-check` inside `nix develop "path:$PWD#manuscript"` (zero LaTeX warnings, byte-identical PDF, full replay pass).

### `papers/sym5-griffiths-level3/`
- `sym5_griffiths_level3.tex`: Added Sections 4–6:
  - Section 4 (*Descent on the sheet curve $Y$*): `prop:splitting` ($\mathrm{Jac}(Y)\sim E_0\times\mathrm{Jac}(C_2)$), `thm:e0-rank` ($E_0(\mathbf Q)\cong\mathbf Z$), `lem:cyclic-sieve` (saturation-free cyclic-reduction sieve), `thm:twist-excl` (global exclusion of $d=31,93$; 6 surviving residues mod $90\,552\,000$ for $d=1$), `thm:rank-obstruction` ($\operatorname{rank}\mathrm{Jac}(D_1)(\mathbf Q)\ge 2$, $\operatorname{rank}\mathrm{Jac}(C_2)(\mathbf Q)\ge 3$, $\operatorname{rank}\mathrm{Jac}(Y)(\mathbf Q)\ge 4$).
  - Section 5 (*Cubic-field elliptic covers for the surviving twist*): `thm:cubic-covers` ($\mathcal C_e\to F_e$ over $K=\mathbf Q(\sqrt[3]{2})$ with rational $t$-map), `thm:cubic-ranks` (conservative 2-isogeny descent bounds $\operatorname{rank} F_1(K)\le 2$ and $\operatorname{rank} F_\delta(K)\le 3$, explicitly noting $F_\delta$ does not yet meet $<3$ for elliptic Chabauty).
  - Section 6 (*Local obstructions and bounded exclusion for $H_1$*): `thm:h1-squareclass`, `thm:h1-denom` ($3,5\nmid b$ and $p\nmid b$ for $p\equiv 1\pmod 3$, $(5/p)=-1$), `prop:h1-parity` (separated supports $S_A,S_Q$), `prop:h1-bounded` (bounded exclusion through naive height $5\,000\,000$, explicitly qualified as bounded).
- Verification bundles shipped in `papers/sym5-griffiths-level3/verification/descent/` (with `SHA256SUMS`) and `papers/sym5-griffiths-level3/verification/cubic-covers/` (with `SHA256SUMS`), wired into `papers/sym5-griffiths-level3/verification/replay.sh` and documented in Section 7, `README.md`, and `verification/README.md`.
- AI assistance disclosures in both papers and both READMEs were preserved verbatim.

## 4. Cold Referee Reads and Revisions (Gate 3)

Fresh read-only `research` subagents performed cold journal-style referee reads on both updated manuscripts:
- **`sym5-griffiths-exceptional`:** Recommendation *Accept after minor revision*; 0 major comments, 7 minor comments. Fixed: renamed auxiliary prime from $r$ to $q$ in `prop:aux-prime` (avoiding collision with $Q_r, G_r$), noted enlargement of $S$ to exclude places over $q$, tightened phrasing in `prop:aux-prime` and `prop:resolvent` (naming open base $V\subset\mathbf P^1_j$), added $J_1(w), J_1(w)-1728$ unit exclusions and fixed typo ("over $v$") in `thm:frobenius-conditions`, and synced `README.md` Verification table with `trust.tex`. Re-ran `check-claims.py --update-map` and `make manuscript && make release-check`.
- **`sym5-griffiths-level3`:** Recommendation *Minor revision*; 3 major comments, 11 minor comments. Fixed all 3 major comments: (1) resolved self-contradictory quantifier in `prop:h1-bounded` (now states *no* rational $j$ of naive height $\le 5\times 10^6$ outside the branch locus survives, noting in the proof that the algebraic sieve over the box leaves only the two CM branch values $j=0,1728$); (2) decoupled `definition` from the `theorem` counter so `thm:five` is Theorem 1, matching `README.md` and `verification/README.md`; (3) updated Section 1 contribution summary to cover Sections 4–6. Applied all 11 minor clarifications (`\disc(f)` unit, $N(-1)=-1$, projective $(a:b)$ in \eqref{eq:twists}, order-2 quotient $E_a(\mathbf F_p)/2E_a(\mathbf F_p)$, good reduction at $7,13,17$ for $C_2$, $[-\theta]=[\delta]$, real positivity of $e$ and integrality of $a,b$ in `thm:cubic-ranks`, lowest-terms numerator of $J'(h)$, explicit finite-field norm test in `prop:h1-bounded`, exact computation boundary in Section 7, and `verification/README.md` toolchain line). Rebuilt `sym5_griffiths_level3.pdf` with zero warnings and zero overfull hboxes.

## 5. Closeout Pass (`ej` + `tt`) and Mystery Ledger

- **Cheap upgrades completed:** Extended `sym5-griffiths-exceptional/verification/prime/checks.py` with the full $7\le\ell<300$ split-determinant check (pure stdlib, keeping the flake dependency-free), added `sieve.py` to `sym5-griffiths-level3/verification/descent/` after `replay.sh` caught the import, and resolved every referee minor comment in both papers.
- **Discovery-track review:** All findings were direct deliverables or stated scope boundaries of C1397; no incidental discovery to log.
- **Mystery ledger:**
  1. **Rank bound gap on $F_\delta(K)$ ($\le 3$ vs $<3$):** *Open.* The conservative 2-isogeny descent leaves 16 candidates on $F_\delta'$ (vs 8 on $F_1'$) due to the three split primes above $31$ and conservative dyadic retention at $N=9$. Gate: sharpen $\operatorname{rank} F_\delta(K) \le 2$ (higher dyadic precision, full 2-descent, or alternative cover) and compute saturated finite-index Mordell–Weil subgroups for elliptic Chabauty on $H_7$.
  2. **Global closure of $H_1$ and $H_4$:** *Open.* `thm:h1-denom` leaves all inert primes $p\equiv 2\pmod 3$ ($p\ne 2,5$) unrestricted in the denominator of $j$, so the $H\le 5\times 10^6$ certificate gives no global height bound; $X_{S_3}$ ($H_4$) has no descent beyond its explicit genus-3 quartic model.
  3. **Exact saturation index of $P_0=(0,77)$ in $E_0(\mathbf Q)\cong\mathbf Z$:** *Open (not blocking current theorems).* Bypassed by `lem:cyclic-sieve` for the twist exclusion, but relevant if $E_0(\mathbf Q)$ is combined directly with Chabauty on $H_7$.
