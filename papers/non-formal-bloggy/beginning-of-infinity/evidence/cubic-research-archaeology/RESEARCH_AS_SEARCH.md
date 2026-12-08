# Mathematical research as structured search

Tavis describes an organizing analogy behind this programme: mathematical research can be approached as a search through possible questions, representations, experiments and proof routes. Game-tree solvers and algebraic solvers offer ideas about how to order that search, reuse structure and test candidate moves [G05]. This is an account of the research strategy—not a claim that the programme has a complete formal search space, that mathematics is solved by minimax, or that an algorithm guarantees a valuable theorem.

## The game-tree analogy: order expensive work

A game-tree solver cannot examine every continuation in a large game. It uses relatively cheap assessments to decide which lines to investigate first, and spends deeper effort on promising or decisive continuations. The July 2026 gem-mining method applies that idea to research questions. Its “moves” are possible mathematical questions and approaches; its expensive “leaves” are the actual mathematical work and sufficiently deep reading of the literature. Cheap screening is intended to order that work, not replace it. The method explicitly describes its product as a **reading budget**, not an exemption from reading. [G01]

That distinction matters. A weak or superficial screen can help decide what to investigate next; it cannot certify that a result is new, that no prior work exists, or that a proof is correct. Research has no known complete set of legal moves, and a human chooses objectives, judges value and intervenes throughout. The analogy concerns allocation of attention, not a proven game-theoretic value of a research programme.

## Two kinds of search: objects and questions

The gem-mining lane describes **object mining** as starting with a complete census of objects, evaluating a chosen invariant, and looking for an exceptional result that lands in a meaningful classified family. For example, an invariant might turn a geometric object into a named graph, code or algebraic curve. The method calls for stating the ordinary or “null” outcome in advance, then testing a surprising candidate against symmetries, nearby cases and competing explanations. Its caution is that a miss has a stronger meaning in a genuinely exhaustive census than in a hand-picked list. [G04]

The companion **gap-mining** note shifts the search from objects to questions. It represents a candidate as a triple:

1. **Object:** something already studied, such as a geometric configuration.
2. **Dictionary:** a valid translation that carries that object into another mathematical language.
3. **Question:** a natural question in the second language, pulled back to the original object.

A single well-understood dictionary and survey can inform many related questions, so the cost of reading and checking can be shared across a region of the search. But a valid translation does **not** establish that the resulting question is new or interesting. The method requires checking that a composed translation really applies to the object and is not degenerate, and that the question does not collapse to a coarser, already-studied one. [G02]

## Screening, attempted refutation and deeper checks

The documented workflow proposes cheap, falsifiable checks before expensive promotion: state an uninteresting null explanation; ask whether the question has already been studied in another vocabulary; look for a decisive known answer; test the smallest **non-degenerate** example and a neighboring case; and, when possible, search by an answer such as a sequence or group order. Surviving candidates then warrant the appropriate deeper source reading and mathematical proof. A positive hit can quickly eliminate a novelty claim; a search miss by itself is very weak evidence of absence. [G03]

The non-degeneracy qualification is essential. An apparently decisive small example can be too small for the phenomenon to exist at all. Treating it as a normal test could discard a useful direction for the wrong reason. The same discipline appears elsewhere in the packet as explicit scope, stop conditions, certificates and fresh criticism; those are related practices, not evidence that every investigation followed this specific gem-mining procedure.

## What went wrong with the screen

The gap-mining note is unusually explicit that its founding example failed its own historical check. A screen suggested a seam between geometric and coding-theory literature was empty. A later completeness hunt found relevant coding work the sample had missed, and a calibration found that the instrument was biased toward reporting that kind of emptiness. The note corrects the interpretation and leaves its broader prospective test unresolved. [G01,G03]

This is part of the method's lesson: a plausible heuristic is not a certificate. Search order can improve how a finite budget is spent, while a bad representation, incomplete index or biased screen can steer the search away from relevant evidence. The documented correction matters more than treating the method as uniformly successful.

## The Ergodis analogy: change the representation, retain the obligation to check

Ergodis is an exact-computation system designed to exploit structure, compile useful representations and test proposed reductions with witnesses or verification. The research analogy is that a mathematical problem can sometimes become more tractable when expressed in another representation: an appropriate translation exposes reusable structure, lets a new question be asked, or makes a finite check possible. [T01,G05]

The analogy has a strict limit. Ergodis can verify specified properties of an admitted computational reduction; a researcher's analogy between fields is not automatically such a reduction. A translation must be justified, its hypotheses and degeneracies checked, and mathematical or novelty claims assessed with their own proofs and sources. The Fano-cycle case illustrates reuse across geometric and arithmetic representations, but the available record does not establish that its investigators explicitly applied the July gap-mining protocol to that episode. [B19–B25]

## The human and agents inside the search

Tavis reports varying agents, separate chats, expert perspectives, imported context and prompts such as `tt`, `ej`, `aa` and `dof` to broaden the directions explored and challenge an emerging line of reasoning [A42]. In the search analogy, those interventions can propose new moves, critique an evaluation, change the representation or redirect the budget. Cards and reports preserve the resulting questions, evidence, failures and decisions; a supervisor can coordinate bounded worker tasks while Tavis remains in the loop.

The search also returns to earlier work. Tavis reports that new model versions prompt him to revisit old papers and their connections, and that these reviews usually reveal substantial further opportunities [A43]. In the analogy, a change in available models is a reason to reconsider previously explored positions and possible connections, not proof that the earlier search was complete or that the new suggestions are correct.

No controlled comparison in this packet establishes that this strategy optimizes the search, samples models independently, or reliably escapes local minima. Its documented strengths and failures are best assessed through the concrete episodes and evidence boundaries, not through the analogy alone.
