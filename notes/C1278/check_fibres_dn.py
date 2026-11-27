"""Check whether every fibre L(H) is a maximal clique in D_n (n=5,6,7),
and inspect non-fibre maximal cliques and the exact fibre intersection graph D_{n-1}."""
import subprocess, sys
sys.path.insert(0, "notes/C1275")
from deck_overlap_probe import parse_g6, to_g6

def inspect_fibres(n):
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
    fibres = {}
    for cid, gid in zip(canon, owners):
        fibres.setdefault(cid, set()).add(gid)
    adj = [set() for _ in range(N)]
    for fib in fibres.values():
        fl = list(fib)
        for i in range(len(fl)):
            u = fl[i]
            for j in range(i + 1, len(fl)):
                v = fl[j]; adj[u].add(v); adj[v].add(u)

    # 1. Check how many fibres L(H) are MAXIMAL cliques in D_n!
    non_max = []
    for cid, fib in fibres.items():
        # Check if any v not in fib is adjacent to ALL u in fib
        common = set(range(N)) - fib
        for u in fib:
            common &= adj[u]
            if not common: break
        if common:
            non_max.append((cid, len(fib), len(common)))

    # 2. Check max size of intersection of two distinct fibres L(H1) cap L(H2):
    flist = list(fibres.values())
    max_inter = 0
    for i in range(len(flist)):
        for j in range(i + 1, len(flist)):
            inter = len(flist[i] & flist[j])
            if inter > max_inter:
                max_inter = inter

    # 3. For n=5, 6, find max NON-FIBRE clique size via Bron-Kerbosch?
    # For n=5 (N=34) and n=6 (N=156), we can enumerate ALL maximal cliques!
    nf_max = -1
    nf_count = 0
    if n <= 5:
        fib_sets = {frozenset(f) for f in flist}
        def bk(R, P, X):
            nonlocal nf_max, nf_count
            if not P and not X:
                fs = frozenset(R)
                if fs not in fib_sets:
                    nf_count += 1
                    if len(fs) > nf_max:
                        nf_max = len(fs)
                return
            piv = max(P | X, key=lambda v: len(P & adj[v]))
            for v in list(P - adj[piv]):
                bk(R | {v}, P & adj[v], X & adj[v])
                P.remove(v); X.add(v)
        bk(set(), set(range(N)), set())
    print(f"D_{n}: |V|={N}, num_fibres={len(fibres)}, non_maximal_fibres={len(non_max)} {non_max[:3]}, max_|L(H1)capL(H2)|={max_inter}, nf_max_clique={nf_max} (nf_count={nf_count})")

if __name__ == "__main__":
    for n in (5, 6, 7):
        inspect_fibres(n)
