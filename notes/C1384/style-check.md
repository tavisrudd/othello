# C1384 style check: sym5-griffiths-exceptional against papers/style-guide.md

Manuscript `papers/sym5-griffiths-exceptional/sym5_griffiths_exceptional.tex` (29 pp.) and its
README, checked section by section against the style guide. Verdicts: **conforms**, **partly** (with
the gap), **open** (not yet done; owner named).

## Stylistic model

| Item                                              | Verdict  | Evidence                                                                                                  |
|---------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------|
| Central idea visible early                        | conforms | §1.1 "The key idea" names the torsor, the criterion and the gonality bound before any technical section |
| Severe skeleton; main theorem early               | conforms | Theorem 1.1 (`thm:main`) on p. 1; Theorem 1.2 (`thm:main-seven`) follows                                |
| Calm tone; no "remarkable/surprising/powerful"    | conforms | grep for the listed words is empty                                                                        |
| Expand the bottleneck, compress the routine       | conforms | the relative class (Lemma `lem:relative-class`) and the criterion are written in full; routine group facts compressed |

## Governing principles

| Item                                              | Verdict  | Evidence                                                                                                  |
|---------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------|
| Object, question, result first                    | conforms | intro opens with the summand and the theorem; related work follows the strategy                           |
| Every word tells; no defensive prose              | partly   | one more sentence-level pass is due after the cold read                                                   |
| Hierarchy of main ideas, census, provenance       | conforms | census data (the avoider table) inside Theorem `thm:avoiders`; trust in §12 only                          |
| Claims at natural strength, trust boundary visible| conforms | ineffectivity stated in Theorem 1.1, the abstract and §10; imports named in §1.2 and §12                  |

## Layered exposition

| Item                                              | Verdict  | Evidence                                                                                                  |
|---------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------|
| Gloss specialized terms at first use              | conforms | coefficient prime, certificate, sheets, sibling flip, avoids, admissible, curve of sections glossed where introduced |
| Translate at interfaces only                      | conforms | affine fixed point = nonzero local class stated once (end of §3, §6.2)                                    |
| No reteaching; conventions stated                 | conforms | §3 conventions (fields, coefficients, covariant Tate modules, labels of the companion)                    |
| Roadmap before multi-stage arguments              | conforms | section openings of §§4–8, 11 state the goal in one or two sentences                                       |
| Concrete example before dense construction        | partly   | no worked example of a single j; the prime 7 (§11) plays the role of the explicit case                     |

## Two-track architecture

| Item                                              | Verdict  | Evidence                                                                                                  |
|---------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------|
| Four rhetorical levels separated                  | conforms | problem (§1), mechanism (§1.1, §2), exact proofs (§§3–11), verification (§12)                             |
| Conceptual overview before literature/trust       | conforms | §1.1–1.2 precede §1.3 related work                                                                         |
| One model case                                    | partly   | the prime 7 is presented as the explicit-prime case with a visible boundary; no smaller model case         |
| Unconditional vs computational layers separated   | conforms | §1.2 and §12 list the computational inputs; theorems carry `\evidence` annotations                         |
| One job per navigational device                   | conforms | §1.1 why; §2 proof map (dependencies); theorems exact; §12 trust                                           |
| First-pass reading guidance before dense proofs   | partly   | §2 "Where the difficulty lies"; no explicit skip guidance inside §4                                        |
| Results-and-mechanisms table                      | conforms | Table 1 in §2 (step, obstruction, mechanism, statement)                                                    |
| Conceptual diagram                                | open     | none; a diagram of torsor → criterion → finiteness could replace part of §2 prose (cold-read decision)     |
| No duplicated proof summaries                     | conforms | abstract, §1.1 and §2 each carry a different layer                                                         |

## Introductions and abstracts

| Item                                              | Verdict  | Evidence                                                                                                  |
|---------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------|
| Abstract: object, theorem, mechanism, boundaries  | conforms | object and theorem (sentence 1), ineffectivity, mechanism highlighted in conceptual terms (torsor with full affine monodromy, Galois-image criterion, gonality, change of prime) without proof details, boundary at 7, computer assistance |
| No table of contents in the abstract              | conforms |                                                                                                           |
| Main theorem on p. 1–2; plain-language key idea   | conforms | §1, §1.1                                                                                                  |
| Novelty account proportionate                     | conforms | no novelty claim; related work positions neighbours (claim ledger: no novelty rows)                       |
| Conceptual vs finite verification distinguished   | conforms | §1.2 last paragraph, once                                                                                 |
| Default opening sequence                          | conforms | object → theorem → key idea → strategy → related work                                                     |

## Programme papers

| Item                                              | Verdict  | Evidence                                                                                                  |
|---------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------|
| No banners, ordinals, programme maps              | conforms |                                                                                                           |
| Companion named by its title at first mention     | conforms | §1 first paragraph; cited as [Density] thereafter                                                         |
| "this paper" for the current paper                | conforms |                                                                                                           |
| Coda for cross-paper placement                    | n/a      | no programme placement is made                                                                            |

## README math

| Item                                              | Verdict  | Evidence                                                                                                  |
|---------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------|
| No `\operatorname` or custom macros               | conforms | only `$\`\overline{\mathbb Q}\`$`; the rest Unicode (ℚ, ℂ, E⁵, X₀(3), 𝔽ℓ, SL₂)                             |
| Multi-token sub/superscripts braced               | conforms | no TeX subscripts in the README                                                                           |
| Lede checker normalization in step                | conforms | `check-claims.py` lede() maps the README spelling to the abstract; gate passes                            |
| Rendered on GitHub before export                  | open     | to be viewed at export time (no export in this card)                                                      |

## Theorem and proof architecture

| Item                                              | Verdict  | Evidence                                                                                                  |
|---------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------|
| Lead with the contribution's form                 | conforms | Theorem 1.1 qualitative cofinite statement; precise form Theorem `thm:cofinite-ell`                       |
| One conceptual scale per theorem                  | conforms | torsor, criterion, level 3, gonality, large primes split into separate statements                         |
| Stable semantic identifiers                       | conforms | every theorem-like statement labelled (`thm:`, `prop:`, `lem:`, `cor:`); claim map keyed by label        |
| `\label`/`\eqref`, no `\tag`                      | conforms | `eq:family-class` referenced by `\eqref`                                                                  |
| Imports and finite steps named before/inside proofs | conforms | `\imports`/`\evidence` annotations; proofs say where each enters                                        |
| Strategy paragraph for substantial proofs         | conforms | §2, §4 opening, §6 opening, §11 opening                                                                   |
| Conceptual reduction vs finite exclusion visible  | conforms | e.g. Theorem `thm:avoiders` proof separates completeness from the computed table                          |
| No "clearly/obviously"                            | conforms | grep empty                                                                                                |
| No filenames, hashes in proofs                    | conforms | proofs cite "exact computation, §12"; filenames only in the verification README                           |

## Computational and formal evidence

| Item                                              | Verdict  | Evidence                                                                                                  |
|---------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------|
| Five categories distinguished                     | conforms | §12 "Categories" (text, non-author imports, companion, computations; no formal proofs)                    |
| Search domain, completeness, exact arithmetic     | conforms | §12 "Search domains and completeness"; Table 2                                                            |
| Toolchain, entry point, determinism               | conforms | §12 "Replay"; verification/README.md (versions, commands, no randomness)                                  |
| Formalization statement                           | conforms | "Nothing in this paper is formalized in a proof assistant."                                               |

## AI assistance disclosure

| Item                                              | Verdict  | Evidence                                                                                                  |
|---------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------|
| Unnumbered section before bibliography, standard form | conforms | text identical to the companion's, plus one sentence naming the exact-computation tools                 |
| README "AI assistance" before Citation            | conforms | identical text, gate-checked                                                                              |

## No process details

| Item                                              | Verdict  | Evidence                                                                                                  |
|---------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------|
| No reviews, drafts, forecasts, card/session history | conforms | `check-claims.py` scans every text file of the paper tree for card ids, reviewer, referee, red team, forecast, registered, "fixed before", draft; passes. Bundle scripts and outputs scrubbed |

## Literature, novelty, tone

| Item                                              | Verdict  | Evidence                                                                                                  |
|---------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------|
| Cite the source at theorem/page level             | partly   | pinpoints for all imports in `imported-sources.json`; Sutherland–Zywina cited for the moduli interpretation at abstract depth only (open) |
| Verified against originals                        | partly   | 0 of 21 sources at full text, most partial at the pinpoint (`notes/C1384/literature.md`); Frey review/secondary only (its rational-point hypothesis is met: Cor. `cor:bounded-degree`); Stichtenoth number secondary only |
| Neighbouring work at its strongest                | conforms | Cadoret–Tamagawa, Cadoret 2021, EHK, Dvornicich–Zannier, Hain–Matsumoto, Kerr–Tayou described at what was read |
| Priority stated once, neutrally                   | conforms | no priority claim                                                                                         |

## Terminology and notation

| Item                                              | Verdict  | Evidence                                                                                                  |
|---------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------|
| One notation per role                             | conforms | "coefficient prime" throughout (not "regulator prime"); `\cA_\ell`, `b_{\ell,w}`, `c_\ell`, `\cT_\ell` fixed |
| Acronyms defined                                  | conforms | CM spelled out at first use in Theorem 1.1 context                                                        |
| Title case                                        | conforms | "Infinite-Dimensional Symmetric-Fifth Griffiths Groups for All but Finitely Many Rational j-Invariants"   |
| Date: month and year only                         | conforms | `\date{December 2026}`, README byline                                                                     |
| Quantifiers, domains, degenerate cases stated     | conforms | admissibility (Lemma `lem:admissible`), hypotheses (a)–(d), conditions on ℓ listed in §10                 |

## Figures, tables, exact data

| Item                                              | Verdict  | Evidence                                                                                                  |
|---------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------|
| Tables with captions leading with the conclusion  | conforms | Table 1 (proof map), Table 2 (computations)                                                               |
| Rendered float check                              | partly   | clean build with no overfull boxes; page-by-page visual check not yet done                                |

## Sentence and paragraph discipline

| Item                                              | Verdict  | Evidence                                                                                                  |
|---------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------|
| One job per paragraph, topic sentence first       | partly   | first pass done; a paragraph-by-paragraph pass belongs after the cold read                                |
| Chatbot register words and syntax                 | conforms | grep for the listed words empty; no "Moreover/Furthermore"                                                |
| No architectural metaphors for dependence         | conforms |                                                                                                           |

## Conclusions and open problems

| Item                                              | Verdict  | Evidence                                                                                                  |
|---------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------|
| End mathematically                                | conforms | §13 "Open problems" follows the trust section                                                             |
| Concrete open problems                            | conforms | the bad primes P_η, rational points, ℓ-independence, number fields without a real place                   |

## Revision and review protocol

| Item                                              | Verdict  | Evidence                                                                                                  |
|---------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------|
| Statements-and-openings read                      | conforms | done once while assembling the proof map                                                                  |
| Clean build, warnings, references                 | conforms | `make release-check` passes (no warnings, byte-identical PDF)                                             |
| Cold reader (fresh Fable, companion mirror read-only) | open | gate item of the card; supervisor step                                                                    |
| Blind before/after comparison                     | n/a      | first version                                                                                             |
| Red-team overview and tables against the spine    | open     | with the cold read                                                                                        |

## Revision 1 (answer to cold read 1)

| Item                                              | Verdict  | Evidence                                                                                                  |
|---------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------|
| Abstract item 3 (mechanism, conceptual)           | conforms | conditional monodromy wording, P_η clause, "for such ℓ"; no proof details; README lede in step (gate)     |
| Proof map covers both main theorems               | conforms | rows "Prime 7" and "Boundary at 7" added below a rule; caption says which rows each theorem uses         |
| Cite the source at theorem/page level             | partly   | Sutherland–Zywina, Poonen, SGA 4 XVIII (3.2.6.2), Serre §4.4 closed; Frey, Faltings 1991, Brosnan–Pearlstein, Griffiths/Clemens/Nori below pinpoint (literature addendum) |
| AI disclosure matches what was checked            | conforms | sentence now refers to the depth recorded in the claim ledger                                            |
| No process details                                | conforms | `check-claims.py` vocabulary scan passes                                                                  |
| Notation overload (referee §4)                    | partly   | "eligible" primes instead of a second "admissible"; Π, P, W, D, S, B, Y overloads not renamed            |
| Conceptual diagram                                | open     | unchanged                                                                                                 |
