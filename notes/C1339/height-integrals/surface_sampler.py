"""Sample the 16-sheet graph cover of the complex w-marked Fano surface."""

from functools import lru_cache
from itertools import product
from pathlib import Path
import runpy

import numpy as np


W_MARKING = 27 / np.sqrt(-11 + 0j)
# Evaluate the same rational edge formulas used by the exact graph circuit.
_CHART = runpy.run_path(str(Path(__file__).resolve().parents[1] / "mixed-sum" / "chart-circuit.py"))
_BINARY_POINTS = np.array([[1, 0], [0, 1], [1, 1], [1, -1]], dtype=float)


_LABELS = (None, 0, 1, 4, 2, 3)
_PENCIL_TO_LABELS = np.array([
    [1, 0, 1, 0, 0],
    [1, 0, -1, 0, 0],
    [0, 1, 0, 1, 0],
    [0, 1, 0, -1, 0],
    [-1, -1, 0, 0, 1],
    [-1, -1, 0, 0, -1],
])
_LABELS_TO_BASE = np.array([
    [1, 1, 0, 0, 0, 0],
    [0, 0, 1, 1, 0, 0],
    [1, -1, 0, 0, 0, 0],
]) / 2


def _frames():
    permutations = set()
    for a, b, c, d in product(range(5), repeat=4):
        if (a*d-b*c) % 5 != 1:
            continue
        images = []
        for label in _LABELS:
            top, bottom = (a, c) if label is None else ((a*label+b) % 5, (c*label+d) % 5)
            images.append(_LABELS.index(top*pow(bottom, -1, 5) % 5 if bottom else None))
        permutations.add(tuple(images))
    assert len(permutations) == 60
    return np.array(sorted(permutations))


_FRAMES = _frames()
_FRAME_INVERSES = np.argsort(_FRAMES, axis=1)
_FRAME_PROJECTIONS = _LABELS_TO_BASE @ _PENCIL_TO_LABELS[_FRAMES]


class _Differential:
    """A complex scalar with its two holomorphic partial derivatives."""

    circuit = None

    def __init__(self, value, partials=0):
        if isinstance(value, type(_CHART["K"].unit)):
            value = np.polyval([float(item) for item in value.to_list()] or [0], np.sqrt(-11 + 0j))
        self.value = complex(value)
        self.partials = partials
        self.circuit = self
        self.num = self.value

    @staticmethod
    def coerce(value):
        return value if isinstance(value, _Differential) else _Differential(value)

    @staticmethod
    def require(value, reason):
        if value == 0:
            raise ArithmeticError(reason)

    def __add__(self, value):
        rhs = self.coerce(value)
        return _Differential(self.value + rhs.value, self.partials + rhs.partials)

    __radd__ = __add__

    def __neg__(self):
        return _Differential(-self.value, -self.partials)

    def __sub__(self, value):
        return self + -self.coerce(value)

    def __rsub__(self, value):
        return self.coerce(value) + -self

    def __mul__(self, value):
        rhs = self.coerce(value)
        return _Differential(
            self.value * rhs.value,
            self.partials * rhs.value + self.value * rhs.partials,
        )

    __rmul__ = __mul__

    def __pow__(self, exponent):
        return _Differential(
            self.value**exponent,
            exponent * self.value ** (exponent - 1) * self.partials,
        )

    def divide(self, value, reason):
        rhs = self.coerce(value)
        self.require(rhs.value, reason)
        quotient = self.value / rhs.value
        return _Differential(quotient, (self.partials - quotient * rhs.partials) / rhs.value)


def _equations(base, roots, t):
    """Evaluate the four binary cubics at (1,0), (0,1), (1,1), (1,-1)."""
    a, b = _BINARY_POINTS.T
    x = _BINARY_POINTS @ base
    y, w = (roots.reshape(-1, 2, 2) @ _BINARY_POINTS.T).transpose(1, 0, 2)
    p = t * (a**3 + a*a*b - 2*a*b*b - b**3) - 3*a*b*(a+b)
    ly, lw = t*a+(t+3)*b, -(t+3)*a-3*b
    lx = 3*a-t*b
    terms = np.broadcast_arrays(p, lx*x*x, ly*y*y, 2*t*x*y*w, lw*w*w)
    value = sum(terms)
    scale = np.maximum(1, sum(np.abs(term) for term in terms))
    dy = 2 * (ly*y + t*x*w)
    dw = 2 * (lw*w + t*x*y)
    dx = 2 * (lx*x + t*y*w)
    jacobian = np.concatenate(
        (dy[..., None] * _BINARY_POINTS, dw[..., None] * _BINARY_POINTS), axis=-1,
    )
    return value, jacobian, dx[..., None] * _BINARY_POINTS, scale


def _quartics(base, t, basis, frame):
    # In the diagonal pencil basis, solve
    # u*(alpha*u+beta*v)^2 + v*(gamma*u+delta*v)^2 = -P-(3a-tb)*x^2.
    a, b = (_BINARY_POINTS @ np.linalg.inv(basis).T).T
    x = base[0]*a + base[1]*b
    constant = -(t*(a**3+a*a*b-2*a*b*b-b**3)-3*a*b*(a+b)+(3*a-t*b)*x*x)
    p0, p3, p_plus, p_minus = constant
    p1 = (p_plus-p_minus)/2-p3
    p2 = (p_plus+p_minus)/2-p0
    roots = []
    for alpha in (np.sqrt(p0), -np.sqrt(p0)):
        for delta in (np.sqrt(p3), -np.sqrt(p3)):
            # beta = (p1 - gamma**2)/(2*alpha). Substitute into beta**2+2*gamma*delta=p2.
            polynomial = [1, 0, -2*p1, 8*alpha**2*delta, p1**2-4*alpha**2*p2]
            for gamma in np.roots(polynomial):
                beta = (p1-gamma**2)/(2*alpha)
                roots.append((frame @ np.array([[alpha, beta], [gamma, delta]]) @ basis).ravel())
    return np.stack(roots)


@lru_cache(maxsize=2)
def _start(t):
    basis = np.array([[t, t+3], [-(t+3), -3]])
    roots = _quartics(np.zeros(2), t, basis, np.eye(2))
    value, _, _, scale = _equations(np.zeros(2), roots, t)
    if np.max(np.abs(value)/scale) > 2e-12:
        raise ArithmeticError("x=0 fiber did not solve the graph equations")
    return roots


def _diagonal(base, t):
    a, b = base
    first = np.array([[t, t*a], [t*a, -(t+3)]])
    second = np.array([[t+3, t*b], [t*b, -3]])
    # The two pencil operators are symmetric under transpose. Generalized
    # eigenvectors with distinct eigenvalues are orthogonal for both forms.
    eigenvalues, frame = np.linalg.eig(np.linalg.solve(second, first))
    if abs(eigenvalues[0]-eigenvalues[1]) < 1e-10*(1+np.max(np.abs(eigenvalues))):
        raise ArithmeticError("quadratic pencil has nearly coincident eigenvalues")
    basis = np.stack((np.diag(frame.T @ first @ frame), np.diag(frame.T @ second @ frame)), axis=1)
    roots = _quartics(base, t, basis, frame)
    value, jacobian, derivative, scale = _equations(base, roots, t)
    # Polish the quartic solutions in the original equations to limit error
    # from the congruence and change of variables.
    for _ in range(2):
        roots -= np.linalg.solve(jacobian, value[..., None])[..., 0]
        value, jacobian, derivative, scale = _equations(base, roots, t)
    if (
        not np.all(np.abs(value)/scale < 3e-14)
        or not np.all(_separation(roots) > 1e-8*(1+np.linalg.norm(roots, axis=1)))
    ):
        raise ArithmeticError("diagonal pencil did not produce 16 distinct graph solutions")
    return roots, -np.linalg.solve(jacobian, derivative)


def _separation(roots):
    distances = np.linalg.norm(roots[:, None] - roots[None, :], axis=-1)
    np.fill_diagonal(distances, np.inf)
    return np.min(distances, axis=1)


def _track(base, t, bend):
    roots = _start(t).copy()
    current = 0.0
    step = 0.06
    value, jacobian, derivative, scale = _equations(np.zeros(2), roots, t)
    while current < 1:
        following = min(1.0, current + step)
        position = (following + bend*following*(1-following)) * base
        previous = (current + bend*current*(1-current)) * base
        change = (derivative @ (position-previous))[..., None]
        prediction = roots - np.linalg.solve(jacobian, change)[..., 0]
        tolerance = 0.12 * _separation(roots)
        trial = prediction.copy()
        for _ in range(8):
            value, jac, dx, scale = _equations(position, trial, t)
            if np.max(np.abs(value)/scale) < 3e-14:
                break
            trial -= np.linalg.solve(jac, value[..., None])[..., 0]
            if np.any(np.linalg.norm(trial-prediction, axis=1) > tolerance):
                break
        else:
            value, jac, dx, scale = _equations(position, trial, t)
        separation = _separation(trial)
        if (
            np.max(np.abs(value)/scale) < 3e-14
            and np.all(np.linalg.norm(trial-prediction, axis=1) < tolerance)
            and np.all(separation > 1e-8 * (1 + np.linalg.norm(trial, axis=1)))
        ):
            roots, jacobian, derivative = trial, jac, dx
            current = following
            step = min(0.12, step * 1.5)
        else:
            step *= 0.5
            if step < 1e-7:
                raise ArithmeticError("graph-line continuation could not separate all sheets")
    return roots, -np.linalg.solve(jacobian, derivative)


def graph_lines(base, s=W_MARKING, *, continuation=False):
    """Return 16 graph solutions (C,D,E,F) and their Jacobians in (A,B)."""
    base = np.asarray(base, dtype=complex)
    t = 6 / (complex(s) - 1)
    if not continuation:
        try:
            return _diagonal(base, t)
        except (ArithmeticError, np.linalg.LinAlgError):
            pass
    for bend in (0, 0.35j, -0.5j):
        try:
            return _track(base, t, bend)
        except (ArithmeticError, np.linalg.LinAlgError) as error:
            failure = error
    raise ArithmeticError(f"graph continuation failed at base {base!r}") from failure


def _base_points(s):
    z = s*s
    first = (3*(z*z+22*z+96*s+153), -108*(z*z+8*z*s+30*z+88*s+81))
    second = (3*(z+3)*(z+19), 108*(z*z+22*z-7))
    return (first, first, second, second, None)


def _scale(point):
    x, y = point
    # Paper B's w-side isomorphism followed by the change to the minimal model.
    c = -21/11
    return x*(c**-2/576)+192/576, y*(c**-3/13824)


def _edge_stars(base, graph, gradient, s, omega, inverse_frame=None):
    a, b = base
    c, d, e, f = graph
    dc, dd, de, df = gradient
    first = (1, 0, _Differential(a, np.array([1, 0])), _Differential(c, dc), _Differential(e, de))
    second = (0, 1, _Differential(b, np.array([0, 1])), _Differential(d, dd), _Differential(f, df))
    field = _CHART["K"]
    marking = field.convert(27 if s.imag < 0 else -27) / field.unit
    t = field.convert(6)/(marking-field.one)
    points, jacobians = [], []
    for index, (permutation, origin) in enumerate(zip(_CHART["PERMUTATIONS"], _base_points(s), strict=True)):
        if inverse_frame is not None:
            permutation = inverse_frame[list(permutation)]
        x, y = _CHART["elliptic_edge"]((first, second), t, marking, permutation, f"edge {index}")
        x, y = _scale((x, y))
        jacobians.append(x.partials/(2*y.value*omega))
        x, y = x.value, y.value
        if origin is not None:
            origin_x, origin_y = _scale(origin)
            slope = (y+origin_y)/(x-origin_x)
            translated_x = slope*slope+1-x-origin_x
            x, y = translated_x, slope*(x-translated_x)-y
        points.append((x, y))
    return np.array(points), np.array(jacobians)


def sample_surface(s, rng, omega=1, *, continuation=False):
    """Draw one line and return (based w-star xy, dz/d(A,B), (A,B)).

    Draw three independent standard complex Gaussians and divide their first
    two coordinates by the third. The ratio has Fubini–Study probability law.
    Choose one of the 16 enumerated sheets uniformly. A numerical chart failure
    is reported for the original draw and must never silently change the law.
    """
    s, base, graph, gradient = _draw_graph(s, rng, continuation)
    points, jacobians = _edge_stars(base, graph, gradient, s, omega)
    return points, jacobians, base


def _draw_graph(s, rng, continuation):
    s = complex(s)
    if not np.isclose(s*s, W_MARKING*W_MARKING, rtol=1e-13, atol=0):
        raise ValueError("expected one of the two conjugate w markings")
    coefficients = rng.standard_normal(3) + 1j*rng.standard_normal(3)
    base = coefficients[:2] / coefficients[2]
    roots, gradients = graph_lines(base, s, continuation=continuation)
    sheet = rng.integers(len(roots))
    return s, base, roots[sheet], gradients[sheet]


def _frame_densities(base, graph, gradient):
    """Return the Fubini–Study densities in this chart, before dividing by 16."""
    a, b = base
    c, d, e, f = graph
    dc, dd, de, df = gradient
    rows = np.array([[1, 0, a, c, e], [0, 1, b, d, f]])
    partials = np.array([
        [[0, 0], [0, 0], [1, 0], dc, de],
        [[0, 0], [0, 0], [0, 1], dd, df],
    ])
    columns = _FRAME_PROJECTIONS @ rows.T
    differentials = np.einsum("fij,ljk->fkil", _FRAME_PROJECTIONS, partials)
    left, right = columns[..., 0], columns[..., 1]
    normal = np.cross(left, right)
    tangent = (
        np.cross(differentials[..., 0], right[:, None])
        + np.cross(left[:, None], differentials[..., 1])
    )
    normal_squared = np.sum(np.abs(normal)**2, axis=1)
    if np.any(normal_squared == 0):
        raise ArithmeticError("a translated projection is undefined at the sampled line")
    triple = np.sum(normal * np.cross(tangent[:, 0], tangent[:, 1]), axis=1)
    return (2/np.pi**2)*np.abs(triple)**2/normal_squared**3


def sample_surface_mixture(s, rng, omega=1, *, continuation=False):
    """Return (global based w-star xy, dz/d(A,B), (A,B), mixture density).

    Sample one of the 60 translated graph projections uniformly. The
    derivatives and density both use the sampled frame's coordinates (A,B).
    Density is measured against dRe(A) dIm(A) dRe(B) dIm(B) on this sheet.
    """
    s, base, graph, gradient = _draw_graph(s, rng, continuation)
    inverse_frame = _FRAME_INVERSES[rng.integers(len(_FRAMES))]
    points, jacobians = _edge_stars(base, graph, gradient, s, omega, inverse_frame)
    density = np.mean(_frame_densities(base, graph, gradient))/16
    if not np.isfinite(density) or density <= 0:
        raise ArithmeticError("mixture density is nonpositive or nonfinite")
    return points, jacobians, base, density
