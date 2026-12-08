# Research coordination, records and investigation protocols

These named protocols describe the rules in the pinned 8 December 2026 workspace snapshot. They are a description of the programme's documented research system, not proof that every rule existed or was followed during every earlier episode. The evidence codes resolve in `data/evidence.tsv`; the underlying workspace guides are not included in this packet. The terms and an example card folder are explained in `CONTEXT_AND_GLOSSARY.md`.

## 1. Lane routing and workspace ownership

**Purpose.** Keep simultaneous lines of work legible and prevent one task from disturbing another. The repository organizes research into named *lanes*, each with an entry document and linked task cards. A lane is a research area, not a claim that ideas cannot move between areas.

**Procedure.** The current guide says to select a lane from the user's explicit alias or named task; read its entry and inspect ready and started tasks with `c --lane <lane> next`. A bare numbered card selects its associated lane. The lane entry and handoff establish ownership and, where relevant, allowed paths. When adjacent work belongs to another lane, the worker records the connection instead of opportunistically changing or cleaning that lane's files or processes. Handoffs retain state and references across sessions. [PR01]

**Output and limit.** A selected work context, with documented boundaries and references. The model is organizational: it does not mean a mathematical question has a unique natural discipline, and it is not itself an evidence or review gate. The legacy task queue and archive are frozen pre-cutover snapshots; current rules permit bounded exact-card queries, not full reads. The chronology packet separately reports how much of the older lane was recoverable. [PR01,PR02]

## 2. Org cards and the `c` task lifecycle

**Purpose.** Preserve why a task exists, what it is trying to establish, its acceptance gate, its evidence, and what actually happened. Cards also let multiple agents and the user coordinate work without relying on a single chat transcript.

**Procedure.** A current card lives at `notes/C<ID>/index.org`; its metadata identifies its number, lane, status, origin and often the creating session. The `c` command allocates IDs and creates cards, displays a bounded packet or the full card, and manages states such as TODO, STARTED, WAITING and DONE. IDs are not invented or recycled by agents. A card can also contain subtask headings, scope and allowed paths, prerequisites, a stop condition, linked reports, and a lifecycle log. The tool manages lane status links and the archive receipt; the rules forbid manually changing state metadata or moving those links. The normal closeout records the outcome, closes the card with a short note, checks the lane's incidental observations, runs `c check`, and commits owned files. Supervised workers have a narrower contract: they report to the supervisor, who owns card closure. [PR02,PP08]

**Concrete example.** C1305 asked for an audit of a projected Fano cycle. Its `index.org` records the origin, goal and status; its neighboring reports explain the construction, comparisons with literature, and working consequences; a script, output and checksum record a finite check. The script also imports an earlier model outside the folder, so the card folder alone is not a complete standalone replay package. The seven filenames and their roles are reproduced in `CONTEXT_AND_GLOSSARY.md`. [B36–B40]

**Limit.** A status is a project lifecycle receipt. `DONE` may mean the scoped work was completed, an attempted route failed, or a bounded negative was documented. It does not by itself certify a proof or mean every successor question is solved.

## 3. Research reports, closeout and session/turn reports

**Purpose.** Separate a durable research record from the short conversation needed to direct the work. A *turn* is one exchange in the working conversation; a *task report* is a file intended to preserve the outcome and evidence after the conversational context moves on.

**Procedure.** Substantial work records findings, hypotheses, evidence, boundaries and unresolved questions in a dated report or card-owned report. The current workspace rules ask that a substantial math/proof task, after its main gate passes, receive an explicit `ej` plus `tt` closeout: look for unexpected consequences, unexamined assumptions, defects, and inexpensive task-owned improvements. A **mystery ledger** records genuinely unexplained features and, for each open item, the evidence gap or owning successor; it should say when nothing genuine remains rather than manufacture mysteries. Revalidate any resulting changes. [PR03]

The current chat-report convention asks for a brief, organized report using full paper directory names, with details left in the on-disk records. For a substantial C-item chunk it also requests a one-line *vibe check* and a copyable next-card or lane command; routine administrative updates do not receive those additions. A status report is an interface for the human to steer the next step, not a substitute for the underlying proof or evidence. [PR03]

**Observed example.** See the November 30 C1305 exchange in `WORKED_RESEARCH_LOOP.md` for the repeated passes and the assistant’s response. That record does not date adoption of the closeout rule or independently check the resulting mathematics. [B26–B28]

## 4. Incidental discovery track

**Purpose.** Preserve promising side observations without letting them silently expand a scheduled task. Each proof/math lane has an append-only companion log for unexpected observations, connections, failed intuitions and questions that arise incidentally.

**Procedure.** The decision rule is “Was I looking for this as part of the present deliverable?” If yes, put it in the task report, claim ledger or handoff; if no, it may belong in the discovery track. Record date, provenance, what was noticed, possible significance and evidence level. A log entry is a lead, not an allocation, proof or instruction to expand scope. If pursued later, it goes through ordinary lane routing and card allocation, and the original log gains a pointer to the promoted work. A handoff reviews incidental observations but does not invent any. [PR04]

**Related novelty-failure protocol.** When prior literature pre-empts a planned mathematical result, the guide calls for one bounded extraction pass for adjacent possibilities, then closing the failed item. Intended extraction candidates and tests stay in the task record; only genuinely incidental side observations belong in the discovery track. This keeps a negative finding useful without recursively broadening the audit. [PR04]

## 5. Literature-audit and provenance protocol

**Purpose and trigger.** A claim that depends on the *absence* of prior work—novelty, priority, a forward-citation closure, or a manuscript's “to our knowledge”—needs an auditable search. Ordinary background reading does not automatically require a full novelty audit, though source attribution still needs to be accurate. [PR05]

**Procedure.** Record each named source's exact reading depth: full text, specified partial text, review only, secondary source only, or abstract/metadata only. Record version and access route, cache keys and hashes where applicable, and which passages were actually checked. For screened collections, record the set, provenance, size, fields examined and selection rule; a screened item is not automatically a fully read paper. Separate the source's actual claim from the researcher's inference. Record the precise search and the sources that could not be accessed: *not found in a stated search* differs from *not accessible*. When a negative depends on enumerating forward citations, the current convention compares independent counts from OpenAlex, Crossref and Semantic Scholar, records disagreements and screens the largest set. [PR05]

**Limit.** Even a documented finite search does not prove that no unknown predecessor exists. C1305's comparison report explicitly says it reached no field-wide priority verdict; the distinction belongs in a historical account as well. [B39]

## 6. Computational evidence and replay protocol

**Purpose.** Make a paper-facing computation a durable, inspectable argument rather than an assertion that an agent ran code.

**Procedure.** The project's conventions call for a Git-visible bundle: a dated report, exact script or generator, and compact machine-readable output or certificate, committed together. The report records the exact command and working directory, inputs and parameters, version or random-seed information when relevant, what the output checks and does not check, SHA-256 hashes and byte counts, and an independent replay, reference implementation or invariant check—or a reason none is available. Outputs should be canonical and deterministic where practical. If a generator or input changes, regenerate and validate the full affected bundle rather than editing generated evidence by hand. Large artifacts require a compact manifest and a durable certificate or approved sharding strategy. [PR06]

**Limit.** Correctly rerunning a finite script does not by itself establish that the modeled objects and conditions match the mathematical theorem. Negative computational findings must name the exact domain and stopping condition, rather than becoming unrestricted nonexistence claims. The archaeology's checksum and Git-count checks concern this packet and do not replay the focal mathematical certificates. [PR06]

## 7. Expert-perspective and alternative-attack protocol

**Purpose.** Make it routine to ask for a stronger conceptual perspective, identify unexplained constraints, and change tactics when stuck. The guide defines `tt`, `ej`, `dof` and `aa`; `CONTEXT_AND_GLOSSARY.md` gives their meanings and a worked example. [A32]

**Procedure.** For a nontrivial proof, the workspace guide directs the worker to the applicable entry in the named-expert context index and only the relevant dossier. The index distinguishes real cited work from methods to emulate and explicitly says its purpose is not hiring or attribution. In C907, it routes the stabilization question to a specific quantum-monodromy dossier. Such a perspective is AI-generated or drawn from a dossier; it is not direct communication with a named mathematician. Actual expert outreach is a separate human channel, documented in the stabilization case with the limits of the available evidence. [A26,A36,A37]

## 8. Supervised worker protocol

**Purpose.** In the December workflow, allow a supervisor agent to coordinate bounded research by worker agents while Tavis remains in the direction and feedback loop. This is one organizational mode, not a description of every earlier session.

**Procedure.** The supervisor chooses and assigns a scoped card or subtask, paths and a gate. The worker reports a ready result, question, external block, spent budget or request to run a heavy operation through the documented mailbox and leaves card closure to the supervisor. The supervisor maps workers to tmux terminal panes, sends scoped assignments to the appropriate pane and watches a local append-only mailbox for structured one-line worker reports. The card and report retain the details. The supervisor reviews, provides feedback in the pane or card, coordinates further work, and takes decisions to Tavis as appropriate. The worker protocol distinguishes a supervisor decision from a recorded Tavis decision. See `WORKED_RESEARCH_LOOP.md` for the part of the December 4 handoff visible in the public messages. [A34,A35,B17,B41–B43]

## 9. Iterative human and external feedback

**Purpose.** Actively improve questions and expose weak explanations throughout a session. Tavis reports that he generally does not use `/goal` and is almost always in the interaction loop, directly or with a coordinating supervisor [A33]. The transcripts show examples rather than a measured frequency.

**Procedure and evidence.** The user can challenge a result, ask whether a different theory or earlier paper offers a useful connection, request `tt` or `ej` passes, commission a cold read, or bring a suggestion back from another ChatGPT conversation. The records distinguish the source of a proposal from the decision to act on it and the evidence of a subsequent test. See `WORKED_RESEARCH_LOOP.md` for examples of these exchanges. [B20–B28,B30,B31]

Paper drafting, independent referee review, formal annotation, Lean guardrails, export, versioning and mirror synchronization are detailed separately in `PROTOCOLS_PAPERS.md`. Together, these documents describe a layered research process; they do not establish comparative performance or that a claimed mathematical result is correct.
