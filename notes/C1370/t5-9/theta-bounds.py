"""Outward analytic quadrature bounds, excluding PARI rounding."""
import json
from math import factorial

from flint import arb, ctx

ctx.prec = 600


def bounds(conductor, step_denominator):
    pi = arb.pi()
    h = arb(1) / step_denominator
    width = arb(14) / 5
    end = arb(20)
    b = (width / 2).cos()
    central_factor = conductor / (2 * pi**3)
    log_derivative = arb(conductor).log() / 2 + 1 - 2 * arb.const_euler() - 2 * (2 * pi).log()
    log_second_derivative = pi**2 / 3 - 1
    correction = abs(log_derivative**2 - log_second_derivative)

    gamma4 = 48 / (2 * pi)**7
    strip_bound = 4 * 16 * gamma4 * conductor**2 * b**(-7)
    strip_integral = strip_bound * (width**2 + width + arb(1) / 2 + correction)
    alias = 2 * strip_integral / (central_factor * ((2 * pi * width / h).exp() - 1))

    z = 108 * pi
    gamma9 = (-z).exp() * factorial(8) * sum(z**j / factorial(j) for j in range(9))
    node_bound = 2 * (16 * pi**2)**(-arb(9) / 2) * arb(conductor)**(arb(9) / 4) * gamma9
    cutoff = 2*h*node_bound*(end**2 + correction) / (central_factor*(1 - (-5*h/2).exp()))

    end_exponent = 4 * pi * (end.exp() / arb(conductor).sqrt()).sqrt()
    assert end_exponent > 108 * pi
    ratio = (2*h - end_exponent*((h/2).exp() - 1)).exp() * (1 + h/end)**2
    assert ratio < 1
    tail = 4*h*(2*end-end_exponent).exp()*(end**2 + correction) / (central_factor*(1-ratio))

    total = alias + cutoff + tail
    assert total < (arb('1e-102') if step_denominator == 16 else arb('3e-44'))
    return dict(conductor=conductor, step_denominator=step_denominator,
                alias=alias.str(10), coefficient_cutoff=cutoff.str(10),
                omitted_grid_nodes=tail.str(10), analytic_error=total.str(10))


print(json.dumps([bounds(conductor, step) for conductor in (1157625, 16261426944)
                  for step in (16, 8)], indent=2))
