# Cubic-threefolds research archaeology

A bounded retrospective evidence packet for *The Beginning of Infinity*, a study of how a human researcher and AI agents generated questions, tested explanations, corrected errors and developed their research methods together. It follows two focal manuscripts back through their predecessors and forward to selected consequences. The monorepo evidence is pinned to `othello` revision `dc8fdef39a6cb55a899dc6437dae104d07efde1d` (2026-12-08); dated reports can describe older events, and Git author dates need not be discovery dates. No mathematical results were re-proved for this packet.

Start with `WORKED_RESEARCH_LOOP.md`. It follows a mathematical connection through a failed test and a new result, then shows how Tavis redirected a supervised follow-up.

The two papers ask different questions:

- **`cubic-stabilization-m1`.** Can adding one extra geometric parameter make a smooth complex cubic threefold parametrizable by rational functions? The paper reports that even after adding a projective line, the threefold remains irrational.
- **`sym5-fano-selmer`.** Can the lines on a cubic threefold supply two independent geometric classes that account for part of an elliptic curve's arithmetic? For the curve labelled `176c2`, the paper reports that two such classes form an integral basis for a rank-two Selmer group in the setting studied. It separately reports that the associated L-function vanishes to order two at its central point.

- Follow the **history** in `FINDINGS.md` and the two case studies linked below.
- See **how the work was done** in `RESEARCH_PRACTICES.md`, `RESEARCH_AS_SEARCH.md` and `USER_SESSION_EXAMPLES.md`.
- Inspect **what the evidence supports** in `CLAIMS_AND_VERIFICATION.md` and `COUNTEREVIDENCE_AND_LIMITATIONS.md`.

The rough diagrams identify major research branches, not every card or a proof-dependency graph. Solid arrows denote a documented succession, use, or recorded research branch; dotted arrows indicate a broad programmatic link or unresolved causal choice. Edges and their evidence/confidence are in `data/discovery_edges.tsv`. Long-range beginnings are a retrospective contextual map, not evidence that an Othello calculation logically implies a cubic theorem.

## A. One-stabilization irrationality

See `CASE_A_STABILIZATION.md`.

```mermaid
flowchart LR
  O[Othello and Queens] -. research programme .-> G[Games and projective caps]
  G --> Q[q=11 arcs and conic deep holes]
  Q --> C[Clebsch rigidity and code reconstruction]
  C -. programme development .-> V[Golden orientation, Paper V and cubic epilogue]
  V -. choice of quantum method unresolved .-> K[C907 quantum block]
  K --> R[Atomwise claim retracted; framed comparison]
  V --> L[Cubic lane and m=1 manuscript]
  R --> D[C924 comparison repair]
  L --> D
  D --> F[Fano families and Hodge conservation]
  F --> M[Current one-stabilization manuscript]
  M --> P[Lower bound for exact level two]
  X[Stable rationality counterexamples] --> P
```

## B. Fano cycles and symmetric-fifth arithmetic

See `CASE_B_FANO_CYCLES.md`.

```mermaid
flowchart LR
  O[Othello and Queens] -. research programme .-> G[Games and projective caps]
  G --> Q[q=11 arcs and conic deep holes]
  Q --> C[Clebsch programme]
  C -. shared cubic-pencil lineage .-> P[A5 cubic pencil and marked Fermat member]
  P --> I[Hartlieb isogeny and Fassina derivative combined]
  I --> S[Fano cycle projected to Sym5 on E5]
  S --> T[816b target ruled out for this construction]
  T --> U[324c2 finite-field test]
  U --> V[Reciprocal cubics yield pair on 176c2]
  V --> W[Integral Selmer basis]
  W --> Y[Central analytic order two]
  W -. seed and new questions .-> Z[Families, heights and Griffiths groups]
```

For the arrows and their limits, see A18–A22 and B01–B44; the human prompt, assistant's proposed bridge, and failed first arithmetic target have message-level records B20–B25. The two diagrams share early research context; they do not assert that the one-stabilization theorem itself implies the Fano-cycle construction.

## Document inventory

- **Orientation and history.** `CONTEXT_AND_GLOSSARY.md` defines the mathematics, participants and shorthand and gives a worked card-folder example. `LANE_CHRONOLOGY.md` explains the census. `FINDINGS.md`, `CASE_A_STABILIZATION.md`, `CASE_B_FANO_CYCLES.md` and `CORRECTIONS_IN_PRACTICE.md` trace the cases, including failed approaches. `POST_DOI_ITERATIONS.md`, `POST_DOI_CASE_A.md` and `POST_DOI_CASE_B.md` trace release-era revisions and explain the limits of local commit and tag timestamps.
- **Working practices.** `WORKED_RESEARCH_LOOP.md` and `USER_SESSION_EXAMPLES.md` show documented interactions. `RESEARCH_PRACTICES.md` connects those interactions to written policy. `RESEARCH_AS_SEARCH.md` explains the game-tree move-ordering and algebraic-solver analogies, including a recorded screening failure. `PROTOCOLS_RESEARCH.md` and `PROTOCOLS_PAPERS.md` detail research coordination, drafting, review, reproducibility, formalization and export. `TOOLING.md`, `TOOLING_COMPUTE_EVIDENCE.md` and `TOOLING_NAV_EVIDENCE.md` describe software and its documented uses.
- **Evidence and limits.** `CLAIMS_AND_VERIFICATION.md` traces individual claims to their declared support. `COUNTEREVIDENCE_AND_LIMITATIONS.md` gives the strongest objections and reading boundaries. `SESSION_EVIDENCE_METHOD.md`, `SESSION_EVIDENCE_STABILIZATION.md`, `SESSION_EVIDENCE_FANO.md`, `STEERING_REVIEW_EVIDENCE.md` and `STEERING_BRIDGES_EVIDENCE.md` document selected session evidence.

Evidence codes resolve in `data/evidence.tsv`. Paths are relative to `<research-checkout>` at the pinned revision. Session entries use pseudonymous session labels and stable evidence IDs. This public snapshot withholds exact session locators and private correspondence, and the original session archive is absent. The tables state their bases for dates and interpretations, identify retrospective records, and sometimes include superseded claims.

## Tables, reconstruction and verification

- `data/cards.tsv` — compact card inventory with source locations, date bases and recorded outcomes. Some titles and descriptions are normalized for clarity or generalized to protect private correspondence; the inventory is bounded by surviving reports and handoffs, and is not asserted complete beyond that boundary.
- `data/milestones.tsv`, `data/discovery_edges.tsv`, `data/evidence.tsv` — normalized graph and evidence records; the case-specific TSVs retain their supporting records.
- The compact tables preserve the counting methodology and source revisions. Source-based regeneration requires the separately held research repositories and session archive; the public packet does not distribute the extraction scripts or private session locators.
- `SHA256SUMS` covers packet files, not the external research sources or session archive. Verify with `sha256sum -c SHA256SUMS` or `python3 scripts/verify_packet.py`; the latter also checks evidence and graph references.

This packet is a purposively selected case study. It documents reported research processes and interpretations, not mathematical correctness, novelty, human comprehension, comparative performance or counterfactual necessity.
