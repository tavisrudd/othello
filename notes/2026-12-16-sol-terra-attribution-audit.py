"""Check the Sol, Terra and Luna inventory against the local Codex records.

Read-only. Prints counts and never prints message text.
"""

import csv
import hashlib
import json
import re
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

NOTES = Path(__file__).parent
ROOT = Path.home() / ".codex"
# Notes that record the hash of a file before its attribution was corrected.
HASHED = (
    ("587e00a89", "C1554/discriminant.org", "C1565/literature.org"),
    ("587e00a89", "C1554/discriminant.org", "C1565/overlap.org"),
    ("587e00a89", "C1554/hyperbolic-descent.org", "C1674/labesse.org"),
    ("587e00a89", "C1555/descent-disposition.org", "C1674/labesse.org"),
    ("587e00a89", "C1554/2026-12-14-direct-reduction.org", "C1674/peng.org"),
    ("587e00a89", "C1554/hypotheses.org", "C1674/peng.org"),
    ("587e00a89", "C1554/reconstruction.org", "C1674/peng.org"),
    ("0ba67ae9d", "C1639/tame.org", "C1648/higher.org"),
)
TAGS = ('"session_meta"', '"turn_context"', '"token_usage_record"')


def check(value, message):
    if not value:
        raise ValueError(message)


def check_child(row):
    child = row["child"]
    path = ROOT / row["rollout"]
    check(path.resolve().is_relative_to(ROOT.resolve()), child)
    launch = int(row["launch_line"] or 0)
    models, usage, meta = {}, {}, None
    with path.open() as source:
        for line, text in enumerate(source, 1):
            if line != launch and not any(tag in text[:300] for tag in TAGS):
                continue
            rec = json.loads(text)
            p = rec["payload"]
            if rec["type"] == "session_meta" and meta is None:
                meta = p
            elif rec["type"] == "turn_context":
                models[line] = p["model"]
            elif rec["type"] == "token_usage_record":
                usage[line] = p["model"]
            if line == launch:
                words = " ".join(c.get("text", "") for c in p["content"])
                name = row["name"].capitalize()
                check(re.search(rf"\b{name}\b", words[:200]), child)
    spawn = meta["source"]["subagent"]["thread_spawn"]
    check(meta["id"] == child, child)
    check(spawn["parent_thread_id"] == row["parent"], child)
    check((spawn.get("agent_path") or "") == row["task"], child)
    forked = "inherited" if meta.get("forked_from_id") else "fresh"
    check(forked == row["context"], child)
    check(set(models.values()) == {row["model"]}, child)
    check(set(filter(None, usage.values())) == {row["model"]}, child)
    check(min(models) == int(row["context_line"]), child)
    check(("yes" if row["name"] in row["model"] else "no") == row["match"], child)


def check_spawns(parent, rows):
    paths = list(ROOT.glob(f"sessions/*/*/*/rollout-*-{parent}.jsonl"))
    check(len(paths) == 1, parent)
    wanted = {int(r["spawn_line"]): r for r in rows}
    with paths[0].open() as source:
        for line, text in enumerate(source, 1):
            row = wanted.pop(line, None)
            if row is None:
                continue
            call = json.loads(text)["payload"]
            args = json.loads(call["arguments"])
            check(call["name"].endswith("spawn_agent"), parent)
            check(args["task_name"] == row["task"].split("/")[-1], row["child"])
            check((args.get("model") or "") == row["model_requested"], row["child"])
    check(not wanted, parent)


def check_hashes():
    for commit, name, note in HASHED:
        old = subprocess.run(["git", "show", f"{commit}^:./{name}"],
                             cwd=NOTES, capture_output=True, check=True).stdout
        text = (NOTES / note).read_text()
        check(hashlib.sha256(old).hexdigest() in text, f"{note} {name}")
        check(f"before {commit}" in text, f"{note} {name}")


def main():
    with Path(__file__).with_suffix(".tsv").open() as source:
        rows = list(csv.DictReader(source, delimiter="\t"))
    check(len(rows) == len({r["child"] for r in rows}), "duplicate run")
    parents = defaultdict(list)
    corrected = {"corrected_records": set(), "work_records": set()}
    for row in rows:
        check_child(row)
        if row["spawn_line"]:
            parents[row["parent"]].append(row)
        for column, names in corrected.items():
            for name in row[column].split():
                check(row["match"] == "no", name)
                text = (NOTES / name).read_text()
                token = "sol-terra-attribution-audit.org"
                if not name.endswith("/index.org"):
                    token = row["child"]
                check(token in text, f"{name} {row['child']}")
                names.add(name)
    for parent, group in parents.items():
        check_spawns(parent, group)
    check_hashes()
    print("Verified", len(rows), "threads")
    for column, names in corrected.items():
        print(column, len(names))
    for key, n in sorted(Counter((r["kind"], r["name"], r["model"], r["context"]) for r in rows).items()):
        print(n, *key)


if __name__ == "__main__":
    main()
