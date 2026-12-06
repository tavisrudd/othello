"""Evaluate conic incidence sums in the original quadratic parameter algebra.

Write each row form as (v,w,q,y,h)+t*(V,W,Q,Y,H). The intersection
is f(t)=A*t^2+B*t+C, where A=Q^2-V*W, B=2*q*Q-v*W-V*w, C=q^2-v*w.
For A and the discriminant nonzero, let K=F[t]/(f), an etale quadratic
algebra even if f is irreducible. Arithmetic below represents elements of K
by coefficient pairs; division uses conjugation and the norm.

In K form x=x_scale*(v+t*V)/(w+t*W)+x_const and
 y=y_scale*((h+t*H)/(w+t*W)+(q+t*Q)*(y+t*Y)/(w+t*W)^2).
Check the elliptic equation in K. If x=x0+x1*t and y=y0+y1*t, and x1
is nonzero, the chord slope is y1/x1, its intercept is y0-slope*x0,
and the two x coordinates sum to Tr(x)=2*x0-x1*B/A. The group law
gives X=slope^2-Tr(x), Y=-slope*X-intercept. This needs neither roots
nor the second verifier's normalized chord chart.

The original evaluator handles degree below two, ramification, a pole in
K, x1=0, and unsupported curve models. An equation failure is an error,
not a fallback, so a bad optimized calculation cannot silently pass.
"""
import sys


def make_incidence_sum(original, counters, verify=False):
    def incidence_sum(first, second, model, chart):
        def fallback():
            counters["fallback"] += 1
            return original(first, second, model, chart)

        v, w, q, y, h = first
        V, W, Q, Y, H = second
        a = Q * Q - V * W
        b = 2 * q * Q - v * W - V * w
        c = q * q - v * w
        if not a or not (b * b - 4 * a * c):
            return fallback()
        if model.a1() or model.a2() or model.a3():
            return fallback()
        trace_t, norm_t = -b / a, c / a

        def add(u, z):
            return u[0] + z[0], u[1] + z[1]

        def mul(u, z):
            cross = u[1] * z[1]
            return (u[0] * z[0] - cross * norm_t,
                    u[0] * z[1] + u[1] * z[0] + cross * trace_t)

        def scale(u, k):
            return u[0] * k, u[1] * k

        def inverse(u):
            norm = u[0] * u[0] + u[0] * u[1] * trace_t + u[1] * u[1] * norm_t
            if not norm:
                return None
            return (u[0] + u[1] * trace_t) / norm, -u[1] / norm

        inverse_w = inverse((w, W))
        if inverse_w is None:
            return fallback()
        x_scale, x_const, y_scale = chart
        zero = a.parent().zero()
        x = add(scale(mul((v, V), inverse_w), x_scale), (x_const, zero))
        y_value = scale(add(mul((h, H), inverse_w),
                            mul(mul((q, Q), (y, Y)), mul(inverse_w, inverse_w))),
                        y_scale)
        if not x[1]:
            return fallback()
        x2 = mul(x, x)
        rhs = add(add(mul(x2, x), scale(x, model.a4())), (model.a6(), zero))
        if mul(y_value, y_value) != rhs:
            raise ArithmeticError("incidence point does not lie on the elliptic curve in the quadratic algebra")
        slope = y_value[1] / x[1]
        intercept = y_value[0] - slope * x[0]
        trace_x = 2 * x[0] + x[1] * trace_t
        result_x = slope * slope - trace_x
        result = model(result_x, -slope * result_x - intercept)
        counters["fast"] += 1
        if verify:
            expected = original(first, second, model, chart)
            counters["verified"] += 1
            if result != expected:
                raise AssertionError("quadratic-algebra incidence differs from the original evaluator")
        return result
    return incidence_sum


_COUNTERS = None
_ORIGINAL_CLASS = None


def one_class(index):
    for key in _COUNTERS:
        _COUNTERS[key] = 0
    result = _ORIGINAL_CLASS(index)
    print(f"incidence class={index} fast={_COUNTERS['fast']} "
          f"fallback={_COUNTERS['fallback']} verified={_COUNTERS['verified']}",
          file=sys.stderr, flush=True)
    return result


def install(verify=False):
    """Install before forking; print per-class fast/fallback/calibration counts."""
    import k1_marked_sums
    import twist_fixed_lines

    global _COUNTERS, _ORIGINAL_CLASS
    _COUNTERS = {"fast": 0, "fallback": 0, "verified": 0}
    original = twist_fixed_lines.incidence_sum
    twist_fixed_lines.incidence_sum = make_incidence_sum(original, _COUNTERS, verify)
    _ORIGINAL_CLASS = k1_marked_sums.one_class
    k1_marked_sums.one_class = one_class
    return original
