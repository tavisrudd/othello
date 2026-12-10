import sys
sys.argv = sys.argv[:1] + ["/home/tavis/src/othello/notes/C1404", "7"]
src = sys.argv[1]
exec(open("lines.py").read().split("# line unions:")[0].split('sys.argv = sys.argv[:1]')[0] + open("lines.py").read().split("# line unions:")[0].split('src = sys.argv[1]\n',1)[1])
from collections import Counter
sizes = Counter(find(i) for i in range(len(states)))
for r, sz in sizes.items():
    z = states[r]
    stab = []
    for g in group:
        pi, e = eps_of(g)
        if (act(pi, e, z[None, :])[0] == z).all():
            stab.append(tuple(int(v) for v in pi))
    def order_(pi):
        k, cur = 1, pi
        ident = tuple(range(n))
        while cur != ident:
            cur = tuple(pi[c] for c in cur); k += 1
        return k
    print("orbit", sz, "stab", len(stab), "element orders", sorted(Counter(order_(s) for s in stab).items()))
