# C1444 — Deformation Ceiling & General-q Projective Deformation Codes: Ingestion, Priority Audit, and All-q Upgrade

- **Date:** 2026-12-11
- **Lane:** `gem-mining`
- **Card:** `notes/C1444/index.org`
- **Upstream source:** `~/Downloads/deformation_ceiling_research_packet.zip` (SHA-256 `adc4b95553eb19288478b84a507faa6803e2fd36e85db06addd8b6ede5b2b89f`; 21/21 internal `SHA256SUMS` verified independently)
- **Replay command (from repo root; since §6, `code/collapse_allq.py` needs python-flint 0.9.0 (FLINT, LGPL), run through uv):**
  ```sh
  uv run --no-project --with python-flint==0.9.0 python notes/C1444/run_bundle.py --check
  ```
- **Pre-§6 replay (stdlib only; valid for the first six certificates):**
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
- **Tracked checksum manifest:** `notes/C1444/SHA256SUMS` (full hashes and byte counts in §2.3 below).

---

## 1. Executive Summary

Three high-EV moves were executed on `C1444` in the first session, followed by the Rank 1 push in the second:

1. **Move 1 (Repeatability Ingestion & Proof Audit):** Adapted all 5 upstream stdlib Python scripts (`verify.py`, `verify_strategies.py`, `integrate.py`, `decode.py`, `tower.py`) plus the 4 upstream GHZ witness tables (`ghz_r3.txt`..`ghz_r6.txt`, SHA-256 identical to upstream) into a side-effect-free, canonical-JSON bundle under `notes/C1444/` gated by `run_bundle.py --check`. Spot-checked all 6 theorems of `report.tex` line by line: all 6 proofs are sound.
   - **Key finding from full-text comparison against BKM (`arXiv:2211.13741`):** `report.tex` Lemma 3 achieves $\mathrm{val}(\mathrm{GHZ}^{\otimes r}) \le c \cdot 2^{-r/25}$ in 10 lines via a single Cauchy–Schwarz step on $S = A \cup B \cup C$, Reiher–Schoen BSG (`arXiv:2308.10245` Thm 1.2, explicit constant $2^{33}\varepsilon^{-9}$), Petridis Plünnecke–Ruzsa, and the disjoint-translate trick $S' + p\cdot S' \subseteq (p+1)S'$. By contrast, BKM's FOCS 2023 proof pays two Cauchy–Schwarz steps plus Gowers's Freiman-8 homomorphism lemma to obtain $2^{-r/1028 + O(1)}$. Thus Lemma 3 is a **41× explicit exponent improvement over BKM** ($1/25$ vs $1/1028$) while simultaneously generalizing uniformly to every finite commutative local ring $(R, \mathfrak{m}, \F_q)$ with $p \ne 0$, independent of $|R|$ and ramification index.
2. **Move 2 (Literature & Priority Audit):** Verified every citation in `report.tex` (including all three 2026 arXiv preprints: `arXiv:2610.30455`, `arXiv:2608.16439`, `arXiv:2603.08016`) and cached 5 load-bearing PDFs in `/tmp/persistent/tavis/lit-search/`. **2 sources were read at full text** (`arXiv:2211.13741`, `arXiv:2308.10245`), **3 at partial text** (`arXiv:2304.01608`, `arXiv:2610.30455`, `arXiv:2603.08016`), and **4 at abstract/metadata level**. No pre-emption was located for the two-way projective-lifting $\leftrightarrow$ parallel-repetition transfer, the uniform local-ring dichotomy, the 4-line + 1-arithmetic-bit dual presentation, the rank-5 extremum $P_5 = 100$, or the full-threshold local/tower decoders. MathSciNet is explicitly recorded as **NOT COVERED**.
3. **Move 3 (All-$q$ Extension — Analytic Theorems + Exact Certificates for $q = 2, 3, 4, 5$):** Generalized the deformation-code distance, local patch decoder, and all-order Hensel tower decoder from binary $\PG(r-1, 2)$ over $\Z/2^n$ to **every finite field $\F_q$ and every Witt tower $W_n(\F_q)$** (in particular $\Z/p^n$), with complete self-contained analytic proofs (Lemmas A–B and Theorems G1–G2 below). Furthermore, exact linear-algebra computation uncovered a striking **Desarguesian cohomology collapse**: although on a single plane $\PG(2, \F_q)$ the internal codimension is $(q-2)(q^2-2) + 1$ ($1, 8, 29, 70$ for $q = 2, 3, 4, 5$), in $\PG(3, \F_q)$ the exterior plane checks alone have rank $\dim E_4^{(q)} - \dim C_4^{(q)} - 1$ for every tested $q \in \{2, 3, 4\}$ (including the non-prime Galois ring $\mathrm{GR}(4,2) = W_2(\F_4)$!), collapsing $\dim_{\F_q} H^1_{\mathrm{ext}}(\PG(3, \F_q)) = 1$, spanned by the Witt-vector carry cocycle $\kappa^{(q)}$.
4. **Rank 1 (second session, §6):** proved the all-$q$ hyperplane step and the reduction of the $r=4$ base to Lemma P (a $\GL_3$-invariance statement on $\PG(2,q)$). Lemma P is certified for $q \in \{2,3,4,5,7,8,9,11,13\}$, which gives $\dim H^1_{\mathrm{ext}} = 1$ for all $r \ge 4$ at those $q$. Also delivered: an all-$q$ constructive integrator, and the minimum dual weight $4$ (quadrilaterals) for all $q$.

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
| `code/collapse_allq.py` | 39613 | `42a75839db0e4e22c0dc0839c2958d72eaeb00704ab11b4b001e38f728d877ef` |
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
| `results/collapse_allq.json` | 7682 | `23ad5648cd6fe71e68df99d9cc6ac84ccf24f9552f7445fbd463c05732961eec` |
| `results/decode.json` | 1202 | `9915aebaeb4d770add4297eeb91d7af4ec05c465040774449c89c4792e557d32` |
| `results/general_q_check.json` | 3786 | `84e7b519dc34b42d30e160af913a195f29719295c8ad8e1d5e13b3dc6d2b7b0e` |
| `results/ghz_witnesses.json` | 6089 | `2b4405558e0f44d2fb99aa9b89ff122f4c4028e622bf47169e2c7c9161d48eea` |
| `results/integrate.json` | 486 | `f770a6e40131b47cd7dd211104a20ac3af9d652e12e005c7eadc6f9f5859eeff` |
| `results/tower.json` | 622 | `e673e6156240992887a7536a1c46b65331f242c49fbd09284f10c486a43a51ad` |
| `results/verify.json` | 2883 | `d2dd3005365ab991d8861406869be8687808682fdfd28378de26ca6f59a8610d` |
| `run_bundle.py` | 4801 | `df8229cf4b4e4e089ffc14b2fb901e6e05e574d5e60e5a70ccc0b74ac235dcf6` |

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
Indeed the three coordinate heights prescribe the off-diagonal entries of the matrix, and the fourth height prescribes the two independent diagonal differences. On a coordinate line the height stays in that line since its two coordinate points have height zero and the line is preserved. In particular $w(t)$ below detects the whole remaining height at $(0,1,t)$ modulo that point.

For each $(1,b,c)$ with $b,c \in \F_q^\times$, write $h_{(1,b,c)} \equiv (0, u(b,c), v(b,c)) \pmod{(1,b,c)}$.
- Preservation of $\langle e_3, (1,b,0)\rangle$ (covector $(b,-1,0)$) forces $u(b,c) = u(b)$ and $h_{(1,b,0)} \equiv (0,u(b),0)$.
- Preservation of $\langle e_2, (1,0,c)\rangle$ (covector $(c,0,-1)$) forces $v(b,c) = v(c)$ and $h_{(1,0,c)} \equiv (0,0,v(c))$.
- Preservation of $\langle e_1, (0,1,t)\rangle$ on $(1, b, tb) = e_1 + b(0,1,t)$ (covector $(0,t,-1)$) gives $t u(b) - v(tb) = b\, w(t)$ for $w(t) = (0,t,-1)\cdot h_{(0,1,t)}$.

From $h_{(1,1,1)} = 0$, $u(1) = v(1) = 0$. Setting $b = 1$ gives $w(t) = -v(t)$, so $v(tb) = b v(t) + t u(b)$ for all $b,t \in \F_q^\times$. Symmetry in $(b,t)$ gives $t(u(b)-v(b)) = b(u(t)-v(t))$; setting $t=1$ forces $u(b) = v(b)$ for all $b \in \F_q^\times$. Dividing $v(tb) = b v(t) + t v(b)$ by $tb$ shows $D(t) := v(t)/t$ is a group homomorphism $D : (\F_q^\times, \cdot) \to (\F_q, +)$. Because $\gcd(q-1, q) = 1$, $D \equiv 0$, hence $u \equiv v \equiv w \equiv 0$ and $h \equiv 0$ on every point of $\PG(2, \F_q)$. Conversely, perturbing one non-frame point $h_x$ in one direction $u \notin \langle x\rangle$ preserves $\langle x, u\rangle$ and breaks the other $q$ lines through $x$. $\square$

**Rank-three kernel (consequence of Lemma B).** With no broken lines the preceding subtraction leaves the zero height. Thus $\ker\delta$ on the rank-three point heights consists precisely of $x\mapsto Ax\bmod\langle x\rangle$, with $A$ unique modulo scalars. This is the only part of Lemma B used by the elementary proof of Lemma P. Theorem B in §6.4 is the separate rank-four reduction.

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
| **M2. All-$q$ exterior-check cohomology collapse** ($H^1_{\mathrm{ext}} = \F_q\kappa^{(q)}$, $r \ge 4$) | **Settled for $q \in \{2,3,4,5,7,8,9,11,13\}$ and all $r \ge 4$ (§6). The all-$q$ case is reduced to Lemma P**, via Lemma S, Theorem H (hyperplane step) and Theorem B (perspectivity reduction). There are direct cross-checks at $(3,5)$, $(2,5)$ and $(2,6)$. | **Update (§6.7):** Lemma P is now proved for every $q = p^k$ with $p \ge 5$, by reduction to $H^2(\GL_3(q),\mathfrak{pgl}_3)$ and the UGA VIGRE Algebra Group Theorem 1.2.5. The collapse therefore holds for all $q$ except $2^k$ ($k \ge 4$) and $3^k$ ($k \ge 3$). **Open:** an upper bound $\dim H^2(\SL_3(q), M) \le 1$ for $p \in \{2,3\}$.
| **M3. Minimum dual block supports of $(C_4^{(q)})^\perp$** | **Settled.** The minimum block weight is $4$ for every $q$. Weight-$4$ supports are exactly the planar quadrilaterals, and each carries exactly a $1$-dimensional space of exterior scalar words (analytic, §6.6). For $q = 2, 3$, all weight-$4$ words are exterior and span the exterior-check hyperplane of $C_4^\perp$ (rank $414/415$ at $q = 3$). | For $q \ge 4$, it is computed only that quadrilateral words exist. Whether they span all exterior checks, which would extend the "4-line + 1 arithmetic check" presentation to all $q$, is unchecked. That span is the scalar plane statement $(\operatorname{im}\delta_0)^\perp = \langle\text{quadrilaterals}\rangle$ on $\PG(2,q)$.
| **M4. Dimension-independent coboundary expansion of $V/\langle x\rangle \to V/L$** | **Boundary pinned** — full-text/intro check of Dikstein–Dinur (`arXiv:2304.01608`) confirms it treats only constant coefficient groups $\Gamma$; our near-codeword bound extends to all $q$ (Thm G1(3)). | **Open proof target:** test whether Dikstein–Dinur color-restriction + short cones adapts to the tangent-quotient sheaf $V/\langle x\rangle \to V/L$ (mod $\F_q \kappa^{(q)}$). |
| **M5. Exact classical GHZ values $v_3, v_4$ and rank-5/6 lifting optima** | **Open** — `verify.py` certifies $v_1=3/4, v_2=10/16$; $r=3..6$ are lower witnesses only; note $v_2 = 10/16$ already beats the symmetric base-3 ceiling ($\sqrt{10} > 3$). | Candidate Ergodis exact search targets: exact $v_3(\mathrm{GHZ})$, rank-5 optimizer uniqueness (slack-900 budget), rank-6 interval $[248, 270]$. |
| **M6. Missing source/code of `background/rank5_report.pdf`** | **Open provenance boundary** — PDF only in upstream zip. | Locate/ingest preceding rank-5 packet zip if available, or re-derive the rank-4 $2^{30}$ boundary census independently under `C1444`. |
| **M7. Monomial threshold in Lemma P** | **Open (new).** The monomial subgroup $T \rtimes S_3$ alone already forces the invariants down to $1$ dimension for $q \le 7$, but leaves $2$ for $q \in \{8,9,11,13\}$. Transvection-only invariant dimensions are irregular ($193$, $190$ for $q = 8, 9$ versus $100$, $144$ for $q = 11, 13$). | The extra monomial-invariant class for $q \ge 8$ is unidentified. Next move: compute it explicitly and test whether it is a Frobenius-twisted or cubic-character class. This would also say which minimal subgroup an analytic proof of Lemma P must use. |
| **M8. $\kappa_3 \notin C_3$ for all $q$** | **Certified per $q$** for the nine listed values; this is needed for the direct sum. | **Update (§6.7):** proved analytically for every $q \ge 5$ with $p \ne 3$, by identifying $[\kappa]$ with the $W_2$-lifting class and applying Manoharmayum Prop 3.7. For $p = 3$ there is a likely adaptation (§6.7, item 3). Earlier note: an analytic proof was sketched only: a von Staudt chain $1+1+\dots+1$ ($p$ terms) on a lifted frame forces the lifted point $(1:p:0) \neq (1:0:0)$ over $W_2$. Write it out in full. |

---

## 6. Rank 1 — The All-$q$ Collapse: Hyperplane Induction, Perspectivity Reduction, Lemma P

*Added 2026-12-11 (second session; Claude Opus 5.5).* The earlier session ended without completing this rank. This section is the work done on it.

**Summary.** For every prime power $q$ and every $r \ge 4$, $\ker(\mathrm{ext}_r) = C_r^{(q)} \oplus \F_q\kappa^{(q)}$ is reduced, by analytic arguments, to one finite statement about the plane $\PG(2,q)$. This is **Lemma P**: the $\GL_3(\F_q)$-invariants of $E_3/C_3$ are exactly $\F_q[\kappa_3]$. Lemma P is certified by exact rank computation for $q \in \{2,3,4,5,7,8,9,11,13\}$, so the collapse theorem holds for those $q$ and every $r \ge 4$. An analytic proof of Lemma P for all $q$ remains the single open step.

### 6.1 Notation

For a $2$-space $L$ and an $\F_q$-space $M$, let $Q(L;M) = \mathrm{Homog}_1(L,M)/\mathrm{Hom}(L,M)$. Here $\mathrm{Homog}_1(L,M)$ is the space of maps $g$ with $g(tv) = t\,g(v)$ for $t \in \F_q$. The map $g \mapsto \big(g(x_0 + c y_0) - g(x_0) - c\,g(y_0)\big)_{c \in \F_q^\times}$ is an isomorphism $Q(L;M) \cong M^{q-1}$. Hence $E_r = \bigoplus_L Q(L;V/L)$, and a word $d$ has a well-defined *defect* $d(u,v) \in V/\langle u,v\rangle$ on independent pairs. The maps in this setup are as follows.

- **Coboundary.** For point heights $h_x \in V/\langle x\rangle$, $\delta h$ restricts the homogeneous extension of $h$ to each line, taken modulo $L$.
- **Carry word.** $\kappa$ is built from coordinatewise Teichmüller lifts in $W_2(\F_q)$: $\kappa_{L;c} = p^{-1}(\hat x_0 + \hat c\hat y_0 - \hat\lambda_c\hat z_c) \bmod L$.
- **Exterior checks.** For each plane $P$ and each $a \in \mathrm{ann}(P)$, the check requires $a \circ d|_P \in \operatorname{im}\delta_0^P$, the scalar coboundary on $P$.
- **Internal projection.** For a hyperplane $U$ and a point $e \notin U$, write $d^{U,e}$ for the $U$-internal projection along $e$, namely the image of $d_L$ in $Q(L;U/L)$ for each line $L \subset U$.

**The carry passes the checks.** Write $k=\F_q$, $[x]$ for coordinatewise Teichmüller lift and $\partial:pW_2(k)\to k$ for $\partial(p\widetilde z)=z$, with $\widetilde z$ any lift of $z$. We use $\Delta g(x,y)=g(x+y)-g(x)-g(y)$. On $L=\langle u,v\rangle$ take the homogeneous representative
\[
 g_L(su+tv)=\partial([s][u]+[t][v]-[su+tv])\pmod L .
\]
It vanishes at the two basis vectors and gives the displayed block coordinates. In its defect the scalar carries multiplying $u,v$ vanish modulo $L$, leaving
\[
 \kappa(x,y)=\partial([x]+[y]-[x+y])\pmod L .
\]
If $a$ annihilates a plane $P$, lift it to a row $\widetilde a$ over $W_2(k)$. On $P$ the scalar function $x\mapsto-\partial(\widetilde a[x])$ is defined and homogeneous. Taking its defect gives $a\kappa$. Thus $\kappa$ passes every exterior check, as does $\delta h$ by using the primitive $ah$ on $P$.

**Change of coordinates.** For an injection $i:U\to V$ with retraction $\pi$ choose a matrix lift $\widetilde i$. Then $b_i(x)=\partial(\widetilde i[x]-[ix])$ is homogeneous. Subtracting the two carry formulas gives
\[
 \pi\kappa_V(ix,iy)=\kappa_U(x,y)+\Delta(\pi b_i)(x,y)
 \pmod{\langle x,y\rangle}.
\]
Thus the class modulo coboundaries is intrinsic. For a coordinate inclusion take the coordinate lift, so the correction is zero.

### 6.2 Lemma S (vector integration, all $q$)

*Let $W$ and $M$ be $\F_q$-spaces and $f \in \bigoplus_{L \subset W} Q(L;M)$. If $f$ is integrable on every plane of $W$, then $f = [g|_L]_L$ for some $g \in \mathrm{Homog}_1(W,M)$.*

*Proof.* Let $c(x,y)$ be the defect of $f$, with $c = 0$ on dependent pairs. On any line, $c$ is the coboundary of a representative of $f_L$; on any plane, it is the coboundary of the plane primitive. Therefore $c$ is a symmetric $2$-cocycle on $(W,+)$. Put the group law $(x,a)+(y,b) = (x+y,\,a+b+c(x,y))$ on $A = W \times M$. Then $t\cdot(x,a) = (tx,ta)$ is an $\F_q$-scalar action, for three reasons:

1. $c(tx,ty) = t\,c(x,y)$, so nonzero scalars act by automorphisms and zero acts by the zero endomorphism.
2. $c(sx,tx) = 0$, so the action distributes over $s+t$.
3. $(st)\cdot = s\cdot(t\cdot)$.

So $A$ is an $\F_q$-vector space and $A \to W$ is $\F_q$-linear. A linear section $x \mapsto (x,g(x))$ gives the required $g$.

*Constructive form.* Take an $\F_p$-section $g_p$ built along an $\F_p$-basis. Then $g(x) = -\sum_{t \in \F_q^\times} t^{-1} g_p(tx)$ is the $\F_q^\times$-average, using $1/(q-1) = -1$. $\square$

*Corollary.* Let $d \in \ker(\mathrm{ext})$ and $a \ne 0$. Then $a \circ d$ is integrable on the whole hyperplane $\ker a$.

### 6.3 Theorem H (hyperplane step, all $q$, $r \ge 4$)

*Write $V = U \oplus \langle e\rangle$ and let $d \in \ker(\mathrm{ext}_V)$. If $d^{U,e} \in C_U + \F_q\kappa_U$, then $d \in C_V + \F_q\kappa_V$.*

*Proof.* Use coordinates with $U = \{x_r = 0\}$ and $e = e_r$, so that $\kappa_V$ projects to $\kappa_U$. The preceding coordinate calculation allows this choice. After the carry term is removed, we subtract only coboundaries.

**(a) Internal part.** Subtract $t\kappa_V + \delta h^U$, where $d^{U,e} = \delta_U h^U + t\kappa_U$ is the hypothesis. Extend the heights on $U$ by zero off $U$, here and in (b). After this, $d^{U,e} = 0$.

**(b) Scalar part on $U$-lines.** Let $\varepsilon \in \mathrm{ann}(U)$ with $\varepsilon(e) = 1$. The scalar word $\varepsilon \circ d$ on $U$-lines passes every plane check inside $U$. By Lemma S it equals $\delta g$, and subtracting $\delta(g\,e)$ makes $d = 0$ on every line of $U$.

**(c) Radial lines.** Every point other than $e$ lies on exactly one line $\langle e,u\rangle$. On each such line, use the heights at the points $u + se$ ($s \ne 0$) to cancel $d$ on that line. These heights do not affect the lines of $U$.

**Normalization before (d).** For each vector three-space $K$ and $a\in\mathrm{ann}(K)$ choose a homogeneous primitive $g$ for $a\circ d|_K$. On $K\cap U$ it is linear, since all defects there vanish by (b) and (c). Subtract a linear functional on $K$ extending this restriction. When $e\in K$, prescribe also its value $g(e)$ at $e$. These prescriptions are compatible because $e\notin U$. The subtraction preserves every defect. We now have $g|_{K\cap U}=0$ and, when applicable, $g(e)=0$.

**(d) Remaining lines.** Let $M$ be a line missing $e$ and not contained in $U$. Put $P=\langle M,e\rangle$. For every $a\in\mathrm{ann}(P)$, the normalized primitive vanishes on $P$. Indeed every radial line in $P$ has zero defect, and the primitive is zero at $e$ and at its point in $U$. The common kernel of these contractions in $V/M$ is $P/M$. Hence $d_M=f_M\otimes(e\bmod M)$ for a unique $f_M\in Q(M;k)$. Define $f_M=0$ on lines in $U$.

On each plane $P'$ missing $e$ choose $a\in\mathrm{ann}(P')$ with $a(e)=1$. Its normalized primitive gives $f$ on every line there. For independent $u,u'\in U$ define $D(u,u')$ as the defect of $f$ on $(e+u,u'-u)$. A plane missing $e$ containing $e+u,e+u'$ exists by adjoining a vector in $U\setminus\langle u,u'\rangle$. On any such plane,
\[
 D(u,u')=g(e+u')-g(e+u)-g(u'-u)=g(e+u')-g(e+u).
\]
The last equality uses the normalization on $P'\cap U$. It gives antisymmetry. For three independent vectors their translates by $e$ span a plane missing $e$, so the sum around the triangle telescopes. For a dependent triangle of pairwise independent vectors split it through a fourth vector outside their span. Here $\dim U\ge3$ suffices.

The independence graph on $U\setminus\{0\}$ is complete multipartite, with one-spaces as parts. Every chordless cycle of length at least four is a four-cycle alternating between two parts. Coning to a vertex in a third part expresses it as a sum of triangles. Consequently the connected graph admits a potential $\alpha$ with $D(u,u')=\alpha(u')-\alpha(u)$. Set $A=0$ on $U$ and $\langle e\rangle$ and $A(s(e+u))=s\alpha(u)$ for $u\ne0$. Write a remaining line as $M=\langle e+u,v\rangle$ with $u,v\in U$ independent. The edges $(u,u+cv)$ give all $q-1$ defect coordinates, so $\delta(Ae)=d$ on $M$. This coboundary vanishes on $U$-lines by construction and on radial lines since they contain $e$. $\square$

*Corollary (induction).* $d^{U,e} \in \ker(\mathrm{ext}_U)$, because exterior checks of $U$ extend by $a(e) = 0$. Hence the theorem at $r = 4$ implies the theorem for all $r \ge 4$.

### 6.4 Theorem B (the $r = 4$ base reduces to Lemma P)

Let $r = 4$ and $d \in \ker(\mathrm{ext})$. For a plane $U$, define $\rho_U(d) := [d^{U,e}] \in E_U/C_U$. Four claims show that $\rho_U(d)$ is a $\GL(U)$-invariant class.

1. **$\rho_U$ does not depend on $e$.** Rescale a second complementary vector to $e'=e+u_0$, which leaves its projection unchanged. Then $d^{U,e} - d^{U,e'}$ has blocks $[g|_L]\cdot(u_0 \bmod L)$, where $g$ is the primitive of $\varepsilon\circ d$ on $U$. This equals $\delta_U(g\,u_0)$, which lies in $C_U$.
2. **$\rho_U$ is gauge-invariant.** $(\delta H)^{U,e} = \delta_U(\text{projection of } H \text{ along } e) \in C_U$.
3. **$\rho$ is natural under perspectivities.** Let $U'$ be another plane and $e \notin U \cup U'$, and let $\pi: U' \to U$ be the projection along $e$. Choose the gauge in which $d$ vanishes on all lines through $e$, as in step (c). Given $L'\subset U'$, put $L=\pi L'$ and $K=\langle L,e\rangle=\langle L',e\rangle$. Choose a nonzero annihilator of $K$ and subtract a linear functional from its primitive $g$ so that $g(e)=0$. We only need this one normalization here. Linearity on radial lines gives $g(x+se)=g(x)$ on $K$. The annihilator identifies both $U/L$ and $U'/L'$ with $k$ and commutes with projection. Thus $d^{U',e}_{L'}=\pi^*d^{U,e}_L$ and $\rho_{U'}=\pi^*\rho_U$.

4. **Double perspectivities generate $\GL(U)$.** Let $U'$ be the graph of $t \in U^*$, with $\ker t = \ell$. Write the graph as $\{x+t(x)e_1:x\in U\}$ and take $e_2=e_1+sc$ with $c\in U$ and $1-s\,t(c)\ne0$, precisely the condition $e_2\notin U^\prime$. Then $\pi_{e_2}\circ\pi_{e_1}^{-1} = \mathrm{id} - s\,t(\cdot)\,c$. Choosing $c \in \ell$ gives every transvection with axis $\ell$. Choosing $c \notin \ell$ gives every dilation with axis $\ell$, since its factor $1 - s\,t(c)$ takes every nonzero value. Transvections and dilations generate $\GL(U)$.

So $\rho_U(d) \in (E_U/C_U)^{\GL(U)}$. **Lemma P** then gives $\rho_U(d) = t[\kappa_U] = t\,\rho_U(\kappa_V)$, and Theorem H finishes the proof.

**Theorem C (all prime powers).** For every $q$ and every $r\ge4$,
\[
 \ker(\mathrm{ext}_r)=C_r^{(q)}\oplus\F_q\kappa^{(q)}.
\]
Indeed the elementary proof of Lemma P in `2026-12-12-lemma-p-elementary-proof.md` gives the rank-three invariant class and its nonvanishing, including the separate binary case. The preceding argument proves rank four. Apply the induction corollary to reach every higher rank. Restricting to a coordinate three-space and projecting along its coordinate complement takes coboundaries to internal coboundaries and the carry to its rank-three representative. This proves directness in every rank. The finite checks below are independent of this proof.

### 6.5 Lemma P: certificates, controls and a structural bound

| $q$ | $\dim E_3$ | $\dim C_3$ | $\operatorname{codim} C_3$ | $\dim (E_3/C_3)^{\GL_3}$ | identity control | transvection only | monomial subgroup |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 7 | 6 | 1 | **1** | 1 | 1 | 1 |
| 3 | 26 | 18 | 8 | **1** | 8 | 4 | 1 |
| 4 | 63 | 34 | 29 | **1** | 29 | 17 | 1 |
| 5 | 124 | 54 | 70 | **1** | 70 | 16 | 1 |
| 7 | 342 | 106 | 236 | **1** | 236 | 36 | 1 |
| 8 | 511 | 138 | 373 | **1** | 373 | 193 | 2 |
| 9 | 728 | 174 | 554 | **1** | 554 | 190 | 2 |
| 11 | 1330 | 258 | 1072 | **1** | 1072 | 100 | 2 |
| 13 | 2196 | 358 | 1838 | **1** | 1838 | 144 | 2 |

Each codimension equals $(q-2)(q^2-2)+1$. This is analytic, because $\ker\delta = \mathfrak{pgl}_3$ by the proof of Lemma B. Then $\dim E_3 - \dim C_3 = (q^2+q+1)(q-1) - 2(q^2+q+1) + 8 = q^3 - 2q^2 - 2q + 5 = (q-2)(q^2-2)+1$. The identity control returns the full codimension, so the rank machinery is not degenerate.

The method is as follows. $\GL_3$ is generated by $\mathrm{diag}(\omega,1,1)$, a $3$-cycle, a transposition and $I + E_{12}$. The invariant space is computed as the dimension of $\{w : (T_g - 1)w \in C\}$ minus $\dim C$, from FLINT $\F_p$-ranks of the $\F_p$-expansion. Before that, each generator is checked to preserve $C$ and to fix $[\kappa]$.

**Structural bound (Singer).** Let $S = \F_{q^3}^\times$, a $p'$-group acting regularly on lines modulo scalars. Averaging over $S$ shows $(E/C)^{\GL_3} \hookrightarrow E^S$, and $\dim E^S = q-1$. Also $E^S \cap C = \delta(\mathrm{Pts}^S) = 0$, because the centraliser of $S$ in $\mathfrak{pgl}_3$ already fills the $2$-dimensional space $\mathrm{Pts}^S$. So Lemma P asks for a $1$-dimensional subspace of an explicit $(q-1)$-dimensional space.

The conceptual reading is $\mathrm{Exal}_{\Z}(\F_q,\F_q) \cong \F_q$. The **Carry Lemma** holds by Maschke averaging over $\F_q^\times$: the symmetric $2$-cocycles $c$ on $(\F_q,+)$ with $c(\lambda s,\lambda t) = \lambda c(s,t)$ form exactly $\F_q\cdot c_W$, where $c_W$ is the Witt carry. This lemma is the expected engine of an all-$q$ proof of Lemma P, but no such proof is written yet.

### 6.6 Direct cross-checks, integrator and the bonus dual-weight result

- **Direct $H^1_{\mathrm{ext}}$.** The exact ranks give $\dim H^1_{\mathrm{ext}} = 1$ at $(q,r) = (2,4), (3,4), (4,4), (2,5), (2,6)$. At $(3,5)$ the same value is certified by a seeded row projection: its rank $6799$ is an exact lower bound, and it meets the exact upper bound $\dim E - \dim(C + \F_q\kappa)$, with $H$ annihilating $C + \kappa$ chunk by chunk. This is a direct check of Theorem H at $q = 3$.
- **Constructive integrator** (`Integrator` in `code/collapse_allq.py`). It follows §6.3–6.4 literally. The base case solves $d^{U,e} = \delta_U h + t\kappa_U$ on one plane, a system of size $O(q^2)$, so the integrator does not depend on Lemma P at run time. Steps (b)–(d) are explicit formulas, so the total work is polynomial in the input size, with no dense global solve.
  - It recovers $t$ and the word exactly on seeded trials for $(q,r) \in \{2,3,4,5\} \times \{4\}$ and $\{2,3,4\} \times \{5\}$.
  - It rejects every single-block corruption in those trials.
  - It replaces the dense solve $\delta h^{(k)} = d^{(k)}$ in Theorem G2's tower decoder, for all $q$.
- **Bonus: minimum dual words of $C_4^\perp$.**
  - *Analytic lower bound (private-point lemma, all $q$).* If a support line has at least $q-1$ private points, its block is $0$, because $\delta_L$ restricted to heights on those points is surjective. So the minimum block weight is at least $4$, and weight $4$ forces a planar quadrilateral with no three lines concurrent.
  - *Weight exactly 4, all $q$.* Every quadrilateral carries exactly a $1$-dimensional space of exterior scalar dual words. A function that is linear on the four lines is linear on the whole plane, so the relevant rank is $4q-5$ on $4q-4$ unknowns. For $r \ge 4$ this means the minimum block weight is exactly $4$ for every $q$.
  - *Computed for $q = 2, 3$.* All weight-$4$ words are exterior (there are $9360$ quadrilaterals for $q = 3$). They span exactly the exterior-check space, of rank $414 = \dim C^\perp - 1$ for $q = 3$.
  - *Consequence.* The "4-line + 1 arithmetic check" dual presentation extends from $q = 2$ to $q = 3$: $C_4^\perp = \langle\text{quadrilateral words}\rangle \oplus \F_q\cdot\chi_\kappa$.

### 6.7 Lemma P for every $q = p^k$ with $p \ge 5$ (Rank 1b, literature route)

*Added 2026-12-11 (third session; Claude Opus 5.5).* The literature check comes first, as the card asked. It resolves Lemma P for every prime $p \ge 5$, through a reduction of Lemma P to the second cohomology of $\GL_3(q)$ with adjoint coefficients. Notation: $G = \GL_3(\F_q)$, $q > 4$, and $V = \F_q^3$.

**Modules.** $\mathrm{Pts} = \bigoplus_x \mathrm{Hom}(\langle x\rangle, V/\langle x\rangle) = \mathrm{Ind}_{G_x}^G N$ with $N = \mathrm{Hom}(\langle x\rangle, V/\langle x\rangle)$. $E = \bigoplus_L Q(L;V/L) = \mathrm{Ind}_{G_L}^G Q(L;V/L)$. By Lemma B's proof (no broken line forces $h \in \mathfrak{pgl}_3$), $K := \ker\delta$ is the image of $\mathfrak{gl}_3 \to \mathrm{Pts}$, $A \mapsto (Ax \bmod x)_x$, whose kernel is the scalars. So $K \cong \mathfrak{gl}_3/\F_q I$ with the adjoint action, and $K \cong \mathfrak{sl}_3$ when $p \ne 3$. There are two short exact sequences, $0 \to K \to \mathrm{Pts} \to C \to 0$ and $0 \to C \to E \to E/C \to 0$.

**Step 1: $E^G = 0$.** By Shapiro, $E^G = Q(L;V/L)^{G_L}$. For $L = \langle e_1,e_2\rangle$, $\mathrm{diag}(1,1,\mu) \in G_L$ fixes $L$ pointwise and scales $V/L$ by $\mu$, so it acts on $Q(L;V/L)$ as $\mu$. Take $\mu \ne 1$.

**Step 2: $H^1(G,\mathrm{Pts}) = 0$ for $q \notin \{2,3,4\}$.** By Shapiro this is $H^1(G_x, N)$ with $x = e_1$. The unipotent radical $U_x = \{\begin{psmallmatrix}1&b\\0&I\end{psmallmatrix}\}$ acts trivially on $N$. In the Levi, $z = \mathrm{diag}(1,\lambda,\lambda)$ is a central $p'$-element acting on $N$ as $\lambda$. So for $\lambda \ne 1$, $H^\ast(\mathrm{Levi}, N) = 0$: conjugation by $z$ is trivial on cohomology and also equals multiplication by $\lambda$. Inflation–restriction then leaves $\mathrm{Hom}(U_x,N)^{\mathrm{Levi}} \subseteq \mathrm{Hom}_{\F_p}(U_x,N)^{z}$. Here $z$ scales $b$ by $\lambda^{-1}$, so an invariant $\varphi$ satisfies $\varphi(\mu b) = \mu^{-1}\varphi(b)$ for all $\mu\in\F_q^\times$. Split $\varphi$ into its $\sigma^i$-semilinear components ($0 \le i < k$, with $\sigma$ the Frobenius). A nonzero component needs $(q-1) \mid p^i + 1$. But $2 \le p^i+1 \le p^{k-1}+1 < q-1$ unless $q \in \{2,3,4\}$.

**Step 3: reduction.** Steps 1 and 2 make both maps injective: $(E/C)^G \hookrightarrow H^1(G,C) \hookrightarrow H^2(G,K)$. Hence
$$\dim_{\F_q}(E/C)^G \le \dim_{\F_q} H^2(\GL_3(\F_q), \mathfrak{gl}_3/\F_q) \qquad (q \ge 5).$$

**Step 4: identifying $[\kappa]$.** Let $\hat g$ be the entrywise Teichmüller lift of $g$. Since $\hat g$ is $W_2$-linear, $g\kappa$ is the carry word built from the lifts $\hat g\hat x$. Two lift systems differ by $p\,u$, and their carry words differ by $\delta u$. So $g\kappa - \kappa = \delta h_g$ with $h_g(gx) = p^{-1}(\hat g\hat x - \text{std lift of } gx) \bmod gx$, where the Teichmüller rescaling to canonical representatives is radial and vanishes in $\mathrm{Pts}$. Then $h_{gg'} - h_g - g\,h_{g'}$ is the image in $K$ of $p^{-1}(\widehat{gg'} - \hat g\hat g')$. That is the factor set of $1 \to 1+pM_3(\F_q) \to \GL_3(W_2(\F_q)) \to \GL_3(\F_q) \to 1$ for the Teichmüller section, pushed out to $\mathfrak{gl}_3/\F_q$, up to the sign convention. **So the composite of Step 3 sends $[\kappa]$ to the class of the $W_2$-lifting extension.** This is lead 2 of the card, now a proved statement.

**Step 5: the cohomology input.** For $p \ne 3$, $\mathfrak{gl}_3/\F_q \cong \mathfrak{sl}_3$. Restriction from $\GL_3(q)$ to $\SL_3(q)$ is injective, because the index $q-1$ is prime to $p$. By extension of scalars to $k = \overline{\F}_p$ (exact for finite groups),
$$\dim_{\F_q} H^2(\GL_3(q),\mathfrak{sl}_3) \le \dim_{\F_q} H^2(\SL_3(q),\mathfrak{sl}_3) = \dim_k H^2(\SL_3(q), L(\tilde\alpha)) = 1 \quad (p > 3).$$
The last equality is Theorem 1.2.5 of the UGA VIGRE Algebra Group paper (arXiv:1110.0228v2). Its type $A_n$ hypotheses are Table 1's "$p > 3$" and "$p \nmid n+1$" for $\lambda = \tilde\alpha = \omega_1+\omega_n$; for $A_2$ there is no condition on $q$, and the conclusion is "one-dimensional". Its group is the simply connected $G(\F_q) = \SL_3(\F_q)$ over $k$ algebraically closed, and for $p > 3$ it identifies $L(\tilde\alpha)$ with $\mathfrak g$.

**Step 6: lower bound.** $\SL_3(W_2(\F_q)) \to \SL_3(\F_q)$ does not split for $|\F_q| \ge 4$ with $\F_q \ne \F_4$ (Manoharmayum, arXiv:1304.1196v2, Proposition 3.7 with $n = 3$, $m = 1$). For $p \ne 3$, $\SL_3(W_2) \to \GL_3(W_2)/(1+p\F_q I)$ is injective, because $\det(1+paI) = 1+3pa$, and its image is the full preimage of $\SL_3(\F_q)$. So the pushed-out extension restricted to $\SL_3(q)$ is that nonsplit extension, and its class is nonzero. By Steps 3 and 4, $[\kappa] \ne 0$ in $E/C$, that is, $\kappa_3 \notin C_3$.

**Theorem P$_{\ge 5}$.** *For every $q = p^k$ with $p \ge 5$, $(E_3/C_3)^{\GL_3(\F_q)} = \F_q[\kappa_3] \cong \F_q$. This also gives $\kappa_3 \notin C_3$, which is M8 for these $q$. Moreover $(E_3/C_3)^{G} \cong H^1(G,C_3) \cong H^2(\GL_3(q),\mathfrak{pgl}_3)$, with $[\kappa_3]$ going to the $W_2(\F_q)$-lifting class.*

**Corollary (Main Theorem, upgraded).** For every prime power $q$ except $q = 2^k$ with $k \ge 4$ and $q = 3^k$ with $k \ge 3$, and every $r \ge 4$: $\ker(\mathrm{ext}_r) = C_r^{(q)} \oplus \F_q\kappa^{(q)}$ and $\dim H^1_{\mathrm{ext}} = 1$. This combines Theorem P$_{\ge 5}$ with the certificates for $q \in \{2,3,4,8,9\}$. **The open cases are $q \in \{16, 32, \dots\} \cup \{27, 81, \dots\}$.**

**What remains for $p = 2, 3$.**
1. Step 2 already holds for every $q \ge 5$, so the reduction (Step 3) is valid for $q = 2^k$ ($k \ge 3$) and $q = 3^k$ ($k \ge 2$). Lemma P for those $q$ is equivalent to $\dim H^2(\GL_3(q),\mathfrak{gl}_3/\F_q) \le 1$ once $[\kappa] \ne 0$.
2. For $p = 2$ and $q \ge 8$, Step 6 applies verbatim ($\mathfrak{pgl}_3 \cong \mathfrak{sl}_3$), so $\kappa_3 \notin C_3$ is proved analytically. Only the upper bound is missing.
3. For $p = 3$, $\mathfrak{gl}_3/\F_q$ is not $\mathfrak{sl}_3$ but an extension of $\F_q$ by $\mathfrak{psl}_3$. Our inference, not checked in the source: the $p = 3$ branch of Manoharmayum's Proposition 3.7 uses only the $(1,2)$ and $(2,1)$ entries of $A(x)$, which a scalar correction does not touch, so it also gives $[\kappa] \ne 0$ for $q = 3^k \ge 9$.
4. The missing input is $\dim H^2(\SL_3(q), M) \le 1$ for $p \in \{2,3\}$, with $M = \mathfrak{sl}_3$ or $\mathfrak{gl}_3/\F_q$. The VIGRE paper excludes $p \le 3$, and no source for these primes was found in this pass. Two candidate routes are a Borel/$T$-weight bound $\dim H^2(U,M)^T$ on the Heisenberg group $U$, which is the generic-cohomology route, and the Singer-reduction certificates at $q = 16$ and $27$.

**Mystery M7** (the monomial threshold) is not addressed by this route. The cohomological proof uses the whole of $\GL_3$ through $H^2$, and says nothing about which subgroup already suffices.

**Sources (read depth).** Both were read at partial depth, from arXiv PDFs cached in `/tmp/persistent/tavis/lit-search/`.

| Source | Key | SHA-256 (prefix) | Read depth |
|---|---|---|---|
| UGA VIGRE Algebra Group, *Second cohomology for finite groups of Lie type* | arXiv:1110.0228v2 | `a0dfdb9c9f3c` | partial: §1 (Thm 1.2.3, Cor 1.2.4, Thm 1.2.5, Tables 1–2) read verbatim; §4.9 proof scanned for its case structure only |
| J. Manoharmayum, *A structure theorem for subgroups of $\GL_n$ over complete local Noetherian rings with large residual image* | arXiv:1304.1196v2 | `67012803d4df` | partial: §3 to §3.2 read verbatim, including Thm 3.2, Lemma 3.3 and the full proof of Prop 3.7 |

The arXiv abstract page gives J. Algebra 360 (2012), 21–52 as the published version of the VIGRE paper; only the arXiv v2 was read. Further sources were named by these papers or by search snippets and were not read; their read depth is `abstract/metadata only`. They are Burichenko, *2-cohomologies of the groups SL(n, q)*, Algebra Logic 47(6) (2008), as printed in Manoharmayum's bibliography, whose abstract snippet treats $S^2(V)$, not the adjoint; Sah 1974/1977; Bell; and McNinch, Theorem C. Nothing here is an absence claim, so the audit conventions bind only through attribution.

### 6.8 Priority check: Klingenberg and Hjelmslev geometry (Rank 3 slice)

*Added 2026-12-11 (third session).* This was a bounded check of whether the collapse theorem is a known result in ring geometry. **Verdict: it is very likely the first-order, $\F_q$-linear shadow of two classical theorems.** It is not a verbatim pre-emption, but it must not be presented as conceptually new.

Two classical results bear on it. Both are known here only through Keppens's survey: the primary papers were not read, so their read depth is `secondary only`.

- **Lück 1970 and Machala.** Keppens, §"spaces over arbitrary rings", says that Lück "proves that in an axiomatically defined PK–space of dimension at least three, the theorem of Desargues holds and that it must be isomorphic to a space derived from a module over a local ring. Hence all projective Klingenberg spaces of dimension ≥ 3 are desarguesian". Machala proved the same independently. Here a PK-space is a projective Klingenberg space. The citations as printed by Keppens are [J34] Lück H.-H., *Projektive Hjelmslevräume*, J. Reine Angew. Math. 243, 121–158 (1970), and Machala [J35]–[J39].
- **Cronheim 1978.** Keppens, §Hjelmslev planes, says that Cronheim "obtained a complete classification of all finite uniform desarguesian projective Hjelmslev planes … They are either planes over a ring of twisted dual numbers over GF(q) … or over a truncated Witt ring $W_2(q)$ of length 2." The citation as printed is [E13] Cronheim A., *Dual numbers, Witt vectors, and Hjelmslev planes*, Geom. Dedicata 7, 287–302 (1978).

**The dictionary below is our inference and has not been checked against the primary papers.**

| Classical statement                                                 | Our statement                                                                                                                                                                |
|---------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Level-2 thickening of $\PG(n,q)$                                    | A word $d \in E_r$: the line defects of lifted points                                                                                                                         |
| Ring $\F_q[t]/t^2$ (dual numbers)                                   | The coboundaries $C_r$, i.e. $\PG(r-1, \F_q[\varepsilon])$ with the point lifts moved                                                                                         |
| Ring $W_2(\F_q)$                                                    | The class $\F_q^\times\kappa$                                                                                                                                                 |
| Twisted dual numbers $\F_q[t;\sigma]/t^2$                           | $\sigma$-semilinear defects. These lie outside our $\F_q$-homogeneous $E_r$ by construction, which explains why the certificates find only one class.                         |
| Desargues is automatic in dimension $\ge 3$ (Lück, Machala)          | The collapse holds at $r \ge 4$, i.e. projective dimension $\ge 3$. The threshold matches.                                                                                    |
| Many non-Desarguesian Hjelmslev planes exist                        | $\operatorname{codim} C_3 - 1 = (q-2)(q^2-2)$ non-arithmetic plane deformations                                                                                              |

**What remains ours, provisionally.**
1. The linear, cohomological formulation is ours: the code $C_r$, the exterior checks, $\dim H^1_{\mathrm{ext}} = 1$, and the exact plane codimension $(q-2)(q^2-2)+1$.
2. The identification of the invariant class with the $W_2$-lifting class in $H^2(\GL_3(q),\mathfrak{pgl}_3)$ (§6.7) is ours.
3. The coding consequences are ours: Theorems G1 and G2, the integrator, and the dual presentation by quadrilaterals.

**Effect on the programme.** The collapse theorem drops from a headline to a framing lemma. A manuscript must cite Lück, Machala and Cronheim and present the collapse as their linearization. The coding and expansion results (Ranks 2 and 4) carry the novelty. Before any manuscript claim, Lück [J34] and Cronheim [E13] must be read at full text. They are probably behind paywalls (Crelle and Geom. Dedicata), so this is NOT COVERED here. The open question to settle on reading them is whether either already contains a first-order or linear version.

**Update: Lück read at full text** (`lit/2026-12-11-luck-1970-extraction.md`, from a scan Tavis supplied). Satz 4 (p. 153) states that every desarguesian projective Hjelmslev space is S(L,M) for a unique local ring L, which may be noncommutative. Rank ≥ 4 is desarguesian unconditionally (p. 122, and (3.14) on p. 134), including residue field F₂. The paper has no finiteness, level, examples, linearization or cohomology. **Verdict:** this is not a verbatim pre-emption. Our collapse theorem is the linear, first-order counterpart of Lück's Satz 4 combined with a classification of length-2 rings, and the rank-4 threshold matches exactly. Cronheim [E13] is still unread.

**A new route to Lemma P for all q (our inference).** Build a Lück space from each word $d \in \ker(\mathrm{ext}_4)$ and verify Axioms I–VI; Axioms I, IV and V carry the work. Counting neighbour classes forces $|L| = q^2$. Then $L \in \{\F_q[\varepsilon], W_2(\F_q), \F_q[\varepsilon;\sigma]\}$, and $\F_q$-homogeneity must exclude the twisted case. This would cover $p = 2, 3$ with no $H^2$ bound.

### 6.9 The collapse for every $q$ via Lück's coordinatization (geometric route)

*Added 2026-12-11 (third session).* This section proves the collapse theorem for **every** prime power $q$ and every $r \ge 4$. It goes around Lemma P and around the $H^2$ bound that §6.7 still lacks at $p = 2, 3$. The input is Lück 1970, Satz 4 with (3.14); see `lit/2026-12-11-luck-1970-extraction.md`.

**Construction.** Fix $r \ge 4$ and $d \in \ker(\mathrm{ext}_r)$. Points are written with canonical representatives. Define an incidence structure $\mathcal G(d)$ as follows.
- *Points:* pairs $(x,a)$ with $x \in \PG(V)$ and $a \in V/\langle x\rangle$.
- *Neighbours:* $(x,a) \sim (x',a')$ if and only if $x = x'$.
- *Lines:* pairs $(L,g)$ with $g \in \mathrm{Homog}_1(L, V/L)$ and $[g] = d_L$ in $Q(L;V/L)$. Since $Q(L;V/L) = \mathrm{Homog}_1/\mathrm{Hom}$, the lines over $L$ form an affine space over $\mathrm{Hom}(L,V/L)$.
- *Incidence:* $(z,c) \in (L,g)$ if and only if $z \in L$ and $c \equiv g(z) \pmod L$.

Concretely, the line through $(x_0,a)$ and $(y_0,b)$ has $g(z_c) = \lambda_c^{-1}(a + c\,b + d_{L;c})$.

**Subspace models.** Let $W \le V$. When $\dim W \ge 3$, the word $d \bmod W$ is integrable on $W$: the exterior checks for $a \in \mathrm{ann}(W)$ make it integrable on every plane of $W$, and Lemma S does the rest. So there is $F_W \in \mathrm{Homog}_1(W, V/W)$ with $[F_W|_M] = d_M \bmod W$ for every line $M \subseteq W$. Put
$$S_W = \{(z,c) : z \in W,\ c \bmod W = F_W(z)\}.$$
When $\dim W = 2$, $S_W$ is a line. When $\dim W = 1$, it is a single point.

**Lemma 1 (closure).** $S_W$ is closed under joins: two non-neighbour points of $S_W$ span a line contained in $S_W$. Moreover, the closure of $\dim W$ points lying over a basis of $W$ is exactly the $S_W$ through them.
- *Join closure.* A line $(M,g)$ through two non-neighbour points of $S_W$ has $M \subseteq W$. Then $g \bmod W$ and $F_W|_M$ have the same class and agree at two independent points, so they are equal.
- *The closure covers $W$.* The underlying set of the closure is join-closed, so it is all of $W$. Over a point $u \in W$, the closure contains the coset $c + M/\langle u\rangle$ for each line $M \ni u$ in $W$. Starting from one point and alternating directions fills $c + W/\langle u\rangle$.

**Lemma 2 ($\mathcal G(d)$ satisfies Lück's Axioms I–VI).**
- **Axiom I.** For non-neighbours $(x,a)$ and $(y,b)$, a line through both must lie over $L = x \vee y$. The line is then unique, because $g$ is fixed up to an element of $\mathrm{Hom}(L,V/L)$ by its values at $x$ and $y$.
- **Axiom II.** Each line carries $q+1 \ge 3$ pairwise non-neighbour points.
- **Axiom III.** If $P \sim P'$ and $Q \sim Q'$, then $P \vee Q$ and $P' \vee Q'$ lie over the same $L$, so they are neighbours.
- **Axiom IV (Veblen–Young).**
  - *Setup.* Take $P_1, P_2, Q_1, Q_2, R$ over $x_1, x_2, y_1, y_2, z$, with the hypotheses of Axiom IV. Then $x_1, x_2, z$ span a plane $\Pi$, and $y_1 \in x_1z \setminus\{x_1\}$, $y_2 \in x_2z$ and $y_1 \ne y_2$. So the lines $A = x_1x_2$ and $B = y_1y_2$ are distinct and meet at a point $w$. A point over $w$ lying on both lifted lines exists if and only if $g_A(w) \equiv g_B(w) \pmod \Pi$.
  - *The exterior primitive.* Fix $a \in \mathrm{ann}(\Pi)$. The exterior check gives a function $G$ on $\Pi$ with $[a\circ g_M] = [G|_M]$. So $\varphi_M := a\circ g_M - G|_M$ is linear on each of the four lifted lines $A$, $B$, $C = P_1\vee R$ and $D = P_2 \vee R$.
  - *Matching values.* Shared points force the $\varphi_M$ to agree: $\varphi_A = \varphi_C$ at $x_1$, $\varphi_A = \varphi_D$ at $x_2$, $\varphi_C = \varphi_D$ at $z$, $\varphi_C = \varphi_B$ at $y_1$, and $\varphi_D = \varphi_B$ at $y_2$. Each $a(\cdot)$ is well defined because $a$ vanishes on $\Pi$.
  - *Conclusion.* Let $\Lambda \in \Pi^*$ interpolate the values at $x_1, x_2, z$. Then $\Lambda$ equals $\varphi_A$, $\varphi_C$ and $\varphi_D$, and therefore also $\varphi_B$, which it matches at $y_1 \ne y_2$. Hence $a(g_A(w)) = a(g_B(w))$ for every $a \in \mathrm{ann}(\Pi)$.
- **Axiom V.** Let $U$ be the closure of an independent set over $W$, so $U \subseteq S_W$, and let $(M,g)$ meet $U$ in two points.
  - If the two points are non-neighbours, the line lies in $U$.
  - If they are neighbours $(z,c) \ne (z,c')$, then $c - c' \in (M \cap W)/\langle z\rangle$, which forces $M \subseteq W$. The line is then a neighbour of $U$, since $U$ covers $W$ by Lemma 1.
- **Axiom VI.** Any $r$ points over a basis of $V$ form a basis, by Lemma 1 with $W = V$.

**Coordinatization.** Since $r \ge 4$, $\mathcal G(d)$ is desarguesian (Lück (3.14)). Satz 4 then gives $\mathcal G(d) \cong S(\Lambda, \Lambda^r)$ for a unique local ring $\Lambda$.
- *Counting.* $\Lambda$ is finite, since it has at least $|\Lambda|^{r-1}$ points. The fibre over $(1{:}0{:}\dots{:}0)$ is $\{\langle(1,\rho)\rangle : \rho \in \mathrm{rad}^{r-1}\}$, so $|\mathrm{rad}\,\Lambda| = q$. Lines have $q+1$ residue points, so $\Lambda/\mathrm{rad} = \F_q$ by Wedderburn. Nakayama gives $\mathrm{rad}^2 = 0$.
- *Characteristic $p^2$.* The unit group splits as $(1+\mathrm{rad}) \rtimes H$ with $H \cong \F_q^\times$ cyclic, and $\mathrm{rad} = p\Lambda$. So $\Lambda = H\cup\{0\} + pH$ is commutative and $\Lambda \cong W_2(\F_q)$.
- *Characteristic $p$.* $K = H \cup \{0\}$ is a coefficient field, because elements of $H$ commute and $(a+b)^q = a+b$. Then $\Lambda = K \oplus \varepsilon K$ with $\varepsilon a = \sigma(a)\varepsilon$, which is the twisted dual numbers $\F_q[\varepsilon;\sigma]$.

**Standard words.** In canonical coordinates, the line families of the model spaces are:

| Ring                                    | Line family                                                                                        |
|-----------------------------------------|----------------------------------------------------------------------------------------------------|
| $\F_q[\varepsilon]$                     | $\mathcal G(0)$                                                                                    |
| $W_2(\F_q)$                             | $\mathcal G(\kappa)$, since $\hat x_0 + \hat c\hat y_0 = \hat\lambda_c\hat z_c + p\,\kappa_{L;c}$  |
| $\F_q[\varepsilon;\sigma]$              | $g(z_c) = \sigma(\lambda_c)^{-1}(A + \sigma(c)B)$                                                  |

For $\F_q[\varepsilon;\sigma]$, the fibre coordinate is $\Phi(\hat x + \varepsilon a) = \sigma(a) \bmod x$, which is well defined because $\hat x\varepsilon = \varepsilon\sigma^{-1}(\hat x)$.

**Rigidity.** Let $\psi : \mathcal G(d) \to S(\Lambda,\Lambda^r)$ be an isomorphism.
1. *Covering the identity.* $\psi$ induces a collineation of $\PG(V)$, induced by a semilinear map (FTPG). That map lifts to an automorphism of $S(\Lambda,\Lambda^r)$: use any matrix lift, together with the Witt Frobenius or the coordinatewise $\tau$ on $\F_q[\varepsilon;\sigma]$, where $\sigma$ and $\tau$ commute. So we may assume $\psi$ covers the identity.
2. *Fibre maps are affine.* On each fibre $V/\langle x\rangle$, $\psi$ permutes the cosets of $M/\langle x\rangle$ (lines) and of $\Pi/\langle x\rangle$ (planes). The fundamental theorem of affine geometry then makes it semi-affine. For $q = 2$ the planes are what make this work. The semilinear part fixes every 1-dimensional subspace, so it is a scalar: $\psi_x(a) = \mu_x a + h_x$.
3. *Comparing coefficients.* Compare the line through $(x_0,a)$ and $(y_0,b)$ with its image, as an identity in $a, b \in V/L$.
   - *Twisted target.* The coefficients give $\mu_z\lambda^{-1} = \sigma(\lambda)^{-1}\mu_{x_0}$ and $\mu_z\lambda^{-1}c = \sigma(\lambda)^{-1}\sigma(c)\mu_{y_0}$. Hence $c = \sigma(c)\,\mu_{y_0}/\mu_{x_0}$. At $c = 1$ this gives $\mu_{y_0} = \mu_{x_0}$, and then $\sigma = \mathrm{id}$. **So twisted dual numbers never occur.**
   - *Untwisted target.* $\mu$ is constant and $\mu\,d = d' - \delta h$, where $d' \in \{0, \kappa\}$.

**Theorem C (all $q$).** *For every prime power $q$ and every $r \ge 4$, $\ker(\mathrm{ext}_r) = C_r^{(q)} \oplus \F_q\kappa^{(q)}$ and $\dim H^1_{\mathrm{ext}} = 1$.*

The direct sum needs $\kappa_r \notin C_r$. If $\kappa = \delta h$, shifting by $h$ gives $\mathcal G(\kappa) \cong \mathcal G(0)$. Then $S(W_2(\F_q), W_2^r) \cong S(\F_q[\varepsilon], \F_q[\varepsilon]^r)$, which contradicts the uniqueness of $\Lambda$ in Satz 4, since the two rings have characteristics $p^2$ and $p$. The proof of Theorem H subtracts only coboundaries, so $\kappa_3 \in C_3$ would force $\kappa_4 \in C_4$. **Hence M8 also holds for all $q$.**

**Independent check (2026-12-11).** A fresh adversarial sub-agent reviewed this section and found no mathematical error. It recomputed the signs, every degenerate Veblen–Young case, and the twisted line family. Its one gap and three terse steps are closed as follows.
- **Axiom V scope.** Lück p. 124 defines a set $\{P_i\}$ as *unabhängig* (independent) when no $P_j$ is a neighbour of the hull spanned by the others. A *Teilraum* is the hull of an independent set. Two neighbouring points are therefore not independent, so the checker's literal-reading counterexample is outside the axiom's scope. Independent points lie over independent base points, by induction on the size of the set. A subset of an independent set is independent (p. 124), so the hull of the others is some $S_{W'}$ covering $W'$ (Lemma 1). If $x_j \in W'$, then $P_j$ would be its neighbour. Line-to-set neighbourhood ("every point of $\mathfrak U$ is a neighbour of $\mathfrak V$", p. 123) is the notion used in the Axiom V argument.
- **The coefficient field $K = H \cup \{0\}$ is additively closed.** Take $a, b \in K$. If $a+b$ is a unit, then $\langle H, a+b\rangle$ is abelian of order prime to $p$, so it injects into $\F_q^\times$, and $a+b \in H$. If $a+b \in \mathrm{rad}$, then $a+b = (a+b)^q = 0$. In characteristic $p^2$, read "$pH$" as $pT$.
- **The model isomorphisms.** Over each $L$, both $\mathcal G(\kappa)$ and $S(W_2,W_2^r)$ have $|\mathrm{Hom}(L,V/L)|$ lines, and likewise $\mathcal G(0)$ and $S(\F_q[\varepsilon],\cdot)$. The incidence-preserving map is injective, so it is bijective.
- **The $t = 0$ refinement of Theorem H.** Steps (b)–(d) subtract only coboundaries. So $d^{U,e} \in C_U$ implies $d \in C_V$. This is the form used to transfer $\kappa_4 \notin C_4$ down to $\kappa_3 \notin C_3$.

**Status and caveats.**
1. The proof is complete and has been checked once independently. Before a manuscript, it still needs a cold referee read.
2. It uses Lück at full text. The statements used are Axioms I–VI, (3.14), the definition of "desarguessch" and Satz 4. The main session checked each against the page images. In $\mathcal G(d)$ with $r \ge 4$, three independent points span only some $S_\Pi$, so no basis has exactly three points, and the rank-3 conditions 2 and 3 of "desarguessch" are vacuous.
3. Lemma P, the statement about plane invariants, remains open at $p = 2, 3$ as a standalone result. Its role in the main theorem is now taken by Theorem C.
4. The §6.7 cohomological route stays valuable. It identifies $[\kappa]$ with the $W_2$-lifting class in $H^2(\GL_3(q),\mathfrak{pgl}_3)$.

**The Cronheim classification, triangulated (Cronheim itself not read).** Three secondary sources agree, and none of them is Cronheim's paper:
- **Keppens.** arXiv:2003.02881v1, read in part; see §6.8.
- **Lorimer.** *Dual numbers and topological Hjelmslev planes*, Canad. Math. Bull. 26(3) (1983), Remark 4.4. Read at full text from a PDF Tavis supplied in `~/Downloads`. It says: "In Cronheim [4] all finite Hjelmslev rings with jacobson radical nilpotent of degree 2—the uniform H-rings—and hence all finite uniform desarguesian PH-planes, were determined."
- **A web-search snippet.** It attributes to Cronheim the statement that every finite uniform chain ring with $R/J \cong \mathrm{GF}(q)$ is $\mathrm{GF}(q)[x;\sigma]/(x^2)$ or $W_2(q)$, giving $r+1$ classes of order $q^2$ for $q = p^r$. The supporting source is presumably Keppens's companion survey (arXiv:2003.02900) or Havlicek–Blunck–Zanella (arXiv:1304.1338). Its read depth is `abstract/metadata only`.

This agrees with the self-contained ring classification in the coordinatization step above. Theorem C does not depend on Cronheim; he matters only for priority.

**Framing.** Theorem C is literally "Lück + length-2 ring classification, linearized". That confirms §6.8's priority verdict. The paper should state the collapse as a corollary of Lück's coordinatization, with the rigidity step as our contribution.

### 6.10 Lemma P for every $q$ by an elementary proof, and what follows (2026-12-12)

The full proof is in `2026-12-12-lemma-p-elementary-proof.md`. It was drafted by a Fable sub-agent from the main session's sketch, and the main session spot-checked Lemmas 4, 6, 8, 12 and 14. It uses no Lück, no Cronheim and no $H^2$ input.

- **Lemma P holds for every $q$, in a stronger form.** Invariance under the line stabiliser $B_0 \cong \mathrm{AGL}_2(q)$ alone forces $w \in C + \F_q\kappa$. The engine is a lifted translation group $\tilde T$, an abelian extension of $\F_q^2$ by $\F_q^2$. Its $p$-th power map is $t_w\cdot\mathrm{id}$, with $t_w$ linear in $w$, $t_{\kappa} = 1$ and $t_C = 0$. When $t_w = 0$, a split section integrates $w$. The case $q = 2$ is a direct count.
- **Theorem C now has a proof without Lück.** Lemma P with Theorems B and H gives $\ker(\mathrm{ext}_r) = C_r \oplus \F_q\kappa$ for every $q$ and every $r \ge 4$. Lemmas 14 and 15 give $\kappa \notin C$ for $q\ge3$ and $q=2$ respectively. The §6.9 proof via Lück stays as the conceptual explanation.
- **A cohomology corollary (novelty unchecked).** By §6.7, $(E/C)^G \cong H^1(G,C) \cong H^2(G,K)$ whenever four conditions hold: $E^G = 0$, $H^1(G,E) = 0$, $H^1(G,\mathrm{Pts}) = 0$ and $H^2(G,\mathrm{Pts}) = 0$. Here $K = \mathfrak{gl}_3/\F_q$. The central-torus weight argument of Step 2 also covers $H^2(G_x,N)$: a nonzero term needs a sum of two or three powers of $p$ to be $\equiv 0 \bmod q-1$, which happens only for $q \in \{2,3,4,8\}$. Hence:
  $$\dim_{\F_q} H^2(\GL_3(\F_q),\ \mathfrak{gl}_3/\F_q) = 1 \quad \text{for every } q \notin \{2,3,4,8\},$$
  and the dimension is at least $1$ for $q = 8$. For $p > 3$ this agrees with the UGA VIGRE Algebra Group's Theorem 1.2.5. For $p = 2, 3$ that paper excludes these primes, so the statement may be new. A bounded literature check is needed first (Bell 1978, Dempwolff 1973). The weight argument for $H^2(G_x,N)$ should also be written out in full before any claim.
- **Independent check: PASSED (2026-12-12).** An adversarial sub-agent checked every lemma. It found one misstatement: Lemma 9 part 4 needs the centre to lie on $\tilde\ell_\infty$. It also flagged four terse steps. All five are fixed in the proof file. Its numerical replay of Lemma 10 gives $t_{c\kappa+\delta R} = c$ for $q = 3, 4$, which confirms linearity, $t_\kappa = 1$ and $t_C = 0$.
  - Replay: `uv run --no-project --with python-flint==0.9.0 python notes/C1444/code/lemma_p_tw_check.py <q> 1`.
  - Output: `results/lemma_p_tw_check.txt`, SHA-256 `553c8a94e8a6…`.
  - Script SHA-256: `b4524c9aa714…`.
  - The strict rows are the proof's conditions. The `relax+Kd` rows show the wrong value at $q = 4$ when the centre is not constrained to lie on $\tilde\ell_\infty$.

### 6.11 Corollary: $H^2(\GL_3(\F_q), \mathfrak{gl}_3/\F_q)$ for all $q \notin \{2,3,4,8\}$ (2026-12-12)

**Digit-sum lemma.** Let $q = p^k$ and let $s = \sum_{i=1}^m p^{a_i}$ with $0 \le a_i < k$. If $(q-1) \mid s$, then $m \ge k(p-1)$.

*Proof.* Write $\sigma_p$ for the base-$p$ digit sum, so $\sigma_p(s) \le m$. If $n = A + p^k B$, then $n \equiv A + B \pmod{q-1}$ and $\sigma_p(A+B) \le \sigma_p(A) + \sigma_p(B) = \sigma_p(n)$. Folding repeatedly reaches a number in $[1, q-1]$ that is $\equiv s$, and the digit sum never increases on the way. If $(q-1) \mid s$, that number is $q-1$, whose digit sum is $k(p-1)$. ∎

**Weight vanishing.** Use the Lyndon–Hochschild–Serre spectral sequence $H^a(M, H^b(U, X))$, where $M$ is the Levi factor and $U$ the unipotent radical. The Levi factor contains a central $p'$-element $z$, and $H^a(M, Y) = H^a(M, Y^{z})$. So a term with no $z$-eigenvalue equal to $1$ vanishes. Over $\overline{\F}_p$, the eigenvalues of $z$ on $H^b(U,\F_p) \otimes X$ are $\lambda^{s}$, where $s$ is a sum of $m$ powers of $p$ and $\lambda$ generates $\F_q^\times$. For $b = 0, 1, 2$ the number of powers is $m \le 1, 2, 3$. This uses $H^1(U) = U^*$; $H^2(U) = \Lambda^2 U^* \oplus \beta U^*$ for $p$ odd; and $H^2(U) = S^2U^*$ for $p = 2$. The two cases are:

| Case                                 | $z$                          | Weight on the coefficient | Weight on $U$                               |
|--------------------------------------|------------------------------|---------------------------|---------------------------------------------|
| $\mathrm{Pts} = \mathrm{Ind}_{G_x}^G N$ | $\mathrm{diag}(1,\lambda,\lambda)$ | $N$: $\lambda$            | $U_x$: $\lambda^{-1}$, so $U_x^*$ has $\lambda^{p^i}$ |
| $E = \mathrm{Ind}_{G_L}^G Q(L;V/L)$  | $\mathrm{diag}(\lambda,\lambda,1)$ | $Q$: $\lambda^{-1}$       | $U_L$: $\lambda$                            |

By the lemma, a $z$-fixed vector in degree $\le n$ needs $k(p-1) \le n+1$. Hence:
- $E^G = 0$ for $q \ne 2$;
- $H^1(G,E) = 0$ and $H^1(G,\mathrm{Pts}) = 0$ for $q \notin \{2,3,4\}$;
- $H^2(G,\mathrm{Pts}) = 0$ for $q \notin \{2,3,4,8\}$.

All three use Shapiro's lemma.

**Corollary.** For every prime power $q \notin \{2,3,4,8\}$,
$$\dim_{\F_q} H^2(\GL_3(\F_q),\ \mathfrak{gl}_3/\F_q I) = 1,$$
and the group is spanned by the class of $1 \to (1+pM_3)/(1+p\F_q) \to \GL_3(W_2(\F_q))/(1+p\F_q) \to \GL_3(\F_q) \to 1$.

For $q = 8$ the dimension is at least $1$. For $p \ne 3$ the coefficient module is $\mathfrak{sl}_3$.

*Proof.* The two short exact sequences of §6.7 and the vanishings above give $(E_3/C_3)^G \cong H^1(G,C_3) \cong H^2(G,K)$, with $K \cong \mathfrak{gl}_3/\F_q$ by Lemma B. Lemma P (§6.10) gives $(E_3/C_3)^G = \F_q[\kappa_3]$. §6.7 Step 4 identifies the image of $[\kappa_3]$ as the $W_2$-lifting class. For $q = 8$, only $H^1(G,\mathrm{Pts}) = 0$ is available, which gives injectivity. ∎

**Consistency.** For $p > 3$ this agrees with UGA VIGRE Algebra Group Theorem 1.2.5 (arXiv:1110.0228v2) through the restriction to $\SL_3$.

**Literature check (bounded; no novelty claim).** No source was located that computes this group for $p \in \{2,3\}$.

| Source                                                                                                  | Read depth                                                                                     | What it covers                                                                                                                                  |
|---------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| UGA VIGRE Algebra Group, arXiv:1110.0228v2                                                              | partial (see §6.7)                                                                             | Adjoint case only for $p > 3$.                                                                                                                  |
| D. Stewart, *The second cohomology of simple $SL_3$-modules*, arXiv:0907.4626 (Comm. Algebra 40(12))     | `abstract/metadata only`, via a search snippet                                                 | Finite groups $\SL_3(q)$ only for $p > 7$.                                                                                                      |
| McNinch, Theorem C                                                                                      | `secondary only`, via a search snippet of arXiv:math/0006105                                   | $\dim H^2(G, \mathfrak g^{[d]}) = 1$ for the algebraic group, with $p > h$.                                                                     |
| arXiv:2108.13652                                                                                        | `abstract/metadata only`                                                                       | The Lie algebra $\mathfrak{sl}_3$ in characteristic $3$, not the finite group.                                                                  |

Query (standard and extended web search): "second cohomology SL_3(q) characteristic 2 OR characteristic 3 adjoint module H^2 …".

Not covered: Bell 1978 and Dempwolff 1973, which treat natural modules (not read); Sah 1977; MathSciNet. **A pre-submission gate stays open:** a full audit under `notes/literature-audit-conventions.md` is required before any "new" or "to our knowledge" sentence.

**Source.** D. Keppens, *On the history of ring geometry (with a thematical overview of literature)*, arXiv:2003.02881v1. Cache key `arXiv:2003.02881`, SHA-256 `235e04a4b3f1…`. Read depth: partial, namely the §§ on Hjelmslev planes (Cronheim, Artmann), spaces over local rings (Lück, Machala) and embeddings, plus the bibliography entries [A17], [E13] and [J34].

**Replay.** `uv run --no-project --with python-flint==0.9.0 python notes/C1444/run_bundle.py --check`. The `--check` run regenerates every certificate, including `results/collapse_allq.json`. FLINT (LGPL) is used because Ergodis exposes no general dense $\F_q$ rank or nullspace kernel.
