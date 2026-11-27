"""Deep probe of the Kelly-Ulam deck-overlap graph D_n (graphs) and D_n^tour (tournaments):
1. Check twin pairs in D_3, D_4 (explaining |Aut|=4) and twin-freeness in D_5, D_6, D_7.
2. Check min degree = n-1 uniquely at {E_n, K_n} for n=5,6,7.
3. Compute |Aut(D_n^tour)| and twin pairs for tournaments n=3..7 (Stockmeyer counterexamples!).
"""
import subprocess, sys
sys.path.insert(0, "notes/C1267")
sys.path.insert(0, "notes/C1275")
from x_dn_explore import nauty_aut_order
from deck_overlap_probe import parse_g6, to_g6

def check_graphs_twins_and_mindeg(n):
    proc = subprocess.run(["geng", "-q", str(n)], text=True, capture_output=True, check=True)
    graphs = [line.strip() for line in proc.stdout.splitlines() if line.strip()]
    N = len(graphs)
    raw_cards, owners = [], []
    for gid, g6 in enumerate(graphs):
        _, edges = parse_g6(g6)
        for omit in range(n):
            se = [(u - (u > omit), v - (v > omit)) for u, v in edges if u != omit and v != omit]
            raw_cards.append(to_g6(n - 1, se))
            owners.append(gid)
    lproc = subprocess.run(["labelg", "-q"], input="\n".join(raw_cards) + "\n",
                           text=True, capture_output=True, check=True)
    canon = [line.strip() for line in lproc.stdout.splitlines() if line.strip()]
    setdecks = [set() for _ in range(N)]
    fibres = {}
    for cid, gid in zip(canon, owners):
        setdecks[gid].add(cid)
        fibres.setdefault(cid, set()).add(gid)
    adj = [set() for _ in range(N)]
    for fib in fibres.values():
        fl = list(fib)
        for i in range(len(fl)):
            u = fl[i]
            for j in range(i + 1, len(fl)):
                v = fl[j]; adj[u].add(v); adj[v].add(u)
    # Count true twins (closed neighborhood equality) and setdeck collisions:
    twins = []
    sd_coll = []
    for i in range(N):
        ni = adj[i] | {i}
        for j in range(i + 1, N):
            if ni == (adj[j] | {j}):
                twins.append((i, j))
            if setdecks[i] == setdecks[j]:
                sd_coll.append((i, j))
    degs = [len(adj[i]) for i in range(N)]
    mind = min(degs)
    min_verts = [i for i, d in enumerate(degs) if d == mind]
    print(f"D_{n}: |V|={N}, true_twins={len(twins)}, setdeck_collisions={len(sd_coll)}, min_deg={mind} (count={len(min_verts)}, expected n-1={n-1})")

def analyze_tournaments(n):
    # Generate all unlabeled n-vertex tournaments with gentourng -q n
    proc = subprocess.run(["gentourng", "-q", str(n)], text=True, capture_output=True, check=True)
    # gentourng outputs dig6 or adjacency matrix? Let's use -g? Actually gentourng outputs graph6-like? Let's check with showg or direct parse!
    # Wait: gentourng outputs adjacency matrix in 0/1 when passed no flags? No, it outputs dig6! Let's check first line!
    lines = [l.strip() for l in proc.stdout.splitlines() if l.strip()]
    print(f"gentourng {n}: count={len(lines)}, sample={lines[0]!r}")

if __name__ == "__main__":
    for n in (3, 4, 5, 6, 7):
        check_graphs_twins_and_mindeg(n)
    analyze_tournaments(5)
