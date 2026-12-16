"""The two selected arguments and their explicitly recorded manuscript inputs."""

import json
from pathlib import Path
import sys

CLAIMS = Path(__file__).with_name("claims.json")


def emit(manifest: dict) -> str:
    # The inputs are reasoned dependencies, not a scrape of TeX references.
    nodes = {r["manuscript_label"]: r["coverage"] for r in manifest["claims"]}
    edges = {(src, r["manuscript_label"]) for r in manifest["claims"] for src in r["uses"]}
    for src, _ in edges:
        nodes.setdefault(src, "outside scope")
    lines = ["digraph selected_passages {", "  rankdir=LR;"]
    for label, status in sorted(nodes.items()):
        fill = "#fde8c8" if status == "fragment" else "#ffffff"
        lines.append(f'  "{label}" [style=filled, fillcolor="{fill}", tooltip="{status}"];')
    lines.extend(f'  "{src}" -> "{dst}" [style=solid];' for src, dst in sorted(edges))
    return "\n".join([*lines, "}", ""])


if __name__ == "__main__":
    output = emit(json.loads(CLAIMS.read_text(encoding="utf-8")))
    if len(sys.argv) == 1:
        print(output, end="")
    else:
        Path(sys.argv[1]).write_text(output, encoding="utf-8")
