# C1445 · Editorial evidence and open decisions

Private calibration for `skewness-k3` · 11 December 2026 · Research baseline `237d4be1bee2fff23fdf61474b8a9ed8d66ac740`. Four partial comparisons, zero end-to-end reads counted for this editorial exercise. These observations inform placement and reader expectations. No priority adjudication.

## Which readers would stay for the proof?

| Reader | Reason to open | Point at which the reader needs help | Decision |
|---|---|---|---|
| Arithmetic geometer working on explicit periods | A real cycle on a specified K3 and exact control of its scalar | Why coarea still works at a critical value, why the final analytic bound is decisive | Primary language and pace |
| Specialist in special functions and exact integrals | A Gamma evaluation with a nontrivial prefactor | Why a pole surface supplies an absolute period and what the odd-prime comparison fixes | Retain the normalization calculations in the main text |
| Small-sample distribution theorist | An exact benchmark at a nonsmooth density value | Why six observations lead to five nodes and what the local slope says | Self-contained opening through the sphere integral |
| Metastability researcher | Exact per-destination rate | Which prior stochastic result supplies the rate reduction | Optional corollary, no second introduction |

## Calibration copies

Access via shared lit-search PDF and extracted text. Dates below identify arXiv versions. Observations are our editorial choices, with no inference about journal requirements.

1. **Spencer Bloch, Matt Kerr and Pierre Vanhove, [A Feynman integral via higher normal functions](https://arxiv.org/abs/1406.2664v3)** (2015, v3), partial. Introduction pp. 3–6 from (1.1) to the paper plan, Theorem 2.1.1, Theorem 2.2.1 and its proof opening, §7.1 pp. 61–62 including Proposition 7.1.1 and the opening of §7.1.1. The introduction gives an actual integration domain before explaining the cohomology. The special-value argument names the coefficient ambiguity and the cycle pairing. Here put the real locus and form together before discussing CM, and say exactly when the unknown algebraic multiplier disappears. Their relative integral is a comparison in exposition, not an imported evaluation. `arXiv:1406.2664` SHA-256 `f731f239365f71e7d1c9fddfac9438f4ace3731d6d54959ff358c565c417246f`.
2. **Yajun Zhou, [Wick rotations, Eichler integrals, and multi-loop Feynman diagrams](https://arxiv.org/abs/1706.08308v4)** (2017, v4), partial. §§1.1–1.2 through the first display of results (1.2.1–2), Theorem 2.2.2 through the contour deformation (2.2.3), §3.1 remark around (3.1.12). The Gamma identity is legible before the modular machinery. The proof opens with a change of integral that explains access to the special value. Use the same ordering for the statistic and its sphere integral. `arXiv:1706.08308` SHA-256 `733c57832a928a4ccfdc50f72c3c40b462678f5fa95e0429589f206f66ce3275`.
3. **Kenji Hashimoto, [Period Map of a Certain K3 Family with an S₅-Action](https://arxiv.org/abs/0904.0072v1)** (2009, v1), partial via Astra (terra). §0 pp. 1–5, §3.1 and opening of §3.2 pp. 22–23, Theorem 4.15 and proof pp. 33–35, §7.3 pp. 58–60 and appendix opening pp. 63–64. Proposition 3.1 isolates the exceptional fibers and Theorem 4.15 distinguishes their lattices. Give the parameter conversion and name the exact lattice at the point of use. Keep the selection of the period vector in the main proof, as distinct from the lattice input. `arXiv:0904.0072` SHA-256 `8c31ee0b1eb968f0c5a30d5baf69054164922638df8976d3c6f0ac0d4f807c90`.
4. **Shigekazu Nakagawa, Hiroki Hashiguchi and Yoko Ono, [Approximation to probability density functions in sampling distributions based on Fourier cosine series](https://arxiv.org/abs/2103.11712v2)** (2021, v2), partial via Astra (sol), substantive §§1–5 pp. 1–13 including tables and captions. The precise statistic precedes the recurrence and cosine approximation in §4 (6)–(8). Figure 1 gives a statistical check. Use their moment convention, but explain the local corner and distinguish the arithmetic role of certified bounds from a fit or simulation. `arXiv:2103.11712` SHA-256 `56e93baf83b952111c1752db9c8e06cc841c92e8a2c9731eedffcf6c447341f2`.

## Research inputs and intended placement

This is a reading index for the charter. All note stems below have prefix `notes/C1439/2026-12-11-c1439-` and suffix `.md`. Treat mathematical assertions as proposed results under verification.

| Semantic label | Role and destination | Evidence and outstanding check |
|---|---|---|
| central-density | Principal theorem, opening | `skewness-bound` opening, combining all inputs below. Audit exact antecedents separately from approximations. |
| real-integral | Enabling, first section | `conference-segre` §§3–6. Proof in notes. Isolate from oscillator setup and check all factors of two and sphere area. |
| corner | Supporting, near the question | `skewness-period` §4. Subsequent calculation, check both one-sided slopes and compare prior singular terms. |
| absolute-period | Enabling, main argument | `skewness-period` §§1–3. Check real orientation, empty real pole locus, tube, and imported lattice. |
| period-vector | Enabling, main argument | `skewness-cycle` §§1–4. Check transport and five linking numbers. Distinguish the dual coordinates from the projected vector. |
| cm-scale | Enabling, main argument | `skewness-cycle` §§5–6. Check original CM and Chowla–Selberg sources, differential weights and Galois ambiguity. |
| odd-valuations | Enabling, main argument | `skewness-odd-primes` §§1–4. Check the integral form, local equations and both inequalities on differentials. |
| dyadic-isolation | Essential analytic and certificate step, main conclusion plus appendix | `skewness-bound` §§1–3 and adjacent Python and JSON. Independent replay reported there. Recheck implementation against inequalities in the frozen paper. |
| rate | Optional application | `conference-segre` §4 and `skewness-bound` opening. Verify the published convention in `conference-noise-metastability` before including it. |

## Private workflow

Use the author's `01-editorial-guidance-workflow.zip` (SHA-256 `62870ee259524e91ae54ed6cc2a1692912834836543d9dd4ccb66aa457d76ab5`), especially the identity guide, charter template, style guide Part I and review workflow. Apply its context envelope separately for each role. Withhold this brief, the visual guide and older reviews in the first blind inference test. The guide has its own proposed opening and would supply the very answers the test should elicit. Record the first readers’ inferred identities, divergences and dispositions on the private card. Assign one ID per distinct defect with revision, location, evidence, consequence, owner, disposition and verification. No unresolved mathematical blocker can be settled by a stylistic choice.

The private visual study uses `notes/visual-proof-design.md`. The Clebsch PDF supplied the cover and interior layout reference. The oscillator source supplied the rhythm of question, construction and consequence. The footer uses the exporter’s landing URL `https://github.com/tavisrudd/skewness-k3` throughout. The public destination depends on Tavis creating the repository.

## Reviewer attribution correction · 2026-12-16

The review credits to Sol and Terra came from OpenAI `gpt-6.3-astra`.
The launch prompts used the names.

- Sol, run `01a2682d-17dc-7001-9d6c-730cb9f8ca5f`. It started without the parent's conversation.
- Terra, run `01a2682d-44ca-7062-be5a-34ad732d5a6c`. It started without the parent's conversation.

See [the attribution audit](../2026-12-16-sol-terra-attribution-audit.org).
