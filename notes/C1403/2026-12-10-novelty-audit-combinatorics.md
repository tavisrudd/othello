# C1403 novelty audit (combinatorics): binary +l states of Paley conference matrices

- Date: 2026-12-10. Card `C1403`, lane `conference-networks`. Protocol: `notes/literature-audit-conventions.md`.
  Cache: `/tmp/persistent/tavis/lit-search/`. Builds on the C1404 audit
  `notes/C1404/2026-12-08-literature-audit.md` (cited below as "C1404 audit"; its partial reads are
  reused as `secondary only` where not re-read here).
- Objects: `C` the Paley conference matrix of order `n = q + 1`, `q = p^2`, `l = p`; a binary `+l`
  state is a `+-1` vector `z`, apex `+1`, with `Cz = lz`. Counts 6 / 130 / 5726 at `p = 3 / 5 / 7`
  (C1404 report Secs. 3, 7, 12).
- **Opening count.** Sources named: 37 (33 works, datasets or web pages, plus 4 OEIS entries). Read at
  `full text`: **2** — one paper (Byzov 2026, arXiv v1) and one dataset (Spence's list of
  SRG(50,21,8,9), every graph parsed and canonicalised). `partial`: 7. `secondary only`: 7.
  `abstract/metadata only`: 21 (17 works + 4 OEIS entries). MathSciNet and Google Scholar NOT COVERED. zbMATH Open queried.
- **Headline (auditor's own computation, Sec. 2.3).** Under `PSigmaL(2,49)` the 5726 states at order
  50 form exactly **three** orbits, `5726 = 350 + 1176 + 4200 = 117600/336 + 117600/100 + 117600/28`,
  i.e. the switching class of the Paley two-graph on 50 points contains exactly three isomorphism
  types of SRG(50,21,8,9), with automorphism groups `PGL(2,7)` (order 336), `C25 : C4` (order 100,
  vertex-transitive; canonical form identical to Byzov's graph) and `D14` (order 28). The first is
  the order-336 graph of Maksimović's 2018 S3 classification (auditor's inference); the second is
  Byzov/Bailey-Nagy-Smaldore; **the third (order 28) was not located in any consulted source.**

## 0. Verdict table

| Q  | Claim                                                                                         | Verdict                                         | Closest sources                                                                                          |
|----|-----------------------------------------------------------------------------------------------|-------------------------------------------------|----------------------------------------------------------------------------------------------------------|
| Q1 | 6, 130, 5726 (and variants) as an integer sequence                                            | **no predecessor located** (OEIS: no match)     | OEIS A002457 matches only the line-union subfamily 6, 30, 140 (trivial binomial identity)              |
| Q2a | Binary `+l` states = equitable 2-partitions / regular sets of `P(q)`, = regular graphs in the switching class of the Paley two-graph | **known** (reformulation)                   | BvM 2022 Prop. 1.1.4 and Sec. 8.10; Bailey et al. 2018; C1404 audit Sec. 2.1                            |
| Q2b | 130 at order 26, one orbit, stabilizer 120                                                   | **known up to a one-line orbit-stabilizer derivation**; the number 130 itself not printed in any source read | BMS 1981 (Paley two-graph on 26 points, group 15600, contains one SRG(26,10,3,4) type); BvM Table 10.1 (`A10`, group 120); MathWorld/Gyürki-Klin-Ziv-Av 2020 (Paulus-Rozenfeld-Thompson graph, group 120; full text not accessed) |
| Q2c | Classification at order 26 (30 line unions + 100 carry sets)                                  | **known**                                       | Bailey-Cameron-Gavrilyuk-Goryainov 2018 Thm 5.4 (corner sets), via C1404 audit                         |
| Q2d | 5726 at order 50; orbit structure                                                            | **no predecessor located** for the count and for the complete three-type classification; **partly known** for two of the three types | Maksimović 2018 Thm 9 / Table 9 (one SRG(50,21,8,9) with group of order 336); Byzov 2026 and BNS 2026 (group 100); BMS 1981 ("only partial results" on SRG(50,…) in the 18 switching classes) |
| Q2e | Intriguing / tight-set, m-ovoid, Cameron-Liebler, PDS, Delsarte framings                     | **partly known** (the general framework applies; no Paley-specific classification located) | De Bruyn-Suzuki (secondary via BvM); arXiv 2204.10115 (polar-space SRGs; metadata); Goryainov et al. (minimum-support eigenfunctions, a different extremal object) |
| Q3 | Kuramoto / XY ground states with conference-matrix or Paley couplings, order-26 picture       | **no predecessor located** outside Tavis's own released paper | own `papers/conference-noise-metastability` (already states the 130 count at order 26); Medvedev-Tang (Kuramoto on Paley graphs, positive coupling; metadata); small ±J SK landscapes (metadata) |

## 1. Q1: OEIS

Service: `https://oeis.org/search?q=<terms>&fmt=data`, fetched with `curl` on 2026-12-10, every
query HTTP 200. Empty vs error: an empty result page contains the literal string
"Sorry, but the terms do not match anything in the table."; a hit page contains
"Displaying i-j of N results" or, for a single hit, the entry body (the entry ID was then fetched
with `q=id:<A-number>&fmt=text` and its `%N` line read).

| Query (`q=`)         | Meaning                                         | Result                                             |
|----------------------|-------------------------------------------------|----------------------------------------------------|
| `6,130,5726`         | counts, apex-normalised                         | no match                                           |
| `1,6,130,5726`       | with a `p = 1`/trivial term                     | no match                                           |
| `130,5726`           | last two terms                                  | no match                                           |
| `12,260,11452`       | counts without apex normalisation (`+-z`)       | no match                                           |
| `3,65,2863`          | halved counts                                   | no match                                           |
| `1176,5726`          | carry count, total                              | no match                                           |
| `0,100,1176`         | carry-set counts                                | no match                                           |
| `6,30,140`           | line-union counts                               | 7 results, incl. A002457 `(2n+1)!/n!^2`            |
| `1,30,140`           | variant                                         | 5 results, none relevant on name                   |
| `2,6,130`            | variant                                         | 1 result, A288185 (continued-fraction periods; coincidence) |
| `0,0,4410`           | "other" family                                  | 1 result, A046775 (partition counts; coincidence)  |
| `720,15600,117600`   | two-graph group orders                          | 1 result, A138409 `prime(n)^6 - prime(n)^2` (= `|PSigmaL(2,p^2)|`, trivial) |
| `1,1,8` / `1,1,9`    | apex-stabilizer orbit counts                    | 4335 / 4302 results: non-discriminating, not screened |
| `1,120` , `10,21`    | stabilizer 120; negative-set sizes              | 541 / 1484 results: non-discriminating, not screened |

New orbit sequence from Sec. 2.3 (`1, 1, 3` full-group orbits) is too short and generic to query.
Verdict Q1: **no predecessor located**. A002457 matches the line-union subfamily because
`((p+1)/2) * C(p, (p-1)/2) = (2m+1)!/m!^2` with `p = 2m+1` (auditor's identity; not a finding).
Every OEIS entry above: `abstract/metadata only` (name line `%N`, data line `%S`, via OEIS text format).

## 2. Q2: combinatorial literature

### 2.1 The framing is classical (verdict: known)

A `+-1` eigenvector of a Seidel/conference matrix is a switching that makes the graph regular; with
the apex fixed, binary `+l` states are the regular graphs of one fixed valency in the switching class
of the Paley two-graph, equivalently regular sets (equitable 2-partitions) of `P(q)` of size
`l(l-1)/2` with eigenvalue `(l-1)/2` (C1404 audit Sec. 2.1, resting on BvM Prop. 1.1.4, Sec. 8.10 and
the BvM sentence "In descendants of regular two-graphs, switching sets are regular sets").

Own computation (Sec. 2.3 script): at `p = 5` every one of the 130 negative sets `N` is an equitable
2-partition of `P(25)` with quotient matrix `[[6, 6], [4, 8]]` (each vertex of `N` has 6 Paley
neighbours in `N`, each vertex outside has 4), and the switched graph is SRG(26,10,3,4). At `p = 7`
the quotient is `[[12, 9], [9, 15]]` and the switched graph is SRG(50,21,8,9) for all 5726. This
confirms the C1404 derivation; it is not new.

In intriguing-set language (De Bruyn-Suzuki; BvM Sec. 1.1.13 per C1404 audit) the sets `N` are
intriguing sets of `P(q)` for the positive restricted eigenvalue, i.e. tight-type sets. Searches for a
Paley-specific classification of intriguing/tight sets, m-ovoids or Cameron-Liebler-type sets found
nothing (Sec. 4). The Goryainov line of papers (1801.00438, 2104.08839, 2611.25727, 2503.09914) studies
minimum-support eigenfunctions and canonical cliques; their characteristic-function results give the
eigenspace basis (C1404 audit Sec. 2.1) but do not enumerate `0/1`-valued (two-valued) eigenfunctions.
Keyword grep of the four cached texts for `equitable|perfect colo(u)ring|intriguing|tight set|switching|two-graph`
returned no matches (auditor's grep; not a read).

### 2.2 Order 26 (verdict: known up to derivation)

BMS 1981 (re-read this session, paragraph on `n = 26`): four regular two-graphs on 26 points with
groups 15600, 72, 39, 6, "the first case corresponds to the Paley two-graph"; the four switching
classes contain the 10 SRG(26,10,3,4). BvM Table 10.1 (C1404 audit): the 15600 two-graph contains
only `A10`, group 120. MathWorld: the Paulus graph on 26 vertices with the largest automorphism group
(120) is the Paulus-Rozenfeld-Thompson graph, citing Gyürki-Klin-Ziv-Av 2020. Orbit-stabilizer gives
`15600/120 = 130` (C1404 audit's derivation; reconfirmed by own computation: one orbit, stabilizer
120, stabilizer vertex orbits `6 + 20`, so the PRT graph's group is not vertex-transitive).

Gyürki-Klin-Ziv-Av 2020 (78 pages on this graph) is the most likely place for an explicit "130 copies
in the Paley two-graph" statement. **Could not access** (Springer, closed; no arXiv version: arXiv API
`ti:Paulus AND ti:Thompson` returned `totalResults 0`; Crossref and Semantic Scholar have no
abstract). Carry forward as an open gap; it cannot overturn "known up to derivation", only upgrade it
to "known".

### 2.3 Order 50 (verdict: count not located; classification partly known) — own computation

Method (auditor's own computation, scratch only, not a repo artifact). Input: the 5726 negative sets in
`notes/C1404/c1404_binary_p7.json` (read-only). The script enumerates `PSigmaL(2,49)` (117600
permutations of `F_49 ∪ {inf}`, Möbius maps of determinant 1 composed with Frobenius), computes for each
the switching signs `eps` with `C[pi][:, pi] = eps eps^T ∘ C` (checked on 200 random elements and on
every generator), acts by `z -> normalise(eps ∘ z[pi])`, and takes orbits with the generators
`x+1`, `g^2 x`, `-1/x`, `x^7`. Every image landed in the state set (a lookup failure would have
aborted). Stabilizers were found by scanning the whole group; their sizes equal `117600/|orbit|` in
every case, which also checks that the generators generate the whole group.

| Full orbit | Stabilizer = Aut(graph) | Element orders of the stabilizer                         | Group (auditor's identification)   | Stabilizer vertex orbits | Ridge families inside (C1404 Sec. 12) |
|------------|-------------------------|-----------------------------------------------------------|------------------------------------|--------------------------|---------------------------------------|
| 350        | 336                     | 1:1, 2:49, 3:56, 4:42, 6:56, 7:48, 8:84                   | `PGL(2,7)` (= `PSL(3,2) : 2`)      | 8 + 42                   | 56 line unions + 294 other            |
| 1176       | 100                     | 1:1, 2:25, 4:50, 5:4, 25:20                               | `C25 : C4`                         | 50 (vertex-transitive)   | 1176 other                            |
| 4200       | 28                      | 1:1, 2:15, 7:6, 14:6                                      | `D14` (dihedral of order 28)       | 1 + 7 + 14 + 14 + 14     | 84 line unions + 1176 carry + 2940 other |

Each orbit representative's switched graph was checked to be SRG(50,21,8,9). The p = 5 run of the
same script reproduces one orbit of 130 with stabilizer 120. Graph identity was then tested with
nauty `labelg` 2.9.3 (canonical graph6): Byzov's graph (built from his eq. (3.8): `F_49 = Z7[x]/(x^2+6x+3)`,
`P(49)` plus an isolated vertex, switched on his 21-set `W`) has the **same canonical form** as the
1176-orbit graph. None of Spence's 18 SRG(50,21,8,9) (from the 18 `S(2,4,25)` systems) is isomorphic
to any of the three types or to their complements.

Placement against the literature:

- `C25 : C4`, order 100: Byzov 2026 (full text; constructs it, says it lies in the two-graph with
  group 117600 and is realised from `P(49)`, and that it differs from the graphs in Spence's list and
  Maksimović 2018/2023); BNS 2026 Thm 6.4 (via C1404 audit: exactly two vertex-transitive types in the
  switching class, complementary, group `C_{(q+1)/2} : C_{4e}`). Known.
- `PGL(2,7)`, order 336: Maksimović 2018 Thm 9 is a complete classification of the SRG(50,21,8,9)
  with an automorphism group `S3`; its Table 9 lists exactly one graph with full group of order 336.
  `PGL(2,7)` contains `S3`, so the 336-type must be that graph (auditor's inference from completeness
  of Thm 9 and uniqueness of the order-336 row; not verified by comparing adjacency matrices, since
  Maksimović's data file [23] was not retrieved). Maksimović 2023 Table 8 also lists one known
  SRG(50,21,8,9) with group `PSL(3,2) : Z2`, order 336. Known.
- `D14`, order 28: 28 is prime to 3, so this type lies outside both Maksimović classifications (S3,
  and order-six groups); it is not among Spence's 18 (checked); Maksimović 2023 Table 8 (list of known
  SRG(50,21,8,9), group orders 1, 3, 6, 9, 18, 18, 21, 63, 72, 150, 336, 504) has no order 28 or 100;
  Brouwer's table row gives constructions only, no list. **No predecessor located** for this graph.
  Byzov's newness claim for the order-100 graph against the same sources is consistent with this
  picture. MathSciNet NOT COVERED; BMS 1981 says only partial results on SRG(50,…) in the 18 switching
  classes were obtained (so a 1981 listing is possible but was not printed in the paragraph read).

Verdict Q2d: the number 5726 (apex-normalised SRG(50,21,8,9) in the Paley(49) switching class) and the
statement "exactly three isomorphism types, with groups of orders 336, 100, 28" were **not located**.
Two of the three types are known graphs; the `D14` type is, to our knowledge, not in the literature
consulted. Caveat inherited from C1404: the 5726 enumeration has no independent second method yet;
the three-orbit result is an independent consistency check (orbit sizes sum to 5726 and each orbit is
closed under the group) but not a recount.

Incidental observation: the C1404 ridge families are not `PSigmaL`-invariant (they depend on the apex
choice): line unions split 56 / 84 across the 336 and 28 types, and the carry sets all lie in the
28 type.

## 3. Q3: phase-oscillator / XY / Ising with conference or Paley couplings (verdict: no predecessor outside own work)

- Own released paper `papers/conference-noise-metastability` (README line 29 and
  `verification/EVIDENCE.md` Sec. "Order 26: Paley(25) binary ground states"): already states the
  130-state count at order 26 with energy `-65` and a 3-dimensional ground torus. Read depth `partial`
  (those two passages, repo working copy). Any C1403 novelty sentence about 130 must cite it.
- The binary `+l` states are also exactly the ground states of the Ising model with coupling `-C` that
  attain the spectral bound `z^T C z <= l n` (auditor's remark: equality iff `z` is a `+l`
  eigenvector). The ±J SK small-system landscape study (arXiv 2412.13580) treats complete-graph
  signed couplings and gauge (switching) invariance generically; no conference/Paley case found
  (`abstract/metadata only`, search snippet).
- Kuramoto on Paley graphs: Medvedev-Tang arXiv 1407.3990 (positive coupling, twisted states;
  `abstract/metadata only`, search snippet). Algebraic Kuramoto equilibria: arXiv 2111.02568
  (`abstract/metadata only`). Binary-sign Kuramoto couplings: Coolen-Pérez arXiv cond-mat/0210540
  (`abstract/metadata only`). Repulsive/frustrated oscillators: arXiv 2606.02512 (`abstract/metadata
  only`). Hong-Strogatz conformists/contrarians arXiv 1108.6117 (`abstract/metadata only`, cache
  title; read depth per C1404 audit also metadata).
- zbMATH Open: `conference matrix Kuramoto` 5 hits (all proceedings volumes, irrelevant on title);
  `conference matrix XY model` 1 hit (Metric algebraic geometry, 2024; irrelevant on title).

## 4. Search log (verbatim, load-bearing)

| Service                         | Query                                                                                                                        | Result                                                                                                              |
|---------------------------------|------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|
| OEIS                            | see Sec. 1                                                                                                                    | see Sec. 1                                                                                                          |
| zbMATH Open API `document/_search`, `results_per_page=8` | `Tables of two-graphs` (positive control)                                                                  | 9 hits incl. BMS 1981, 1979: control passed                                                                         |
| zbMATH Open                     | `Paley two-graph`                                                                                                             | 1 hit: Gyürki-Klin-Ziv-Av 2020 (zbMATH 1442.05248)                                                                  |
| zbMATH Open                     | `Paley switching strongly regular`                                                                                            | 1 hit: *New strongly regular graphs on 53 vertices* (2026), irrelevant on title                                     |
| zbMATH Open                     | `two-graph 50 vertices`                                                                                                        | 2 hits: Tables of two-graphs (1979), Strongly regular graphs (2022)                                                 |
| zbMATH Open                     | `Paley equitable partitions`; `Paley perfect colorings`; `Paley intriguing sets`; `strongly regular graphs (50,21,8,9)`       | 0 each                                                                                                              |
| zbMATH Open                     | `Paley tight sets`                                                                                                             | 7 hits, all ETF/frames/cliques on title; none on tight sets of Paley graphs                                         |
| zbMATH Open                     | `regular sets Paley graph`                                                                                                     | 23 hits; first 8 titles screened (PDS, cliques, clique number); none on regular sets of `P(q^2)`                   |
| zbMATH Open                     | `Latin square graph perfect colorings`                                                                                         | 4 hits, proceedings/orthogonal colourings, irrelevant                                                               |
| zbMATH Open                     | `ab:"Paley" & ab:"equitable partition"`                                                                                       | 2 hits: Goryainov et al. (1801.00438 published), *Average hitting times in f-equitable graphs*                      |
| zbMATH Open                     | `ab:"Paley" & ab:"intriguing"`                                                                                                 | 3 hits, all analysis (Paley-Wiener etc.), irrelevant                                                                 |
| arXiv API                       | `ti:Paulus AND ti:Thompson`; `abs:"Paley two-graph"`                                                                          | `totalResults 0` each                                                                                               |
| WebSearch                       | `tight sets OR intriguing sets Paley graph square order classification eigenvalue (q-1)/2`                                     | Goryainov et al., 2203.16081, 1902.03695, 1809.02644, 2102.11142; none classifies Paley intriguing sets             |
| WebSearch                       | `"intriguing sets" OR "Cameron-Liebler" Paley graph OR "Latin square graph" OR "net graph" affine plane parallel classes`       | 2204.10115 (polar-space SRGs), Cameron-Liebler in PG(3,5)/bilinear forms; nothing Paley-specific                   |
| WebSearch (extended)            | `strongly regular graphs (50,21,8,9) switching class Paley two-graph enumeration all graphs`                                    | Byzov, BNS, Maksimović 2023, BMS, Brouwer; no enumeration of the class                                             |
| WebSearch (extended)            | `"(50,21,8,9)" strongly regular graph automorphism group dihedral order 28 OR "Paley two-graph" all strongly regular graphs switching class 117600` | Maksimović 2018, 2023, Byzov; nothing with group of order 28                                  |
| WebSearch                       | `Gyürki Klin Ziv-Av "Paulus-Rozenfeld-Thompson graph" 26 vertices arXiv`                                                        | MathWorld only                                                                                                      |
| WebSearch (extended)            | `Kuramoto OR XY model conference matrix couplings ground states Paley`                                                          | own paper (GitHub/Zenodo), generic XY/Kuramoto                                                                      |
| WebSearch                       | `frustrated XY model OR phase oscillators coupling matrix two-graph OR Seidel matrix OR "equiangular" ground state manifold binary states` | 2606.02512, cond-mat/0210540; nothing on Seidel/two-graph couplings                                      |
| WebSearch                       | `Ising spin glass complete graph Seidel switching two-graph gauge ground states regular graph switching class`                  | 2412.13580, 0810.3189, Wikipedia; nothing on conference couplings                                                   |
| WebSearch                       | `Kuramoto oscillators "conference matrix" coupling equilibria OR "Paley graph" Kuramoto synchronization ground states`          | 2111.02568, 1407.3990, 1705.06568; nothing on conference couplings                                                  |
| Spence site                     | `https://www.maths.gla.ac.uk/~es/SRGs/50-21-8-9` (HTTP 200, 46018 bytes)                                                       | 18 graphs, all parsed (see Sec. 2.3)                                                                                |
| Brouwer table                   | `https://aeb.win.tue.nl/graphs/srg/srgtab1-50.html` (HTTP 200)                                                                  | row `50 21 8 9`: "switch OA(7,4)+*; switch skewhad 2 +*; 2-graph"; no list                                          |

Empty vs error: zbMATH returns `status_code 404` with `internal_code "successful access. No results
found."` for a genuine empty result (verified on the body); every zero above carried that string.
Web searches are first-page only.

## 5. Sources and read depth

| Source (as consulted)                                                                                                          | Read depth | Access / version / sections |
|--------------------------------------------------------------------------------------------------------------------------------|------------|-----------------------------|
| V. A. Byzov, *The Partition of Paley Graphs into Petersen Graphs and a New Strongly Regular Graph with Parameters (50,21,8,9)*, arXiv:2608.24414 | `full text` | cache `arXiv:2608.24414`, SHA-256 `1cf5667bd4e93bfc4e4f0251e58f9809131cf4a56e84861c1f56dbb3b430620a`; v1 (25 Aug 2026); all sections and references |
| E. Spence, SRG(50,21,8,9) data file (18 graphs from `S(2,4,25)`), maths.gla.ac.uk/~es/SRGs/50-21-8-9                         | `full text` (dataset) | fetched 2026-12-10, SHA-256 `128a5c5795aec1896c0a8d5ecbb20e43f397945cce9489527dab4e8d64cd7bd0`; not cached (not a PDF); all 18 matrices parsed |
| M. Maksimović, *Enumeration of Strongly Regular Graphs on up to 50 Vertices Having S3 as an Automorphism Group*, Symmetry 10(6) 212 (2018), DOI `10.3390/sym10060212` (bibliographic data from Byzov ref. [16] and the PDF) | `partial` | cache `10.3390/sym10060212`, SHA-256 `babde7c280336145768aac6a31b8c7dd4c2e7487c7d5c1a839a60a71117fb285` (added this session); published version; abstract, Sec. 4.6, Thm 9, Table 9 |
| M. Maksimović, *On Some Regular Two-Graphs up to 50 Vertices*, Symmetry 15 (2023) 408, DOI `10.3390/sym15020408`             | `partial` | cache key same, SHA-256 `85e11dd98bf8337a354ee376dc9df4a5a1f8483ca6c07e6dbc166618adaaffc9`; published; abstract, Table 1, Sec. 3.3 opening, Table 8 (extraction readable for Table 8; counts 2, 8, 35, 3, 3, 3, 1, 1, 1, 1, 1, 1) |
| F. C. Bussemaker, R. A. Mathon, J. J. Seidel, *Tables of two-graphs*, LNM (1981), DOI `10.1007/BFb0092256`                   | `partial` | cache, SHA-256 `ac9d300a4a0e5f46d4d4b36b66d5f620f616ffad3197ae93fad50b8ff224748a`; text lines 1700-1725 (n = 26 and n = 50 paragraphs) |
| A. E. Brouwer, SRG parameter table v ≤ 50, aeb.win.tue.nl/graphs/srg/srgtab1-50.html                                          | `partial` | fetched 2026-12-10, SHA-256 `e215469408c10181bc2b6afd44e320ad1a4638de2f0e4f862a4bd1aac359559e`; row (50,21,8,9) only |
| E. Spence, *Strongly Regular Graphs on at most 64 vertices* (index page srgraphs.php)                                         | `partial` | WebFetch + curl 2026-12-10; links and references list only |
| MathWorld, *Paulus-Rozenfeld-Thompson Graph*                                                                                    | `partial` | WebFetch 2026-12-10; whole short page (definition, group order 120, references) |
| Tavis Rudd, `papers/conference-noise-metastability` (own released paper)                                                       | `partial` | repo working copy; README line 29, `verification/EVIDENCE.md` Order-26 section |
| A. E. Brouwer, H. Van Maldeghem, *Strongly Regular Graphs* (CUP 2022)                                                          | `secondary only` | C1404 audit Sec. 1 (partial: Secs. 1.1.13, 8.10, 10.9, Table 10.1) |
| R. A. Bailey, P. J. Cameron, A. L. Gavrilyuk, S. V. Goryainov, *Equitable partitions of Latin-square graphs*, arXiv:1802.01001 | `secondary only` | C1404 audit (partial: Sec. 5.3, Thms 5.4-5.5) |
| R. F. Bailey, G. P. Nagy, V. Smaldore, arXiv:2608.30330                                                                         | `secondary only` | C1404 audit (partial: Sec. 6.1, Thm 6.4); this session only a grep for `336|PGL(2,7)|q = 49|P(49)|order 28|50,21` (no hits) |
| S. Goryainov, V. Kabanov, L. Shalaginov, A. Valyuzhenich, arXiv:1801.00438                                                     | `secondary only` | C1404 audit (partial: abstract, Sec. 1 opening); this session keyword grep only |
| S. Goryainov, H. Lin, arXiv:2104.08839; De Bruyn et al., arXiv:2611.25727; *Cliques in Paley graphs of square order and in Peisert graphs*, arXiv:2503.09914 (cache SHA-256 `048add76…`) | `secondary only` (first two, C1404 audit); 2503.09914 `abstract/metadata only` (cache title) | keyword grep only this session |
| B. De Bruyn, H. Suzuki, *Intriguing sets of vertices of regular graphs*, Graphs Combin.                                         | `secondary only` | BvM reference line via C1404 audit |
| Š. Gyürki, M. Klin, M. Ziv-Av, *The Paulus-Rozenfeld-Thompson Graph on 26 Vertices Revisited and Related Combinatorial Structures*, in *Isomorphisms, Symmetry and Computations in Algebraic Graph Theory*, Springer Proc. Math. Stat. 305, 73-154 (2020), DOI `10.1007/978-3-030-32808-5_4` | `abstract/metadata only` | zbMATH 1442.05248 (review text unavailable), Crossref, Semantic Scholar (no abstract); full text **could not access** |
| *On intriguing sets in five classes of strongly regular graphs*, arXiv:2204.10115                                               | `abstract/metadata only` | WebSearch snippet |
| Intriguing sets / tight sets search hits: arXiv 2203.16081, 1902.03695, 1809.02644, 2102.11142; Cameron-Liebler arXiv 1803.10442, 2004.02104 | `abstract/metadata only` | WebSearch snippets (titles) |
| Medvedev-Tang arXiv:1407.3990; arXiv:2111.02568; arXiv:1705.06568; Coolen-Pérez arXiv:cond-mat/0210540; arXiv:2606.02512; arXiv:2412.13580; arXiv:0810.3189 | `abstract/metadata only` | WebSearch snippets |
| Hong-Strogatz arXiv:1108.6117                                                                                                    | `abstract/metadata only` | cache title |
| OEIS A002457, A288185, A046775, A138409 (and non-screened large result sets)                                                     | `abstract/metadata only` | OEIS `%N`/`%S` lines |

Count check: `full text` 2 (Byzov; Spence dataset). `partial` 7 (Maksimović 2018, Maksimović 2023, BMS,
Brouwer table, Spence index, MathWorld, own paper).

## 6. Coverage statement

- Searched and found nothing: OEIS for all listed sequences; zbMATH Open for Paley +
  equitable/perfect-colouring/intriguing, and for `(50,21,8,9)`; arXiv API for Paley two-graph;
  web searches above (first page only) for Paley/Latin-square intriguing or Cameron-Liebler sets, the
  SRG(50,21,8,9) switching-class enumeration, and conference-coupled Kuramoto/XY/Ising.
- Could not access: Gyürki-Klin-Ziv-Av 2020 full text (closed; no preprint located) — open gap for
  the explicit 130 statement; Maksimović 2018 adjacency data [23] (not retrieved; needed to verify
  the 336-type identification by graph comparison); BMS 1981 later tables (only the paragraph read).
- NOT COVERED: MathSciNet (institutional authentication), Google Scholar (blocks automated access).
  Every "not located" verdict here is "to our knowledge".
- Not searched: forward citations of Byzov 2026 and Maksimović 2018/2023 (three-graph citing-set
  closure per conventions not run); Spence/McKay data for other 50-vertex two-graphs; Peisert graphs.
  These are the first things to run before any manuscript claim that the `D14` graph is new.

## 7. Could this anchor a short standalone combinatorics note? (auditor's assessment)

- The counts 6 and 130 alone: no. 130 is an orbit-stabilizer corollary of BMS 1981 + BvM Table 10.1,
  the order-26 classification is Bailey et al. Thm 5.4, and 130 already appears in Tavis's own paper.
- Order 50: **yes, plausibly**, as a note titled along the lines of "The strongly regular graphs in the
  switching class of the Paley two-graph on 50 vertices": complete certified enumeration (5726
  apex-normalised, i.e. 5726 labelled SRG(50,21,8,9) of one valency), exactly three isomorphism types
  with groups `PGL(2,7)`, `C25 : C4`, `D14`, of which the `D14` graph was not located in the
  literature, plus the line-union / carry / trade description from C1404 Sec. 12. Gates before
  claiming: (1) an independent recount of 5726 (Ergodis, as C1404 Sec. 12 already plans) and a
  repo-committed bundle per `notes/research-reproducibility-conventions.md` (the computation here is
  scratch only); (2) compare the 336-type with Maksimović's data; (3) forward-citation closure on
  Byzov and Maksimović in OpenAlex/Crossref/Semantic Scholar, and a check of Spence/McKay two-graph
  data; (4) MathSciNet stays NOT COVERED. Natural extension: `q = 81` (order 82) and `q = 121`
  (order 122), where meet-in-the-middle is infeasible but the ridge-sum formulation is not.

## 8. Incidental gems (not verdicts)

1. The `D14` SRG(50,21,8,9) (Sec. 2.3): fixes a vertex (stabilizer vertex orbits 1 + 7 + 14 + 14 + 14),
   contains 84 three-line unions and all 1176 carry sets. Candidate new graph.
2. `5726 = 117600 (1/336 + 1/100 + 1/28)`; the line-union family splits 56 / 84 across the 336 and 28
   types, i.e. 14 + 21 of the 35 three-line choices per square direction (auditor's inference: these are
   the two orbits of the square-multiplier affine group on 3-subsets of `F_7`; not computed).
3. The ridge-family split of C1404 Sec. 12 is apex-dependent: none of the three families (lines,
   carry, other) is a union of full `PSigmaL(2,49)` orbits, so the split is a coordinate artefact,
   not an isomorphism invariant (the whole 100-type orbit does lie inside "other").
4. At order 26 the `PSigmaL` stabilizer (order 120) of a state has vertex orbits 6 + 20: the PRT graph
   is not vertex-transitive, while at order 50 exactly one of three types is.

Discovery-track logging and any ledger row are left to the card owner (outside this report's write
scope). No surface currently repeats a C1403 novelty verdict.

Scratch replay (not durable): `/tmp/claude-1000/s/624611592603/scratchpad/orbits.py` (SHA-256 `216c0bd8…`),
`lines.py` (`1010e9a3…`), `stabord.py` (`b0ca9456…`), `byzov_cmp.py` (`bfe8bdd8…`), run under
`nix shell --impure --expr 'with import <nixpkgs> {}; python3.withPackages (p: [p.numpy])'` with
argument `notes/C1404 7`; nauty 2.9.3 `labelg -q all.g6 canon.g6`.
