# Software and information tools supporting the research

The programme uses software to organize ongoing work, navigate accumulated context, carry out selected exact computations and coordinate expensive proof builds. These systems serve different purposes: an organized card is not a proof; a replayed computation is not automatically a proof of its intended interpretation; and a formally checked theorem does not automatically cover an entire paper. This file describes the tools in ordinary language, with selected documented or observed examples. More detailed source notes are in `TOOLING_NAV_EVIDENCE.md` and `TOOLING_COMPUTE_EVIDENCE.md`.

## Cards and `c`: work as explicit, linked units

The `c` command-line tool manages project-local Org cards. A card is a numbered task with an origin, context, scope, acceptance gate, status and links to supporting records. Lanes group related cards; commands can show a lane's ready work, open a bounded summary or full card, record a transition, and retain a closeout note. The shared specification is maintained in `agentic-workflow/ORG-CARDS.org`, while this repository's lifecycle rules determine the local layout. [T07]

For a concrete example, C1305's card records the projected-Fano-cycle question and links to reports and computational artifacts. Its seven files and their roles appear in `CONTEXT_AND_GLOSSARY.md`. This arrangement helps the human, a working agent and a supervisor recover the same task context; a status such as DONE is still a recorded disposition, not an independent mathematical correctness certificate. [T06,B36–B40]

## Org-mode outlines and links: a navigable research graph

Org is a plain-text format with nested headings, properties and links. The research records use headings to organize context, working results, proofs, review feedback and open questions hierarchically. Links join a lane to a card, a card to a report, and a report to a specific section or revision. Thus the archive can be read as an outline within a document and as a graph across documents. For example, the cubic lane entry links to particular sections of C1311 reports rather than merely naming a directory. [T06,T07]

Those are navigation affordances, not a guarantee that every relationship is linked, every link remains valid, or the material behind a link is correct. The `data/discovery_edges.tsv` graph in this packet is a separate curated reconstruction; it is not an automatic extraction of the entire Org graph.

## Peregrine: fast context and source navigation

`peregrine` (`pere`, or `p`) is a terminal viewer designed for Org, Markdown and source code. Its documented features include folding and narrowing outlines, heading and content search, clickable `id:` and file/revision links, split views, and source-symbol navigation. `pere peek` can extract a selected heading, anchor, line or Org ID to standard output. This gives both the person and an agent a way to inspect a small relevant part of a large structured record and follow its links without opening all of its context. Ordinary viewing is read-only; the documentation names explicit survey and link-fixing modes that can write. [T05]

The capability description comes from the pinned `peregrine` README. It does not measure how often Peregrine was used in the two focal histories, or establish that a reader selected the right source.

## ASG: targeted recovery of prior sessions

`asg` searches an index of retained AI sessions. Its command help describes session listing, message search, role/project/date filters, and retrieval of a selected message or range. It can recover narrow windows where cards alone do not establish who asked a question or what happened next. For example, the C1305 exchange records the user's request for connections, the assistant's proposed Fermat–Fassina bridge, and a later request for repeated `tt`/`ej` passes. The public packet retains pseudonymous session references, dates and reading-depth descriptions; exact session and message locators are withheld and whole conversations are not exported. [B20–B28]

An index can be incomplete; a search miss is not evidence that a conversation never occurred. A pasted message can contain another model's proposal, so the role of the containing message does not automatically identify the proposal's author. ASG supplies evidence of recorded messages, not counterfactual necessity or mathematical correctness.

## Ergodis and Ergodis-Evolve: structured exact computation

Ergodis is a Rust-based solver and reasoning system designed to exploit structure such as symmetries, linear relations and reusable blocks rather than always flattening a problem into a generic search. Its documentation describes compiling an admitted problem into efficient kernels and returning witnesses or certificates for separate verification. Ergodis-Evolve proposes and tests candidate reductions; a candidate's use remains bounded by what its checker establishes. These are documented system designs, not a claim that every computation in the programme is certified by Ergodis. [T01]

The December workflow records a preference for native Ergodis, then Ergodis-Evolve, with other mathematical software used for operations the system could not express and the reason recorded. A relevant, bounded example is in the `sym5-fano-selmer` follow-up: C1331 reports a native/Ergodis enumeration trial matching 48 archived class counts over the field of size 653, and a membership/completeness check of 427,695 lines in one class in 56.7 seconds. The report says full marked sums were separate work. The measurement belongs to that particular trial, not to the full theorem or an unrestricted benchmark claim. [T02]

## Supervisor coordination: tmux panes and a mailbox

In the documented December supervision arrangement, **tmux** is a terminal multiplexer: it keeps multiple named terminal panes available while the person, supervisor agent and worker agents carry on related work. The supervisor maps a worker name such as `codex-1` to a pane, writes a scoped assignment to a text file, and uses a helper to deliver that assignment into the worker's pane. The assignment names the card, allowed paths, tasks, acceptance gate and any review requirements. The supervisor remains the coordinating agent acting under Tavis's direction; this arrangement does not imply Tavis has left the conversation. [T08,T09]

A **mailbox** is a local append-only runtime log, not email. A worker writes a single structured line containing a timestamp, worker, card, status, commit reference and brief message; the detailed reasoning stays in the card or report. Statuses distinguish a result ready for review, a question, an external block, a spent work budget and a request to run a heavy job. The supervisor watches for those messages, reads and checks the underlying evidence, sends review feedback to the pane or card, and handles card closure or decisions that need escalation. A separate pane mapping and a handoff note help a later supervisor recover the in-flight state. The protocol says to attribute a supervisor's decision to the supervisor unless the record establishes that Tavis made it. [T08,T09]

This is a description of the documented tooling and protocol. A preserved leading-term session shows Tavis directing the supervisor and later redirecting a proposed numerical approach toward structural alternatives; it does not prove that every historical task used tmux or the mailbox. [B17,B41–B43]

## Nix and NixOS: supplying research environments

The workspace runs on **NixOS**, a system using Nix to manage software packages and environments. The workspace guide calls for `nix shell` or `nix develop`, or `uv` for Python dependencies, and a Nix-provided Sage environment rather than assuming that a particular Python package or Sage is already installed on the user's executable path. The purpose is to make the software needed for a calculation explicit and repeatable across runs. This is complementary to recording inputs, checksums and tool versions; merely using Nix does not establish mathematical correctness or guarantee byte-for-byte reproducibility if the precise package revision and other inputs are not pinned. [T10,T12]

There is a concrete example in the focal arithmetic work. C1331 records a `nix shell nixpkgs#sage` command for independently recounting the two Frobenius traces at 71, comparing the output against a recorded JSON file, and checking the associated SHA-256 manifest. The paper's verification README records SageMath 10.9 and other tool versions. This archaeology cites those instructions; it did not execute that mathematical replay. [T11,T12]

Nix provides environments within the wider workflow; it does not replace the Lean build queue, shared-host resource rules, or evidence-review gates. In particular the Lean guide prohibits bypassing its guarded entry points by composing direct Nix/Lake build commands. [T03,T10]

## Lean build-sys: checked work on a shared, busy host

Lean is a proof assistant; the `build-sys` lane owns infrastructure for Lean builds, packaging and verification. The documented tooling runs builds through guarded, queued entry points that coordinate a host-wide heavy-build window. A detached run can write atomic status to disk, so a worker can return to a bounded result rather than repeatedly polling unrelated processes. Lane ownership and explicit target roots protect concurrent work. [T03,T04]

Resource and performance practices are part of the design. The guide calls for measured build profiles, serial starting points, representative GNU `time` measurements before increasing limits, memory and temporary-filesystem reserves, telemetry and explicit final gates. Splitting memory-heavy targets matters because a thread cap does not necessarily serialize separate Lean processes. These mechanisms support reproducibility and scheduling on a busy host; they do not, merely by existing, prove that the focal papers' full mathematics is formalized. [T03]

## How the pieces can work together

A user or supervisor selects a lane and a card with `c`; in supervised work the assignment can travel to a worker’s tmux pane and a status report returns through the mailbox; its Org outline points to focused reports, proof or computational artifacts. Peregrine helps a person or agent follow the relevant headings and source links. A numerical or exact investigation may produce scripts and certificates, potentially using Ergodis where appropriate. A formal proof, when applicable, is built through the guarded Lean infrastructure. If the durable records do not resolve who posed a question or why a direction changed, ASG can retrieve a small relevant session window. The user can then direct the next investigation or bring feedback from a separate chat or an outside researcher.

This is a documented workflow and a synthesis of selected examples, not a claim that every historical task used every tool. In particular, the packet's evidence tables, chronology and checks depend on the source snapshots and stated reading limits, and the mathematical results were not re-proved for the archaeology.

The broader analogy between research planning, game-tree move ordering and structure-exploiting algebraic solvers is explained in `RESEARCH_AS_SEARCH.md`; it is not a claim that Ergodis formally solves the research-planning problem.
