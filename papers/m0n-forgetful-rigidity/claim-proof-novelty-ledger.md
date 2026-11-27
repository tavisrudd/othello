# Claim, proof, and novelty ledger

This ledger is the single home of every novelty, priority, or "to our
knowledge" statement about `papers/m0n-forgetful-rigidity/m0n_forgetful_rigidity.tex`.
The manuscript, its README, and any summary quote a row here or carry no
independent novelty sentence. As of November 2026, the manuscript and README
contain no novelty or priority claim.

Literature posture rests on the November 2026 audits in `notes/C1256/report.org`
and `notes/C1259/` (OpenAlex, Crossref, zbMATH Open, arXiv, and local cache).
Full-text count: 0; key neighboring sources were read in part (named sections
of arXiv preprints) or at abstract/metadata level. MathSciNet was not covered
and Semantic Scholar was rate-limited (HTTP 429), so any future novelty
sentence derived from a row below must keep "to our knowledge".

| Claim family | Proof status | Literature posture | Manuscript action |
|---|---|---|---|
| All-$n$ combinatorial rigidity of $G_n(F)$ on $M_{0,n}(F)$ (`thm:main`, $n\ge 5$) | written proof for stable ranges ($|F|\ge 14$ at $n=5$, $|F|\ge 10$ at $n=6$, $|F|\ge n+1$ at $n\ge 7$); finite extensions $q=7,9$ ($n=6$) and $q=11,13$ ($n=5$) certified via `nauty`; no Lean formalization | No predecessor located in audited coverage (OpenAlex, Crossref, zbMATH Open, arXiv). Scheme-theoretic $\mathrm{Aut}(\overline{M}_{0,n})=S_n$ is Bruno–Mella (`arXiv:1006.0987`, targeted grep) and Fantechi–Massarenti (`arXiv:1407.2284`, partial: abstract/intro/grep); real/complex webs $\mathcal{W}_{0,n+3}$ are Pirio (`arXiv:2204.04772`, partial: abstract/§1/grep). | Cited and contrasted in Related work; no novelty sentence in manuscript. |
| Sharp $10$-clique bound for $G_5(F)$ (`thm:ten-clique`) | written proof for universal bound $\le 10$, $4$-point-fibre refinements ($7,7,6,5$), and $\mathbb{Q}(\omega)$ attainment; finite attainments (i)–(iv) certified computationally | No predecessor located in audited coverage. Linear $k$-nets over fields (constant cross-ratio $X^2-X+1=0$ for $4$-nets) are Korchmáros–Nagy–Pace (`arXiv:1306.5779`, partial: abstract/§§1–3). | Cited in Related work; no novelty sentence in manuscript. |
| Partial forgetful-map threshold (`thm:k-of-n`) and algebraic stabilizer (`lem:isotopy`, `lem:field-iso`, `prop:stabilizer`) | written proof (self-contained algebraic core from `ContinuationPaper`, Lemmas 5.2–5.3; $n=5,k=4$ graph recovery cited from `ContinuationPaper`, Theorem 1.1) | Algebraic core builds on `ContinuationPaper` (which credits Albert via BCPS and Artstein-Avidan–Slomka). All-$n$ inductive lift and $k$-of-$n$ threshold: no predecessor located in audited coverage. | `ContinuationPaper` credited at Theorem/Lemma level; no novelty sentence. |
| Small-order boundary (`prop:normalizer-tower`, `prop:piecewise-frob`, Table 2) | structural centralizer and involution proofs + `nauty` upper bounds and edge checks | No predecessor located in audited coverage. | Clearly separated into structural vs. computational claims; no novelty sentence. |
| Deterministic $O(\|V\|+\|E\|\,n^2)$ adjacency-list recognition (`thm:recognition`) | written proof + pure-Python reference implementation and independent checker | Analogous in spirit to linear-time Cartesian-product recognition (Imrich–Peterin, metadata only via OpenAlex). No predecessor for $M_{0,n}(F)$ forgetful-map graphs located. | Imrich–Peterin cited in Section 6 remark; no novelty sentence. |

Open gaps that gate any future novelty sentence: MathSciNet coverage, full-text
reads of Pirio (`arXiv:2204.04772`), Fantechi–Massarenti (`arXiv:1407.2284`),
and Imrich–Peterin (2007), and forward-citation screening of Bruno–Mella and
Pirio across OpenAlex, Crossref, and Semantic Scholar.
