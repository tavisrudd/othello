#!/usr/bin/env python3
"""Driver: Sym^5 root-number census over the reciprocal Fano family.

Runs census.gp in height shards (PARI/GP), checks the explicit local-sign formula against
PARI's lfunsympow sign on every fibre, aggregates by height, cross-checks a low-height
sample against Watkins' sympow, and writes summary.json (canonical, no timestamps).

  python3 verification/root-numbers/run.py --gp GP --sympow SYMPOW --hmax 4000 --check
  python3 verification/root-numbers/run.py --gp GP --prefix 30

Run from the paper root. --check regenerates in memory and compares with summary.json
byte for byte (about 19 minutes with 10 workers). --prefix H recomputes the heights up
to H in one shard and compares the per-height counts and formula mismatches with
summary.json (seconds; used by the release check).
"""
import argparse, concurrent.futures as cf, hashlib, json, math, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCHEMA = "sym5-root-number-census/1"
LIST_H = 12          # list every sign -1 fibre up to this height
SYMPOW_H = 40        # sympow cross-check domain
PROG = 11155         # 5*23*97: the progression u = 7 (mod p) at p = 5, 23, 97
PROG_LIST = 12       # first progression fibres with sign -1 to list


def run_gp(gp, script, setup):
    inp = setup + f'read("{script}");\n'
    out = subprocess.run([gp, "-q", "-s", "1G", "-D", "parisizemax=0"], input=inp,
                         capture_output=True, text=True, check=True)
    if out.stderr.strip():
        raise SystemExit(f"gp stderr: {out.stderr[:500]}")
    return out.stdout


def shard(gp, lo, hi):
    text = run_gp(gp, str(HERE / "census.gp"), f"HLO={lo};HHI={hi};\n")
    per_h = {}
    minus, prog, mism = [], [], []
    n = 0
    for line in text.splitlines():
        a, b, w5, f = map(int, line.split())
        n += 1
        h = max(a, b)
        c = per_h.setdefault(h, [0, 0])
        c[0] += 1
        if w5 == -1:
            c[1] += 1
            if h <= LIST_H:
                minus.append((h, a, b))
        if w5 not in (1, -1):
            raise SystemExit(f"bad sign {line}")
        if w5 != f:
            mism.append(line)
        for s in (1, -1):  # u = s*a/b in the progression u = 7 mod 11155 (b prime to 11155)
            if math.gcd(b, PROG) == 1 and (s * a - 7 * b) % PROG == 0:
                prog.append((h, s * a, b, w5))
    return dict(lo=lo, hi=hi, n=n, sha256=hashlib.sha256(text.encode()).hexdigest(),
                bytes=len(text.encode()), per_h=per_h, minus=minus, prog=prog, mism=mism)


def sympow_check(gp, sympow):
    text = run_gp(gp, str(HERE / "models.gp"), f"HHI={SYMPOW_H};\n")
    agree, refused, bad = 0, 0, []
    for line in text.splitlines():
        parts = line.split(" ")
        a, b, w5, model = parts[0], parts[1], parts[-1], "".join(parts[2:-1])
        out = subprocess.run([sympow, "-rootno", "5", "-curve", model],
                             capture_output=True, text=True)
        tag = "Root number for sp:5 is "
        vals = [l.split(tag)[1].strip() for l in out.stdout.splitlines() if tag in l]
        if vals == [w5]:
            agree += 1
        elif not vals and "Curve conductor is too large" in out.stdout + out.stderr:
            refused += 1
        else:
            bad.append(f"{a}/{b} {model} pari={w5} sympow={vals}")
    return dict(domain=f"0 < a,b, max(a,b) <= {SYMPOW_H}", fibres=len(text.splitlines()),
                agree=agree, refused_conductor_too_large=refused, disagree=bad,
                input_sha256=hashlib.sha256(text.encode()).hexdigest())


def build(gp, sympow, hmax, workers):
    S = 32
    cuts = sorted({0, hmax} | {round(hmax * math.sqrt(k / S)) for k in range(1, S)})
    jobs = list(zip(cuts, cuts[1:]))
    with cf.ThreadPoolExecutor(workers) as ex:
        shards = list(ex.map(lambda j: shard(gp, *j), jobs))
    per_h, minus, prog, mism = {}, [], [], []
    for s in shards:
        per_h.update(s["per_h"]); minus += s["minus"]; prog += s["prog"]; mism += s["mism"]
    assert sorted(per_h) == list(range(1, hmax + 1))
    buckets = []
    edges = [0, 10, 30, 100, 300, 1000] + [k for k in (2000, 3000, 4000, 6000, 8000) if k < hmax] + [hmax]
    edges = sorted(set(e for e in edges if e <= hmax))
    for lo, hi in zip(edges, edges[1:]):
        tot = sum(per_h[h][0] for h in range(lo + 1, hi + 1))
        neg = sum(per_h[h][1] for h in range(lo + 1, hi + 1))
        ctot = sum(per_h[h][0] for h in range(1, hi + 1))
        cneg = sum(per_h[h][1] for h in range(1, hi + 1))
        buckets.append(dict(heights=f"({lo},{hi}]", fibres=tot, minus=neg,
                            proportion=f"{neg / tot:.5f}",
                            cumulative_fibres=ctot, cumulative_minus=cneg,
                            cumulative_proportion=f"{cneg / ctot:.5f}"))
    minus.sort()
    prog.sort(key=lambda t: (t[0], abs(t[1]), t[2]))
    return dict(
        schema=SCHEMA,
        domain=f"u = a/b, a > 0, b > 0, gcd(a,b) = 1, max(a,b) <= {hmax}; "
               "the sign is even in u, so each line also covers -u",
        pari="lfunsympow(ellminimalmodel(E_u),5)[6]",
        fibres=sum(c[0] for c in per_h.values()),
        minus=sum(c[1] for c in per_h.values()),
        formula_mismatches=mism,
        buckets=buckets,
        per_height=[[h, per_h[h][0], per_h[h][1]] for h in sorted(per_h)],
        minus_fibres_upto_height=dict(height=LIST_H,
                                      fibres=[f"{a}/{b}" for h, a, b in minus]),
        progression=dict(rule="u = 7 mod p for p = 5, 23, 97 (a = 7b mod 11155, gcd(b,11155) = 1)",
                         fibres=len(prog), minus=sum(1 for t in prog if t[3] == -1),
                         first=[f"{a}/{b}:{w}" for h, a, b, w in prog[:40]],
                         first_minus=[f"{a}/{b}" for h, a, b, w in prog if w == -1][:PROG_LIST]),
        shards=[dict(heights=f"({s['lo']},{s['hi']}]", lines=s["n"], bytes=s["bytes"],
                     sha256=s["sha256"]) for s in shards],
        sympow_crosscheck=sympow_check(gp, sympow),
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gp", required=True)
    ap.add_argument("--sympow")
    ap.add_argument("--prefix", type=int)
    ap.add_argument("--hmax", type=int, default=3000)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    if args.prefix:
        s = shard(args.gp, 0, args.prefix)
        ref = json.loads((HERE / "summary.json").read_text())
        want = [r for r in ref["per_height"] if r[0] <= args.prefix]
        got = [[h, *s["per_h"][h]] for h in sorted(s["per_h"])]
        ok = got == want and not s["mism"] and not ref["formula_mismatches"]
        print(f"prefix {args.prefix}: fibres {s['n']} minus {sum(r[2] for r in got)}",
              "MATCHES" if ok else "DIFFERS")
        sys.exit(0 if ok else 1)
    if not args.sympow:
        ap.error("--sympow is required for the full census")
    data = build(args.gp, args.sympow, args.hmax, args.workers)
    text = json.dumps(data, indent=1, sort_keys=True) + "\n"
    target = HERE / "summary.json"
    if args.check:
        ok = target.read_text() == text
        print("summary.json", "MATCHES" if ok else "DIFFERS")
        sys.exit(0 if ok else 1)
    target.write_text(text)
    print(f"fibres {data['fibres']} minus {data['minus']} mismatches {len(data['formula_mismatches'])}"
          f" sympow {data['sympow_crosscheck']['agree']}/{data['sympow_crosscheck']['fibres']}")


if __name__ == "__main__":
    main()
