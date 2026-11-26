#!/usr/bin/env python3
"""Migrate othello's live Markdown task queue and lanes to Org cards (`c`).

Creates:
  1. Orphan Git ref `refs/heads/_meta_c_state` containing `coordination.json`
     seeded from `notes/codex-task-id-allocations.json` (preserving next_id=1222).
  2. All 19 lane directories (`main` + 18 existing lanes) with `index.org`,
     `archive-log.org`, `active/.gitignore`, and `next/.gitignore`.
  3. Live Org cards `notes/C<ID>/index.org` for all 171 open rows in
     `notes/2026-07-07-codex-task-queue.md`, plus `active/` or `next/` symlinks.
"""

from __future__ import annotations

import json
import os
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
NOTES = ROOT / "notes"
QUEUE_PATH = NOTES / "2026-07-07-codex-task-queue.md"
ALLOC_PATH = NOTES / "codex-task-id-allocations.json"
DATE_STR = "2026-11-26"

KEEP_GITIGNORE = "# Keep the queue directory in Git when it has no card symlinks.\n"

LANES: dict[str, dict[str, str]] = {
    "main": {
        "title": "main lane",
        "handoff": "",
        "note": "Workflow organization, repository tooling, and housekeeping tasks.",
    },
    "ame-lu": {
        "title": "ame-lu lane",
        "handoff": "notes/handoffs/2026-07-24-ame-lu-paper.md",
        "note": "Diagonal isoduality and transversal Clifford groups of MDS--CSS codes.",
    },
    "build-sys": {
        "title": "build-sys lane",
        "handoff": "notes/handoffs/2026-07-14-lean-build-system.md",
        "note": "Lean build system, packaging, and verification infrastructure.",
    },
    "cap": {
        "title": "cap lane",
        "handoff": "notes/handoffs/2026-07-06-projective-cap-game-handoff.md",
        "note": "Projective cap game and sum-free / cap-exclusion research.",
    },
    "clebsch": {
        "title": "clebsch lane",
        "handoff": "notes/handoffs/2026-07-13-clebsch-lane.md",
        "note": "Clebsch / hexagon (spoken synonym) papers and Lean formalizations.",
    },
    "complete-ports": {
        "title": "complete-ports lane",
        "handoff": "notes/handoffs/2026-07-17-complete-ports-paper.md",
        "note": "Complete ports paper and supporting artifacts.",
    },
    "continuation": {
        "title": "continuation lane",
        "handoff": "notes/handoffs/2026-07-17-continuation-paper.md",
        "note": "Continuation paper and reconstruction proofs.",
    },
    "crowns": {
        "title": "crowns lane",
        "handoff": "notes/handoffs/2026-07-17-crowns.md",
        "note": "Crown theorems, integral oval scheduling, and conic-continuation.",
    },
    "cubic": {
        "title": "cubic lane",
        "handoff": "notes/handoffs/2026-07-13-twisted-cubic-transversal-spectrum.md",
        "note": "Twisted cubic transversal spectrum.",
    },
    "cubic-threefolds": {
        "title": "cubic-threefolds lane",
        "handoff": "notes/handoffs/2026-08-15-cubic-threefolds.md",
        "note": "Cubic threefolds and stabilization research.",
    },
    "dihedral": {
        "title": "dihedral lane",
        "handoff": "notes/handoffs/2026-07-17-dihedral-paper.md",
        "note": "Dihedral paper and universal-reduction spine.",
    },
    "gem-mining": {
        "title": "gem-mining lane",
        "handoff": "notes/handoffs/2026-07-14-gem-mining.md",
        "note": "Cross-domain gem mining and exploratory theorem extraction.",
    },
    "golden": {
        "title": "golden lane",
        "handoff": "notes/handoffs/2026-07-31-golden-operator-paper.md",
        "note": "Golden operator paper and tensor-diagram lifts.",
    },
    "kayles": {
        "title": "kayles lane",
        "handoff": "notes/handoffs/2026-07-04-node-kayles-games.md",
        "note": "Node Kayles and sum-free games (dormant).",
    },
    "nofil": {
        "title": "nofil lane",
        "handoff": "notes/handoffs/2026-07-17-nofil-paper.md",
        "note": "Nofil paper and supporting proofs.",
    },
    "paper-frob-eq": {
        "title": "paper-frob-eq lane",
        "handoff": "notes/handoffs/2026-07-14-alternate-orbit-repair.md",
        "note": "Alternate orbit repair / Frobenius-equivariant paper.",
    },
    "quantum-codes": {
        "title": "quantum-codes lane",
        "handoff": "notes/handoffs/2026-08-25-quantum-codes.md",
        "note": "Quantum codes research and distance certificates.",
    },
    "reed-solomon": {
        "title": "reed-solomon lane",
        "handoff": "notes/handoffs/2026-07-22-reed-solomon-deep-holes.md",
        "note": "Reed-Solomon deep holes paper and Lean formalization.",
    },
    "relconic": {
        "title": "relconic lane",
        "handoff": "notes/handoffs/2026-07-17-c210.md",
        "note": "Relative conic arcs (C210) and sharp asymptotics.",
    },
}

ROW_RE = re.compile(
    r"^- \*\*C(?P<cid>\d+)\s+`\[(?P<lane>[^\]]+)\]`\s*(?:\[(?P<status>[^\]]+)\])?\*\*\s*(?:—|--|-|:)?\s*(?P<body>.*)$"
)


def init_meta_c_state() -> None:
    check = subprocess.run(
        ["git", "show-ref", "--verify", "--quiet", "refs/heads/_meta_c_state"],
        cwd=ROOT,
    )
    if check.returncode == 0:
        print("_meta_c_state already exists; skipping creation.")
        return

    allocator = json.loads(ALLOC_PATH.read_text(encoding="utf-8"))
    coord = {
        "allocator": allocator,
        "owners": {},
        "schema": "c-coordination-v1",
    }
    payload = (json.dumps(coord, indent=2, sort_keys=True) + "\n").encode("utf-8")

    blob = subprocess.check_output(
        ["git", "hash-object", "-w", "--stdin"],
        input=payload,
        cwd=ROOT,
    ).decode().strip()

    tree_input = f"100644 blob {blob}\tcoordination.json\n".encode("utf-8")
    tree = subprocess.check_output(
        ["git", "mktree"],
        input=tree_input,
        cwd=ROOT,
    ).decode().strip()

    commit = subprocess.check_output(
        [
            "git",
            "commit-tree",
            tree,
            "-m",
            "Initialize C coordination from codex-task-id-allocations.json (next_id=1222)",
        ],
        cwd=ROOT,
    ).decode().strip()

    subprocess.check_call(
        ["git", "update-ref", "refs/heads/_meta_c_state", commit],
        cwd=ROOT,
    )
    print(f"Created _meta_c_state at {commit[:10]} (next_id={allocator['next_id']}).")


def create_lanes() -> list[pathlib.Path]:
    org_files: list[pathlib.Path] = []
    for lane, info in LANES.items():
        lane_dir = NOTES / lane
        for sub in (lane_dir, lane_dir / "active", lane_dir / "next"):
            sub.mkdir(parents=True, exist_ok=True)
        for sub in ("active", "next"):
            gi = lane_dir / sub / ".gitignore"
            if not gi.exists():
                gi.write_text(KEEP_GITIGNORE, encoding="utf-8")

        handoff_rel = ""
        if info["handoff"]:
            rel = os.path.relpath(ROOT / info["handoff"], lane_dir)
            handoff_rel = f"\n- Legacy lane handoff and context: [[file:{rel}][{pathlib.Path(info['handoff']).name}]]"

        index_path = lane_dir / "index.org"
        if not index_path.exists():
            index_text = (
                f"#+title: {info['title']}\n\n"
                "* Lane\n\n"
                f"{info['note']}\n\n"
                "Cards live at =notes/C<ID>/index.org=. =next/C<ID>= links open TODO, NEXT\n"
                "and WAITING work; =active/C<ID>= links STARTED work. Change state only with\n"
                "=c set=; DONE and CANCELLED cards have no status link.\n\n"
                "This lane uses card-owned scheduling (SCHEDULING_SCHEMA=1): priority,\n"
                "prerequisites and groups belong to each card. =archive-log.org= receives one\n"
                "completion line from each =c set ID done --note RESULT=.\n\n"
                "* Routing\n\n"
                f"Use =c --lane {lane} next= to inspect started and ready work, read a card with\n"
                "=c ID=, then start it with =c set ID started=."
                f"{handoff_rel}\n"
                "- Frozen legacy queue and archive: [[file:../2026-07-07-codex-task-queue.md][2026-07-07-codex-task-queue.md]], "
                "[[file:../2026-07-07-codex-task-queue-archive.md][2026-07-07-codex-task-queue-archive.md]]\n\n"
                "* COMMENT meta\n"
                ":PROPERTIES:\n"
                f":LANE: {lane}\n"
                ":KIND: lane-entry\n"
                ":SCHEDULING_SCHEMA: 1\n"
                ":END:\n"
            )
            index_path.write_text(index_text, encoding="utf-8")
            org_files.append(index_path)

        archive_path = lane_dir / "archive-log.org"
        if not archive_path.exists():
            archive_text = (
                f"#+title: {info['title']} archive log\n\n"
                "* Completions\n\n"
                "=c set <ID> done --note ...= appends one short dated completion entry here.\n"
                "* COMMENT meta\n"
                ":PROPERTIES:\n"
                f":LANE: {lane}\n"
                ":KIND: lane-archive\n"
                ":END:\n"
            )
            archive_path.write_text(archive_text, encoding="utf-8")
            org_files.append(archive_path)

    print(f"Prepared {len(LANES)} lanes ({len(org_files)} new lane Org files).")
    return org_files


def map_status(raw_status: str) -> tuple[str, bool]:
    """Return (TODO_STATE, is_parked) for a legacy queue status bracket."""
    token = raw_status.split(";")[0].strip().upper()
    if token.startswith(("ACTIVE", "RUNNING", "IN PROGRESS", "REOPENED")):
        return ("STARTED", False)
    if token.startswith(("READY", "QUEUED NEXT")):
        return ("NEXT", False)
    if token.startswith(("GATED", "PAUSED", "COMPLETE", "RESEARCH COMPLETE", "CORRECTION COMPLETE", "PAPERS I+II+IV+V COMPLETE")):
        return ("WAITING", False)
    if token == "DORMANT":
        return ("TODO", True)
    return ("TODO", False)


def make_short_title(body: str, max_len: int = 88) -> str:
    # Take first sentence or clause, strip markdown backticks/emphasis for clean Org title.
    clean = re.sub(r"\s+", " ", body).strip()
    # Remove markdown links [text](url) -> text
    clean = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", clean)
    clean = clean.replace("`", "")
    # Split at first sentence boundary if reasonable
    m = re.match(r"^(.{18,110}?)\.(?:\s|$)", clean)
    if m:
        cand = m.group(1)
    else:
        cand = clean
    if len(cand) > max_len:
        cand = cand[: max_len - 1].rsplit(" ", 1)[0].rstrip(" ,;:-") + "…"
    # Avoid leading/trailing punctuation or Org special stars
    cand = cand.lstrip("* ").strip()
    if not cand:
        cand = "Migrated task"
    return cand


def escape_org_body(text: str) -> str:
    """Prevent accidental Org headlines inside imported Markdown paragraphs."""
    lines = []
    for line in text.splitlines():
        if line.startswith("*"):
            lines.append(" " + line)
        else:
            lines.append(line)
    return "\n".join(lines)


def migrate_cards() -> list[pathlib.Path]:
    text = QUEUE_PATH.read_text(encoding="utf-8")
    seen: set[int] = set()
    created_files: list[pathlib.Path] = []
    state_counts: dict[str, int] = {}

    for line in text.splitlines():
        m = ROW_RE.match(line)
        if not m:
            continue
        cid = int(m.group("cid"))
        lane = m.group("lane").strip()
        raw_status = (m.group("status") or "QUEUED").strip()
        body = m.group("body").strip()

        if cid in seen:
            raise RuntimeError(f"Duplicate C{cid} in queue!")
        seen.add(cid)
        if lane not in LANES:
            raise RuntimeError(f"Unknown lane {lane!r} for C{cid}!")

        todo_state, is_parked = map_status(raw_status)
        state_counts[todo_state] = state_counts.get(todo_state, 0) + 1
        title = make_short_title(body)

        card_dir = NOTES / f"C{cid}"
        card_dir.mkdir(parents=True, exist_ok=True)
        card_path = card_dir / "index.org"

        handoff = LANES[lane]["handoff"]
        handoff_line = ""
        if handoff:
            rel_handoff = os.path.relpath(ROOT / handoff, card_dir)
            handoff_line = f"- Lane handoff: [[file:{rel_handoff}][{pathlib.Path(handoff).name}]]\n"

        filetags_line = "#+filetags: :parked:\n" if is_parked else ""
        # Org task heading uses TODO/NEXT/STARTED/WAITING matching card state
        card_text = (
            "* COMMENT meta\n"
            ":PROPERTIES:\n"
            f":CARD_ID: C{cid}\n"
            f":LANE: {lane}\n"
            f":TODO_STATE: {todo_state}\n"
            ":MODE: LEGACY\n"
            ":SOURCE: notes/2026-07-07-codex-task-queue.md\n"
            f":ORIGIN: Migrated from legacy Markdown queue ({DATE_STR})\n"
            ":END:\n"
            f"#+title: C{cid} — {title}\n"
            f"#+date: {DATE_STR}\n"
            "#+TODO: TODO NEXT STARTED WAITING | DONE CANCELLED\n"
            f"{filetags_line}"
            "\n"
            "* Context\n\n"
            f"Legacy queue status at cutover: =[{raw_status}]=\n\n"
            f"{escape_org_body(body)}\n\n"
            f"{handoff_line}"
            "- Frozen queue snapshot: [[file:../2026-07-07-codex-task-queue.md][2026-07-07-codex-task-queue.md]]\n"
            "- Pre-trim row specifications (if truncated on 2026-09-05): "
            "[[file:../2026-09-05-queue-row-specifications.md][2026-09-05-queue-row-specifications.md]]\n\n"
            "* Scope and gate\n\n"
            "Review the lane handoff and any linked dated reports for detailed allowed paths,\n"
            "prerequisites, and acceptance gates before starting or closing this card.\n\n"
            f"* {todo_state} {title}\n\n"
            "Continue work according to the Context and lane handoff above; refine this\n"
            "task outline as needed.\n"
        )
        card_path.write_text(card_text, encoding="utf-8")
        created_files.append(card_path)

        # Create status symlink
        bucket = "active" if todo_state == "STARTED" else "next"
        other_bucket = "next" if bucket == "active" else "active"
        link_path = NOTES / lane / bucket / f"C{cid}"
        other_link = NOTES / lane / other_bucket / f"C{cid}"
        if other_link.is_symlink() or other_link.exists():
            other_link.unlink()
        if not link_path.is_symlink():
            os.symlink(f"../../C{cid}", link_path)

    print(f"Migrated {len(created_files)} open cards: {state_counts}")
    return created_files


def stamp_files(paths: list[pathlib.Path]) -> None:
    if not paths:
        return
    # Batch in chunks of 50 to avoid overly long argv
    for i in range(0, len(paths), 50):
        chunk = [str(p) for p in paths[i : i + 50]]
        subprocess.check_call(["c", "stamp", *chunk], cwd=ROOT)
    print(f"Stamped {len(paths)} Org files.")


def main() -> int:
    init_meta_c_state()
    lane_files = create_lanes()
    card_files = migrate_cards()
    stamp_files(lane_files + card_files)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
