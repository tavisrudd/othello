"""Independent identities on point-count output, using only integer arithmetic."""
import json
import math
import pathlib
import sys

data = json.loads(pathlib.Path(sys.argv[1]).read_text())
old = json.loads(pathlib.Path("notes/C1416/bundle/traces_p7.json").read_text())
assert list(data) == ["p17", "p23", "p7"]
for p, n in [(7, 6), (17, 4), (23, 4)]:
    rows, c, deriv, primes = data[f"p{p}"]
    assert len(rows) == 3*n and len(c) == 11
    assert c[0] == 1 and c[5] == 0
    h = p**3
    for i in range(5):
        assert c[10-i] == -c[i]*h**(10-2*i)
    for index, m in enumerate([1, 5, 7]):
        tr = [0]
        for d, row in enumerate(rows[index::3], 1):
            q = p**d
            assert row[:3] == [d, q, q-3] and row[4] == m
            assert row[3]*d >= q-3
            tr.append(row[5])
            if m == 5:
                assert sum(c[i]*tr[d-i] for i in range(d)) == -d*c[d]
            if m == 7 and p == 7:
                assert tr[d] == old["traces"][d-1]
            if m == 1:
                assert tr[d] == q*(1+(-1)**d)
    for x in [h, -h]:
        assert sum(a*x**(10-i) for i,a in enumerate(c)) == 0
        r = sum((10-i)*a*x**(9-i) for i,a in enumerate(c[:-1]))
        assert r != 0
        if x == h:
            assert r == deriv
    assert all(q > 1 and all(q % i for i in range(2,math.isqrt(q)+1)) for q in primes)
    a = abs(deriv)
    for q in primes:
        assert a % q == 0
        while a % q == 0:
            a //= q
    assert a == 1
    assert deriv % 19 == 0 and deriv % 361 != 0
    print(p, [row[-1] for row in rows[1::3]], deriv, primes)
assert math.prod([7,17,23]) % 24 == 1
assert set.intersection(*(set(item[3]) for item in data.values())) == {2,3,5,19}
