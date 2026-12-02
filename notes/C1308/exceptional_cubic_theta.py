"""Test the complex theta divisors of the four exceptional gluing classes."""
import json
from pathlib import Path
import subprocess
import sys
from sage.all import AA, GF, QQ, ZZ, RealBallField, block_matrix, identity_matrix, matrix, polygen
from exceptional_ternary_gluings import F2, F3, I, gram_list
from isogeny_class_polarizations import ID10
from level_twelve_fivefold import row_lattice


def elliptic_period_interval():
    x = polygen(QQ)
    cubic = x**3 - 68229*x + 6852141
    roots = sorted(cubic.roots(AA, multiplicities=False))
    assert len(roots) == 3 and roots[2] < 171 and cubic(171) > 0
    assert ((3*x**4 - 6*68229*x**2 + 12*6852141*x - 68229**2)
            .roots(QQ, multiplicities=False) == [171])
    field = RealBallField(360)
    m = field((roots[1] - roots[0])/(roots[2] - roots[0]))
    ratio = field(1).agm((1-m).sqrt()) / field(1).agm(m.sqrt())
    scale = 10**85
    n = int((ratio*scale).lower().floor())
    assert ratio > field(n)/scale and ratio < field(n+1)/scale
    return f"[0.{n:085d}+/-1e-85]"


def periods(d, graph, tensor):
    k = d.change_ring(F2).right_kernel().basis_matrix()
    b = k.T.stack(k.T*graph).T.change_ring(ZZ)
    w = d.change_ring(F3).right_kernel().basis_matrix()
    w0 = w.change_ring(ZZ)
    pairing = matrix(ZZ, w0*d*w0.T/3).change_ring(F3)
    h = tensor*pairing
    assert h*h == 0 and h.T*pairing == pairing*h
    g = w.T.stack(w.T*h).T.change_ring(ZZ)
    rows = list((6*ID10).rows()) + list((3*b).rows()) + list((2*g).rows())
    a = row_lattice(rows).T
    original = block_matrix([[0*I, d], [-d, 0*I]])
    f = matrix(ZZ,a.T*original*a/36)
    assert f.det() == 1 and f.is_alternating()
    j, change = f.symplectic_form()
    assert j == block_matrix([[0*I, I], [-I, 0*I]]) and change*f*change.T == j
    basis = a*change.T
    assert max(abs(v) for v in basis.list()) < 2**31
    return '\n'.join(f"{basis[i,j]} {basis[i+5,j]}" for j in range(10) for i in range(5))


def main():
    binary, path = sys.argv[1:3]
    candidate_data = json.loads(Path(path).read_bytes())
    ds = gram_list()
    interval = elliptic_period_interval()
    rows = []
    for lattice in candidate_data["lattices"]:
        d = ds[lattice["gram_index"]]
        k = d.change_ring(F2).nullity()
        n = d.change_ring(F3).nullity()
        for row in lattice["graphs"]:
            if not row["survivors"]:
                continue
            graph = matrix(F2,k,k,row["binary_graph"])
            cases = list(row["survivors"])
            if lattice["gram_index"] == 73:
                cases += [dict(tensor=[0]*n**2, control=True)]
            for case in cases:
                tensor = matrix(F3,n,n,case["tensor"])
                data = periods(d, graph, tensor)
                run = subprocess.run([binary], input=interval+'\n'+data+'\n', text=True,
                                     check=True, stdout=subprocess.PIPE)
                lines = run.stdout.splitlines()
                possible = [int(l.split()[1]) for l in lines[:-1]]
                excluded = 496 - len(possible)
                assert lines[-1] == f"odd 496 excluded {excluded} separated {excluded}"
                rows.append(dict(gram_index=lattice["gram_index"], tensor=case["tensor"],
                                 control=case.get("control",False), possible_odd=possible,
                                 gradient_above_two_to_minus_80=excluded))
    assert len(rows) == 5 and sum(row["control"] for row in rows) == 1
    assert all(len(row["possible_odd"]) == int(row["control"]) for row in rows)
    print(json.dumps(dict(schema=1, elliptic_period_interval=interval, cases=rows),
                     sort_keys=True,indent=2))


if __name__ == "__main__":
    main()
