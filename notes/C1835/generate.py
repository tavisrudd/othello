"""Export strict survivor proofs, keeping the marked exchanges on strategy."""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "rust/scripts"))
from c80_strict_overload_kernel import GEOMETRY, StrictKernel

A = (0, 24, 58, 77, 98, 237, 410, 333)
B = (0, 24, 58, 77, 237, 410, 423, 496)


def mask(points):
    return sum(1 << i for i in points)


def pairs(*edges):
    return {x: y for a, b in edges for x, y in [(a, b), (b, a)]}


def generate():
    g = StrictKernel(23)
    roots = [mask(A), mask(B)]
    # The two outer exchanges share the first root. Only B has the
    # marked carrier transfer with strict drop at both steps.
    left = mask(A + (171, 496))
    right = mask(B + (98, 333))
    common = left | mask((199, 423))
    fixed = {
        roots[0]: {171: 496, 423: 496},
        roots[1]: {98: 333, 119: 347},
        left: {
            **pairs((131, 255), (304, 389), (160, 278)),
            200: 389,
            199: 131,
            423: 131,
        },
        right: {
            **pairs((131, 255), (304, 389), (199, 171), (212, 269)),
            278: 171,
            347: 389,
            510: 212,
        },
        common: pairs((131, 255), (304, 389)),
    }
    todo = roots.copy()
    seen = {}
    while todo:
        s = todo.pop()
        if s in seen:
            continue
        level = g.omega(s)
        if s in roots:
            assert g.contains(s)
        answers = []
        if level:
            for x in GEOMETRY.bits(g.game.legal_mask(s)):
                y = fixed.get(s, {}).get(x)
                if y is None:
                    assert g.contains(s)
                    y = g.responses[s, x]
                assert g.game.legal_mask(s | (1 << x)) >> y & 1
                child = s | mask((x, y))
                assert g.omega(child) < level, (list(GEOMETRY.bits(s)), x, y)
                answers.append([x, y])
                todo.append(child)
        else:
            assert g.boundary_grundy(s) == 0
        seen[s] = [list(GEOMETRY.bits(s)), level, answers]
    assert fixed.keys() <= seen.keys()
    return sorted(seen.values())


if __name__ == "__main__":
    if not __debug__ or sys.argv[1:] not in (["--write"], ["--check"]):
        raise SystemExit("use --write or --check with assertions enabled")
    content = "[\n" + ",\n".join(map(json.dumps, generate())) + "\n]\n"
    path = HERE / "proof.json"
    if sys.argv[1] == "--write":
        path.write_text(content)
    else:
        assert path.read_text() == content
