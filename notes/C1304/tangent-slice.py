"""Verify the split tangent slice in the two markings used in C1304."""
import json
from pathlib import Path
from itertools import combinations

import sympy as sp

if not __debug__:
    raise RuntimeError("run the verifier with assertions enabled")

verification = Path(__file__).resolve().parents[2] / "papers/cubic-stabilization-irrationality/verification"
def conormals(coords, a, b, p):
    """The eight displayed independent quadric equations in the manuscript."""
    (e1,e2,e3,e4,e5,l12,l13,l14,l15,l23,l24,l25,l34,l35,l45,q) = coords
    relations = sp.Matrix([
        e2*l12-e3*l13+e4*l14, a*e2*l12-b*e3*l13+e5*l15,
        e1*l12-e3*l23+e4*l24, e1*l12-b*e3*l23+e5*l25,
        e1*l13-e2*l23+e4*l34, e1*l13-a*e2*l23+e5*l35,
        (b-1)*e1*l14+(a-b)*e2*l24+e5*l45,
        a*l23*l45+(a-b)*l24*l35-e1*q,
    ])
    return relations.jacobian(coords).subs(p), relations


def remarking():
    a, b, c = sp.symbols("a b c")
    e1, e2, e3, r, s, x, y, z = variables = sp.symbols("e1 e2 e3 r s x y z")
    kept = sp.Matrix([(z-x)/(e2*r), (x-y)/(e3*r), (a*z-c*x)/(e2*s),
                      (b*x-a*y)/(e3*s), e1, e2, x/(e2*e3), y/(e1*e3)])
    det = sp.factor(kept.jacobian(variables).det(method="domain-ge"))
    expected = x*(a-c)*(x-y)*(b*x-a*y)/(e1*e2**3*e3**5*r**3*s**3)
    assert sp.cancel(det/expected) in (-1, 1)

    A2, A3, B2, B3, C1, C2, D1, D2 = kept
    xi = sp.cancel(D1*C2/(D2*C1))
    h = sp.cancel(A2*B3*(xi-1)/(A3*B2*(b*xi-a)))
    eta = sp.cancel(xi*(h*c-1)/(h*a-1))
    E3 = sp.cancel(C2*(A2/A3)*(xi-1)/(eta-xi))
    Y = sp.cancel(D2*C1*E3)
    X, Z = xi*Y, eta*Y
    recovered = (C1, C2, E3, (X-Y)/(E3*A3), (b*X-a*Y)/(E3*B3), X, Y, Z)
    assert all(sp.cancel(v-w) == 0 for v, w in zip(recovered, variables))
    return str(det)


def original_marking():
    lattice = json.loads((verification / "slice-cover-certificate.json").read_text(encoding="utf-8"))
    names = [f"E{i}" for i in range(1, 6)]
    names += [f"L{i}{j}" for i, j in combinations(range(1, 6), 2)] + ["Q"]
    coords = sp.symbols(" ".join(names))
    blocks = [block["generators"] for block in lattice["selected_weight_blocks"]]
    a, b, *plane = sp.symbols("a b z1 z2 z3")
    tangent_z, orbit_z = (1, 0, 1), (0, 1, 1)
    orbit_e = (1, -1, 1, 1, 1)
    plane_at_p = dict(zip(plane, tangent_z))
    plane_at_q = dict(zip(plane, orbit_z))
    # Reconstruct the ten line equations from the five marked plane points.
    marks = list(sp.eye(3).columnspace()) + [sp.ones(3, 1), sp.Matrix([1, a, b])]
    e = sp.symbols("v1:6")
    chart = dict(zip(names[:5], e))
    for name in names[5:-1]:
        i, j = (int(index)-1 for index in name[1:])
        linear = marks[i].cross(marks[j]).dot(sp.Matrix(plane))
        # Choose the manuscript's signs for the ten line generators.
        sign = -1 if name in ("L13", "L14", "L15", "L34", "L35") else 1
        chart[name] = sign*linear/(e[i]*e[j])
    chart["Q"] = (b*(1-a)*plane[0]*plane[1] + a*(b-1)*plane[0]*plane[2]
                  + (a-b)*plane[1]*plane[2])/sp.prod(e)
    parametrization = {coord: chart[name] for coord, name in zip(coords, names)}

    p = {**plane_at_p, **dict.fromkeys(e, 1)}
    q = {**plane_at_q, **dict(zip(e, orbit_e))}
    window = sum(blocks, [])
    projection = sp.Matrix([chart[name] for name in window])
    tangent = projection.jacobian([*e, *plane]).subs(p)
    block_cols = sp.zeros(12, 4)
    for j, block in enumerate(blocks):
        for name in block:
            block_cols[window.index(name), j] = chart[name].subs(q)
    augmented = sp.factor(tangent.row_join(block_cols).det(method="domain-ge"))
    assert sp.cancel(augmented/(4*a*b**2*(a-b))) in (-1, 1)

    # Independent conormal test from the manuscript's eight Cox quadrics.
    boundary = ["E3", "E4", "L34", "Q"]
    extra = sp.zeros(16, 8)
    for j, name in enumerate(boundary):
        extra[names.index(name), j] = 1
    for j, block in enumerate(blocks):
        for name in block:
            extra[names.index(name), 4+j] = chart[name].subs(q)
    p_values = {coord: value.subs(p) for coord, value in parametrization.items()}
    conormal, relations = conormals(coords, a, b, p_values)
    assert all(sp.cancel(rel.subs(parametrization)) == 0 for rel in relations)
    paired = conormal * extra
    triangular = paired.extract([5, 6, 3, 2, 1, 0, 4, 7], [6, 5, 0, 7, 4, 1, 2, 3])
    assert triangular.is_lower
    assert list(triangular.diagonal()) == [2*a, 2*(a-b), -b, -1, -b, -1, 1, -1]
    dual = sp.factor(paired.det(method="domain-ge"))
    assert sp.cancel(dual/augmented) in (-1, 1)
    return {"tangent_plane": tangent_z, "orbit_plane": orbit_z, "orbit_exceptionals": orbit_e,
            "tangent_and_blocks": str(augmented), "quadric_conormals": str(dual)}


print(json.dumps({"original": original_marking(), "remarked_minor": remarking()}, indent=2))
