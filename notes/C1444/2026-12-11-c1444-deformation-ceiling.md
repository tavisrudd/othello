# C1444 — Deformation Ceiling & General-q Projective Deformation Codes: Ingestion, Priority Audit, and All-q Upgrade

- **Date:** 2026-12-11
- **Lane:** `gem-mining`
- **Card:** `notes/C1444/index.org`
- **Upstream source:** `~/Downloads/deformation_ceiling_research_packet.zip` (SHA-256 `adc4b95553eb19288478b84a507faa6803e2fd36e85db06addd8b6ede5b2b89f`; 21/21 internal `SHA256SUMS` verified independently)
- **Replay command (from repo root, NixOS stdlib Python 3.13.18, zero third-party deps):**
  ```sh
  nix shell nixpkgs#python3 -c python3 notes/C1444/run_bundle.py --check
  # or directly when Python 3 is on PATH (/home/tavis/.nix-profile/bin/python3):
  python3 notes/C1444/run_bundle.py --check
  ```
- **Regenerate command:**
  ```sh
  python3 notes/C1444/run_bundle.py --write
  ```
- **Ergodis-first rationale (`AGENTS.md`):** Stdlib Python is used here because (i) this task adapts the upstream stdlib Python packet scripts (`verify.py`, `verify_strategies.py`, `integrate.py`, `decode.py`, `tower.py`) to canonical JSON repeatability standards, and (ii) `general_q_check.py` performs finite-field / Galois-ring ($\F_p, \F_4, \mathrm{GR}(4,2)$) exact RREF and Hensel tower linear algebra that Ergodis does not natively express. Future large-scale exhaustive searches (exact classical GHZ $v_3, v_4$, rank-5 optimizer uniqueness via slack-900 budget, rank-6 $[248, 270]$) will use native Ergodis first.
- **Tracked checksum manifest:** `notes/C1444/SHA256SUMS` (17 entries; full hashes and byte counts in §2.3 below).

---

## 1. Executive Summary

Three high-EV moves were executed on `C1444`:

1. **Move 1 (Repeatability Ingestion & Proof Audit):** Adapted all 5 upstream stdlib Python scripts (`verify.py`, `verify_strategies.py`, `integrate.py`, `decode.py`, `tower.py`) plus the 4 upstream GHZ witness tables (`ghz_r3.txt`..`ghz_r6.txt`, SHA-256 identical to upstream) into a side-effect-free, canonical-JSON bundle under `notes/C1444/` gated by `run_bundle.py --check`. Spot-checked all 6 theorems of `report.tex` line by line: all 6 proofs are sound.
   - **Key finding from full-text comparison against BKM (`arXiv:2211.13741`):** `report.tex` Lemma 3 achieves $\mathrm{val}(\mathrm{GHZ}^{\otimes r}) \le c \cdot 2^{-r/25}$ in 10 lines via a single Cauchy–Schwarz step on $S = A \cup B \cup C$, Reiher–Schoen BSG (`arXiv:2308.10245` Thm 1.2, explicit constant $2^{33}\varepsilon^{-9}$), Petridis Plünnecke–Ruzsa, and the disjoint-translate trick $S' + p\cdot S' \subseteq (p+1)S'$. By contrast, BKM's FOCS 2023 proof pays two Cauchy–Schwarz steps plus Gowers's Freiman-8 homomorphism lemma to obtain $2^{-r/1028 + O(1)}$. Thus Lemma 3 is a **41× explicit exponent improvement over BKM** ($1/25$ vs $1/1028$) while simultaneously generalizing uniformly to every finite commutative local ring $(R, \mathfrak{m}, \F_q)$ with $p \ne 0$, independent of $|R|$ and ramification index.
2. **Move 2 (Literature & Priority Audit):** Verified every citation in `report.tex` (including all three 2026 arXiv preprints: `arXiv:2610.30455`, `arXiv:2608.16439`, `arXiv:2603.08016`) and cached 5 load-bearing PDFs in `/tmp/persistent/tavis/lit-search/`. **2 sources were read at full text** (`arXiv:2211.13741`, `arXiv:2308.10245`), **3 at partial text** (`arXiv:2304.01608`, `arXiv:2610.30455`, `arXiv:2603.08016`), and **4 at abstract/metadata level**. No pre-emption was located for the two-way projective-lifting $\leftrightarrow$ parallel-repetition transfer, the uniform local-ring dichotomy, the 4-line + 1-arithmetic-bit dual presentation, the rank-5 extremum $P_5 = 100$, or the full-threshold local/tower decoders. MathSciNet is explicitly recorded as **NOT COVERED**.
3. **Move 3 (All-$q$ Extension — Analytic Theorems + Exact Certificates for $q = 2, 3, 4, 5$):** Generalized the deformation-code distance, local patch decoder, and all-order Hensel tower decoder from binary $\PG(r-1, 2)$ over $\Z/2^n$ to **every finite field $\F_q$ and every Witt tower $W_n(\F_q)$** (in particular $\Z/p^n$), with complete self-contained analytic proofs (Lemmas A–B and Theorems G1–G2 below). Furthermore, exact linear-algebra computation uncovered a striking **Desarguesian cohomology collapse**: although on a single plane $\PG(2, \F_q)$ the internal codimension is $(q-2)(q^2-2) + 1$ ($1, 8, 29, 70$ for $q = 2, 3, 4, 5$), in $\PG(3, \F_q)$ the exterior plane checks alone have rank $\dim E_4^{(q)} - \dim C_4^{(q)} - 1$ for every tested $q \in \{2, 3, 4\}$ (including the non-prime Galois ring $\mathrm{GR}(4,2) = W_2(\F_4)$!), collapsing $\dim_{\F_q} H^1_{\mathrm{ext}}(\PG(3, \F_q)) = 1$, spanned by the Witt-vector carry cocycle $\kappa^{(q)}$.

---

## 2. Move 1 — Repeatability Bundle & Upstream Verification

### 2.1 Verified Upstream Replay Counts

All 6 certificates in `notes/C1444/results/` regenerate deterministically under `python3 notes/C1444/run_bundle.py --check` (stdlib Python 3, zero external dependencies):

| Module | Result file | What it certifies | Trusted boundary / limits |
|---|---|---|---|
| `code/verify.py` | `results/verify.json` | Exact small-game carry optima $(p,r)=(2,1): 3/4$, $(2,2): 10/16$, $(3,1): 7/9$; exact tag-embedding equality (`wins == preserved`); symmetric integral lift $P_r = 4, 20, 100, 381$ ($r=3..6$) and 8-sign identity $\sum = 12P + 12(N-1) + 8$ across 10 seeded random controls per rank (`seed=20261210`). | Exact enumeration only for $(2,1),(2,2),(3,1)$; finite controls for $r=3..6$. |
| `code/verify_strategies.py` | `results/ghz_witnesses.json` | Exhaustive check of both XOR and $(\Z/4)^r$ ring predicates on all $4^r$ ordered inputs for `data/ghz_r{3,4,5,6}.txt`: $31/64$, $106/256$, $328/1024$, $1114/4096$ ($\lambda \ge 0.804922759$, growth base $1114^{1/6} \approx 3.219691 > 3$). | Certified lower witnesses only; not optimality proofs for $r \ge 3$. |
| `code/integrate.py` | `results/integrate.json` | Constructive hyperplane integrator: 100 exact recoveries and 100 single-block corruption rejections for each $r \in \{3,4,5,6\}$ (`seed=20261210`). | Finite randomized checks supporting the analytic theorem of `rank5_report.pdf`. |
| `code/decode.py` | `results/decode.json` | 954 threshold-correct line decodes ($56, 280, 324, 294$ for $r=3..6$; full-word decode at $r=5$) at $2e+s = d_{\min}-1$, plus exact half-distance midpoint ambiguity witnesses (`seed=144`). | Finite randomized trials supporting `report.tex` Thm 5. |
| `code/tower.py` | `results/tower.json` | 16 complete nonlinear framed Hensel tower reconstructions mod $2^n$ across $(r,n)\in\{(3,5),(4,4),(5,3)\}$ at $2e+s = d_{\min}-1$ plus last-digit minimum-distance witnesses (`seed=20261210`). | Requires complete framed vector-valued residuals, not incidence support alone. |
| `code/general_q_check.py` | `results/general_q_check.json` | General-$q$ dimensions ($q=2,3,4,5$), exact $\PG(2,3)$ & $\PG(2,5)$ plane minimum weights, exact $\dim H^1_{\mathrm{ext}}(\PG(3,\F_q)) = 1$ for $q=2,3,4$ with direct generator-rank + explicit matrix orthogonality $H_{\mathrm{ext}} \cdot (C_4^{(q)} \oplus \F_q \kappa^{(q)}) = 0$ and per-plane Witt-carry check, mod-$3^n$ distance witnesses ($d_{\min}=3,12$), and 10/10 mod-$3^4$ Hensel tower reconstructions on $\PG(2,3)$ at $2e+s=2<3$. | Exact linear algebra for listed $(q,r)$ with explicit matrix orthogonality cross-check; analytic proofs for all $q$ in §4 below. |

### 2.2 Proof Spot-Check & Upstream Scope Notes

- **Theorem 1 (Two-way GHZ/line transfer):** Sound. Note an immediate sharpenable observation in §4: even the *exact* $r=2$ GHZ optimum $v_2 = 10/16$ already gives growth base $4\sqrt{10/16} = \sqrt{10} \approx 3.1623 > 3$, refuting asymptotic optimality of the $S_r$-symmetric integral construction without needing any heuristic rank-6 search.
- **Theorem 2 (Finite-pattern transfer over local rings):** Sound. Because $C$ is simple (nonzero, pairwise nonproportional columns), all points $(C_i, x)$ ($i \in [m], x \in k^r$) are strictly distinct projectively in $\PG(d+r-1, k)$, and $[I_d; A]$ is injective for every $A \in k^{r \times d}$. Finiteness of $\mathcal{T}$ holds because $R, d, m$ are fixed.
- **Lemma 3 (Uniform carry obstruction) & Theorem 4 (Arithmetic dichotomy):** Sound. Verified against full text of Reiher–Schoen (`arXiv:2308.10245` Thm 1.2): for $\varepsilon \in (0, 1/2)$, $|A'| \ge (1-\varepsilon) K^{-1/2} |A|$ and $|A' - A'| \le 2^{33}\varepsilon^{-9} K^4 |A'|$. Choosing $\varepsilon = 1/4$ gives explicit constant $c = 2^{51}$ in Lemma 3. Petridis's Plünnecke–Ruzsa inequality applied to $A = -S', B = S'$ with $|A + B| = |S' - S'| \le D|S'|$ yields $|(p+1)S'| \le D^{p+1}|S'|$. The local-ring non-zero-divisor check ($p(a-b)=0 \implies a \equiv b \pmod{\mathfrak{m}^r}$ since $R \setminus \mathfrak{m} = R^\times$ and $p \ne 0$) plus $p \in \mathfrak{m}$ makes distinct residue translates of $p\cdot S'$ disjoint, yielding $(|S'|/3)^2 \le |(p+1)S'| \le D^{p+1}|S'|$ and $\gamma_R(r) \le c_p q^{-r/(8p+9)}$.
- **Theorems 5 & 6 (Local patch & nonlinear Hensel tower decoders):** Sound.
- **Excluded upstream C++ files:** Upstream `ghz_search.cpp` and `search.cpp` are intentionally excluded from the deterministic repeatability bundle because the upstream README notes their heuristic search paths depend on C++ STL PRNG and floating-point implementation details; only the exact witness tables `data/ghz_r{3..6}.txt` are load-bearing and independently verified on all $4^r$ inputs by `code/verify_strategies.py`.
- **Provenance boundary:** `background/rank5_report.pdf` is included only as a compiled PDF in the upstream zip; its LaTeX source and rank-4 boundary census scripts (`hyperplanes.py`, `hyperplane_bounds.cpp`, `independent_census.cpp`) are not yet ingested.

### 2.3 Tracked Artifact Manifest (`notes/C1444/SHA256SUMS`)

| Path (under `notes/C1444/`) | Bytes | SHA-256 |
|---|---:|---|
| `run_bundle.py` | 4591 | `ad5c8a07f470c4e4ae536011bb03b62336483bd0c76dc524a79b4628ad718d6c` |
| `code/decode.py` | 7048 | `2db12427cf2e563f075f7dcfd122b1fcaf02e536e4fb1e90f7da6cef3e1b9864` |
| `code/general_q_check.py` | 38927 | `b67c8793c464d2a2665e17462ab0903a6e1e879b3c4414bd43739566a02ae943` |
| `code/integrate.py` | 3932 | `94d20eedbf05b9cb1f6a2b7b2eb23d66bf58d50f370dfdd342b1135d07592308` |
| `code/tower.py` | 4091 | `4a529270bfe4314848d520fe763c479255a02a939836d5795588cb6eb6e89e9c` |
| `code/verify.py` | 5780 | `d793531fe03a5bffecc4075299dbf807e6aa9b232623cf041100c8fe8ed67d62` |
| `code/verify_strategies.py` | 1829 | `bbed33b0e526ce3d690c8020a03c74e3a290a2067269da9e104a0fa13dc00de9` |
| `data/ghz_r3.txt` | 190 | `94786237647d4007b010c1e04ed0b7c58e8b46a3bb0ec9548dd226114f24fb93` |
| `data/ghz_r4.txt` | 606 | `8ade2822ad2b13455ae50801565025df921cbd77eeb40ffa966386fd3d6fa1e7` |
| `data/ghz_r5.txt` | 5518 | `55abaf51b339d3763646d9154191f57daad0ba331c64fe76e55cd4bc361d5e61` |
| `data/ghz_r6.txt` | 39057 | `bcbfbb8e6d7195164ff517ad3a78b3275a2244808a8357898c6a67a90d28c1e6` |
| `results/decode.json` | 1202 | `9915aebaeb4d770add4297eeb91d7af4ec05c465040774449c89c4792e557d32` |
| `results/general_q_check.json` | 3786 | `84e7b519dc34b42d30e160af913a195f29719295c8ad8e1d5e13b3dc6d2b7b0e` |
| `results/ghz_witnesses.json` | 6089 | `2b4405558e0f44d2fb99aa9b89ff122f4c4028e622bf47169e2c7c9161d48eea` |
| `results/integrate.json` | 486 | `f770a6e40131b47cd7dd211104a20ac3af9d652e12e005c7eadc6f9f5859eeff` |
| `results/tower.json` | 622 | `e673e6156240992887a7536a1c46b65331f242c49fbd09284f10c486a43a51ad` |
| `results/verify.json` | 2883 | `d2dd3005365ab991d8861406869be8687808682fdfd28378de26ca6f59a8610d` |

---

## 3. Move 2 — Literature & Priority Audit

**Read-depth summary:** Of 9 cited/consulted works recorded below, **2 were read at full text**, **3 at partial text**, and **4 at abstract/metadata only**.

### 3.1 Source Register

| Source | Identifier & Cache Key / SHA-256 | Version | Read Depth | Findings Relevant to C1444 |
|---|---|---|---|---|
| Braverman–Khot–Minzer (2022/2023/2026), *Parallel Repetition for the GHZ Game: Exponential Decay* | `arXiv:2211.13741` (FOCS 2023; SICOMP 2026) · cached `arXiv:2211.13741` · `4a75a57f6806b7f63a73c58b8e86720a5092896bceb7e030796ad85e82115446` | arXiv v1 preprint (7 pp.) | `full text` (§§1–2, all 7 pages) | Establishes the $(\Z/4)^n$ section view of GHZ (Lem 1.2) and proves $\mathrm{val}(\mathrm{GHZ}^{\otimes n}) \le 2^{-n/1028 + O(1)}$ via 2 Cauchy–Schwarz steps + Gowers Freiman-8 lemma (Lem 2.7). Does **not** discuss projective lifting, finite local rings, or the direct $S' + p\cdot S'$ bound yielding $2^{-n/25}$. |
| Reiher–Schoen (2023/2024), *Note on the theorem of Balog, Szemerédi, and Gowers* | `arXiv:2308.10245` (Combinatorica 44, 2024, 691–698) · cached `arXiv:2308.10245` · `f4ca64f6d957175691b755dd0cc56a2d5f2c60b25dfaa86b34722c145ef13d16` | arXiv v2 preprint (7 pp.) | `full text` (§§1–3, all 7 pages) | Theorem 1.2 gives $|A'| \ge (1-\varepsilon) K^{-1/2}|A|$ and $|A'-A'| \le 2^{33}\varepsilon^{-9} K^4 |A'|$ for $\varepsilon \in (0, 1/2)$, matching `report.tex` Lem 3 exactly at $\varepsilon = 1/4$. |
| Braverman–Minzer (Oct 2026), *Parallel Repetition for $k$-Player XOR Games* | `arXiv:2610.30455` · cached `arXiv:2610.30455` · `a4654cf7f839690670ce7675fa3fe730b5d220697df14cde227412b3287817f4` | arXiv v1 preprint (18 pp.) | `partial` (Abstract, §§1.1–1.3.2, pp. 1–5) | Proves $\mathrm{val}(\Psi^{\otimes n}) \le (1-\varepsilon(\Psi))^n$ for all $k$-XOR games over $\F_p$ (and finite abelian groups) with $\mathrm{val}(\Psi) < 1$ via commuting-value relaxation + Cauchy–Schwarz tensorization. Does not address projective lifting, arbitrary finite local rings, or ramification-independent explicit rates. |
| Dikstein–Dinur (2023/2024), *Coboundary and cosystolic expansion without dependence on dimension or degree* | `arXiv:2304.01608` (ECCC TR23-043; RANDOM 2024) · cached `arXiv:2304.01608` · `6cf12eced4bdaadc367d22dc84498614d9ea345e549067478c2553368e2ab0af` | arXiv preprint (48 pp.) | `partial` (Abstract & Intro/Overview, lines 1–430, targeted search for coefficient model) | Proves dimension-free coboundary/cosystolic expansion for $\mathrm{SL}_n(\F_q)$ spherical buildings with **constant** coefficient groups $\Gamma$ (abelian for $k$-chains, non-abelian for $1$-chains). Does not treat non-constant quotient/tangent-bundle sheaves $V/\langle x\rangle \to V/L$ with nontrivial $H^1$. |
| Imamura–Shiromoto (Mar 2026), *On Representing Matroids via Modular Independence* | `arXiv:2603.08016` · cached `arXiv:2603.08016` · `94d93ffe47fddd699e2f903f6f6b9fab55501608c86004d977de4c6c0f73b4f0` | arXiv v2 preprint (41 pp.) | `partial` (Abstract, §§1–2.1, pp. 1–4) | Studies exact matrix representation of matroids over local/chain rings via modular independence (Vámos over $\Z/8$, excluded minors for $\F_4$ over $\Z/4$). Does not study asymptotic incidence-survival fractions of $\PG(r-1,q)$ or parallel repetition. |
| Ambainis (Aug 2026), *Optimal bounds on the classical value of the repeated CHSH game* | `arXiv:2608.16439` | web search metadata/abstract | `abstract/metadata only` | Settles exact classical asymptotic value $((1+\sqrt{5})/4)^n$ for repeated 2-player CHSH; does not solve 3-player GHZ. |
| Bhangale–Braverman–Khot–Liu–Minzer (2024), *Parallel repetition for 3-player XOR games* | `arXiv:2408.09352` | web search metadata/abstract | `abstract/metadata only` | Exponential decay for 3-XOR games with no $(\Z,+)$ embedding; superseded in scope by `arXiv:2610.30455`. |
| Baker–Lorscheid (2025), *Lift theorems for representations of matroids over pastures* | `doi:10.1016/j.jctb.2024.08.004` (JCTB 2025) | `rank5_report.pdf` citation + web search metadata | `abstract/metadata only` | Exact lifting of fixed matroid representations over pastures; does not treat approximate/asymptotic incidence preservation of $\PG(r-1,q)$ over local rings. |
| Clarke–Masiero–Mohammadi (2024), *Liftable Point-Line Configurations* | `doi:10.3390/math12193041` (Mathematics 12, 2024, 3041) | `rank5_report.pdf` citation | `secondary only` (`rank5_report.pdf` §7.4) | Realization-space equations for liftable point-line configurations; distinct problem from max-preserved lines mod $p^2$. |

### 3.2 Screened Search Queries & Coverage Statement

- **Targeted web searches run (2026-12-11, screening top result sets by title/abstract/snippet):**
  1. `"GHZ" "parallel repetition" ("projective" OR "Hjelmslev" OR "local ring" OR "Fano") lifting`
  2. `"GHZ game" "parallel repetition" ("10/16" OR "31/64" OR "5/8" OR "0.80" OR "lower bound") classical value`
  3. `("Pasch" OR "Fano") "deformation code" OR ("projective space" "modulo 4" "lines preserved" OR "broken lines")`
  4. `"GHZ" "parallel repetition" ("Reiher" OR "2^{-n/" OR "1028" OR "exponent" OR "simpler proof" OR "Plunnecke")`
  5. `"tangent bundle" OR "quotient" "coboundary expansion" "spherical building" OR "PG(n,2)" OR "Fano" "four-line" OR "Pasch"`
- **Outcome:** Searched and found no prior theorem establishing (a) the two-way projective-lifting $\leftrightarrow$ parallel-repetition transfer, (b) the uniform $p=0$ vs $p \ne 0$ local-ring dichotomy with $q^{-r/(8p+9)}$ rate, (c) the 4-line + 1-arithmetic-bit dual presentation or its all-$q$ Witt-carry cohomology collapse, (d) the rank-5 optimum $P_5 = 100$, or (e) the full-threshold local patch and all-order framed Hensel tower decoders.
- **Coverage gaps (explicitly NOT COVERED):** MathSciNet (institutional auth unavailable); zbMATH / OpenAlex / Crossref / Semantic Scholar three-service forward-citation count closure on BKM (`arXiv:2211.13741`) and Dikstein–Dinur (`arXiv:2304.01608`) has not yet been run. Keep "to our knowledge" phrasing until that citation-graph pass is closed before submission.

---

## 4. Move 3 — All-$q$ Generalization: Analytic Theorems & Witt-Carry Cohomology Collapse

Let $q = p^k$ be any prime power, $V = \F_q^r$ ($r \ge 3$), and $R_n = W_n(\F_q)$ the length-$n$ Witt ring (in particular $\Z/p^n$ when $q = p$, and Galois ring $\mathrm{GR}(4,2)$ when $q = 4, n = 2$). Fix a canonical representative $x \in V \setminus \{0\}$ for each projective point $X = \langle x \rangle \in \PG(V)$ and standard lifts $\hat{x} \in R_n^r$. First-order perturbations of lifts modulo $p^2$ live in the tangent bundle $\bigoplus_{X} V/X$. On each line $L = \langle x_0, y_0 \rangle$ with remaining $q-1$ points $z_c = \lambda_c^{-1}(x_0 + c y_0)$ ($c \in \F_q^\times$), the incidence-defect block lives in $(V/L)^{q-1}$, with homogeneous coboundary
$$(\delta h)_{L;c} = \lambda_c h_{z_c} - h_{x_0} - c h_{y_0} \pmod L \in V/L$$
and arithmetic carry cocycle $\kappa^{(q)}_{L;c} = p^{-1}(\hat{x}_0 + \hat{c}\hat{y}_0 - \hat{\lambda}_c \hat{z}_c) \pmod L$. Let $C_r^{(q)} = \operatorname{im}\delta \subset E_r^{(q)} = \bigoplus_L (V/L)^{q-1}$.

### 4.1 Analytic Proofs for Every Prime Power $q \ge 2$

**Lemma A (Exterior scalar minimum block weight on $\PG(2, \F_q)$).** *Let $g : \F_q^3 \to \F_q$ be homogeneous of degree $1$ with $g(0)=0$. If $g$ is not $\F_q$-linear on $\F_q^3$, then $g|_L$ fails to be linear on at least $q+1$ lines of $\PG(2, \F_q)$, with equality iff the broken lines form a pencil through a single point.*

*Proof.* Suppose $g$ has at most $q$ broken lines. Since each line covers $q+1$ points, the broken lines cover at most $q(q+1) = q^2+q < q^2+q+1$ points, so some point $x_0$ lies on no broken line (all $q+1$ lines through $x_0$ are preserved). Since $q^2 > q$ for all $q \ge 2$, among the $q^2$ lines avoiding $x_0$ there is a preserved line $L^*$. Subtract the unique linear functional $\ell : \F_q^3 \to \F_q$ agreeing with $g$ on $x_0$ and $L^*$. For every $y \ne x_0$, the preserved line $\langle x_0, y\rangle$ meets $L^*$ at a point $z$, and $g-\ell$ is linear on $\langle x_0, z\rangle$ and vanishes at both $x_0$ and $z$, hence vanishes at $y$. Thus $g = \ell$, contradiction. If weight equals $q+1$, $q+1$ non-concurrent lines cover strictly fewer than $1 + (q+1)q = q^2+q+1$ points, so a clean point $x_0$ still exists unless the $q+1$ broken lines form a pencil. $\square$

**Lemma B (Internal homogeneous minimum block weight on $\PG(2, \F_q)$).** *For every prime power $q \ge 2$, the internal deformation code $C_3^{(q)}$ on $\PG(2, \F_q)$ has exact minimum block weight $q$.*

*Proof.* Suppose $h = (h_x \in V/\langle x\rangle)$ has at most $q - 1$ broken lines. The broken lines cover at most $(q-1)(q+1) = q^2 - 1$ points, leaving at least $q + 2$ clean points (every line through them is preserved). Since any line has only $q+1$ points, choose three non-collinear clean points $e_1, e_2, e_3$, take them as the standard basis, and subtract the unique $M \in \mathfrak{pgl}_3(\F_q)$ setting $h_{e_1} = h_{e_2} = h_{e_3} = h_{(1,1,1)} = 0$.
For each $(1,b,c)$ with $b,c \in \F_q^\times$, write $h_{(1,b,c)} \equiv (0, u(b,c), v(b,c)) \pmod{(1,b,c)}$.
- Preservation of $\langle e_3, (1,b,0)\rangle$ (covector $(b,-1,0)$) forces $u(b,c) = u(b)$ and $h_{(1,b,0)} \equiv (0,u(b),0)$.
- Preservation of $\langle e_2, (1,0,c)\rangle$ (covector $(c,0,-1)$) forces $v(b,c) = v(c)$ and $h_{(1,0,c)} \equiv (0,0,v(c))$.
- Preservation of $\langle e_1, (0,1,t)\rangle$ on $(1, b, tb) = e_1 + b(0,1,t)$ (covector $(0,t,-1)$) gives $t u(b) - v(tb) = b\, w(t)$ for $w(t) = (0,t,-1)\cdot h_{(0,1,t)}$.

From $h_{(1,1,1)} = 0$, $u(1) = v(1) = 0$. Setting $b = 1$ gives $w(t) = -v(t)$, so $v(tb) = b v(t) + t u(b)$ for all $b,t \in \F_q^\times$. Symmetry in $(b,t)$ gives $t(u(b)-v(b)) = b(u(t)-v(t))$; setting $t=1$ forces $u(b) = v(b)$ for all $b \in \F_q^\times$. Dividing $v(tb) = b v(t) + t v(b)$ by $tb$ shows $D(t) := v(t)/t$ is a group homomorphism $D : (\F_q^\times, \cdot) \to (\F_q, +)$. Because $\gcd(q-1, q) = 1$, $D \equiv 0$, hence $u \equiv v \equiv w \equiv 0$ and $h \equiv 0$ on every point of $\PG(2, \F_q)$. Conversely, perturbing one non-frame point $h_x$ in one direction $u \notin \langle x\rangle$ preserves $\langle x, u\rangle$ and breaks the other $q$ lines through $x$. $\square$

**Theorem G1 (All-$q$ exact minimum block distance & full-threshold local patch decoder).** *For every prime power $q \ge 2$ and every $r \ge 3$, let $t = (q^{r-2}-1)/(q-1)$ be the number of planes through a line. Then:*
1. *$d_{\min}(C_r^{(q)}) = q \cdot t = q\frac{q^{r-2}-1}{q-1}$.*
2. *For any received word $w$ of known affine class with $e$ erroneous line blocks and $s$ erased line blocks satisfying $2e + s < q t$, the separable plane patch-score minimizer $S_L(a)$ recovers the unique true coordinate $d_L$ at every line $L$ (in time polynomial in $q^r$ for fixed $q$).*
3. *For complete words ($s=0$) at block distance $e \ge 1$, a uniform random plane $P$ rejects with probability at least $\frac{e}{L_r^{(q)}}\max\big(0, 1 - \frac{1 + \lfloor(e-1)/q\rfloor}{t}\big)$.*

*Proof.* For any nonzero difference $\Delta_L = a - d_L \in (V/L)^{q-1}$, let $k = \dim_{\F_q}\operatorname{span}(\Delta_{L;c} : c \in \F_q^\times) \ge 1$.
- If $k = 1$, $\Delta_L$ lies in $P_0/L$ for a unique plane $P_0 \supset L$ (contributing $\ge q-1$ other nonzero blocks by Lemma B) and has nonzero exterior projection in all other $t-1$ planes $P \supset L$ (each contributing $\ge q$ other nonzero blocks by Lemma A), giving at least $1 + (q-1) + q(t-1) = qt$ disjointly supported nonzero blocks on the star of $L$.
- If $k \ge 2$, $\Delta_L$ has nonzero exterior projection in *all* $t$ planes $P \supset L$, giving at least $1 + qt > qt$ nonzero blocks!

Thus every wrong candidate $a \ne d_L$ has patch score $\ge qt - s - e > e \ge S_L(d_L)$, proving both (1) and (2); single-point perturbation attains $qt$. Item (3) follows by counting rejecting plane incidences per erroneous line (at most 1 internal-only valid plane, every other valid plane requiring $\ge q$ additional erroneous blocks). $\square$

**Theorem G2 (All-$q$, all-order nonlinear $W_n(\F_q)$ Hensel tower decoder).** *For every prime power $q \ge 2$, $r \ge 3$, and $n \ge 2$, the code of complete framed line residuals over $W_n(\F_q)$ (in particular $\Z/p^n$) has exact minimum block distance $q\frac{q^{r-2}-1}{q-1}$, and digit-by-digit Hensel decoding recovers the unique normalized lift modulo $p^n$ from $e$ errors and $s$ erasures whenever $2e + s < q\frac{q^{r-2}-1}{q-1}$.*

*Proof.* Identical to `report.tex` Theorem 6: the $p$-adic differential at digit $p^k$ is the homogeneous map $\delta$ over $\F_q$; observations disagreeing modulo $p^k$ are erased (never increasing $2e+s$); Theorem G1 recovers the exact digit $d^{(k)} \in C_r^{(q)}$; and solving the full-rank linear system $\delta h^{(k)} = d^{(k)}$ updates the lift modulo $p^{k+1}$. $\square$

### 4.2 Discovery: Desarguesian Exterior-Check Cohomology Collapse ($H^1_{\mathrm{ext}} \cong \F_q \cdot \kappa^{(q)}$)

On a single projective plane $\PG(2, \F_q)$, the codimension of $C_3^{(q)}$ is
$$\dim(C_3^{(q)})^\perp = (q^2 + q + 1)(q - 1) - 2(q^2 + q - 3) = (q - 2)(q^2 - 2) + 1$$
($1, 8, 29, 70$ for $q = 2, 3, 4, 5$). Only at $q = 2$ do the $(q-2)(q^2-2)$ non-Desarguesian infinitesimal plane deformations vanish.

Yet as soon as $r = 4$ ($\PG(3, \F_q)$), exact Gaussian elimination (`results/general_q_check.json`) proves that **all non-arithmetic internal plane checks are implied by the exterior plane checks alone**:

| Field $\F_q$ | Lift ring $W_2(\F_q)$ | $\dim E_4^{(q)}$ | $\dim C_4^{(q)}$ | Full dual dim | Exterior checks rank | $\dim_{\F_q} H^1_{\mathrm{ext}}$ | Planes verifying $\kappa^{(q)} \in \ker(\mathrm{ext})$ |
|---|---|---|---|---|---|---|---|
| $\F_2$ | $\Z/4$ | 70 | 30 | 40 | 39 | **1** | 15 / 15 |
| $\F_3$ | $\Z/9$ | 520 | 105 | 415 | 414 | **1** | 40 / 40 |
| $\F_4$ | $\mathrm{GR}(4,2)$ | 2142 | 240 | 1902 | 1901 | **1** | 85 / 85 |

Moreover, the inclusion $\kappa^{(q)} \in \ker(\text{exterior plane checks})$ holds analytically for **all $q$ and all $r \ge 3$** in two lines: lifting $a \in \operatorname{ann}(P)$ to $\hat{a} \in W_2(\F_q)^r$, $\hat{a}\cdot \hat{v} = p\, g_a(v)$ defines $g_a : \PG(P) \to \F_q$ whose line coboundary equals $a(\kappa^{(q)}_{L;c})$. Conceptually, for $r \ge 4$ Desargues's theorem forces any infinitesimal thickening annihilated by exterior plane checks to arise from a square-zero commutative ring extension of $\F_q$ by $\F_q$, classified by André–Quillen cohomology $H^2_{\mathrm{AQ}}(\F_q, \F_q) \cong \F_q$ (1-dimensional because $\F_q$ is perfect, generated by $W_2(\F_q)$).

---

## 5. `ej` + `tt` Closeout & Mystery Ledger

| Mystery / Open Feature | Status after `ej`+`tt` pass | Evidence gap / next owning move |
|---|---|---|
| **M1. Lemma 3 vs BKM exponent** ($1/25$ vs $1/1028$) | **Settled** — verified against full text of `arXiv:2211.13741` and `arXiv:2308.10245` Thm 1.2 (explicit constant $c = 2^{51}$ at $\varepsilon = 1/4$). | Check whether a direct 3-set Plünnecke/BSG refinement improves $1/(8p+9)$ further, and run 3-service citation-graph closure on BKM before claiming the best explicit GHZ exponent in print. |
| **M2. All-$q$ exterior-check cohomology collapse** ($H^1_{\mathrm{ext}}(\PG(r-1,\F_q)) = \F_q \cdot \kappa^{(q)}$ for $r \ge 4$) | **Discovered & certified** for $q = 2, 3, 4$ at $r = 4$; $\kappa^{(q)} \in \ker(\text{ext})$ proved for all $q, r$; conceptual link to Desargues + $H^2_{\mathrm{AQ}}(\F_q, \F_q) \cong \F_q$ identified. | **Open proof target:** write an elementary all-$q$, all-$r \ge 4$ proof (Desargues $r=4$ base case + hyperplane induction for $r \ge 5$, extending the all-$q$ scalar integration lemma). |
| **M3. Minimum dual block supports of $(C_4^{(q)})^\perp$ for $q \ge 3$** | **Open** — for $q=2$ they are 4-line Pasch quadrilaterals spanning the exterior dual; the exact minimum block weight and geometry for $q \ge 3$ is not yet computed. | Small exact computation on $\PG(2,3)$ exterior dual ($16$-dim nullspace on 13 lines) to find minimum dual block weight and geometric characterization. |
| **M4. Dimension-independent coboundary expansion of $V/\langle x\rangle \to V/L$** | **Boundary pinned** — full-text/intro check of Dikstein–Dinur (`arXiv:2304.01608`) confirms it treats only constant coefficient groups $\Gamma$; our near-codeword bound extends to all $q$ (Thm G1(3)). | **Open proof target:** test whether Dikstein–Dinur color-restriction + short cones adapts to the tangent-quotient sheaf $V/\langle x\rangle \to V/L$ (mod $\F_q \kappa^{(q)}$). |
| **M5. Exact classical GHZ values $v_3, v_4$ and rank-5/6 lifting optima** | **Open** — `verify.py` certifies $v_1=3/4, v_2=10/16$; $r=3..6$ are lower witnesses only; note $v_2 = 10/16$ already beats the symmetric base-3 ceiling ($\sqrt{10} > 3$). | Candidate Ergodis exact search targets: exact $v_3(\mathrm{GHZ})$, rank-5 optimizer uniqueness (slack-900 budget), rank-6 interval $[248, 270]$. |
| **M6. Missing source/code of `background/rank5_report.pdf`** | **Open provenance boundary** — PDF only in upstream zip. | Locate/ingest preceding rank-5 packet zip if available, or re-derive the rank-4 $2^{30}$ boundary census independently under `C1444`. |
