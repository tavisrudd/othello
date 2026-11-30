"""Census of principal polarizations in the rational isogeny class of T^5."""

from collections import Counter, defaultdict
from itertools import combinations_with_replacement, product
import json
from pathlib import Path

from sage.all import GF, QQ, ZZ, block_diagonal_matrix, block_matrix, identity_matrix, matrix, pari, vector
from sage.quadratic_forms.genera.genus import Genus, genera
from level_twelve_fivefold import row_lattice
from level_twelve_orbits import GALOIS

F2 = GF(2)
I = identity_matrix(ZZ, 5)
ID10 = identity_matrix(ZZ, 10)


def gram_list():
    grams = []
    for entries in json.loads(Path(__file__).with_name("isogeny_class_grams.json").read_text()):
        d = matrix(ZZ, 5, 5)
        for (i,j), x in zip(combinations_with_replacement(range(5),2), entries, strict=True):
            d[i,j] = d[j,i] = x
        assert d.is_positive_definite() and d.elementary_divisors()[-1].divides(6)
        grams.append(d)
    return grams


def certify_genera(grams):
    mass_rows = []
    covered = set()
    for a in (0,2,4):
        for b in range(6):
            determinant = 2**a*3**b
            group = [(i, d, Genus(d)) for i,d in enumerate(grams) if d.det() == determinant]
            for g in genera((5,0),determinant,max_scale=6):
                members = [(i,d) for i,d,symbol in group if symbol == g]
                assert members
                mass = QQ(0)
                for j,(i,d) in enumerate(members):
                    assert i not in covered
                    covered.add(i)
                    assert all(pari(d).qfisom(other) == 0 for _,other in members[:j])
                    mass += QQ(1)/ZZ(pari(d).qfauto()[0])
                assert mass == g.mass()
                mass_rows.append((a,b,len(members),str(mass)))
    assert len(covered) == len(grams) == 74 and len(mass_rows) == 44
    return sorted(mass_rows)


def isometries(d):
    order, gens = pari(d).qfauto()
    gens = [matrix(ZZ,g) for g in gens]
    assert all(g.T*d*g == d for g in gens)
    group = {tuple(I.list()): I}
    pending = [I]
    while pending:
        x = pending.pop()
        for g in gens:
            y = x*g
            key = tuple(y.list())
            if key not in group:
                group[key] = y
                pending.append(y)
    assert len(group) == int(order)
    return list(group.values())


def residual_gluings(d, k):
    n = k.nrows()
    if n == 0:
        return [matrix(F2,0,0)]
    b = matrix(F2,matrix(ZZ,k.change_ring(ZZ)*d*k.change_ring(ZZ).T/2))
    assert b.is_invertible()
    inv = b.inverse()
    pairs = list(combinations_with_replacement(range(n),2))
    identity = identity_matrix(F2,n)
    result = []
    for entries in product((0,1), repeat=len(pairs)):
        t = matrix(F2,n,n)
        for (i,j), val in zip(pairs,entries):
            t[i,j] = t[j,i] = val
        s = inv*t
        if s*s+s+identity == 0:
            result.append(s)
    return result


def quotient_basis(d, k, s):
    # Original lattice is integral. Clear denominators 2 and 3 on the two graph kernels.
    k3 = d.change_ring(GF(3)).right_kernel().basis_matrix().change_ring(ZZ)
    graph = k.T.stack(k.T*s).T.change_ring(ZZ)
    rows = list((6*ID10).rows()) + list((3*graph).rows())
    rows.extend(2*vector(ZZ,list(v)+[0]*5) for v in k3.rows())
    A = row_lattice(rows).T
    J = block_matrix([[0*I,d],[-d,0*I]])
    F = matrix(ZZ,A.T*J*A/36)
    assert F.det() == 1 and F.is_alternating()
    return A,F


def fixed_odd(form, actions):
    f = form.change_ring(F2)
    terms = [(1<<i)|(1<<j) for i in range(10) for j in range(i) if f[i,j]]
    q = [sum((x&t)==t for t in terms)%2 for x in range(1024)]
    constraints = set()
    for u in actions:
        a = u.change_ring(F2)
        assert a.T*f*a == f
        for j in range(10):
            image = sum(int(a[i,j])<<i for i in range(10))
            constraints.add((image^(1<<j), q[image]))
    fixed = [v for v in range(1024) if all((v&t).bit_count()%2 == b for t,b in constraints)]
    return [v for v in fixed if sum(qx^((v&x).bit_count()%2) for x,qx in enumerate(q)) == 528]


def independent_short_counts(d, basis):
    # For a self-adjoint integral projector P, D*P is symmetric and integral on L.
    operators = []
    restrictions = []
    inverse, dual = basis.inverse(), d.inverse()
    for i,j in combinations_with_replacement(range(5),2):
        n = matrix(ZZ,5,5)
        n[i,j] = n[j,i] = 1
        op = dual*n
        operators.append(op)
        restrictions.append((inverse*block_diagonal_matrix([op,op])*basis).list())
    constraints = row_lattice(list(identity_matrix(ZZ,15).rows()) + list(matrix(QQ,restrictions).T.rows()))
    lattice = constraints.inverse().T
    pairing = matrix(QQ,[[(p*q).trace() for q in operators] for p in operators])
    gram = matrix(ZZ,lattice*pairing*lattice.T)
    counts = [int(pari(gram).qfminim(bound)[0]) for bound in (2,5)]
    assert counts[0] == 0
    return {"gram_determinant":int(gram.det()),"nonzero_through_two":counts[0],
            "nonzero_through_five":counts[1]}


def check_orbit(d, k, s, stabilizer):
    # An integral orthogonal reflection gives a product exactly when its half-projector is integral.
    A, F = quotient_basis(d,k,s)
    inverse = A.inverse()
    actions = []
    for g in stabilizer:
        if g != I and g != -I and g*g == I and (g-I).change_ring(F2) == 0:
            p = (I-g)/2
            test = inverse*block_diagonal_matrix([p,p])*A
            if test.denominator() == 1:
                return {"split": True}
        actions.append(g)
    transported = [inverse*block_diagonal_matrix([g,g])*A for g in actions]
    assert all(x.denominator() == 1 for x in transported)
    c = inverse*block_diagonal_matrix([I,-I])*A
    assert c.denominator() % 2 == 1
    odd = fixed_odd(F, transported+[c])
    # The quotient lattice at 2 lies between the original lattice and its half.
    # The induced action on its mod-two quotient therefore factors through T[4].
    finite_galois = []
    for generator in GALOIS:
        diagonal_action = block_matrix([[generator[i,j]*I for j in range(2)] for i in range(2)])
        action = inverse*diagonal_action*A
        assert action.denominator() % 2 == 1
        finite_galois.append(action)
    rational = fixed_odd(F, transported+finite_galois)
    assert set(rational) <= set(odd) and len(rational) <= 1
    return {"split": False, "automorphism_order": len(actions), "real_odd_count": len(odd),
            "rational_odd": rational, "independent_trace_norm": independent_short_counts(d,A)}


def gluing_orbits(d):
    k = d.change_ring(F2).right_kernel().basis_matrix()
    gluings = residual_gluings(d,k)
    if not gluings:
        return []
    group = isometries(d)
    # Sort by the action on the binary discriminant module.
    by_action = defaultdict(list)
    for g in group:
        h = k.solve_left(k*g.change_ring(F2).T).T if k.nrows() else matrix(F2,0,0)
        by_action[tuple(h.list())].append(g)
    by_key = {tuple(s.list()):s for s in gluings}
    unseen = set(by_key)
    rows = []
    while unseen:
        key = min(unseen)
        s = by_key[key]
        orbit = set()
        stabilizer = []
        for hkey, matrices in by_action.items():
            h = matrix(F2,k.nrows(),k.nrows(),hkey)
            t = h*s*h.inverse() if k.nrows() else s
            tkey = tuple(t.list())
            assert tkey in by_key
            orbit.add(tkey)
            if tkey == key:
                stabilizer.extend(matrices)
        assert orbit <= unseen and len(orbit)*len(stabilizer) == len(group)
        unseen.difference_update(orbit)
        row = check_orbit(d,k,s,stabilizer)
        rows.append(dict(row, gluing=list(map(int,key)), orbit_size=len(orbit)))
    return rows


def main():
    grams = gram_list()
    masses = certify_genera(grams)
    rows = []
    for i, d in enumerate(grams):
        entries = gluing_orbits(d)
        row = {"gram_index":i,"determinant":int(d.det()),"orbits":entries}
        if any(o.get("rational_odd") for o in entries):
            row["nonzero_hom_vectors_through_degrees_1_to_5"] = [
                int(pari(d).qfminim(n)[0]) for n in range(1,6)]
        rows.append(row)
    outcomes = Counter("split" if o["split"] else
                       ("cubic_candidate" if o["rational_odd"] else "theta_excluded")
                       for row in rows for o in row["orbits"])
    assert outcomes == {"split":76,"theta_excluded":2,"cubic_candidate":2}
    print(json.dumps({"schema":1,"genera":masses,"lattices":rows,
                      "polarized_classes":dict(outcomes)}, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
