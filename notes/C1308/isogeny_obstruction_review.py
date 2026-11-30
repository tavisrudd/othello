"""Check the exceptional pencil fibres, residual orbit bounds, and four exit traces."""
import json
from pathlib import Path

from sage.all import EllipticCurve, GF, PolynomialRing, QQ, ZZ

from rational_pair_exterior import local_logs


def singular_parameters():
    t = PolynomialRing(QQ, 't').gen()
    a = PolynomialRing(t.parent(), 'a').gen()
    plane = t*(a**3 + a**2 - 2*a - 1) - 3*a*(a+1)
    special_value = plane(t/3)
    discriminant = plane.discriminant()
    assert special_value == t*(t+6)*(t*t-3*t-9)/27
    assert discriminant == (7*t*t+3*t+9)**2
    assert (t+6)**2 - 5*t**2 == -4*(t*t-3*t-9)
    assert (t+6)**2 + 27*t**2 == 4*(7*t*t+3*t+9)
    # The projective fibre t=infinity is the coefficient of t in the marked cubic.
    ring = PolynomialRing(QQ, names=('a', 'b', 'x', 'y', 'w'))
    a, b, x, y, w = ring.gens()
    at_infinity = (a**3 + a*a*b - 2*a*b*b - b**3 - b*x*x
                   + (a+b)*y*y - a*w*w + 2*x*y*w)
    gradient_dimension = int(ring.ideal(at_infinity.gradient()).dimension())
    assert gradient_dimension == 0
    return {'gradient_cone_dimension_at_t_infinity': gradient_dimension,
            'plane_at_t_over_3': str(special_value.factor()),
            'plane_discriminant': str(discriminant.factor())}


def prime_trace(p):
    return p - sum((y*y - x**3 + 9*x - 9) % p == 0
                   for x in range(p) for y in range(p))


def residual_images():
    E = EllipticCurve(QQ, [-9, 9])
    j = ZZ(E.j_invariant())
    assert j == 2**8 * 3**3 and j-1728 == 72**2
    assert E.discriminant() == 2**4 * 3**6
    traces = {p: prime_trace(p) for p in (5, 7)}
    assert traces == {5: -3, 7: -1}
    witnesses = []
    for ell, p in ((5, 7), (7, 5), (11, 7), (13, 5)):
        trace = traces[p]
        discriminant = (trace*trace - 4*p) % ell
        assert trace % ell and pow(discriminant, (ell-1)//2, ell) == ell-1
        witnesses.append([ell, p, trace, discriminant])
    return {'j': int(j), 'model_discriminant': int(E.discriminant()), 'prime_traces': traces,
            'ell_p_trace_discriminant': witnesses}


def square_characters(p):
    residues = {x*x % p for x in range(1, p)}
    return [0] + [1 if x in residues else -1 for x in range(1, p)]


def direct_exit_traces(certificate):
    p = 359
    # Elements are pairs (a,b) representing a+b*v, with v^2=v-7.
    def mul(left, right):
        a, b = left
        c, d = right
        return (a*c-7*b*d) % p, (a*d+b*c+b*d) % p

    def plus_int(value, n):
        return ((value[0]+n) % p, value[1])

    def scale(value, n):
        return (n*value[0] % p, n*value[1] % p)

    char = square_characters(p)
    models = []
    for row in certificate['quotient_pencil_over_exit']:
        z = tuple(row['z'])
        d = plus_int(z, -5)
        linear = plus_int(z, 243)
        base = mul(mul(d, d), plus_int(z, 27))
        a = scale(mul(base, linear), -27)
        quadratic = plus_int(mul(z, plus_int(z, -486)), -19683)
        b = scale(mul(mul(base, d), quadratic), 54)
        lhs = mul(plus_int(z, 27), mul(mul(linear, linear), linear))
        rhs = mul(tuple(certificate['exit_j']), mul(z, mul(z, z)))
        assert lhs == rhs
        models.append((a, b))
    assert len(models) == 4 and len({tuple(r['z']) for r in certificate['quotient_pencil_over_exit']}) == 4
    sums = [0]*len(models)
    for x0 in range(p):
        for x1 in range(p):
            x = (x0, x1)
            cube0, cube1 = mul(mul(x, x), x)
            for i, (a, b) in enumerate(models):
                ax0, ax1 = mul(a, x)
                r = (cube0 + ax0 + b[0]) % p
                s = (cube1 + ax1 + b[1]) % p
                # The quadratic character over the extension is the character of its norm.
                sums[i] += char[(r*r + r*s + 7*s*s) % p]
    traces = [-total for total in sums]
    assert traces == [718]*4
    return traces


def order_37_check(data):
    markings = [row for row in data['tests'] if row['p'] == 31]
    assert sorted(row['s'] for row in markings) == [-9, 9]
    graph = local_logs(31, markings, 'shadow_log_mod_ell', ell=37)
    twist = EllipticCurve(QQ, [-68229, 6852141])
    local = twist.change_ring(GF(31))
    assert local.cardinality() == 37
    assert all(row['root_log_mod_37'] == 30 for row in graph['markings'])
    assert 30*local(0, 5) == local(12, 14)
    # The normalized reciprocal eigenvalue pairs have product 5.
    p, trace = 5, twist.ap(5)
    power_traces = [2, trace]
    for _ in range(2, 6):
        power_traces.append(trace*power_traces[-1] - p*power_traces[-2])
    det = QQ(1)
    for i in range(3):
        det *= 1+p-QQ(p)**(i-2)*power_traces[5-2*i]
    assert det == QQ(10044)/125 and GF(37)(det) == 25
    return {'graph': graph, 'determinant_at_5': str(det), 'residue_mod_37': 25}


def main():
    path = Path(__file__).with_name('isogeny_trace_obstruction.json')
    certificate = json.loads(path.read_text())
    lower = json.loads(path.with_name('twist_fixed_lines.json').read_text())
    print(json.dumps({'order_37_lower_bound': order_37_check(lower),
                      'singular_fibre_checks': singular_parameters(),
                      'global_image_checks': residual_images(),
                      'direct_traces_at_exit': direct_exit_traces(certificate)}, indent=2))


if __name__ == '__main__':
    main()
