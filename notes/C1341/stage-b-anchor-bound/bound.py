"""Coefficient and degree bounds for the AA moving-abscissa equations."""

from dataclasses import dataclass
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


CHART_PATH = (
    Path(__file__).resolve().parents[2] / "C1339/mixed-sum/chart-circuit.py"
)
spec = spec_from_file_location("chart", CHART_PATH)
chart = module_from_spec(spec)
spec.loader.exec_module(chart)


@dataclass(frozen=True)
class Bound:
    """Degrees and binary log coefficient one-norms for a fraction."""

    numerator_degree: int = 0
    denominator_degree: int = 0
    numerator_height: int = 0
    denominator_height: int = 0

    @property
    def num(self):
        return self

    @property
    def circuit(self):
        return self

    def require(self, *_):
        # The height calculation follows the dense open in the source circuit.
        pass

    def coerce(self, other):
        if isinstance(other, Bound):
            return other
        if hasattr(other, "to_list"):
            coefficients = other.to_list()
            assert len(coefficients) <= 1
            other = coefficients[0] if coefficients else 0
        rational = Fraction(str(other))
        return Bound(
            numerator_height=abs(rational.numerator).bit_length(),
            denominator_height=rational.denominator.bit_length(),
        )

    def __add__(self, other):
        other = self.coerce(other)
        return Bound(
            max(
                self.numerator_degree + other.denominator_degree,
                other.numerator_degree + self.denominator_degree,
            ),
            self.denominator_degree + other.denominator_degree,
            1 + max(
                self.numerator_height + other.denominator_height,
                other.numerator_height + self.denominator_height,
            ),
            self.denominator_height + other.denominator_height,
        )

    # Signs do not affect these bounds.
    __radd__ = __sub__ = __rsub__ = __add__

    def __neg__(self):
        return self

    def __mul__(self, other):
        other = self.coerce(other)
        return Bound(
            self.numerator_degree + other.numerator_degree,
            self.denominator_degree + other.denominator_degree,
            self.numerator_height + other.numerator_height,
            self.denominator_height + other.denominator_height,
        )

    __rmul__ = __mul__

    def __pow__(self, exponent):
        if exponent < 0:
            return self.inverse() ** (-exponent)
        return Bound(
            self.numerator_degree * exponent,
            self.denominator_degree * exponent,
            self.numerator_height * exponent,
            self.denominator_height * exponent,
        )

    def inverse(self):
        return Bound(
            self.denominator_degree,
            self.numerator_degree,
            self.denominator_height,
            self.numerator_height,
        )

    def divide(self, other, _reason=""):
        return self * self.coerce(other).inverse()

    __truediv__ = divide

    def __rtruediv__(self, other):
        return self.inverse() * other


def quotient(point, marking):
    """Bound the direct three-isogeny in the original short coordinates."""
    x, y = point
    parameter = marking**2
    chordal = parameter - 5
    type_two = parameter + 27
    kernel_x = 3 * chordal * type_two
    linear = -27 * chordal**2 * (parameter + 3) * type_two
    constant = (
        54 * chordal**3 * type_two * (parameter**2 + 18 * parameter - 27)
    )
    first_velu = 2 * (3 * kernel_x**2 + linear)
    second_velu = 4 * (kernel_x**3 + linear * kernel_x + constant)
    displacement = 1 / (x - kernel_x)
    return (
        x + first_velu * displacement + second_velu * displacement**2,
        y * (1 - first_velu * displacement**2 - 2 * second_velu * displacement**3),
    )


def add(left, right):
    """Bound addition in the original short coordinates."""
    x, y = left
    next_x, next_y = right
    slope = (next_y - y) / (next_x - x)
    sum_x = slope**2 - x - next_x
    return sum_x, slope * (x - sum_x) - y


def main():
    variable = Bound(numerator_degree=1)
    rows = ((1, 0, variable, variable, variable), (0, 1, variable, variable, variable))
    z = s = variable
    t = 6 / (s - 1)
    points = [
        quotient(chart.elliptic_edge(rows, t, s, permutation, "edge"), s)
        for permutation in chart.PERMUTATIONS
    ]
    q = s**2
    first_base = (
        3 * (q**2 + 22 * q + 96 * s + 153),
        -108 * (q**2 + 8 * s**3 + 30 * q + 88 * s + 81),
    )
    second_base = (
        3 * (q + 3) * (q + 19),
        108 * (q**2 + 22 * q - 7),
    )
    bases = [quotient(point, s) for point in (first_base, second_base)]
    # An input can already be based at the origin, or subtract either base point.
    # Inversion and either sign of the mark give the same upper bounds.
    based_points = [
        choice
        for point in points
        for choice in [point] + [add(point, base) for base in bases]
    ]
    graph_bounds = [
        add(left, right)[0] / (36 * (z - 5) * (z + 27))
        for left in based_points
        for right in based_points
    ]
    fields = (
        "numerator_degree", "denominator_degree",
        "numerator_height", "denominator_height",
    )
    maxima = tuple(max(getattr(item, field) for item in graph_bounds) for field in fields)
    assert maxima == (102560, 102558, 748753, 748744)
    # Clear the single linear pencil denominator first. Eight resulting
    # incidence equations have degree <=4. One marking equation has degree 2.
    assert max(maxima[0], maxima[1] + 1) < 2**21
    assert 1 + max(maxima[2:]) < 2**20

    graph_degree = 4**8 * 2 * (2**21)**5
    graph_height = 14 * 2**20 * graph_degree
    assert graph_degree == 2**122
    assert graph_height < 2**147

    term_bound = 2**30
    projected_degree = graph_degree * term_bound
    projected_height = graph_height * term_bound
    assert projected_degree < 2**153
    assert projected_height < 2**178

    polynomial_degree = 2**153
    # log_2(8)=3 bounds the Mahler-to-coefficient constant, and
    # dividing the natural-log height by log(2) costs less than 2.
    polynomial_height = 2 * projected_height + 3 * polynomial_degree
    assert polynomial_height < 2**180
    substitution_cost = 6 * 154 + 5 * polynomial_degree
    assert polynomial_height + substitution_cost < 2**181
    # Formula (1): four signed coefficient valuations, and the correction
    # |k| <= 10D/3 multiplied by |v_p(32)| <= 5.
    valuation_numerator = 8 * 2**181 + 50 * polynomial_degree
    assert valuation_numerator < 32 * 2**184
    assert 2**184 < 10**70

    print("Fraction bounds:", maxima)
    print("Graph degree bound:", graph_degree)
    print("Per-prime valuation bound:", 2**184)


if __name__ == "__main__":
    main()
