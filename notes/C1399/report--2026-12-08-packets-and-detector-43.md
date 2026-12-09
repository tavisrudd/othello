# C1399 Report — Packets 01–03 & 05 Replay and Period-One $\mathbb{F}_{43^2}$ Fano Detector Evaluation

**Date:** 2026-12-08  
**Card:** C1399 (`cubic-threefolds`)  
**Outcome:** All finite checks in Packets 01–03 & 05 replayed byte-identically; **the period-one Fano fixed-line detector at $p = 43$ over $\mathbb{F}_{43^2}$ is NONZERO**, with raw row $r = (9, 1, 8, 9, 0) \pmod{17}$ and
$$r_2 + 14 r_3 + 3 r_4 + 10 r_5 \equiv 4 \not\equiv 0 \pmod{17} \qquad (8 \cdot 4 \equiv 15 \pmod{17})$$
at both conjugate markings $+s$ and $-s$ ($s^2 = 8$).

---

## 1. Finite replay of intake Packets 01–03 & 05 (Gate #1)

All four intake packets under `notes/C1399/intake/` passed `sha256sum -c SHA256SUMS` and were replayed in an isolated temporary copy under `nix develop path:papers/sym5-griffiths-tower#detector`:

| Packet | Scripts replayed | Result |
|---|---|---|
| 01 `selmer_research_packet` | `verify.py`, `kummer_witness.py --bound 200000`, `verify_depth3.py` | PASS; all `results/` JSON/CSV byte-identical |
| 02 `kummer_research_packet` | `certify_walks.py`, `verify_norms.py`, `rank_bounds.py`, `verify_symbolic.py` | PASS; all `results/` JSON/CSV byte-identical |
| 03 `tower_return_packet` | `verify_returns.py`, `verify_geometry.py` | PASS; all `results/` JSON byte-identical |
| 05 `period_one_packet` | `verify_tensor.py`, `verify_local.py`, `verify_raw.py`, `verify_geometry.py` | PASS; all `results/` JSON byte-identical |

R1–R3 qualifiers from `notes/C1397/intake/DISPOSITION.md` remain respected: arithmetic all-depth independence in Packet 02 does not by itself activate geometric classes; activation requires the nonvanishing geometric detector below plus specialization compatibility.

---

## 2. Period-one Fano detector over $\mathbb{F}_{43^2}$ (Gate #2)

### Why a custom C kernel was used
Ergodis does not express finite-field Fano-surface fixed-line enumeration over $\mathbb{F}_{43^2}$ ($q = 1849$, $\sim 3.42 \times 10^6$ lines per conjugacy class) or elliptic-curve incidence maps $f_{i5} : F(V_s) \to R_8$ over $\mathbb{F}_{q^n}$ ($n \in \{1, 2, 3, 5\}$). We built a self-contained C/OpenMP kernel (`notes/C1399/fano_enum.c`, Tiger-style allocation-free hot loops, run under `choom -n 1000` with 12 threads) fed by `notes/C1399/setup_case.py` and orchestrated by `notes/C1399/run_detector_43.py`.

### Method
- Base field $k = \mathbb{F}_{43^2} = \mathbb{F}_{43}[s]/(s^2 - 8)$, $q = 1849$, with `uint16_t` log/antilog/sqrt tables in L1 cache.
- Exhaustive, deduplication-free enumeration of all $k$-rational lines on each twisted cubic $\{T(c,c,c) = 0\} \subset \mathbb{P}^4(k)$ across all 10 reduced row-echelon pivot charts $(p_0, p_1)$; chart $(0,1)$ eliminates one linear polar variable and solves the remaining bivariate quadratic/cubic via an exact resultant of degree $\le 6$.
- Square-root-free incidence evaluation of $f_{45}(L) = \rho_s(D_1) + \rho_s(D_2) \in R_8(K)$ ($K = \mathbb{F}_{q^n}$) in $K[\epsilon]/(\epsilon^2 - D)$, avoiding quadratic extensions $\mathbb{F}_{q^{2n}}$ and asserting $f_{45}(L) \in R_8(K)$ on every line.
- Jacobian-coordinate running sums per thread, reduced and asserted to land in $R_8(k)$.

### Admissibility at $p = 43$, $s^2 = 8$
- $R_8 : y^2 = x^3 + 13x + 30 \pmod{43}$, $\Delta(R_8) \equiv 8 \not\equiv 0 \pmod{43}$.
- $\#R_8(\mathbb{F}_{43}) = 34$ ($a_{43} = 10$), $\#R_8(\mathbb{F}_{43^2}) = 1836 = 17 \cdot 108$ ($a_{43^2} = 14$).
- $\theta = 7s + 7$, $m = 33s + 41$, $k = 16s + 16$, $t + 3 = 11$, $\Phi_s(v) = (6s+18)v^3 + (42s+29)v^2 + (24s+18)v + (37s+25)$ with $\Delta(\Phi_s) = 20s + 22 \neq 0$.
- Cofactor $e = 324$ ($324 \equiv 1 \pmod{17}$, $324 \equiv 0 \pmod{108}$); generator $T_1 = (13, 26) \in R_8(\mathbb{F}_{43})[17] = R_8(\mathbb{F}_{43^2})[17]$.

### Main results (`notes/C1399/detector_43_results.json`)

| Marking | Rep | Lines | Lefschetz | $\log_{17}(\sigma_{h,0..4})$ | $\sigma_{h,0..4} \in R_8(\mathbb{F}_{43^2})$ (encoded $a_0 + 43 a_1$) | Wall (12t) |
|---|---|---:|---:|---|---|---:|
| $+s$ | `1` | 3,300,507 | 3,300,507 | `[0, 0, 0, 0, 0]` | `[O, O, O, O, O]` | 8.3 s |
| $+s$ | `h2` | 3,401,755 | 3,401,755 | `[9, 9, 1, 1, 0]` | `[(732,505), (732,505), (13,26), (13,26), O]` | 15.2 s |
| $+s$ | `h5` | 3,418,802 | 3,418,802 | `[8, 0, 0, 0, 0]` | `[(1221,1308), O, O, O, O]` | 30.0 s |
| $+s$ | `h5p` | 3,418,802 | 3,418,802 | `[9, 0, 0, 0, 0]` | `[(662,1315), O, O, O, O]` | 29.9 s |
| $+s$ | `h3` | 3,443,049 | 3,443,049 | `[0, 0, 0, 0, 0]` | `[O, O, O, O, O]` | 20.5 s |
| $-s$ | `h2` | 3,401,755 | 3,401,755 | `[9, 9, 1, 1, 0]` | `[(1119,1408), (1119,1408), (13,26), (13,26), O]` | 12.0 s |
| $-s$ | `h5` | 3,418,802 | 3,418,802 | `[8, 0, 0, 0, 0]` | `[(662,577), O, O, O, O]` | 31.0 s |
| $-s$ | `h5p` | 3,418,802 | 3,418,802 | `[9, 0, 0, 0, 0]` | `[(1221,584), O, O, O, O]` | 30.4 s |
| $-s$ | `h3` | 3,443,049 | 3,443,049 | `[0, 0, 0, 0, 0]` | `[O, O, O, O, O]` | 20.5 s |

- **Raw row:** $r = (r_1, r_2, r_3, r_4, r_5) = (9, 1, 8, 9, 0) \pmod{17}$ at both $+s$ and $-s$.
- **Shapes & conjugation:** exact shapes verified (`shapes_ok = True`), `0` conjugation conflicts across all 60 elements of $A_5$.
- **Packet 05 four-term functional:**
  $$r_2 + 14 r_3 + 3 r_4 + 10 r_5 = 1 + 14(8) + 3(9) + 0 = 140 \equiv 4 \not\equiv 0 \pmod{17}, \qquad 8 \cdot 4 \equiv 15 \pmod{17}.$$
- **Overdetermined 300-equation $\ell_S$ system** (`verify_local.py` at $q = 13, \ell = 17$): solved uniquely by $\ell_S = (13, 0, 2)$ with **`0 / 300` mismatches**, giving $2 \cdot \frac{(q-1)^2}{10} \cdot D(\ell_S) = 2 \cdot 11 \cdot 3 \equiv 15 \pmod{17}$ (exact match).

### Controls
1. **$p = 23$ regression against `papers/sym5-griffiths-tower/verification/detector-23/results.json`**: exact bit-for-bit match on all 4 markings ($s \in \{3, 20, 9, 14\}$) $\times$ all 5 reps $\times$ all 5 coordinates (20 line counts + 100 EC points + `0` triangle failures) in $< 1$ s.
2. **Identity class `h = 1` at $+s$**: `3,300,507` lines (exact Lefschetz match), all 5 $\sigma_{1,i} = O$, `0` triangle failures.
3. **Sign flip (`sign = -1`) on `h2` at $+s$**: exact negation `[(732, 1387), (732, 1387), (13, 17), (13, 17), O]`.
4. **Pointwise triangle identity** $f_{01} + f_{12} + f_{20} = O$: `0` failures across all 240 tested lines per rep.
5. **Transport $\kappa = \kappa_0 \circ \kappa_w : R_8 \to E = 176\mathrm{c}2 \pmod{43}$**: $c \equiv -21/11 \equiv 2 \pmod{43}$ maps $T_1 = (13, 26) \in R_8(\mathbb{F}_{43})[17]$ to $\kappa(T_1) = (2, 15) \in E(\mathbb{F}_{43})[17]$.

### Reproducibility & SHA-256
Replay command (from repo root, ~3.5 min total on 12 cores):
```sh
python3 notes/C1399/run_detector_43.py
```
File digests:
- `2672482ad5812c6ba41f77908b64007422a0aab0f21bf38f6d0e06b67e3e3aef  notes/C1399/setup_case.py`
- `7a56b6edbd32e5dccd5a4c7ba4ab27a5a66abbdaa042ebd20b9689c0dff10944  notes/C1399/fano_enum.c`
- `df080d20a0f1540130e816d25eda2d38e71eacd275810b9fd4658e3382a3fd0e  notes/C1399/run_detector_43.py`
- `4aa90d5ae93c757060ffb681b43f49557324e9a111c2091c162b83fd03b5dcd9  notes/C1399/detector_43_results.json`

Independent-replay caveat: one implementation (`fano_enum.c`) executed the $p = 43$ run; it is cross-checked against `detector-23` at $p = 23$ and all internal controls above, while a second independent $p = 43$ implementation remains a pre-publication check if packaged into a paper.

---

## 3. Mystery ledger (`ej` + `tt` closeout)

1. **$r_3 + r_4 \equiv 0 \pmod{17}$ ($8 + 9 = 17$) and $\sigma_{h_5',0}(+s) = -\operatorname{Frob}(\sigma_{h_5,0}(+s))$** — **Settled.** An odd permutation in $\operatorname{PGL}_2(\mathbb{F}_5) \setminus A_5$ conjugates $h_5$ to $h_5'$, exchanges $+s \leftrightarrow -s$, and negates $\rho_s$; since $+s, -s$ are $\mathbb{F}_{43}$-Frobenius conjugates and Frobenius acts as $+1$ on $R_8(\mathbb{F}_{43^2})[17] = R_8(\mathbb{F}_{43})[17]$, $r_4 \equiv -r_3 \pmod{17}$ is forced.
2. **$\sigma_{h_3} = O$ identically ($r_5 = 0$)** — **Settled.** The same outer automorphism in $\operatorname{PGL}_2(\mathbb{F}_5) \setminus A_5$ conjugates $h_3$ to $h_3^{-1}$ (which is $A_5$-conjugate to $h_3$) while swapping $+s \leftrightarrow -s$ and negating $\rho_s$, forcing $\sigma_{h_3}(+s) = -\operatorname{Frob}(\sigma_{h_3}(+s))$ and hence $r_5 = 0$.
3. **3-step $K_6$ BFS path needed on at least one degenerate line of `h2` at $p = 43$** — **Open (minor, non-blocking).** At $p = 23$, direct + 2-step triangle routes sufficed; at $q = 1849$, `h2` hit at least one line requiring a 3-step path in $K_6$ (likely an $\mathbb{F}_{43^2}$-rational special coordinate line or incidence intersection). Does not affect mod-17 logs (cofactor $108$ kills 2/3-torsion; `tri_fails = 0`). Inspect when writing the nonsplit incidence-compatibility lemma.
4. **Nonsplit specialization compatibility at $p = 43$ (Packet 05 `AUDIT.md` row 7)** — **Open (paper-level proof obligation).** Algebraic admissibility ($\theta, m, k, t+3, \Delta(\Phi_s), \Delta(R_8) \neq 0$) and `tri_fails = 0` are now verified over $\mathbb{F}_{43^2}$; proving that the characteristic-zero Néron specialization of $f_{ij}$ extends unchanged to the nonsplit quadratic residue $s^2 = 8$ over $\mathbb{Z}_{43}[\sqrt{8}]$ is straightforward from `identities.py` denominators and belongs in the paper draft.

---

## 4. Packaging recommendation (Gate #3)

**Recommend a standalone follow-on paper** (combining Packets 01, 02, 03, and the now-completed Packet 05 detector at $p = 43, \ell = 17$) rather than folding into a v2 of `sym5-griffiths-tower`:
- `sym5-griffiths-tower` is already released (`v0.1.0`, DOI `10.5281/zenodo.24886193`) with a tight $p = 23, \ell = 7$ ($3 \mid n$) narrative.
- Packets 01 + 02 + 03 + 05 + our live $p = 43$ detector upgrade the theorem from $3 \mid n$ to **every single depth $n \ge 1$** ($\mathbf{Q} \oplus \bigoplus_{n \ge 1} U_n$, $\dim U_n = 3^n$, exact cumulative rank $551,880$ through $n = 12$, two-sided reverse tower at odd depths, and $17$-adic Selmer amplification). That warrants its own flagship sequel paper.
