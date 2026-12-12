# Editorial charter · Recognizing Symplectic Graphs from Affine Designs

Approved by Tavis, 12 December 2026. Owner Tavis Rudd. First working-notes deposit,
`symplectic-graph-reconstruction`, C1447 with C1444. No previous PDF.
Baseline c7a33bb55. Tavis confirmed DOI preparation before any broader theorem.

## Identity

Finite geometers and algebraic graph theorists reading a specialist working paper
on divisible design graphs. They know projective duality, affine parallel classes
and graph isomorphism. Explain first digits once for graph readers. Make the
geometry behind common-neighbour counts concrete for the adjacent design theorist.
The question is whether arbitrary matching rules can disguise the same geometry.

Lead with the ring pair and the recognition theorem (thm:recognition).
Recover the fibres, transfer ranks across the matched tests, straighten the labels,
force affine bijections, remove their slopes by triangle products, and enumerate
the resulting classes. The bottleneck is transferring rank without assuming
compatible coordinates. The binary counts six versus four show why the smaller
test has a sharp field restriction. Retain the rank-two dictionary and ring
separation, the rank-three threshold on recognition and classification, and
the zero diagonal. Give the embedded and projective proofs in supporting
sections of this same deposit. The paper does not claim recognition among
all graphs of the same parameters or classification of arbitrary buildings.
Keep TCS, scratch computations, refinement and further generalizations private.

## Calibration and placement

Provisional selective calibration only. For full locators, versions, hashes
and access limits see 2026-12-12-graph-priority.md and
2026-12-12-affine-design-comparison.md. No additional external full reads here.

* Bhowmik and Goryainov, Divisible design graphs from symplectic graphs over
  rings with precisely three ideals (2024, arXiv:2412.04962v1), partial,
  pp. 1–2, 8–9 and 17. Keep X and Y distinct and motivate the partition
  before the formulas. Cite Problem 1 by preprint version.
* Kabanov, Construction of divisible design graphs using affine designs
  (2026, arXiv:2502.12503v2), partial, §§3–5 and 7. Spell out the row numbering
  and give both constructions together before answering the last question.
* Ishizuka and Kharaghani, Auxiliary matrices and decompositions of affine
  divisible design graphs (2026, arXiv:2611.36235v1), partial, §2.5. Place the
  matching rule beside the support convention. Emphasize diagonal blocks.

The proof and review records are 2026-12-12-graph-reconstruction.md,
2026-12-12-graph-gluing.md, 2026-12-12-c1447-symplectic-rigidity-proof.md,
the elementary C1444 proof, and notes/main/2026-12-12-rigidity-b-review.md.
Use the graph terminology in the opening. Keep the direct all-lines proof for
rank two. Avoid global priority negatives. Use no computational evidence.
Preserve the standard author, licence, citation and AI blocks verbatim in
their applicable locations. No separate visual companion in this first deposit.

## Checklist
- [x] Record the alias, owner, source revision, baseline PDF, status and evidence links.
  Use `editorial-charter-template.md` and `editorial-identity-guide.md` in this directory.
- [x] Choose one primary community and venue class. Explain its question, why the
  answer matters, assumed background, terminology and conventions. Identify the
  adjacent reader and the one transition that reader needs explained.
- [x] Locate the principal theorem by stable label. State the mechanism, hardest
  inference, four to six causal steps, example, memorable consequence, hypotheses,
  exclusions, open cases and the evidence for each claim.
- [x] Calibrate against three to five representative works. Record actual passages
  and the writing choice each informs. Label incomplete checks provisional.
  Keep priority evidence in the owning ledger.
- [x] Assign results to the opening, proof, supporting sections and verification
  material. Name distractions, proposed cuts, protected passages and dependencies.
- [x] Record Tavis's approval of the charter and any changes to audience, claims,
  scope or split. Keep pending choices explicit. Reuse prior decisions within scope.

## Review and revision

- [ ] Freeze the exact review revision. Follow `review-workflow.md` and use the
  context envelope and role prompts in `prompts/`. Use independent local subagents
  by default. Do not upload private materials. Only prepare external packets when
  requested, with the entire prompt inside.
- [ ] Use fresh Astra or Fable for cold reads. Request a journal-style report from
  the outset covering summary and contribution, significance and scope, correctness,
  exposition and organization, major and minor comments, and a reasoned editorial
  recommendation. Add this requirement to the role prompt. Keep mathematical
  and literary judgments distinct. Withhold the brief, reviews and author intent.
  Record inferred reader, question, result, mechanism and boundaries first.
- [ ] Reveal the approved brief and calibration in a separate second pass.
  Compare actual and intended readings. Record the smallest sufficient remedy,
  owner and verification for each distinct issue in the private ledger.
- [ ] Check the revised title, abstract, opening, README, diagrams and main proof
  against the brief and evidence. Protect successful explanations. Record reasons
  for net prose growth over 5% using the same scope. This is a diagnostic.
- [ ] For a visual companion, use `notes/visual-proof-design.md` for the plate
  plan, voice, figures, layout and final sign-off. Record the rendered checks
  and review decisions in the private ledger.
- [ ] Resolve correctness blockers. Verify affected claims and the reader's route
  through the rendered version. Record outstanding preferences or accepted limits.
  Stop once the brief is met and no substantive unresolved issue remains.

## Before export

- [ ] Record the disposition of the checklist on the owning card. A first release
  requires a cold read of the assembled manuscript. Never count a technical
  subquestion or a read of an earlier research extract as that review.
- [ ] Complete the repository style, attribution, evidence, build, protected-text,
  disclosure, and mirror checks. Record the exact source, local mirror commit
  and local tag. Tavis controls all publication.
