# Literature Audit — `conference-noise-metastability` (C1395)

- **Date:** 2026-12-08
- **Owning card / lane:** `C1395` (`conference-networks`)
- **Paper:** `papers/conference-noise-metastability/main.tex`
- **Governing protocol:** `notes/literature-audit-conventions.md`
- **Opening summary of read depths:** Of **13** individually named sources below, **0** were read at `full text` end-to-end, **3** were read at `partial` depth directly from cached PDFs in `/tmp/persistent/tavis/lit-search/` (`arXiv:cond-mat/9807384`, `arXiv:1702.01837`, `arXiv:2611.14603`), **1** is an author-owned companion paper (`conference-cut-spectra`, Zenodo `10.5281/zenodo.21766747`, present locally in `papers/conference-cut-spectra/`), and **9** are at `abstract/metadata only` (or search-snippet) depth. Because full-text coverage is partial and MathSciNet is `NOT COVERED`, all novelty statements in `papers/conference-noise-metastability/claim-ledger.md` are scoped strictly to the exact conference-network model and explicitly abstain from unrestricted priority claims.

---

## 1. Cached sources (`/tmp/persistent/tavis/lit-search/`)

All fetched open-access PDFs were verified via `litcache.py add` (`%PDF` magic check + `pdftotext`):

| Cache key | Title & version | SHA-256 | Read depth | Exact passages read |
|---|---|---|---|---|
| `arXiv:cond-mat/9807384` | R. Moessner & J. T. Chalker, *Low-temperature properties of classical, geometrically frustrated antiferromagnets* (arXiv v1 preprint, 1998; published *Phys. Rev. B* 58 (1998), 12049) | `fc64d1f115f179a917c3eccb97722ea5dbea99633df8971cc083556e99e47e58` | `partial` (preprint version read; published PRB version not read separately) | Abstract; §III.A "The single tetrahedron" (text lines 2278–2465, 2567, 2645): four-spin collinear XY order by disorder, non-integrable harmonic weights at singular collinear states. |
| `arXiv:1702.01837` | L. Michel, *About small eigenvalues of the Witten Laplacian* (arXiv preprint; published *Pure Appl. Anal.* 1 (2019), 149–206, DOI `10.2140/paa.2019.1.149`) | `c14308c41fe7f0583ba791735716152f2b587377b9d2132f3ef9d1427371d3cb` | `partial` (preprint version read; published PAA version not read separately) | Abstract, §1 Theorem 1.1 (lines 218–245), §2 compact-manifold hypotheses, §7.1.1 Theorem 7.1 (weighted saddle-graph incidence matrix for equal-depth Morse wells). Confirms $\Delta_\phi = \varepsilon(-L)$ with $\phi=E/2$, $h=\varepsilon$, $2S=\Delta$. |
| `arXiv:2611.14603` | Y. Wang & L. Zhu, *An Eyring-Kramers Formula for Singular Wells* (arXiv v1, 10 Nov 2026) | `49b3d24cf71e1af48b1201e5a5088f26132c9f58e8b5a45321c584bb90afd46d` | `partial` (arXiv v1) | Abstract and §1 Introduction (lines 1–55). Proves exponential Eyring–Kramers formula between two *disconnected* compact zero components across a positive-height nondegenerate index-one Morse saddle. Distinct from our connected zero-energy graph / barrierless polynomial $\varepsilon^{-3/2}$ regime. |
| `arXiv:2210.12788` | P. Abdalla, A. S. Bandeira, M. Kassabov, V. Souza, S. H. Strogatz, A. Townsend, *Expander graphs are globally synchronizing* (arXiv preprint; *Adv. Math.* 2026) | `f70f8f651dbac9199b1eea03017ba649adf3d236a32e1f631d85eb59d8605798` | `abstract/metadata only` (cached for provenance; cited only to contrast unsigned synchronization with signed frustrated couplings) | Title/abstract metadata only. |

---

## 2. Other named sources (unconditional read-depth ledger)

Every source named in the manuscript or screened as a potential predecessor carries its read depth unconditionally:

| Source | Identifier | Read depth | Role / disposition |
|---|---|---|---|
| T. Rudd, *Balanced Cuts of Conference Matrices: Squared-Spectrum Rigidity and Hermitian Holonomy* (Dec 2026) | DOI `10.5281/zenodo.21766747` (local `papers/conference-cut-spectra/`) | `partial` (author-owned sibling paper inspected in monorepo) | Supplies optical cut-spectrum background; no theorem dependency for Sections 2–7 proofs. |
| J. Villain, R. Bidaux, J.-P. Carton, R. Conte, *Order as an effect of disorder*, *J. Physique* 41 (1980), 1263–1272 | DOI `10.1051/jphys:0198000410110126300` | `abstract/metadata only` (ScienceOpen/ResearchGate bibliographic excerpt in intake audit) | Historical attribution for order by disorder; not a theorem dependency. |
| C. L. Henley, *Ordering due to disorder in a frustrated vector antiferromagnet*, *Phys. Rev. Lett.* 62 (1989), 2056–2059 | DOI `10.1103/PhysRevLett.62.2056` | `abstract/metadata only` (APS abstract) | Historical attribution for fluctuation-selected collinear states; not a theorem dependency. |
| A. Bovier, M. Eckhoff, V. Gayrard, M. Klein, *Metastability in reversible diffusion processes I*, *J. Eur. Math. Soc.* 6 (2004), 399–424 | DOI `10.4171/JEMS/14` | `abstract/metadata only` (EMS abstract + search snippet of pp. 415 eqs. 5.6–5.8 in intake audit) | Classical potential-theoretic capacity/hitting-time background; our singular graph capacity limit is proved directly in Section 5. |
| P. R. Halmos, *Two subspaces*, *Trans. Amer. Math. Soc.* 144 (1969), 381–389 | Classic two-projection reference | `abstract/metadata only` (standard citation) | Classical two-projection block decomposition background; Theorem 3.1 is proved directly in full. |
| S. H. Strogatz, *From Kuramoto to Crawford: exploring the onset of synchronization in populations of coupled oscillators*, *Physica D* 143 (2000), 1–20 | DOI `10.1016/S0167-2789(00)00094-4` | `abstract/metadata only` (Crossref API verified 2026-12-08) | Standard Kuramoto phase-oscillator background reference in §1; not a theorem dependency. |
| *Geometric Characterization of the Eyring–Kramers Formula*, *Comm. Math. Phys.* (2023) | DOI `10.1007/s00220-023-04845-z` | `abstract/metadata only` (Springer abstract + search snippet; cited-by graph screened below) | Related degenerate minima/saddles; dismissed as non-overlapping (does not treat barrierless zero-energy graphs). |
| *Metastable diffusions with degenerate drifts*, *Ann. Inst. Fourier* | DOI `10.5802/aif.3636` | `abstract/metadata only` (AIF abstract) | Smooth Morse–Bott setting; dismissed (singular quartic graph junctions are not smooth Morse–Bott manifolds). |
| *Sharp Spectral Gap for Some Degenerate Witten Laplacians*, *Ann. Henri Poincaré* (2026) | DOI `10.1007/s00023-026-01673-4` | `abstract/metadata only` (Springer search excerpts) | Related degenerate semiclassical work; dismissed (no direct application or barrierless graph limit in inspected excerpts). |
| N. Berglund & B. Gentz, *The Eyring–Kramers Law for Potentials with Nonquadratic Saddles* | *Markov Process. Related Fields* | `abstract/metadata only` (abstract) | Nonquadratic positive-barrier saddles; dismissed (distinct from zero-energy arcs). |

---

## 3. Multi-graph citation counts and screened sets (2026-12-08)

Queried OpenAlex, Crossref, and Semantic Scholar independently by pinned DOI (no title-search resolution):

| Seed | Pinned DOI | OpenAlex | Crossref | Semantic Scholar | Notes |
|---|---|---:|---:|---:|---|
| Moessner–Chalker (1998) | `10.1103/PhysRevB.58.12049` | 532 | 432 | 288 | Large physics literature; full citing set not exhaustively screened (532 works). |
| Michel (2019) | `10.2140/paa.2019.1.149` | 49 | 26 | 44 | OpenAlex citing set (`W2735949075`, 48 returned records) screened on `title` with discriminator `conference|kuramoto|quartic|order by disorder|order-by-disorder|frustrated|singular|junction`: **0 hits**. |
| Bovier–Eckhoff–Gayrard–Klein (2004) | `10.4171/JEMS/14` | 449 | 240 | 422 | Classical potential-theory seed; full citing set not exhaustively screened. |
| Degenerate EK (2023) | `10.1007/s00220-023-04845-z` | 14 | 5 | 12 | OpenAlex citing set (`W4387136609`, 13 returned records) screened on `title` with same discriminator: **1 hit** (`arXiv:2611.14603`, Wang & Zhu 2026, promoted above and checked at `partial` depth -> distinct disconnected-well positive-barrier regime). |

Additional OpenAlex metadata queries (2026-12-08; non-exhaustive discovery):
- `search=conference matrix Kuramoto` -> 5,894 works (top results are unsigned Kuramoto synchronization; no signed conference-matrix barrierless metastability match in top results).
- `search=order by disorder Dirichlet capacity metastability` -> 264 works (top results are BEGK 2004, Glauber dynamics, Markov chains).
- `search=quartic junction metastability capacity` -> 205 works (no mathematical diffusion-on-graph match in top results).

Prior search queries from the 2026-12-08 intake pass are preserved verbatim in `notes/C1395/intake/literature_audit.md`.

---

## 4. Coverage statement

- **Searched and found no exact overlap:** OpenAlex citing sets of Michel (2019) (48/49 works, title screen) and Degenerate EK (2023) (13/14 works, title screen; sole hit `arXiv:2611.14603` inspected and distinguished); targeted OpenAlex keyword queries; prior web-search batches in `notes/C1395/intake/literature_audit.md`.
- **NOT COVERED (open gaps carried forward):**
  - **MathSciNet:** NOT COVERED (requires institutional authentication).
  - **zbMATH Open:** Not queried in this pass.
  - **Exhaustive citing-set screen of Moessner–Chalker (532 works) and BEGK (449 works):** Not exhaustively screened; only targeted keyword intersections were checked.
  - **Full-text read of paywalled published versions** of BEGK (2004), Henley (1989), Villain et al. (1980), and `10.1007/s00220-023-04845-z` / `10.1007/s00023-026-01673-4`.

**Consequence for manuscript and ledger:** The manuscript makes **no** unrestricted priority or "first" claim. Order by disorder (Villain, Henley, Moessner–Chalker), potential-theoretic capacity/hitting-time identities (BEGK), two-projection algebra (Halmos), and equal-depth Morse Eyring–Kramers theory (Michel) are attributed explicitly. Novelty is scoped strictly in `papers/conference-noise-metastability/claim-ledger.md` to the exact conference-network realization, uniform quartic comparison, two-sided Dirichlet-form capacity limit with optical resistance formula, and polynomial hitting-time prefactor.
