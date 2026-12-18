"""Reconstruct the marked example by changing the eight-point parent."""

from itertools import combinations

from scout import add, bits, defect, guards, lines, menu, sampled_root


def mappings(u):
    s = u[:8]
    z, w = u[-2:]
    m = menu(s)
    for a in s:
        for p in bits(m & lines[a][z]):
            if p == z or not defect(s, m, p):
                continue
            n = add(s, m, p)
            for r in bits(n & lines[a][w]):
                if r == w:
                    continue
                v = add(s + [p], n, r)
                if v and guards(s + [p, r], v):
                    yield a, p, r, list(bits(v))


def recover():
    a = sampled_root()
    assert a == [0, 24, 58, 77, 98, 237, 410, 333]
    # Fix the two additions and the desired core response from the hit.
    t = a + [423, 496]
    z, w = 199, 171
    assert defect(t, menu(t), z)
    for x, y in combinations(t, 2):
        s = [j for j in t if j not in (x, y)]
        m = menu(s)
        if defect(s, m, z) or not all(defect(s, m, j) for j in (x, y)):
            continue
        for carrier, label, reply, remaining in mappings(s + [x, y, z, w]):
            if (x, y, carrier, label, reply) == (98, 333, 237, 119, 347):
                assert remaining == [107, 189, 389]
                print("Recovered", s, "via", x, y, "carrier", carrier)
                return
    raise ValueError("missing witness")


if __name__ == "__main__":
    recover()
