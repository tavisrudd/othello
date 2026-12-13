# Task lifecycle: Org cards (`c`) and ID allocation

This repository tracks work as project-local Org cards managed by the `c` CLI
(shared contract: `~/src/agentic-workflow/ORG-CARDS.org`). Each live task lives
at `notes/C<ID>/index.org` and belongs to one lane under `notes/<lane>/`.

## Creating and allocating tasks

- Create tasks with `c --lane <lane> new "TITLE" --origin "REASON"`. Never pick
  or reuse an ID by hand.
- IDs are allocated monotonically from the orphan Git branch `_meta_c_state`
  (seeded from `notes/codex-task-id-allocations.json` with `next_id: 1222`).
  `c new` commits the reservation to `_meta_c_state` automatically and leaves
  the card uncommitted so you can fill in Context, Scope and gate before dispatch.
- Use `c allocate` only when reserving a contiguous block of IDs without yet
  creating card files. Inspect allocator state with `c allocator check`.
- Do not use the retired `notes/scripts/allocate_codex_task_ids.py` script or
  edit the frozen `notes/2026-07-07-codex-task-queue.md` file.

## Working and transitioning cards

- Inspect open work with `c --lane <lane> next` (or `c next` across lanes) and
  read a card with `c <ID>` (bounded packet) or `c show-full <ID>`.
- Change card lifecycle state only with `c set <ID> started|next|todo|waiting|done|cancelled`.
  Never edit `TODO_STATE` or move `notes/<lane>/active/` or `next/` symlinks by hand.
- Change content task headings with `c todo notes/C<ID>/index.org org:HEADING-ID STATE`.
- Stamp new Org headings with `c stamp FILE...` to populate missing `ID` and `ADDED`
  properties. Provenance is inferred automatically from the harness; never invent
  session, model, effort, or agent metadata.
- Card-owned scheduling (`SCHEDULING_SCHEMA: 1`): manage priority, prerequisites,
  and groups with `c <ID> priority`, `c <ID> deps`, and `c <ID> groups`.

## Keep the card short

Use `notes/C<ID>/index.org` for the objective, scope, acceptance gate,
next decision or concise outcome, and links to the relevant briefs,
reports and reviews. Put detailed arguments, work logs, measurements
and review responses in linked files beside the index. Reuse an
existing report when it covers the same work.

Leave automatic metadata and logbooks to `c`. A short transition note
is enough. Avoid repeating the state history in the card body.

## Completing a task

When a card's acceptance gate is met:

1. Mark completed task headings with `c todo` and close any open clock (`c clock-out`).
2. Summarize the outcome on the card and link its evidence, for example
   `notes/C<ID>/report--<slug>.org`.
3. Close the card with `c set <ID> done --note "Brief result or commit reference"`.
   This removes its lane status symlink and appends a dated entry to
   `notes/<lane>/archive-log.org`.
4. Review the closed work against `notes/discovery-track-conventions.md` and
   append any genuinely incidental observation to the lane's discovery-track log.
5. Run `c check` and commit explicit paths with the `C<ID>` in the commit message.

## Legacy snapshots

`notes/2026-07-07-codex-task-queue.md`, `notes/2026-07-07-codex-task-queue-archive.md`,
and `notes/2026-09-05-queue-row-specifications.md` are frozen pre-cutover
snapshots (2026-11-26). Query them only with bounded exact-ID lookups when
historical provenance is needed; never read them in full. Existing
`notes/handoffs/*.md` files remain in place as lane reference context linked from
each `notes/<lane>/index.org`.
