# C1393 Round-2 Response Log (Astra Cold Read)

**Date:** 2026-12-07
**Source review:** `notes/C1393/coldread-astra.md`
**Modified files:** `notes/C1393/prelim/c1393-prelim.tex`, `notes/C1393/prelim/c1393-prelim.pdf`, `notes/C1393/bundle/c1393_checks.py`, `notes/C1393/bundle/replay.sh`, `notes/C1393/bundle/SHA256SUMS`, `notes/C1393/index.org`.

## Major comments

1. **Full 2-adic image \(\Gamma(2)\) conflict with Kummer lemma**
   - Deleted the full-\(\Gamma(2)\) second assertion from `cor:kummer` and its proof.
   - Deleted the "generic \(2\)-adic image \(\Gamma(2)\)" curve-lifting clause from Section 5 (`Boundaries`), retaining the exact condition \(\sqrt{D(t_0)}\in K_0(E'_{t_0}[2^\infty])\).
   - Qualified the Introduction's comparison to Shnidman--Sweeting's \cite[Rem.~13.6]{SS-semistable} density-one remark by noting that Lemma `lem:kummer` forces the lower-right entry modulo \(4\) on the untwisted Legendre model \(E'_t\) to be \(1\), excluding \(-I\) and full \(\Gamma(2)\).
   - Moved the \(\Gamma_{\mathrm{diag}}(4)\subset\Gamma(2)\) structural remark (`rem:gamma-diag`) outside `cor:kummer`, where it states the matrix-group fact cleanly without asserting full \(\Gamma(2)\) Galois image.

2. **Conjecture 7.1 scope (`rem:extensions`)**
   - Withdrew the claim that Step 1 settles the bounded-degree case of \cite[Conj.~7.1]{SS-families}.
   - Replaced with an accurately scoped statement: Step 1 proves the analogous bounded-degree non-vanishing for the \(S_4\)-family \(C_t\) (explicitly noting that \cite[Conj.~7.1]{SS-families} is formulated for Hodge-generic families whereas \(C_t\) is not Hodge generic), and explicitly excludes the finitely many bounded-degree CM parameters when passing from non-torsion \(x_t\) to \(\Griff^1(E'^3_{t,\Qbar})\otimes\Q\ne 0\).

3. **Bounded-degree extension of Theorem `thm:main` (`rem:extensions`)**
   - Withdrew the unsupported claim that Theorem `thm:main` extends verbatim to arbitrary bounded degree \(d\), noting that controlling the mod-\(17\) Galois image over fields of arbitrary fixed degree is not supplied by Faltings's theorem.
   - Separated Theorem `thm:bounded-rank`'s bounded-degree extension cleanly, with explicit degree bound \(6d\deg(B^\circ/U)\) and explicit exclusion of finitely many bounded-degree CM \(j\)-invariants.

## Proof clarifications

- **Step 2 (17-adic checkpoint):**
  - Stated finite generation (and hence \(17\)-adic separatedness) of \(H^1(G_{K_0,S},T)\) when writing \(x_{t_0}=17^e y\).
  - Applied Sah's lemma and inflation--restriction directly to \(T/17\) (with \(G_{17}\) acting through its mod-\(17\) reduction) to establish non-vanishing of restriction modulo \(17\).
  - Replaced "the eigenvalue-\(1\) direct summand" with the explicitly chosen monomial basis coordinate \(u_1^2u_2\) of \(\Sym^3(E_{t_0}[17^{e+1}])(-1)\), on which \(\mathrm{diag}(1,d)\) acts trivially even when \(d=1\) or eigenvalues coincide modulo \(17\).
- **Step 3 (Hensel / synchronization):**
  - Added an explicit sentence explaining that replacing \(\tilde{\mathfrak p}_0\) by \(\tau(\tilde{\mathfrak p}_0)\) conjugates the decomposition group by \(\tau\) and transports \(T\) by \(\rho_{17^\infty}(\tau)\), inducing an isomorphism on local cohomology and preserving \(\loc_{\mathfrak p_0}(x_{t_0})\ne 0\).
  - Expanded the injectivity proof for \(F:S_p\to S_p\) in Proposition `prop:periodic`, tracking the labeled \(2\)-torsion points \((P'_0,P'_1)\), the dual isogeny \(\widehat\phi\) with kernel \(\langle P'_0\rangle\), the unique eigenline continuation, and the recovery of the labeled Legendre parameter \(\lambda=x(P_0+P_1)\).
- **Explicit `t_0 = 49` (`thm:t49`):**
  - Added citation \cite[\S 1.12]{Serre72} for Tate's uniformisation / potentially multiplicative reduction yielding a non-trivial mod-\(17\) inertia transvection from \(v_7(j)=-4\), \(17\nmid 4\).
  - Distinguished the extension of \(v_7\) normalised by \(v_7(7)=1\) (giving \(v_7(t_n)=2^{1-n}\)) from the normalised discrete valuations \(w_n\) on \(K_n\) (with value group \(\Z\) and \(w_n(t_n)=1\)).
- **Cofinite bounded-rank theorem (`thm:bounded-rank`):**
  - Took the finite normalisation \(\widetilde B\to U\) before removing the finite bad locus to form \(B^\circ\subset\widetilde B\), making the omitted fibers and lifting of \(t_0\) transparent.
  - Stated explicitly that \(\deg(B^\circ/U)=[k'(B^\circ):\Q(t)]\) includes the constant-field extension \(k'/\Q\).
  - Ended the proof with the explicit conclusion \(\dim_\Q\Griff^1(E^3_{\Qbar})\otimes\Q\ge R\) for all \(j\in\Q\setminus\Phi_R\).
- **Thinness:**
  - Explicitly enlarged the thin exceptional set \(\Sigma\) to include the finite set of branch and bad-specialisation values of \(\widetilde M/\Q(j)\) (including \(0,1728,J(4),J(4/3)\)).

## Bundle & exposition / minor comments

- **`c1393_checks.py` & `replay.sh`:** Added explicit `assert` statements for every mathematical check in `c1393_checks.py` so the script exits non-zero on any failure. Made `replay.sh` directory-independent (`B="$(cd "$(dirname "$0")" && pwd)"`). Regenerated `SHA256SUMS` and verified `replay.sh` from both repository root and bundle directory (`c1393_checks.json` byte-for-byte identical).
- **Abstract:** Tightened to foreground the three principal theorems (`thm:bounded-rank`, `thm:main` + thinness, `thm:t49`) and the one-sentence mechanism summary; kept the square-class criterion and finite-box details in the Introduction (`cor:kummer`, `cor:box`).
- **Status / Dependencies:** Consolidated the three repeated `Status.` paragraphs into a single `Dependencies and effectivity` paragraph distinguishing established theorems from the recent preprints \cite{SS-families,SS-semistable}.
- **Notation clash:** Renamed the two quartic points on \(C_t\) from \(P_1,P_2\) to \(Q_1,Q_2\) so they do not collide with the elliptic \(2\)-torsion points \(P_0,P_1\).
- **Landen proof (`lem:landen`):** Clarified that both non-kernel points of order two map to \(X=0\) while the kernel point \((1,0)\) maps to the identity.
- **Base-point convention (`\iota_e`):** Clarified that \(e_0=\tfrac12(Q_1+Q_2)\in\mathrm{Pic}^1(C_t)\otimes\Q\) is a rational divisor class of degree \(1\), and in Step 1 used the genuine base point \(e=Q_1\in C_{49}(\Q(\omega))\) with base-point/translation comparison and injectivity of restriction on \(\Q_{17}\)-cohomology.
- **Quadratic characters (`rem:gamma-diag`):** Replaced "its two quadratic characters" with "two independent quadratic characters (and three non-trivial ones)".
- **Portable bundle phrasing:** Replaced repository-specific paths (`notes/C1393/bundle/...`) in `c1393-prelim.tex` with portable supplementary-material phrasing (`c1393_checks.py`, `c1393_checks.json`, `replay.sh`, and updated SHA-256 table).

## Validation

- `bash notes/C1393/bundle/replay.sh` (and `(cd notes/C1393/bundle && bash replay.sh)`): PASS (`SHA256SUMS` OK, JSON byte-for-byte identical).
- `pdflatex` (3 passes, `texlive-combined-medium-2025`): 10 pages, 0 errors, 0 warnings, 0 undefined references, 0 overfull/underfull hboxes.
- AI assistance disclosure diff against `papers/sym5-griffiths-density/sym5_griffiths_density.tex`: 0 differences.
- Process-word hygiene grep on `c1393-prelim.tex`: 0 unintended matches.
