# Editorial Review: `papers/summary/README.md`

Target: `papers/summary/README.md` (1,159 lines, 13,809 words as of commit `4c5dc414f`), evaluated against `papers/style-guide.md` (Milnor's reader-first transparency, Serre's structural discipline, Strunk & White's economy).

## Section Size Profile

| Lines | Words | Section |
|---|---:|---|
| 1–39 | 290 | Title, TOC, opening manifesto, status callout |
| 40–219 | 1,557 | Selected headline results |
| 220–227 | 53 | Research frontiers and conditional extensions (1 bullet) |
| 228–270 | 1,599 | Theorems over infinite families (35 rows, wide cells) |
| 271–307 | 1,045 | Papers and entry points (22 rows, unsorted) |
| 308–336 | 204 | Research software (`ergodis`) |
| 337–1124 | 8,833 | Abstracts and non-specialist guides (22 entries) |
| 1125–1143 | 122 | Verification philosophy (duplicates `VERIFICATION.md`) |
| 1144–1159 | 116 | Contact and disclosure |

## 1. Structural & Organizational Defects

1. **Five-fold repetition of every paper.** Each paper is summarized up to five times in one file: (a) Selected headline results, (b) Theorems over infinite families, (c) Papers and entry points, (d) Standout result + Delivers + Why it matters, and (e) verbatim Abstract. Example: `compositional-recovery` repeats the exact 50-word sentence *"Labelled recovery costs determine the exact first equation escape cost and compose associatively..."* verbatim at L204–209, L268, and L829–833, then restates it in the abstract and again in `Delivers`. At 13,809 words, the landing page reads like a 45-page monograph rather than a portfolio front door.
2. **Four conflicting taxonomies across sections.**
   - `Selected headline results` groups by 3 areas (Algebraic geometry; Finite geometry; Coding & QI).
   - `Theorems over infinite families` is an unsorted 35-row wall of 100-word cells.
   - `Papers and entry points` is an unsorted 22-row table interleaving all areas.
   - `Abstracts and non-specialist guides` uses a fourth grouping (`Highlights` / `Clebsch` / `Further Geometry, Coding Theory, and Quantum Information Papers`) that dumps algebraic-geometry papers (`blown-up-theta-lattice`, `discrepancy-one-flips`, `hodge-atom-marker-ledger`) under "Further Geometry, Coding Theory, and Quantum Information".
3. **Orphaned section & incomplete TOC.** `## Research frontiers and conditional extensions` (L220–227) holds a single bullet (`Framed Formal Monodromy`) that already appears in three other sections. The TOC (L5–11) omits `## Research software`.
4. **Duplicated verification prose.** `## Verification philosophy` (L1125–1143) repeats `VERIFICATION.md` (L15–26) almost verbatim, even though the top status callout (L33–38) already links to `VERIFICATION.md`.
5. **No internal navigation.** Tables and headline bullets link straight out to GitHub PDFs/repos, with no anchor links to the abstracts below.

## 2. Prose & Style Defects (vs. `papers/style-guide.md`)

1. **Abstract manifesto instead of concrete mathematics (L13–31).** Three paragraphs about "sparse shadows", "coarse shadows", and "minimally enriched shadows" delay the first concrete mathematical object until line 49. A specialist landing on the page wants objects and theorems immediately, not a post-hoc grant slogan.
2. **Mechanical 4-label boilerplate in `Abstracts` (L337–1124).**
   - `**Who cares.**` is pure filler across all 22 entries (~600 words of *"Algebraic geometers working on X, Y, Z"*).
   - `**Delivers.**` mostly re-lists `**Standout result.**` as a noun-phrase catalog.
   - `**Why it matters.**` frequently lapses into tautological chatbot register (*"Complementary descriptions make different aspects of the same structured calculation visible."*, *"Error-pattern data can expose a code's underlying geometry even when the code is not given directly."*).
3. **Defensive & internal-audit leakage.**
   - Headline bullets carry referee-defense caveats that belong in the paper README (e.g., L60–63: *"It gives neither an integral lattice nor a polarization identification... General projective-bundle machinery is confined to optional extensions."*).
   - `ergodis` (L327–330) narrates retracted ratios it isn't even quoting (*"Two earlier headline ratios were retracted when the protocol was corrected and are not quoted."*).
4. **Notation, title, and formatting drift.**
   - Stray LaTeX / broken stripping: `(Y)` in L207–208 (`a balanced half (Y)... independent of (Y)` from `\(Y\)`), `Shen--Shoemaker`, `Tschinkel--Zhang`, `delta_0--IC--delta_0`.
   - Inconsistent math style: `F₁₁`, `Fq²`, `F_{p^e}`, `(Z/2)^10` vs `(Z/2)¹⁰`, `SL_2(q)` vs `SL₂(q)`, `lambda=uv`, `nu=1` vs `ν=1`, bare `q=13` (L134).
   - Stale/truncated titles: *Arcs complete outside a conic* (L586, old title of *Secant Defects with Prescribed Holes...*); `[Robust Local-Unitary Rigidity]` (L190, truncated).
   - Formatting nits: `> *Abstract*` vs `> *Abstract.*`, `ergodis` vs `Ergodis`, unused `figures/research-activity/` directory.

## 3. Recommended Reorganization Options

### Option A (Recommended): Crisp Front Door (`README.md`, ~2,500–3,500 words) + `ABSTRACTS.md`
1. **Opening (1 paragraph + 3-line status callout):** Name the three areas and concrete objects in 4–6 sentences; compress the unifying theme to 1–2 sentences; link `VERIFICATION.md`.
2. **Selected Highlights (6–8 flagship results, grouped by area):** 2–4 sharp sentences each (theorem + mechanism + PDF/repo link), stripped of defensive caveats.
3. **Catalogue by Area (4 grouped tables: Algebraic Geometry & Rationality; Finite Geometry & Designs; Clebsch & Conference-Matrix Series; Coding Theory & Quantum Information):** Replaces *both* `Theorems over infinite families` and `Papers and entry points` (and folds `Framed Formal Monodromy` in with a `[conditional]` marker). Columns: Paper (PDF · repo · DOI), Main Result, Scope / Quantifier.
4. **Research Software (`ergodis`):** 1 tight paragraph with current paired-protocol numbers only (drop internal retraction history).
5. **`ABSTRACTS.md` (linked from `README.md`):** Grouped in the same 4 areas. Each entry keeps only: Title + PDF/repo/DOI + **1–2 sentence orientation** + **verbatim Abstract** + any quoted **Attribution/Priority boundary** (preserving `literature-audit-conventions.md` § "Novelty text has one home"). Drop `Standout result`, `Delivers`, and `Who cares`.
6. **Footer:** Drop duplicate `Verification philosophy`; keep `Contact and disclosure` concise.

### Option B: Single-File Tighten (`README.md`, ~6,000–7,000 words)
Keep everything in `README.md`, applying the same opening rewrite, 4-area unified table, `ergodis` cleanup, notation/title fixes, and collapsing the stripped-down abstracts into per-area `<details>` blocks.
