"""Compute the Kelly-Ulam deck-overlap graph D_n on unlabeled n-vertex graphs for n = 3..7
and its automorphism group via nauty (geng + labelg + dreadnaut)."""
import re, subprocess, sys
sys.path.insert(0, "notes/C1267")
from x_dn_explore import nauty_aut_order

def parse_g6(s):
    """Parse graph6 string into (n, list of (u, v) edges)."""
    b = [ord(c) - 63 for c in s.strip()]
    n = b[0]
    bits = []
    for x in b[1:]:
        for k in range(5, -1, -1):
            bits.append((x >> k) & 1)
    edges = []
    idx = 0
    for j in range(1, n):
        for i in range(j):
            if bits[idx]:
                edges.append((i, j))
            idx += 1
    return n, edges

def to_g6(n, edges):
    """Encode (n, edges) into graph6 string."""
    eset = set()
    for u, v in edges:
        if u > v: u, v = v, u
        eset.add((u, v))
    bits = []
    for j in range(1, n):
        for i in range(j):
            bits.append(1 if (i, j) in eset else 0)
    while len(bits) % 6 != 0:
        bits.append(0)
    out = [chr(n + 63)]
    for k in range(0, len(bits), 6):
        val = 0
        for r in range(6):
            val = (val << 1) | bits[k + r]
        out.append(chr(val + 63))
    return "".join(out)

def analyze_Dn(n):
    # Generate all unlabeled n-vertex graphs with geng -q n
    proc = subprocess.run(["geng", "-q", str(n)], text=True, capture_output=True, check=True)
    graphs = [line.strip() for line in proc.stdout.splitlines() if line.strip()]
    N = len(graphs)
    # Build all (n-1)-vertex vertex-deleted subgraphs and canonicalize in one batch via labelg -q!
    raw_cards = []
    card_owners = []
    for gid, g6 in enumerate(graphs):
        _, edges = parse_g6(g6)
        for omit in range(n):
            sub_edges = []
            for u, v in edges:
                if u == omit or v == omit: continue
                nu = u - 1 if u > omit else u
                nv = v - 1 if v > omit else v
                sub_edges.append((nu, nv))
            raw_cards.append(to_g6(n - 1, sub_edges))
            card_owners.append(gid)
    # Batch canonicalize with labelg -q
    lproc = subprocess.run(["labelg", "-q"], input="\n".join(raw_cards) + "\n",
                           text=True, capture_output=True, check=True)
    canon_cards = [line.strip() for line in lproc.stdout.splitlines() if line.strip()]
    assert len(canon_cards) == len(raw_cards)
    # Group graphs by shared canonical (n-1)-card (= fibres L(H)!)
    fibres = {}
    for cid, gid in zip(canon_cards, card_owners):
        fibres.setdefault(cid, set()).add(gid)
    adj = [set() for _ in range(N)]
    for fib in fibres.values():
        fl = list(fib)
        for i in range(len(fl)):
            u = fl[i]
            for j in range(i + 1, len(fl)):
                v = fl[j]; adj[u].add(v); adj[v].add(u)
    E = sum(len(a) for a in adj) // 2
    aut = nauty_aut_order(N, adj)
    fsizes = sorted(len(f) for f in fibres.values())
    print(f"D_{n}: |V|={N}, |E|={E}, num_fibres={len(fibres)}, fibre_sizes=[min={fsizes[0]}, med={fsizes[len(fsizes)//2]}, max={fsizes[-1]}], |Aut(D_{n})|={aut}")

if __name__ == "__main__":
    for n in (3, 4, 5, 6, 7):
        analyze_Dn(n)
