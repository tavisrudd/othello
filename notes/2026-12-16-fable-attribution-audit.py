"""Check the local reviewer receipts without displaying transcript contents."""

import csv
import json
from collections import Counter, defaultdict
from pathlib import Path


def check(value, message):
    if not value:
        raise ValueError(message)


def payloads(path, wanted):
    with path.open() as source:
        for line, text in enumerate(source, 1):
            if line in wanted or any(tag in text[:100] for tag in
                                     ('"turn_context"', '"token_usage_record"')):
                yield line, json.loads(text)


def main():
    root = Path.home() / ".codex/sessions"
    with Path(__file__).with_suffix(".tsv").open() as source:
        rows = list(csv.DictReader(source, delimiter="\t"))
    check(len(rows) == len({r["child"] for r in rows}) == 53, "inventory")
    parents = defaultdict(list)
    for row in rows:
        child = row["child"]
        parents[row["parent"]].append(row)
        path = root / row["rollout"]
        check(path.resolve().is_relative_to(root.resolve()), child)
        answers = set(map(int, row["answer_lines"].split(",")))
        wanted = {1} | answers
        models = {}
        usage = {}
        seen = set()
        for line, rec in payloads(path, wanted):
            p = rec["payload"]
            if line == 1:
                check(p["id"] == child and p["model_provider"] == "openai", child)
                spawn = p["source"]["subagent"]["thread_spawn"]
                check(spawn["parent_thread_id"] == row["parent"], child)
                check(spawn["agent_path"] == row["task"], child)
            if rec["type"] == "turn_context":
                models[line] = p["model"]
            if rec["type"] == "token_usage_record":
                usage[line] = p["model"]
            if line in answers:
                check(p["role"] == "assistant" and p["phase"] == "final_answer", child)
                seen.add(line)
        check(seen == answers, child)
        check(min(models) == int(row["context_line"]), child)
        check(set(models.values()) == {row["model"]}, child)
        if row["usage_line"]:
            check(min(usage) == int(row["usage_line"]), child)
            check(set(usage.values()) == {row["model"]}, child)
        else:
            check(not usage and row["cards"] == "C447", child)

    for parent, group in parents.items():
        paths = list(root.glob("*/*/*/rollout-*-" + parent + ".jsonl"))
        check(len(paths) == 1, parent)
        wanted = {int(r[key]) for r in group for key in ("spawn_line", "receipt_line")}
        with paths[0].open() as source:
            lines = {}
            for i, line in enumerate(source, 1):
                if i in wanted:
                    lines[i] = json.loads(line)["payload"]
                if len(lines) == len(wanted):
                    break
        for row in group:
            call = lines[int(row["spawn_line"])]
            receipt = lines[int(row["receipt_line"])]
            check(call["name"].endswith("spawn_agent"), parent)
            args = json.loads(call["arguments"])
            check("/root/" + args["task_name"] == row["task"], parent)
            check(args["fork_turns"] == row["fork_turns"], parent)
            check(receipt["call_id"] == call["call_id"], parent)
            check(json.loads(receipt["output"])["task_name"] == row["task"], parent)
    print("Verified", len(rows), "review threads in", len(parents), "parent sessions")
    print(dict(Counter(row["model"] for row in rows)))


if __name__ == "__main__":
    main()
