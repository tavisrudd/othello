# A worked research loop: from a connection to a new arithmetic question

This episode follows one branch of the work around `sym5-fano-selmer`. A cubic threefold has an associated *Fano surface* parametrizing its lines. An elliptic curve is a different geometric object with rich arithmetic. The key possibility was that a construction from the surface could give an interesting algebraic cycle on a product of five copies of an elliptic curve. The account below describes recorded proposals and checks, not an independent verification of the mathematics. Evidence identifiers resolve in `data/evidence.tsv`, with RB identifiers additionally in `data/session_evidence_fano.tsv`; session timestamps are UTC, whereas some card dates use local time.

| When | Recorded interaction | What changed or remained open |
|---|---|---|
| 19 Aug 2026, 04:11–05:17 | Tavis selected C914 and asked whether the generic A5 pencil lay in a previously studied locus. The assistant reported a generic exclusion and identified the Fermat cubic as an exceptional member. [RB01,RB02] | It supplied a marked geometric example for later work. The earlier investigation had different objectives. |
| 30 Nov, 05:29–05:59 | Tavis asked what recent advances connected to the papers and the day's results. The assistant proposed combining the marked Fermat example, Hartlieb's intermediate-Jacobian decomposition and a derivative calculation by Fassina; it recommended investigating a projected Fano cycle. [B20–B22] | A broad connection question became a specific construction to test. The assistant's proposal does not establish who conceived each ingredient. |
| 30 Nov, 06:03–06:10 | Tavis requested `tt -> ej -> tt -> ej2`: successive prompts for expert-like criticism and further consequences. The assistant accepted four passes and reported exploring ramification and isogenies as a possible route from one class to independent classes. [B26–B28] | The conversation turned from one example to a possible mechanism for producing more; the preserved windows do not prove the request was a necessary cause of the idea. |
| 30 Nov, 06:44–14:37 | Tavis requested a card and asked what would elevate the result. C1307 pursued an explicit rational example, initially targeting 816b1. The assistant later reported an obstruction to obtaining that target by this construction and identified 324c2 as another candidate. [B23–B25] | The first target failed on the recorded approach. The replacement still required its own nonvanishing test; a generic result was not enough. |
| 30 Nov–1 Dec | C1308 pursued twists and two independent cycles. A route via reciprocal cubics eventually supplied a pair on the elliptic curve labelled 176c2; the specific originator of that reciprocal construction is not established by these records. [B04,B05,B07] | A geometric construction had become a named arithmetic problem. An attempted second rational cycle on the original twist remained open. |
| 1 Dec | Tavis asked why the result held structurally and what other theories it connected to. He also relayed an Astra-in-chat brainstorm about higher motives and Fano cycles; the working assistant selected coefficient-field descent as a testable component. [B29–B31] | An additional, separate conversation became input to the working session. The pasted mathematical proposal is attributed to that other chat; the user's selection and transfer are his recorded actions. The selected test is not, by itself, a completed theorem. |
| 1–4 Dec | The investigation reported an integral rank-two Selmer basis for 176c2. An earlier analytic result allowed order zero or two for the associated L-function; subsequent work and checks were recorded as establishing exact order two. [B08–B13] | The Selmer-basis result and the analytic statement were distinct, and the later stronger statement should not be read back into the earlier one. |

The resulting Selmer and analytic claims use substantial geometric arguments, arithmetic inputs and computation. The packet does not replay those arguments. For C1308, Tavis commissioned a fresh Fable read and asked that the existing Neon report be withheld until the new reader had completed its own assessment. That instruction shows what information the fresh review was intended to have. The record does not attribute every later repair to the review. [B18]

## December 4: a supervised follow-up changes direction

The result on the order of vanishing led to a new question about the first nonzero coefficient of the L-function at its center. The public excerpts also record a related calculation involving heights. This sequence follows the handoff as far as the surviving messages allow.

| UTC | Who acted | What the public record shows |
|---|---|---|
| 14:29 | Tavis | Commissioned the supervisor to pursue the normalized leading-coefficient comparison and fuller Beilinson–Bloch–Kato verification. [B17] |
| 16:31 | Supervisor, reporting back after a worker stage | Reported that direct sampling for the heights calculation had proved impractical and proposed another numerical approach. The report back and the proposed next step are visible as supervisor statements. [B41] |
| 16:34 | Tavis | Asked the supervisor to hold off on that numerical step and look for structural simplifications and theories that could give testable predictions. [B42] |
| 16:36 | Supervisor, reporting its response | Said it held the numerical step, started a worker on structural shortcuts and kept separate work going. [B43] |

The worker's original report and the exact assignment are not separately preserved in the public excerpts. The excerpts also leave the outcome of the structural search open. The written supervisor protocol describes how a scoped assignment, a worker status report and supervisor review are normally handled. It documents the procedure at the December 8 snapshot and does not fill those gaps in the December 4 record. [T08,T09]

## How participants and records interacted

The diagram is a map of possible documented routes, not a claim that every arrow was active in every session or that an agent worked without supervision between each message.

```mermaid
flowchart TD
  H[Tavis: questions, criticism, choices and feedback]
  W[Working agent: proposes, investigates and reports]
  X[Separate chat model: brainstorm or feedback]
  S[Supervisor agent: scopes, reviews and coordinates]
  C[Card and reports: task, evidence, status]
  A[Worker agent: bounded research or checks]
  R[Fresh reviewer: independent critique]
  H <--> W
  H <--> X
  H <--> S
  S <--> A
  W <--> C
  A <--> C
  S <--> C
  W -. review request .-> R
  S -. review request .-> R
  R -. report and objections .-> C
  C -. results and uncertainty .-> H
```

In the supervised mode the assignment can be sent to a worker's terminal pane, while a local mailbox carries short status reports back; the card and reports retain the detailed work [T08,T09]. Tavis describes usually remaining in the loop, directly or through the supervisor, and generally not using `/goal` [A33]. The selected sessions show examples of that practice; they do not measure its frequency. The diagram also does not imply that a named expert persona is a real person's participation, that an AI cold read is external peer review, or that a DOI or card closure ends revision.
