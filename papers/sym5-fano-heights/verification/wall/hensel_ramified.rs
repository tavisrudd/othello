//! Replay the nodal multiplicity witnesses over Q_11(u), where u^4 = -11.
use ergodis::matrix::Matrix;
use std::alloc::{GlobalAlloc, Layout, System};
use std::ops::{Add, Div, Mul, Neg, Sub};
use std::sync::atomic::{AtomicUsize, Ordering};

mod segre_offsets;

struct CountingAllocator;

static ALLOCATIONS: AtomicUsize = AtomicUsize::new(0);
#[global_allocator]
static ALLOCATOR: CountingAllocator = CountingAllocator;

// SAFETY: allocation and deallocation forward unchanged arguments to System.
unsafe impl GlobalAlloc for CountingAllocator {
    unsafe fn alloc(&self, layout: Layout) -> *mut u8 {
        ALLOCATIONS.fetch_add(1, Ordering::Relaxed);
        unsafe { System.alloc(layout) }
    }

    unsafe fn dealloc(&self, pointer: *mut u8, layout: Layout) {
        unsafe { System.dealloc(pointer, layout) }
    }
}

const P: i128 = 11;
const DIGITS: u32 = 8;
const MODULUS: i128 = P.pow(DIGITS);
const LIMIT: i32 = 4 * DIGITS as i32;

#[derive(Clone, Copy, Debug)]
struct Ball {
    coefficients: [i128; 4],
    order: i32,
    precision: i32,
}

fn inverse(a: i128) -> i128 {
    let (mut r, mut next_r) = (MODULUS, a.rem_euclid(MODULUS));
    let (mut x, mut next_x) = (0, 1);
    while next_r != 0 {
        let q = r / next_r;
        (r, next_r) = (next_r, r - q * next_r);
        (x, next_x) = (next_x, x - q * next_x);
    }
    assert_eq!(r, 1);
    x.rem_euclid(MODULUS)
}

fn product(a: [i128; 4], b: [i128; 4]) -> [i128; 4] {
    let mut output = [0; 4];
    for i in 0..4 {
        for j in 0..4 {
            let k = i + j;
            output[k % 4] += if k >= 4 {
                -P * a[i] * b[j]
            } else {
                a[i] * b[j]
            };
        }
    }
    output.map(|value| value.rem_euclid(MODULUS))
}

impl Ball {
    fn new(mut coefficients: [i128; 4], mut order: i32, mut precision: i32) -> Self {
        precision = precision.min(order + LIMIT);
        coefficients = coefficients.map(|v| v.rem_euclid(MODULUS));
        if coefficients == [0; 4] {
            return Self {
                coefficients,
                order: precision,
                precision,
            };
        }
        while order < precision && coefficients[0] % P == 0 {
            let [a, b, c, d] = coefficients;
            coefficients = [b, c, d, -a / P];
            order += 1;
        }
        if order >= precision {
            return Self {
                coefficients: [0; 4],
                order: precision,
                precision,
            };
        }
        let digits = precision - order;
        for (k, coefficient) in coefficients.iter_mut().enumerate() {
            let keep = (digits - k as i32 + 3).max(0) as u32 / 4;
            *coefficient = coefficient.rem_euclid(P.pow(keep));
        }
        Self {
            coefficients,
            order,
            precision,
        }
    }

    fn integer(value: i128) -> Self {
        Self::monomial(value, 0)
    }

    fn monomial(value: i128, order: i32) -> Self {
        Self::new([value, 0, 0, 0], order, order + LIMIT)
    }

    fn units_at(self, order: i32) -> [i128; 4] {
        let shift = (self.order - order) as u32;
        if shift >= LIMIT as u32 {
            return [0; 4];
        }
        let mut shifted = [0; 4];
        for (k, coefficient) in self.coefficients.into_iter().enumerate() {
            let power = shift + k as u32;
            shifted[power as usize % 4] = coefficient * (-P).pow(power / 4) % MODULUS;
        }
        shifted
    }

    fn coefficient(self, order: i32) -> i128 {
        assert!(self.precision > order && self.order >= order);
        if self.order == order {
            self.coefficients[0] % P
        } else {
            0
        }
    }

    fn square(self) -> Self {
        self * self
    }

    fn reciprocal(self) -> Option<Self> {
        if self.order == self.precision {
            return None;
        }
        let mut inverse_coefficients = [inverse(self.coefficients[0]), 0, 0, 0];
        for _ in 0..5 {
            let [a, b, c, d] = product(self.coefficients, inverse_coefficients);
            inverse_coefficients = product(inverse_coefficients, [2 - a, -b, -c, -d]);
        }
        Some(Self::new(
            inverse_coefficients,
            -self.order,
            self.precision - 2 * self.order,
        ))
    }
}

impl Add for Ball {
    type Output = Self;
    fn add(self, rhs: Self) -> Self {
        let order = self.order.min(rhs.order);
        let a = self.units_at(order);
        let b = rhs.units_at(order);
        Self::new(
            std::array::from_fn(|j| a[j] + b[j]),
            order,
            self.precision.min(rhs.precision),
        )
    }
}

impl Neg for Ball {
    type Output = Self;
    fn neg(self) -> Self {
        Self::new(self.coefficients.map(|v| -v), self.order, self.precision)
    }
}

impl Sub for Ball {
    type Output = Self;
    fn sub(self, rhs: Self) -> Self {
        self + -rhs
    }
}

impl Mul for Ball {
    type Output = Self;
    fn mul(self, rhs: Self) -> Self {
        Self::new(
            product(self.coefficients, rhs.coefficients),
            self.order + rhs.order,
            (self.precision + rhs.order).min(rhs.precision + self.order),
        )
    }
}

impl Div for Ball {
    type Output = Self;
    fn div(self, rhs: Self) -> Self {
        self * rhs.reciprocal().expect("divisor known to be nonzero")
    }
}

fn cubic(t: Ball, [a, b, x, y, w]: [Ball; 5]) -> Ball {
    let three = Ball::integer(3);
    let two = Ball::integer(2);
    t * (a.square() * a + a.square() * b - two * a * b.square() - b.square() * b)
        - three * a * b * (a + b)
        + (three * a - t * b) * x.square()
        + (t * a + (t + three) * b) * y.square()
        + two * t * x * y * w
        - ((t + three) * a + three * b) * w.square()
}

fn graph([a, b, c, d, e, f]: [Ball; 6]) -> [[Ball; 5]; 2] {
    let zero = Ball::integer(0);
    let one = Ball::integer(1);
    [[one, zero, a, c, e], [zero, one, b, d, f]]
}

fn equations(t: Ball, line: [Ball; 6]) -> [Ball; 4] {
    equations_on_rows(t, graph(line))
}

fn equations_on_rows(t: Ball, [left, right]: [[Ball; 5]; 2]) -> [Ball; 4] {
    let f0 = cubic(t, left);
    let f1 = cubic(t, std::array::from_fn(|i| left[i] + right[i]));
    let fneg = cubic(t, std::array::from_fn(|i| left[i] - right[i]));
    let f3 = cubic(t, right);
    let half = Ball::integer((MODULUS + 1) / 2);
    [f0, (f1 - fneg) * half - f3, (f1 + fneg) * half - f0, f3]
}

fn jacobian(equations: impl Fn([Ball; 6]) -> [Ball; 4], residue: [i128; 6]) -> [[u8; 6]; 4] {
    let line = residue.map(Ball::integer);
    let equations_before = equations(line);
    let columns: [[u8; 4]; 6] = std::array::from_fn(|column| {
        let mut shifted = line;
        shifted[column] = shifted[column] + Ball::monomial(1, 1);
        let after = equations(shifted);
        std::array::from_fn(|row| (after[row] - equations_before[row]).coefficient(1) as u8)
    });
    std::array::from_fn(|r| std::array::from_fn(|c| columns[c][r]))
}

fn lift(
    equations: &impl Fn([Ball; 6]) -> [Ball; 4],
    residue: [i128; 6],
    expected_columns: Option<[usize; 4]>,
    free_s_digits: [i128; 2],
) -> Option<[Ball; 6]> {
    let jac = jacobian(equations, residue);
    let basis = Matrix::new::<11>(4, 6, jac.into_iter().flatten().collect::<Vec<_>>())
        .unwrap()
        .canonical_row_basis::<11>()
        .unwrap();
    if basis.rows() != 4 {
        return None;
    }
    let columns: [usize; 4] = std::array::from_fn(|r| {
        basis.as_slice()[6 * r..6 * (r + 1)]
            .iter()
            .position(|&v| v != 0)
            .unwrap()
    });
    if let Some(expected_columns) = expected_columns {
        assert_eq!(columns, expected_columns);
    }
    let mut line = residue.map(Ball::integer);
    // Fix the free coordinates as the supplied integers plus s times their digits.
    for (j, digit) in (0..6).filter(|j| !columns.contains(j)).zip(free_s_digits) {
        line[j] = line[j] + Ball::monomial(digit, 2);
    }
    let augmented: [u8; 32] = std::array::from_fn(|index| {
        let (row, column) = (index / 8, index % 8);
        if column < 4 {
            jac[row][columns[column]]
        } else {
            u8::from(row == column - 4)
        }
    });
    let reduced = Matrix::new::<11>(4, 8, Vec::from(augmented))
        .unwrap()
        .canonical_row_basis::<11>()
        .unwrap();
    let inverse: [[i128; 4]; 4] = std::array::from_fn(|row| {
        let entries = &reduced.as_slice()[8 * row..8 * (row + 1)];
        assert_eq!(
            entries[..4],
            std::array::from_fn::<_, 4, _>(|column| u8::from(column == row))
        );
        std::array::from_fn(|column| i128::from(entries[column + 4]))
    });

    let solved_precision = LIMIT - 3;
    let allocations_before = ALLOCATIONS.load(Ordering::Relaxed);
    for order in 1..solved_precision {
        let error = equations(line).map(|value| value.coefficient(order));
        for (row, column) in inverse.into_iter().zip(columns) {
            let residual: i128 = row.into_iter().zip(error).map(|(a, b)| a * b).sum();
            let digit = (-residual).rem_euclid(P);
            line[column] = line[column] + Ball::monomial(digit, order);
        }
    }
    assert_eq!(ALLOCATIONS.load(Ordering::Relaxed), allocations_before);
    assert!(
        equations(line)
            .iter()
            .all(|value| value.order >= solved_precision)
    );
    // The invertible Jacobian places the exact root in this ball.
    Some(line.map(|value| {
        assert!(value.precision >= solved_precision);
        Ball::new(value.coefficients, value.order, solved_precision)
    }))
}

const PERMUTATIONS: [[usize; 6]; 5] = [
    [4, 3, 2, 1, 0, 5],
    [2, 4, 0, 3, 1, 5],
    [1, 3, 0, 4, 2, 5],
    [2, 0, 4, 1, 3, 5],
    [0, 1, 2, 3, 4, 5],
];

fn incidence([a, b, x, y, w]: [Ball; 5], t: Ball, p: [usize; 6]) -> [Ball; 5] {
    let row = [a + x, a - x, b + y, b - y, -a - b + w, -a - b - w];
    let [u0, u1, u2, u3, u4, u5] = p.map(|i| row[i]);
    let half = Ball::integer(2).reciprocal().unwrap();
    let [a, b, x, y, w] = [u0 + u1, u2 + u3, u0 - u1, u2 - u3, u4 - u5].map(|v| half * v);
    let three = Ball::integer(3);
    [
        t * a + (t + three) * b,
        -(t + three) * a - three * b,
        t * x,
        y,
        w,
    ]
}

type Point = [Ball; 2];

fn edge(
    rows: [[Ball; 5]; 2],
    marking: Ball,
    t: Ball,
    p: [usize; 6],
    reciprocal: bool,
) -> Option<Point> {
    let [[v, w, q, y, h], [vv, ww, qq, yy, hh]] = rows.map(|row| incidence(row, t, p));
    let det_inv = (v * ww - vv * w).reciprocal()?;
    let select = |x, xx| [(x * ww - xx * w) * det_inv, (v * xx - vv * x) * det_inv];
    let [a, b] = select(q, qq);
    let [c, d] = select(y, yy);
    let [e, f] = select(h, hh);
    let a_inv = a.reciprocal()?;
    let i = Ball::integer;
    let trace = (i(1) - i(2) * a * b) * a_inv.square();
    let norm = b.square() * a_inv.square();
    let m = e + a * d + c * (a_inv - b);
    let n = f + b * d - c * b.square() * a_inv;
    (i(1) - i(4) * a * b).reciprocal()?;
    (m.square() * norm + m * n * trace + n.square()).reciprocal()?;
    let size = t.square() + i(3) * t + i(9);
    let factor = t.square() - i(3) * t - i(9);
    let size_cube = size.square() * size;
    let alpha = t * (t + i(6)) * factor / size_cube;
    let beta = factor
        * (i(2) * t.square().square()
            - i(6) * t.square() * t
            - i(54) * t.square()
            - i(54) * t
            - i(81))
        / (t.square() * size_cube);
    let scale = i(18) * (marking.square() + i(3)) / (marking - i(1));
    // Normalize the reciprocal root curve before computing the chord.
    let scale = if reciprocal {
        scale * i(11) / i(-21)
    } else {
        scale
    };
    let x_mul = alpha * scale.square();
    let x_shift = beta * scale.square() / i(3);
    let y_mul = alpha * scale.square() * scale;
    let slope = m * scale;
    let x = slope.square() - i(2) * x_shift - trace * x_mul;
    let y = slope * (x_shift - x) - n * y_mul;
    let (x, y) = if reciprocal {
        (x, y)
    } else {
        let z = marking.square();
        let d = z - i(5);
        let root_x = i(3) * d * (z + i(27));
        let linear = i(-27) * d.square() * (z + i(3)) * (z + i(27));
        let constant = i(54) * d.square() * d * (z + i(27)) * (z.square() + i(18) * z - i(27));
        let v = i(2) * (i(3) * root_x.square() + linear);
        let u = i(4) * (root_x.square() * root_x + linear * root_x + constant);
        let inv = (x - root_x).reciprocal()?;
        (
            x + inv * v + inv.square() * u,
            y * (i(1) - inv.square() * v - i(2) * inv.square() * inv * u),
        )
    };
    Some([(x + i(192)) / i(576), y / i(13824)])
}

fn add([x, y]: Point, [xx, yy]: Point) -> Option<Point> {
    let slope = (yy - y) * (xx - x).reciprocal()?;
    let z = slope.square() + Ball::integer(1) - x - xx;
    Some([z, slope * (x - z) - y])
}

fn based(mut point: Point, j: usize, reciprocal: bool) -> Option<Point> {
    let i = Ball::integer;
    let s = Ball::monomial(1, 2);
    // The first four base values come from evaluating the raw edge formulas
    // at the marked base line and applying the two transports to E. The
    // fifth raw chart is exceptional there and has base value O by the
    // cited marked-map convention. Subtracting O leaves that point intact.
    let base = match (reciprocal, j) {
        (_, 4) => return Some(point),
        (true, 0 | 1) => [(i(465) - i(33) * s) / i(98), (i(957) + i(418) * s) / i(343)],
        (true, _) => [i(2032) / i(441), i(-30437) / i(9261)],
        (false, 0 | 1) => [(i(281) - i(7) * s) / i(50), (i(-123) + i(56) * s) / i(125)],
        (false, _) => [i(0), i(-17)],
    };
    point = add(point, [base[0], -base[1]])?;
    Some(point)
}

fn evaluate(rows: [[Ball; 5]; 2], marking: Ball, t: Ball, reciprocal: bool) -> Option<[Point; 5]> {
    let mut points = [[Ball::integer(0); 2]; 5];
    for (j, p) in PERMUTATIONS.into_iter().enumerate() {
        let point = based(edge(rows, marking, t, p, reciprocal)?, j, reciprocal)?;
        let [x, y] = point;
        let i = Ball::integer;
        let residual = y.square() - x.square() * x + x.square() + i(77) * x - i(289);
        assert_eq!(residual.order, residual.precision);
        points[j] = point;
    }
    Some(points)
}

fn check_witness(
    variables: [i128; 6],
    direction: [i128; 6],
    expected_orders: [i32; 5],
    expected_columns: [usize; 4],
    reciprocal: bool,
) -> [u8; 5] {
    let i = Ball::integer;
    let u = Ball::monomial(1, 1);
    let s = u.square();
    let marking = if reciprocal { i(27) / s } else { s };
    let t = i(6) / (marking - i(1));
    let initial_line = variables.map(i);
    assert!(equations(t, initial_line).iter().all(|f| f.order >= 2));

    // Row-reduce the special-fibre Jacobian while recording the row operations.
    let jac = jacobian(|line| equations(t, line), variables);
    let augmented = jac
        .into_iter()
        .enumerate()
        .flat_map(|(r, row)| row.into_iter().chain((0..4).map(move |c| u8::from(r == c))))
        .collect::<Vec<_>>();
    let basis = Matrix::new::<11>(4, 10, augmented)
        .unwrap()
        .canonical_row_basis::<11>()
        .unwrap();
    assert_eq!(basis.rows(), 4);
    let reduced: [[u8; 10]; 4] =
        std::array::from_fn(|r| basis.as_slice()[r * 10..(r + 1) * 10].try_into().unwrap());
    let rank = reduced
        .iter()
        .filter(|row| row[..6].iter().any(|&entry| entry != 0))
        .count();
    assert!(rank < 4);
    let row_change: [[Ball; 4]; 4] =
        reduced.map(|row| std::array::from_fn(|k| i(i128::from(row[6 + k]))));
    // The constant terms have order at least two. The last 4 - rank
    // rows also annihilate the linear part modulo u. The indicated
    // divisions therefore yield integral polynomials in the direction.
    let inverse_uniformizer = u.reciprocal().unwrap();
    let divisors = std::array::from_fn::<_, 4, _>(|row| {
        if row < rank {
            inverse_uniformizer
        } else {
            inverse_uniformizer.square()
        }
    });
    let blown = |direction: [Ball; 6]| {
        let line = std::array::from_fn(|j| initial_line[j] + u * direction[j]);
        let equations = equations(t, line);
        std::array::from_fn(|r| {
            let transformed = (0..4).fold(i(0), |sum, j| sum + row_change[r][j] * equations[j]);
            transformed * divisors[r]
        })
    };

    assert!(blown(direction.map(i)).iter().all(|f| f.order > 0));
    let blown_jacobian = jacobian(blown, direction);
    let lifted = lift(&blown, direction, Some(expected_columns), [0, 0])
        .expect("rank-four blow-up Jacobian");
    let line = std::array::from_fn(|j| initial_line[j] + u * lifted[j]);
    let points = evaluate(graph(line), marking, t, reciprocal).expect("nonzero chart divisors");
    let weights = points.map(|point| i(116) * point[0] - i(631));
    assert_eq!(weights.map(|weight| weight.order), expected_orders);
    let residues = weights.map(|weight| weight.coefficient(weight.order) as u8);
    println!(
        "marking={} residue={variables:?} direction={direction:?} rank={rank}",
        if reciprocal { "w" } else { "z" }
    );
    println!("blow-up Jacobian={blown_jacobian:?}");
    println!("W orders={expected_orders:?}, leading residues={residues:?}");
    residues
}

fn main() {
    if std::env::args().nth(1).as_deref() == Some("--segre-offsets") {
        segre_offsets::check();
        return;
    }
    let w_residues = check_witness(
        [0, 1, 1, 0, 0, 0],
        [8, 6, 3, 5, 1, 0],
        [4, 2, 4, 2, 4],
        [0, 1, 2, 3],
        true,
    );
    assert_eq!(w_residues, [7, 8, 7, 7, 8]);
    let midpoint_directions = [
        [10, 1, 4, 2, 1, 0],
        [7, 2, 10, 4, 1, 0],
        [9, 10, 10, 9, 3, 0],
    ];
    let midpoint_residues = std::array::from_fn(|j| {
        let columns = [[0, 1, 2, 3], [0, 1, 2, 3], [0, 1, 2, 4]][j];
        check_witness(
            [8, 3, 8, 3, 3, 0],
            midpoint_directions[j],
            [6; 5],
            columns,
            false,
        )
    });
    assert_eq!(
        midpoint_residues,
        [[1, 7, 7, 9, 9], [9, 7, 9, 7, 1], [7, 1, 9, 9, 7]]
    );

    // The midpoint points make P(0) divisible by u^6. For those rows the
    // constant column represents P(0)/u^6, while it vanishes in the w rows.
    // Apply the simultaneous involution (0 1)(2 3) fixing the two based stars.
    let mut rows = [[0; 6]; 8];
    for (j, [a, b, c, d, e]) in midpoint_residues.into_iter().enumerate() {
        rows[2 * j] = [1, a, b, c, d, e];
        rows[2 * j + 1] = [1, b, a, d, c, e];
    }
    rows[6] = [0, 0, w_residues[1], 0, w_residues[3], 0];
    rows[7] = [0, w_residues[1], 0, w_residues[3], 0, 0];
    let rank = Matrix::new::<11>(8, 6, rows.into_iter().flatten().collect::<Vec<_>>())
        .unwrap()
        .canonical_row_basis::<11>()
        .unwrap()
        .rows();
    assert_eq!(rank, 6);
    println!("constant and linear coefficient constraint rank={rank}");
}
