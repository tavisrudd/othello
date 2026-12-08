# Findings

For the mathematical background, command definitions and a concrete example of a card and its files, see `CONTEXT_AND_GLOSSARY.md`. `WORKED_RESEARCH_LOOP.md` follows an entire episode; `CORRECTIONS_IN_PRACTICE.md` examines failed routes; and `CLAIMS_AND_VERIFICATION.md` traces manuscript claims through their metadata and supporting records.

## Continuous direction and supervised work

Tavis reports that he generally does not use `/goal` and is almost always engaged in the session loop: either directly with the agents or, since December, with a supervisor agent directing workers under his feedback [A33]. This is a first-person description of the usual practice, not a quantified session census. The research record should not be pictured as a single conjecture handed to an autonomous system with no further human interaction. Individual workers can still carry out bounded tasks between interventions.

The December 4 handoff in `WORKED_RESEARCH_LOOP.md` shows two distinct decisions: Tavis changed what kind of answer to pursue, and the supervisor decided how to redeploy a worker. The recorded shift establishes that the direction of work changed. The success and counterfactual necessity of the new approach remain open. [B17,B41–B43]

## The recorded sequence is recursive, but not uniformly successful

The strongest case is a sequence in which an existing geometric representation made a new question askable, a check changed the target, and a new representation made the replacement tractable. It does not imply that any actor could not have found the same answer alone. The August-to-December comparison is also an uneven record: the first-stabilization case has a documented early technical history but no located transcript establishing who first proposed its central question or chose quantum cohomology. The Fano-cycle case has a particularly informative user–assistant exchange. [A09,A22,B20–B25]

On November 30 UTC, after work on possible isogenies in the cubic pencil, the user asked what recent advances might combine with the papers and that day's results. An assistant subsequently identified a possible connection from the pencil's Fermat member to Fassina's derivative formula and proposed checking projection to a symmetric-fifth summand. It then described the ingredients as the previously developed Fermat coordinates, Hartlieb's intermediate-Jacobian isogeny, and the derivative calculation. The user later requested a new card; the assistant opened C1307 with an explicit curve target. This is evidence of a broad human question, an AI-proposed mathematical bridge, and subsequent human selection of work. It does not establish where every constituent idea was first conceived, or that the bridge was correct merely because it was proposed. [B19–B24]

The initial arithmetic target was not a success: the recorded rational 3-isogeny obstruction ruled out the 816b class for the construction, and a field-of-definition trace also vanished. A different pencil fibre, 324c2, supplied a rational cycle; its particular nonvanishing needed a further finite-field test. Subsequently C1308 pursued twists and independence; the twist search gave independence over a quadratic field but not the desired second rational cycle on that twist. Reciprocal cubics and quadratic markings instead led to a pair of rational cycles on 176c2. The location of the first reciprocal proposal and its proposer remain unresolved. [B03–B07,B25]

That new pair rephrased the problem twice. Frobenius-graph intersections reduced part of the lower-bound question to finite fixed-line data; a residual induced-module and degree-48 descent made an upper-bound calculation possible. The result was recorded as an integral seven-adic Selmer basis. The representation changes did not eliminate dependence on nontrivial geometric identification, imported arithmetic or certified computation. [B08,B10,B13]

A separate analytic question remained. Earlier evidence supported central order zero or two; the current `sym5-fano-selmer` account reports exact order two using an additional reciprocity argument and nonzero twist values. A whole-fifth-cohomology vanishing test was too coarse to isolate the symmetric-fifth factor. The change from conditional to current claim must be narrated as a later repair, not projected backward onto the initial Selmer basis. [B09,B11,B13]

## Changing perspectives is a deliberate research strategy

Tavis describes moving work among agents and separate chats, varying personas and imported context, and using nudges such as `ej`, `tt`, `aa` and `dof` to seek ideas and objections that one line of investigation might miss [A42]. He frames the aim as sampling more broadly from the models' latent spaces and escaping local fixation or blind spots. The recorded exchanges show examples of repeated passes, separate-model feedback and subsequent checking [B26–B28,U08]; they do not measure sampling coverage or demonstrate a comparative advantage. `RESEARCH_PRACTICES.md` distinguishes the strategy from the evidence of its outcomes.

Tavis also reports deliberately revisiting older papers and asking about connections and latent synergies whenever new model versions become available. In his experience, these revisits usually surface substantial further opportunities (`ej`) [A43]. The selected session evidence illustrates revisiting and cross-paper questioning, but does not establish a release-triggered success rate or a controlled improvement from one model version to another. [U08,B20–B22]

## Research as a structured search

The programme also uses search as a research-planning analogy. A July gem-mining note compares candidate selection to game-tree **move ordering**: cheap assessments prioritize which questions merit costly mathematics and deep literature reading. It formalizes candidate questions through an object, a justified translation into another field and a question in that field. It also records a serious failure: a biased screen missed relevant coding literature and incorrectly suggested an empty seam [G01–G04]. Tavis additionally relates the strategy to algebraic solvers such as Ergodis, where changing representation and checking candidate reductions can make structure usable [G05,T01]. `RESEARCH_AS_SEARCH.md` explains the analogy and its limits; neither a heuristic screen nor an analogy proves novelty or correctness.

## Criticism altered the mathematics

The stabilization story supplies a stronger counterexample to a simple discovery-success narrative. The earliest recorded C907 account built a fractional quantum-monodromy block and multiple stabilized copies but explicitly had no stable-rationality obstruction. An atomwise obstruction was then advanced and its rationale retracted after the distinction between formal-monodromy data and an actual categorical summand became decisive. A framed route replaced it; subsequent foundation checks identified additional comparison issues. [A09,A14,A15,A22]

C924 repaired a purported embedding of quantum-module completions by comparing over a common faithful coefficient ring. This is a concrete explanatory transformation: it identifies the actual interface at which the argument can be compared, but still requires the geometry and vanishing inputs. A later proposed stronger birational-invariance strategy was withdrawn for a splitting gap and circularity; a proposed integrality condition also met a negative-normal counterexample. Separately, external stable-rational examples ruled out a universal all-stabilization irrationality objective. These setbacks do not disprove the one-stabilization statement, and not every correction can be assigned a human or AI author from the inspected sources. [A02,A03,A04,A10]

The eventual reported formulation isolates selected generalized eigenspaces, analyzes possible weak-factorization centers and extends the first-stabilization question across smooth Picard-rank-one Fano threefold families. The Hodge-conservation refinement is a separate ingredient. A sharp level-two family uses the one-step theorem for its lower bound while a different constructive rationalization supplies the upper bound. This pairing of an obstruction and a construction is more informative than a claim that the earliest universal ambition simply expanded. [A05,A07,A11–A13,A16,A17]

## Repeated intellectual steering across conversations

The user was also directing the *kind* of thinking, not only selecting a topic or approving a card. Directly after the C1305 cycle construction, he requested `tt -> ej -> tt -> ej2`; the assistant accepted the four passes and subsequently explored a ramification/isogeny route to independence [B26–B28]. In C1308 he asked why the result was structurally inevitable and what other theories might explain it [B29]. Such prompts are documented intellectual interventions: they ask for new viewpoints, consequences, and criticism. The evidence does not isolate what the assistant would have done without them.

The research loop also crossed chat boundaries. The user reports often taking interim results to disconnected ChatGPT models for feedback [A31]. A retained example shows him pasting an Astra-in-chat brainstorm about higher motives and Fano cycles into the C1308 session; the working assistant explicitly chose coefficient-field descent as a testable part [B30,B31]. Another pasted chat connected several Clebsch papers to the cubic pencil, and the assistant undertook to test its proposed bridge [B32,B33]. Later the user asked for a `tt` pass on overlooked transports; the response reported both a Richelot connection and a negative signed-tensor lift [B34,B35]. Attribution matters: the pasted mathematical proposals are identified as the other chat's, while selecting them and bringing them back into the research session are the user's actions. These selected examples demonstrate the mechanism, not its frequency or independent correctness.

For `cubic-stabilization-m1`, contemporaneous messages show: Tavis requested a category-theory diagram and later asked for two proof routes to specialize one categorical proof spine. When the assistant treated shorter exposition as a gate, he corrected it: the decision was his, while shortening remained the agent’s goal [RA01–RA07,RA10–RA13]. Separately, the C907 archive records a categorical Serre-dimension route with two missing theorems and a false general monotonicity assertion [A24]. The exact relationship between these discussions and that route remains open.

## Steering and methodological leverage

The author instructed the cubic lane re-pegging and the later Fano/Hodge integration. He also selected the normalized leading-coefficient and Bloch–Kato follow-up after the seed-fibre result. A later card records an AI-and-human decision to separate the family paper from the heights note. The documentation supports assigning the scope and ownership decisions to the participants named in those records. It leaves the origin of the underlying mathematics open. [A01,A16,B14,B17]

The seed result created distinct follow-up questions: families, leading terms and Griffiths groups. The registered third-fibre calculation had a prediction and substantial preliminary work but its certified derivative awaited authorization for an expensive run. This is also evidence against assuming that every newly opened branch was completed. The broader lane has independently open geometric and arithmetic work; the census records dispositions without equating a closed card with a proved theorem. [B14–B16; `data/cards.tsv`]

Agreement between artifacts can be misleading when they share a transcription error, as the manuscript and checker did in the September episode in `USER_SESSION_EXAMPLES.md`. The assistant reported adding a separate regression check. The archaeology did not replay the fix. [U08]

## Feedback also crossed the research community boundary

Tavis reports sharing early versions of the two stabilization papers with researchers in related geometry and seeking feedback [A36]. The available record does not establish the date, response or effect of every exchange. This was a separate feedback channel alongside AI cold reads and other-model brainstorming; neither solicited feedback nor an AI review is the same as completed external peer review.

## Research practices became part of the object of inquiry

The current research workspace records a repeatable protocol around the mathematics: targeted named-expert dossiers, fresh-context referee reads, source-linked cards and incidental discovery tracks, reproducible computational bundles, guarded Lean workflows, and a style guide that makes the argument and trust boundaries legible [A25–A30]. These practices encode different functions: prompting for ideas, identifying defects, preserving evidence, checking formal or computational claims, and communicating them. They should not be collapsed into a single claim that all mathematics is formally verified.

The C1308 review request in `WORKED_RESEARCH_LOOP.md` documents how a fresh assessment was insulated from a prior review while other repair work was already under way. The Selmer paper records finite checking controls, and C1133 distinguishes formal coverage from supplied geometric inputs. These examples establish specific uses; the December policy snapshot alone gives neither an adoption date nor evidence of compliance in an earlier episode. [B18,B10,B13,A06]

## The information and software layer supported the research loop

The programme built tools for distinct roles: `c` and Org cards track tasks and link durable reports; Peregrine lets people and agents navigate outlines, links and source files; ASG recovers targeted earlier session context; Ergodis supplies structured exact-computation machinery; and the Lean build system schedules and measures heavy work on a shared host. The `sym5-fano-selmer` record includes a bounded Ergodis/native enumeration trial, while the C1305 session provides an ASG-based attribution example [T01–T07,B20–B28]. These examples do not mean every paper used every tool or that the archaeology replayed the mathematics. `TOOLING.md` distinguishes capabilities from observed use.

## A DOI did not end revision

The `cubic-stabilization-m1` local mirror has 280 commits after its 12 August first local tag through the pinned 8 December snapshot, including 94 that touch primary `.tex` or `.bib` files and 19 later tag labels. Its README also records a later archived DOI version. These are mechanical counts, not 94 proven mathematical research cycles; the first tag is a release-era proxy whose exact relationship to the DOI deposit is unverified [A38,A41].

`sym5-fano-selmer` has six local tagged states across 3–4 December with changes to proof, verification and exposition. Its README records first publication on 4 December, but the deposit time is unavailable, so the evidence does not determine how many same-day substantive changes followed publication [A39,A40]. In both cases, local Git history does not itself establish GitHub push timing. `POST_DOI_ITERATIONS.md` and the underlying tables give the counting rules and distinctions.

## Five question-generation events supported by the record

1. The Clebsch/cubic epilogue generated a separately owned stabilization investigation; the first question's proposer and selection of quantum methods remain open. [A01,A20–A22]
2. A broad human request to connect recent advances led to an assistant's Fassina–Fermat proposal and a projected-cycle test. [B20,B21]
3. The assistant recommended prioritizing the fifth-power construction; a user requested a card and upgrades, yielding a rational-cycle test. [B22–B24]
4. Failure on 816b and a successful alternate fibre prompted the twist and independent-cycle search; C1308 records a human request for an arithmetic comparison and independence plan. [B04,B25]
5. The Selmer result exposed separate central-order, leading-term, family and Griffiths questions. Human selection of the leading-term pursuit is directly recorded, while the origins of other follow-ups are not all established. [B09,B11,B14,B17]

The most defensible interpretation is therefore a documented interplay of existing mathematics, question selection, representation changes, error correction and later questions. It is a selected historical sequence, not an estimate of the frequency of that pattern or a comparative experiment.
