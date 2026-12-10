# Supervisor runbook (othello)

How the Claude Code supervisor runs Codex workers on othello cards. Workers
follow `PROTOCOL.md` in this directory; this file is the supervisor's side.
Adapted from `~/src/peregrine/scripts/supervisor/`; othello work is mostly
notes, proofs and certificates committed on `main`, so there are no worker
worktrees or branches to land.

## Files

- Tracked, in `notes/supervisor/`: `PROTOCOL.md` (the worker contract),
  `RUNBOOK.md` (this file), `send.sh` and `status.sh`.
- Runtime, untracked, in `~/.cache/othello/supervisor/`:
  - `mailbox.log`: one line per worker report (format in `PROTOCOL.md`).
  - `panes.txt`: `codex-1=%ID codex-2=%ID ...` on one line.
  - `msg-*.txt`, `assign-*.txt`: messages written before sending.
  - `handoff.md`: the in-flight picture for the next supervisor session
    (workers, cards, open decisions); rewrite it before a session ends.

## Setup (once per worker)

1. `mkdir -p ~/.cache/othello/supervisor` and create an empty `mailbox.log`.
2. Record the worker's tmux pane ID (`tmux display -p -t othello:N
   '#{pane_id}'`) in `panes.txt`.
3. Brief a worker already running Codex with a message that names
   `~/src/othello/notes/supervisor/PROTOCOL.md` to read in full first and
   gives its worker name. Launching or restarting a Codex pane needs Tavis's
   OK.

## Assigning

1. Choose from the selected lane's `c --lane <lane> next` and Tavis's
   direction. `c set <ID> started` if it is not started, and commit the card
   change.
2. Write the assignment to `assign-<worker>.txt` and send it with
   `notes/supervisor/send.sh PANE FILE`. It names the worker, the protocol,
   the card and lane, the allowed paths, the exact tasks to work (and those
   not to start), the gate, any cold-read or replay requirement, and a
   reminder that reports go through the mailbox.
3. `send.sh` pastes the file and presses Enter, which delivers it
   immediately even while Codex works; it fails if the text is still in the
   input box. Do not queue (`--queue`, Tab) by default: the worker manages
   its own queue and sub-agents (Tavis, 2026-12-04).

## Monitoring

- Watch the mailbox with the Monitor tool:
  `tail -n0 -F ~/.cache/othello/supervisor/mailbox.log 2>/dev/null | grep --line-buffered -E 'worker='`
  at the maximum timeout; re-arm on every expiry. After each re-arm,
  `tail -3` the mailbox and handle any unanswered line written in the gap.
- `status.sh` gives one line per worker: pane, BUSY or IDLE, the Codex
  context and weekly budget, and the last mailbox line. `-v` adds recent
  activity. Capture a pane only to answer a specific question.
- A message pasted into a busy pane waits until its turn ends; for an
  urgent stop send `tmux send-keys -t PANE Escape` first.
- A worker near full context or out of weekly budget: tell Tavis before
  assigning more; Tavis decides about budget.

## Handling reports

- `ready`: review (below), then close the task or send one numbered
  feedback round.
- `question`: read the question in the card. Answer it when it is within
  the card's scope and recorded decisions; otherwise bring it to Tavis with
  a recommendation.
- `blocked`: read the card's note, fix the environment or bring it to Tavis.
- `budget-spent`: accept the finite result; decide whether the card closes,
  goes WAITING, or gets a narrower successor (`c --lane <lane> new`).
- `heavy`: check that no other heavy build or computation runs on the host
  (Lean builds are host-wide), then give the go-ahead for exactly the named
  run.

## Reviewing

- Read the worker's report and the evidence it cites, not only its summary:
  replay certificates that run in seconds, check SHA-256 manifests, and
  check claims of verification against what was actually read or run.
- Check scope: changed paths inside the card's allowed paths
  (`git show --stat`), no foreign files staged, `c check` passes.
- For a proof or math claim, separate what was proved, what is imported,
  and what was only checked by consistency. Ask for a fresh `gpt-6-astra`
  cold referee read (no audit history) before treating a substantial result
  as reviewed. A referee re-reading its own report after the author's
  replies is not a cold read.
- Send defects back as one numbered feedback round in the pane or as a
  `** Review feedback <date>` heading under the task.

## Closing

1. `c todo` for finished task headings the worker did not mark, then
   `c set <ID> done --note <result and commits>` at a verified gate.
2. Review the worker's incidental observations for the lane's discovery
   track.
3. `c check`, then commit the card and lane files with explicit pathspecs.
4. Report to Tavis with the vibe check and the next `go C<id>` line, per
   `AGENTS.md`.

## End of session

Record any new procedure or decision below and commit it. Rewrite
`~/.cache/othello/supervisor/handoff.md` with each pane's worker name,
model, effort, context and budget, its card and state, unanswered mailbox
lines, the rules that bite on cards in flight, the next card per worker, and
any decision waiting on Tavis.

## Decisions from Tavis

- 2026-12-03: worker `codex-1` is tmux window `othello:1`. Do not send work
  to `othello:3`.
- 2026-12-03: C1331 scope expands to write `papers/sym5-fano-selmer/`
  (Paper B) for the linear order-two proof, after the notes consolidation is
  reviewed. Worker reads `papers/style-guide.md` first; mirror sync under
  `~/src/math-papers/` still needs its own go-ahead.
- 2026-12-03: Tavis manages the Codex budget; a low weekly figure in the
  footer is not a reason to hold work unless Tavis says so.
- 2026-12-04: for C1339 computations, Ergodis comes first: native Ergodis,
  then Ergodis-Evolve, then PARI/GP or Sage only for what Ergodis cannot
  express, with the reason recorded. Paper B mirror sync approved once
  (2026-12-04); later syncs need a new go-ahead.
- 2026-12-04 (standing rule, all cards): every computation uses Ergodis
  first, as above; PARI/GP, SYMPOW, Sage or ad hoc C only for what
  Ergodis cannot express, with the reason recorded. Put this in every
  assignment that involves computation.
- 2026-12-04: when current Ergodis cannot express a computation, the
  preferred answer is a custom Ergodis kernel, built in ergodis-private or
  in othello using ergodis as a library, never in ergodis core. Default is
  in othello under the card, with spec, checker and certificate. A reusable
  kernel goes to ergodis-private, on a dedicated branch (never main),
  through that repository's own C cards.
- 2026-12-04: any worker designing or writing an Ergodis kernel first reads
  ~/src/ergodis-dev/PERFORMANCE.md completely and follows it.
- 2026-12-04: never use ssh, and never `git push` to any remote,
  even when asked to "push to mirror" (that means a local mirror sync).
  Mirror pushes, GitHub repos, releases and DOIs are Tavis's; the
  supervisor syncs and commits mirrors locally and hands off.
- 2026-12-04: Tavis wants priority stamped fast: fold new findings
  into the current draft (heights note) and release quickly, split into
  companions later. A priority-stamp round may skip the cold read if
  its status language is exact; substantive rounds still get one.
- 2026-12-04: priority wording lives first in the paper's claim
  ledger (rows quoted verbatim); changing a quoted claim is Tavis's call.
- 2026-12-04: in mirrors run the release gate on a clean tree and
  confirm the tracked PDF still equals the authority's afterwards.
- 2026-12-04: do not raise or act on a worker's context-window level;
  Codex manages its own compaction. Do not propose pane restarts for
  context reasons.
- 2026-12-05: build a certified SYMPOW replacement as an Ergodis kernel
  (ergodis-private C1621, branch `sympow-kernel`); it may link FLINT/Arb
  in its own crate and supports 64-bit primes. PARI `lfunsympow` is the
  imported source for bad factors. Queued behind C1339.
- 2026-12-05: worker `codex-2` is tmux window `othello:7` (pane %234),
  on C1320 ten-slot association.
- 2026-12-05: launch or resume Codex panes only with Tavis's bash alias
  `cx` (`choom -n 1000 -- codex --yolo`), e.g. `cx resume <session-id>`;
  plain `codex` stops on approval prompts. To restart a pane: `/quit`,
  read the printed session id, then `cx resume <id> --dangerously-bypass-approvals-and-sandbox` (the alias's --yolo before `resume` does not lift a resumed session's sandbox).
- 2026-12-05 (standing, all workers): use sol or terra
  sub-agents wherever work can be delegated; put this in every
  assignment. Cold reads stay on fresh gpt-6-astra. Never delegate math
  they cannot handle: new proof steps, gate-deciding arguments and
  full-context work stay with the worker (or astra); sol/terra get only
  bounded, checkable work, verified by the worker.
- 2026-12-05: every cold read follows AGENTS.md "Paper prose" exactly:
  fresh gpt-6-astra or a Claude sub-agent running Fable (no other
  Claude model), no drafting context or
  earlier reviews, full journal-style report from the outset (summary and
  contribution, significance and scope incl. literature positioning,
  correctness, exposition incl. abstract and README lede, major and minor
  comments, recommendation). No narrow single-question reads as a
  substitute. No first release of a new paper without one; the stamp-round
  exception covers only small revisions of a reviewed paper.
- 2026-12-05: no process details anywhere in a paper or README (style
  guide "No process details"): no reviewers, drafts, forecasts,
  registration timing, corrected-mistake history. Process records stay in
  notes/. Before any first export or release, read the abstract and README
  lede against the style guide's abstract diagnostic, and grep the paper for
  process words (reviewer, forecast, registered, fixed before, draft).
  Checkers must never pin process phrases.
- 2026-12-05: anyone (worker or sub-agent) responding to cold-reader or
  referee feedback reads papers/style-guide.md completely first and
  conforms to it; put this in every such brief. The AI assistance
  disclosure is mandatory in every paper (style guide).
- 2026-12-05: abstracts and README ledes say "We prove", not "This paper
  proves" (Tavis). Keep paper abstracts in step with README ledes.
- 2026-12-05: Ergodis kernels take no external GPL code (no msolve, no
  Singular binding or hint); LGPL FLINT is allowed. Exact-algebra kernel
  is ergodis-private C1622.
- 2026-12-05: supervisor may open queued follow-on cards on Tavis's
  "your call" (C1354, Sym^3 at BST t = 5/2).
- 2026-12-05 late: Codex quota is low. Workers finish their current
  items; assign no new work to any Codex pane until Tavis says otherwise.
  Corrections inside an item already assigned are allowed.
- 2026-12-05 late: cold readers of a paper that imports from companion
  papers get read-only access to those companions' public repositories
  under ~/src/math-papers/ (manuscript, README, verification), and may run
  their documented replays when these take minutes. They use them to check
  imported statements against the exact companion text and record which
  they checked. Still no access to notes/ or to drafting history. Put this
  in every cold-read brief.
- 2026-12-05 late: certificates stay Ergodis-produced; public checkability
  comes from converting them to standard formats (Arb balls, PARI/Sage
  data, LRAT, documented hash-committed tables) for public checkers. The
  converter is ergodis-private packages/certificate-provider (LRAT export
  today); Tavis wants it migrated to ergodis core. This is an explicit
  exception to the "never in ergodis core" kernel rule, for the converter
  only. The work goes through ergodis-private's own C cards; publishing
  the needed tools stays a fallback for claims no standard format fits.
- 2026-12-06 (standing): the supervisor keeps papers/summary/README.md
  (paper rows) and ABSTRACTS.md in step with every paper's abstract and
  status, as part of each export: update the summary authority, commit,
  then copy it over ~/src/math-papers/math-papers-summary and commit there.
- 2026-12-06: Codex quota out; supervised work runs on Claude sub-agents
  (drafting/response rounds on the default model; red teams, audits and cold
  reads on Fable). Same briefs and rules as for Codex workers; sub-agents may be
  refused report files under notes/ — the supervisor records their reports.
- 2026-12-06: refer to papers by their full alias (sym5-griffiths-tower,
  sym5-griffiths-density), never "tower paper" / "paper B" (Tavis).
- 2026-12-06: README math must render on GitHub (style guide "README math": no
  \operatorname or custom macros, braced subscripts, Unicode for short
  symbols); check before every export.
- 2026-12-06: exporter gap — a fresh or synced mirror whose .gitignore has
  `*.out` drops tracked `*.out` files; after `materialize`/`sync`, force-add
  every `*.out` that `git ls-files` lists in the authority, then verify.
- 2026-12-06 late: the version tag bump is part of
  every export. After the mirror commit, the supervisor creates a lightweight
  `vX.Y.Z` tag on it locally, never GPG-signed (same style as existing mirror tags; bump minor
  for content rounds, patch for small fixes), names it in the hand-off, and
  Tavis pushes commit and tag. Tavis's ~/src/math-papers/push-all.sh (his to run,
  never the supervisor's) fetches remote tags into every mirror, so local
  `git tag` shows the last release after his next push run; before that, check
  the hand-off or Tavis for the last version. sym5-griffiths-density v0.4.0 = ca6a167;
  v0.5.0 = 35fed11; v0.6.0 = 40ab6a8; v0.6.1 = 777b4aa; v0.7.0 = deaec21. sym5-griffiths-exceptional v0.2.0 = 59cc3c0; v0.2.1 = d3036ed.
- 2026-12-07: sym5-griffiths-exceptional v0.1.0 = mirror 934afbc (new repo,
  no remote; Tavis creates the GitHub repo and Zenodo deposit). Exported from
  side ref refs/heads/release/sym5-griffiths-exceptional-v0.1.0 (742a3f49b,
  pre-revision paper + Shnidman-Sweeting) because a revision worker was
  editing main. Procedure for a release while main is mid-edit: build the
  change in a scratch git-archive copy, run its release-check there, write a
  side commit with a temporary GIT_INDEX_FILE + commit-tree + update-ref, and
  export with --source-ref that commit; the worker carries the change to main.
  Concept DOI 10.5281/zenodo.24942644 (summary updated; README badge comes with v0.2.0).
- 2026-12-07 (standing, Tavis): no edit of any mandatory block (AI
  disclosure, license, citation, author line) without Tavis's explicit
  authorization; see AGENTS.md "Paper prose". Group-1 papers (attestation
  removed) restored with his authorization: continuation-graph-rigidity
  (mirror v0.5.0 = cd51773), m0n-forgetful-rigidity (mirror v0.4.0 = e480760),
  higher-dim-projective-rigidity and transformation-group-rigidity (no mirror).
- 2026-12-07 (standing, Tavis, emphatic): the AI assistance disclosure is
  the author's personal attestation, verbatim standard text. No agent
  (supervisor included) rewords, qualifies, hedges or weakens it, or tells a
  worker to. Unchecked sources are fixed by checking them or by reporting the
  gap to Tavis, never by editing what he attests. (The 2026-12-07 incident was
  caused by a supervisor brief telling a worker to weaken it.) Put this in every
  paper brief, and diff the disclosure against sym5-griffiths-density's in
  every review before export.
- 2026-12-07: Ceresa scouting card opened as C1388 after sym5-griffiths-exceptional v0.2.0.
- 2026-12-06 late: while no Codex pane is working, do not arm the mailbox
  Monitor; Claude sub-agents report through their completion notifications
  (Tavis). Re-arm only when a Codex worker is assigned again.
- 2026-12-06 late (standing, all papers): abstracts and README ledes carry
  no proof details, only a short (one-sentence) mechanism summary, highlighted
  when the mechanism is itself the headline advance; the full
  mechanism goes in a proof-map section in the body,
  and nothing cut from an abstract may be lost from the body. Every paper
  conforms to papers/style-guide.md; new papers end with an item-by-item
  style check recorded in the card.
- 2026-12-06 late: Theorem C (C1381) goes in a new paper (C1384), importing
  only sym5-griffiths-density plus non-author literature; the mod-7 torsor is
  proved in full there (C1383 first). Not folded into sym5-griffiths-density.
- 2026-12-07: parallel workers share one git index. Every brief says: commit
  only with a pathspec on the commit itself (`git commit -m ... -- <paths>`),
  staging immediately before. (C1392's staged renames were swept into
  C1391's commit 5487f454c; content unchanged.)
- 2026-12-07 (Tavis): new results get the mathematics plus a short
  preliminary note under notes/C<id>/prelim/ fit to stamp a DOI quickly;
  stamping waits for a fresh Fable red team/referee and a full-text read of
  the imports the note relies on (the disclosure attests sources checked).
- 2026-12-07 (Tavis): red teams and cold reads go to Codex again, run as a
  fresh gpt-6-astra sub-agent launched by a Codex pane worker (no drafting
  context, full journal-style brief); no new Fable red teams or cold reads.
  Claude sub-agents still do the drafting and math work. Arm the mailbox
  Monitor while any Codex pane has an assignment.
- 2026-12-06 late: before each export, check every SHA256SUMS-listed file
  is tracked in the authority (see export-and-mirror-conventions.md); a
  worker's `.out` evidence passed the authority gate untracked (C1379).
- 2026-12-09: "load-bearing" / "load bearing" is banned everywhere (style guide). Two AI-disclosure
  forms are approved (standard and formal-proof; style guide); export checks accept either word
  for word. Keep all work off CPU cores 3 and 15 (`taskset -c 0-2,4-14,16-23`). Cold reads use a
  fresh Fable agent with a named-specialist persona and an item-by-item style-guide section.
- 2026-12-09 late: Alpöge's unrefereed claims (and, more cautiously, OpenAI's) are used as working
  conjectures: specialize to our objects, then backfill with direct proofs or alternative routes
  (notes/recent-advances-in-math.org; notes/C1422/recent-advances-connections.md §7). Fable stays the
  model for such scans; state deliverables such as tables of ruled-out cases in the original brief
  as mathematical results, and send no mid-run messages about how an agent works (a safeguard
  stopped one run that received such a message).
