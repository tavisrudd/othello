# C1393 preliminary note: round-1 fix log (2026-12-07)

Target: `notes/C1393/prelim/c1393-prelim.tex` and `notes/C1393/bundle/`.
Inputs addressed: `notes/C1393/referee-fable.md`, `notes/C1393/imports-fullread.md`,
and `notes/C1393/astra-input-2-2026-12-07.md`.

## Major items

- **M1 (two-prime sign synchronization at non-quadratic steps; T1 $17$-adic checkpoint; explicit $t=49$):**
  - **General (W) repair (Section 3, Steps 2–3):** Fix the (W) prime $\mathfrak p'$ first and build a single global tower $(K_n, t_n)$ along the periodic cycle at $\mathfrak p'$, choosing the sign of $\sqrt{t_n} \in K_n$ at non-quadratic steps and the split prime $\mathfrak p'_{n+1} \mid \mathfrak p'_n$ at quadratic steps. This fixes a primitive line $L' = \varprojlim C_n \subset T_2 E'_{t_0}$ lifting $P_1$. In a basis $(v_0, v_1)$ with $L' = \Z_2 v_1$, choose $g_* = \mathrm{diag}(1, 1+2^k) \in \Gamma(2^k) \subset \rho_{2^\infty}(G_{K_0})$ and prescribe $\Frob_{\mathfrak p_0} \equiv g_* \pmod{2^{2k+1}}$ via Chebotarev. By Lemma~\ref{lem:hensel}(iii), $\rho_{2^\infty}(\Frob_{\tilde{\mathfrak p}_0})$ is admissible with $P_1$-eigenvector $w_1 = (u, 1)$, $u \in 2^{k+1}\Z_2$, so $h = \begin{pmatrix}1 & -u \\ 0 & 1\end{pmatrix} \in \Gamma(2^{k+1}) \subset \rho_{2^\infty}(G_{K_0})$ conjugates a Frobenius $\sigma_0$ above $\mathfrak p_0$ to have exact $P_1$-eigenline $L'$. Induction via Lemma~\ref{lem:kummer} then shows $\sigma_0 \in G_{K_n}$ for all $n$, so the *same* global tower returns periodically at $\mathfrak p_n \mid \mathfrak p_0$.
  - **T1 $17$-adic checkpoint (Step 2):** Working at finite level $17^{e+1}$ ($x_{t_0} = 17^e y$, $y \bmod 17 \ne 0$), Sah's lemma (proved inline via central $-I$) and Nakayama's lemma give $\Gal(L_{17}/K_0) \cong (T/17^{e+1}) \rtimes G_{17}$. Since $P = (T/17^{e+1}) \rtimes \SL_2(\Z/17^{e+1}\Z)$ is perfect and $\Gal(M_2/K_0)$ is a $2$-group, $L_{17} \cap M_2 \subset K_0(\mu_{17^{e+1}})$. Matching $d \in \det(G_{17})$ to $g_*$ on the intersection and choosing $v \in T/17^{e+1}$ with coordinate $1$ on the eigenvalue-$1$ summand of $\mathrm{diag}(1, d)$ yields $\loc_{\mathfrak p_0}(x_{t_0}) \ne 0$ (projection to $\Z/17^{e+1}\Z$ is $17^e \not\equiv 0$).
  - **Explicit $t_0 = 49$ example (Theorem~\ref{thm:t49}):** Added as a standalone theorem for $j(E'_{49}) = 13027640977/21609 = 2353^3/(3^2 \cdot 7^4)$ (where $49 = 7^2$ violates hypothesis (b) of \cite[Thm.~13.2]{SS-semistable}). Uses one-prime Chebotarev on $L_{17} M / \Q$ with $M = \Q(i, \sqrt{-3}, \sqrt{715})$ (unramified at $17$, linearly disjoint from $L_{17}$), mod-$17$ image via Schoen's proof of Prop.~3.1(i) or transvection at $7$ ($v_7(j) = -4$, $17 \nmid 4$) plus irreducibility, and quadratic steps for all $n \ge 1$ via $v_7(t_n) = 2^{1-n}$ ($t_1 \in \{7/16, -7/9\}$). Avoids both Cadoret's theorem and Serre's open image theorem.

- **M2 (thinness of $\Omega$ and title):**
  - Proved $\Omega \subset \Q$ is thin in Section 2: $-1, t, 1-t, D(t)$ are independent in $\Q(t)^\times/\Q(t)^{\times 2}$ (valuations at $t=0,1,4$ and $-1 \notin \Q^{\times 2}$), so $M = \Q(t)(\sqrt{-1},\sqrt{t},\sqrt{1-t},\sqrt{D(t)})$ has degree $16$ over $\Q(t)$; Hilbert's irreducibility theorem applied to the Galois closure $\widetilde M/\Q(j)$ keeps them independent outside a thin set, where Corollary~\ref{cor:kummer} gives (W).
  - Added Remark~\ref{rem:1728-family} noting $J(t) - 1728 = 64(t+1)^2(2t-1)^2(t-2)^2/(t^2(1-t)^2)$ (certified in bundle), so $j = 1728 - v^2$ forces $\sqrt{-1} \in K_0$ and defeats the sufficient criterion $-1 \notin W_0$ on an infinite thin family.
  - Updated title to *Infinite-Dimensional Griffiths Groups of $E^3$ Outside a Thin Set of Rational $j$-Invariants*.
  - Fixed Boundaries citation: $\sqrt{D(t_0)} \in K_0(E'_{t_0}[2^\infty])$ follows from Proposition~\ref{prop:S}, Lemma~\ref{lem:hensel}(ii), and Serre's open image theorem (not Corollary~\ref{cor:kummer}).

- **M3 and `imports-fullread.md` items:**
  - Replaced `[Lemma 4.1, SS-families]` with `[Lemma 5.1, SS-families]` in all 3 places (Introduction, Step 3, Imports).
  - Defined $E_t : (4-t)y^2 = x(x-1)(x-1+t)$ explicitly as the quadratic twist of $E'_t$ by $4-t$.
  - Replaced conflation of Schoen's $E_{47}$ with $E'_{49}$ by the exact relation: $E_{47}$ is $2$-isogenous over $\Q$ to $E_{49}$ (the twist of $E'_{49}$ by $4-49 = -45$), verified in `c1393_checks.py`.
  - Fixed Step 3 transition from $x_{t_n}$ non-torsion to $\kappa_n \ne 0$ in $\Griff^1(E^3_{\Qbar})\otimes\Q$: cites \cite[Lemmas~3.4 and~5.4]{SS-families} (or the Hodge--Tate weight argument of Step 1), \cite[Thm.~1.5.5]{Zhang2010}, \cite{Beauville86}, and Nori's isogeny lemma \cite[p.~195]{Nori89} applied to \cite[Lemma~5.1]{SS-families}.
  - Fixed $P_{1,2}$ sign typo: $P_1 = [\omega : \omega^2 : 1]$, $P_2 = [\omega^2 : \omega : 1]$.
  - Step 2 prime $\mathfrak p_0$ explicitly avoids $2, 3, 17$, bad-reduction primes, and residues $0, 1, 4$.
  - Citations added and verified against `/tmp/persistent/tavis/lit-search/` cache and `notes/C1393/imports-fullread.md`:
    - `Cadoret`: notes "(preprint, 2017)" for Corollary 4.4.2 numbering (published Contemp. Math. 767 chapter not directly inspected; carried forward as an open verification item for Tavis).
    - `SerreMcGill` (1968), `Serre72` (Invent. Math. 15, 1972, 259–331), `Serre81` (Publ. Math. IHES 54, 1981, 123–201), `Mazur78` (Invent. Math. 44, 1978, 129–162), `Beauville86` (Math. Ann. 273, 1986, no. 4, 647–651), `Zhang2010` (Invent. Math. 179, 2010, no. 1, 1–73): all bibliographic details verified from cached texts.
    - `BST`: end page omitted (not verified against final page image).
    - Faltings's theorem and Hilbert's irreducibility theorem: cited by name without bibliographic entries (primary texts not in local cache; carried forward as unchecked if formal bibliography entries are desired later).
    - Note on primary-source read depth (per `imports-fullread.md`): Serre McGill IV-11 and IV-23 Lemma 3, Mazur 1978, Faltings, and Beauville 1986 were not read in primary full text (Serre McGill and Mazur verified as cited in Serre 1981; Beauville verified as cited in Zhang).

## Minor items

- **m1:** Abstract revised to lead with T2, then T1 (with thinness of $\Omega$ and both $-1, D(t_0) \notin W_0$), then explicit $j(E'_{49})$, ending with a one-sentence mechanism summary; opens with "We prove".
- **m2:** Definition~\ref{def:admissible} requires *distinct* eigenvalues in $\Z_2$; Lemma~\ref{lem:hensel}(ii) states openness of admissibility in $\Gamma(2)$.
- **m3:** Step 2 writes out choice of $d$, cyclotomic-intersection compatibility, and eigenvalue-$1$ projection $\pi_1$ at level $17^{e+1}$.
- **m4:** Step 2/3 explicitly distinguishes non-quadratic steps (sign choice of $\sqrt{t_n} \in K_n$) from quadratic steps (split prime choice).
- **m5:** Proof of Theorem~\ref{thm:bounded-rank} replaces $B$ by a smooth open subset $B^\circ$, passes to its field of constants $k'$ for geometric connectedness, renames the base curve to $U = \Pone \setminus \{0,1,4,\infty\}$ (removing clash with $T$), and includes CM $j$ and boundary points in $\Phi_R$.
- **m6:** Corollary~\ref{cor:box} states explicitly that it certifies no individual named $j$ for infinite rank ($\Phi$ ineffective), and includes the Hensel / simple-root proof linking the mod-$p'$ search ($j \not\equiv 0, 1728 \pmod{p'}$) to a degree-one prime witnessing (W).
- **m7:** Added Theorem~\ref{thm:t49} ($j(E'_{49})$) and Remark~\ref{rem:extensions} (rank $\ge 1$ by-product for bounded-degree $t$, i.e. bounded-degree case of \cite[Conj.~7.1]{SS-families}; bounded-degree extension of Theorems~\ref{thm:bounded-rank} and~\ref{thm:main}).
- **m8:** Introduction sharpens contrast with \cite[Thm.~13.2, Rem.~13.6]{SS-semistable} (rational $t$ is thin on the $j$-line) and positions against Schoen's transcendental-$j$ theorem \cite[Thm.~0.1]{Schoen2000}. Unchecked background references suggested from referee recollection (Totaro, Rosenschon–Srinivas, Gao–Zhang, Kerr–Tayou, Ellenberg–Logan–Srinivasan, Bloch) were not added without cache verification.
- **m9:** Expanded Lemma~\ref{lem:kummer} proof with explicit $2$-descent coordinates; removed unused non-CM hypothesis from Proposition~\ref{prop:S}; clarified $x_t$ field notation; defined $\iota_e$, $\Sigma$, and $\Delta_{e_0}$.
- **m10:** Removed literal `[thm:...]` / `[lem:...]` optional titles from all theorem environments; separated $\mathfrak p'$ (prime of $K_0$) and $p'$ (rational prime).
- **m11:** Section 5 lists exact citations and notes the 2017 preprint numbering for Cadoret; read-depth / unchecked-source notes stay here and in `imports-fullread.md` (no process details in the manuscript).

## Bundle and verification updates

- Extended `notes/C1393/bundle/c1393_checks.py` with exact SymPy/integer checks for `j_minus_1728` and the `base_point_t49` arithmetic ($E_{47}$ $2$-isogenous to $E_{49}$, $j(E'_{49}) = 2353^3/(3^2 \cdot 7^4)$, square-class independence of $-1, -3, 715$, unramified at $17$, $v_7(t_1) = 1$). Python/SymPy used because Ergodis does not support symbolic rational-function elimination.
- Regenerated `c1393_checks.json` and `SHA256SUMS`; `bash notes/C1393/bundle/replay.sh` passes byte-for-byte.
- Updated SHA-256 table in Section~\ref{sec:imports}.
- AI assistance disclosure diffed verbatim against `papers/sym5-griffiths-density/sym5_griffiths_density.tex`: zero diff.
- Process-word / forbidden-word grep on `c1393-prelim.tex`: zero hits.
