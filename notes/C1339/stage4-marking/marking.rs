use ergodis::matrix::Matrix;

type Point = Option<[i64; 2]>;
type Line = [[i64; 6]; 2];

// Images of the six labels under g, used to pull a line back by g.
const EDGE_PERMUTATIONS: [[usize; 6]; 5] = [
    [4, 3, 2, 1, 0, 5],
    [2, 4, 0, 3, 1, 5],
    [1, 3, 0, 4, 2, 5],
    [2, 0, 4, 1, 3, 5],
    [0, 1, 2, 3, 4, 5],
];
const GAMMA: [usize; 6] = [0, 1, 4, 5, 3, 2];
const GAMMA_INVERSE: [usize; 6] = [0, 1, 5, 4, 2, 3];

struct Field<const P: u8>;

impl<const P: u8> Field<P> {
    fn reduce(value: i64) -> i64 {
        value.rem_euclid(i64::from(P))
    }

    fn div(value: i64, denominator: i64) -> i64 {
        let denominator = Self::reduce(denominator);
        let inverse = (1..i64::from(P))
            .find(|&candidate| Self::reduce(candidate * denominator) == 1)
            .expect("nonzero denominator");
        Self::reduce(Self::reduce(value) * inverse)
    }

    fn basis(rows: usize, columns: usize, data: impl IntoIterator<Item = i64>) -> Matrix {
        Matrix::new::<P>(
            rows,
            columns,
            data.into_iter()
                .map(|entry| Self::reduce(entry) as u8)
                .collect::<Vec<_>>(),
        )
        .unwrap()
        .canonical_row_basis::<P>()
        .unwrap()
    }

    fn cubic(t: i64, [a, b, x, y, w]: [i64; 5]) -> i64 {
        Self::reduce(
            t * (a.pow(3) + a * a * b - 2 * a * b * b - b.pow(3)) - 3 * a * b * (a + b)
                + (3 * a - t * b) * x * x
                + (t * a + (t + 3) * b) * y * y
                + 2 * t * x * y * w
                - ((t + 3) * a + 3 * b) * w * w,
        )
    }

    fn smooth(marking: &Marking) -> usize {
        let t = marking.t;
        let terms = [
            ([3, 0, 0, 0, 0], t),
            ([2, 1, 0, 0, 0], t - 3),
            ([1, 2, 0, 0, 0], -2 * t - 3),
            ([0, 3, 0, 0, 0], -t),
            ([1, 0, 2, 0, 0], 3),
            ([0, 1, 2, 0, 0], -t),
            ([1, 0, 0, 2, 0], t),
            ([0, 1, 0, 2, 0], t + 3),
            ([0, 0, 1, 1, 1], 2 * t),
            ([1, 0, 0, 0, 2], -t - 3),
            ([0, 1, 0, 0, 2], -3),
        ];
        let columns = monomials(6);
        let multipliers = monomials(4);
        let rows = 5 * multipliers.len();
        let mut matrix = vec![0; rows * columns.len()];
        for i in 0..5 {
            for (j, multiplier) in multipliers.iter().enumerate() {
                for (powers, coefficient) in terms {
                    if powers[i] != 0 {
                        let mut product = std::array::from_fn(|k| powers[k] + multiplier[k]);
                        product[i] -= 1;
                        let column = columns.binary_search(&product).unwrap();
                        matrix[(i * multipliers.len() + j) * columns.len() + column] +=
                            i64::from(powers[i]) * coefficient;
                    }
                }
            }
        }
        let rank = Self::basis(rows, columns.len(), matrix).rows();
        assert_eq!(rank, columns.len());
        rank
    }

    fn marking(s: i64) -> Marking {
        let t = Self::div(6, s - 1);
        let z = Self::reduce(s * s);
        assert_ne!(Self::reduce(z * (z + 27) * (z - 5)), 0);
        let elliptic_a = Self::reduce(-27 * (z - 5).pow(2) * (z + 3) * (z + 27));
        let elliptic_b = Self::reduce(54 * (z - 5).pow(3) * (z + 27) * (z * z + 18 * z - 27));
        let k = Self::div(18 * (z + 3), s - 1);
        let m = Self::reduce(t * t + 3 * t + 9);
        // The leading coefficients of the residual cubic follow from its
        // values at v = 0, 1, 2, 3 using exact native interpolation.
        let data = (0_i64..4).flat_map(|v| {
            let a = Self::div(-3 * v - t - 3, m);
            let b = Self::div((t + 3) * v + t, m);
            let polynomial = Self::cubic(t, [a, b, 0, 0, 0]);
            let f = -polynomial - Self::div((3 * a - t * b) * v, t * t);
            [1, v, v * v, v.pow(3), f]
        });
        let interpolation = Self::basis(4, 5, data);
        assert_eq!(interpolation.rows(), 4);
        let beta = i64::from(interpolation.as_slice()[14]);
        let alpha = i64::from(interpolation.as_slice()[19]);
        let ax = Self::reduce(k * k * alpha);
        let bx = Self::div(k * k * beta, 3);
        let ay = Self::reduce(k.pow(3) * alpha);
        assert_ne!(ax * ay, 0);
        let base_a = Some([
            Self::reduce(3 * (s.pow(4) + 22 * s * s + 96 * s + 153)),
            Self::reduce(-108 * (s.pow(4) + 8 * s.pow(3) + 30 * s * s + 88 * s + 81)),
        ]);
        let base_b = Some([
            Self::reduce(3 * (s * s + 3) * (s * s + 19)),
            Self::reduce(108 * (s.pow(4) + 22 * s * s - 7)),
        ]);
        let marking = Marking {
            t,
            elliptic_a,
            elliptic_b,
            ax,
            bx,
            ay,
            base_a,
            base_b,
        };
        Self::on_curve(&marking, base_a);
        Self::on_curve(&marking, base_b);
        marking
    }

    fn on_curve(marking: &Marking, point: Point) {
        if let Some([x, y]) = point {
            assert_eq!(
                Self::reduce(y * y - x.pow(3) - marking.elliptic_a * x - marking.elliptic_b),
                0
            );
        }
    }

    fn neg(point: Point) -> Point {
        point.map(|[x, y]| [x, Self::reduce(-y)])
    }

    fn add(marking: &Marking, lhs: Point, rhs: Point) -> Point {
        let (Some([x, y]), Some([xx, yy])) = (lhs, rhs) else {
            return lhs.or(rhs);
        };
        if x == xx && Self::reduce(y + yy) == 0 {
            return None;
        }
        let slope = if x == xx {
            Self::div(3 * x * x + marking.elliptic_a, 2 * y)
        } else {
            Self::div(yy - y, xx - x)
        };
        let out_x = Self::reduce(slope * slope - x - xx);
        let out = Some([out_x, Self::reduce(slope * (x - out_x) - y)]);
        Self::on_curve(marking, out);
        out
    }

    fn to_coordinates([a, b, x, y, w]: [i64; 5]) -> [i64; 6] {
        [a + x, a - x, b + y, b - y, -a - b + w, -a - b - w].map(Self::reduce)
    }

    fn from_coordinates([x0, x1, x2, x3, x4, x5]: [i64; 6]) -> [i64; 5] {
        [x0 + x1, x2 + x3, x0 - x1, x2 - x3, x4 - x5].map(|value| Self::div(value, 2))
    }

    fn permute(line: Line, permutation: [usize; 6]) -> Line {
        line.map(|row| {
            let mut out = [0; 6];
            for (source, destination) in permutation.into_iter().enumerate() {
                out[destination] = row[source];
            }
            out
        })
    }

    fn line_on_cubic(marking: &Marking, line: Line) {
        assert_eq!(Self::basis(2, 6, line.into_iter().flatten()).rows(), 2);
        let [left, right] = line.map(Self::from_coordinates);
        for n in 0..3 {
            assert_eq!(
                Self::cubic(marking.t, std::array::from_fn(|j| left[j] + n * right[j])),
                0
            );
        }
        assert_eq!(Self::cubic(marking.t, right), 0);
    }

    fn edge(marking: &Marking, line: Line) -> Option<Point> {
        let t = marking.t;
        let rows = line.map(|row| {
            let [a, b, x, y, w] = Self::from_coordinates(row);
            [t * a + (t + 3) * b, -(t + 3) * a - 3 * b, t * x, y, w]
        });
        if Self::reduce(rows[0][0] * rows[1][1] - rows[0][1] * rows[1][0]) == 0 {
            return None;
        }
        let solution = Self::basis(2, 5, rows.into_iter().flatten());
        let entries = solution.as_slice();
        assert_eq!(
            [entries[0], entries[1], entries[5], entries[6]],
            [1, 0, 0, 1]
        );
        let [mu, xi, rho, nu, psi, sigma] = [
            entries[2], entries[3], entries[4], entries[7], entries[8], entries[9],
        ]
        .map(i64::from);
        let discriminant = Self::reduce(1 - 4 * mu * nu);
        if mu == 0 || discriminant == 0 {
            return None;
        }
        let v_sum = Self::div(1 - 2 * mu * nu, mu * mu);
        let v_product = Self::div(nu * nu, mu * mu);
        let m = Self::reduce(rho + mu * psi + xi * (Self::div(1, mu) - nu));
        let n = Self::reduce(sigma + nu * psi - Self::div(xi * nu * nu, mu));
        if Self::reduce(n * n + m * n * v_sum + m * m * v_product) == 0 {
            return None;
        }
        let slope = Self::div(marking.ay * m, marking.ax);
        let x = Self::reduce(slope * slope - marking.ax * v_sum - 2 * marking.bx);
        let y = Self::reduce(slope * (marking.bx - x) - marking.ay * n);
        let out = Some([x, y]);
        Self::on_curve(marking, out);
        // When the two conic points split, evaluate each endpoint directly
        // and check their group sum against the chord computation.
        if let Some(root) =
            (0..i64::from(P)).find(|&value| Self::reduce(value * value) == discriminant)
        {
            let points = [root, -root].map(|sign| {
                let v = Self::div(1 - 2 * mu * nu + sign, 2 * mu * mu);
                let u = Self::reduce(mu * v + nu);
                assert_eq!(Self::reduce(u * u), v);
                let r = Self::reduce(rho * v + sigma + u * (xi * v + psi));
                let point = Some([
                    Self::reduce(marking.ax * v + marking.bx),
                    Self::reduce(marking.ay * r),
                ]);
                Self::on_curve(marking, point);
                point
            });
            assert_eq!(Self::add(marking, points[0], points[1]), out);
        }
        Some(out)
    }

    fn star(marking: &Marking, line: Line) -> Option<[Point; 5]> {
        let mut star = [None; 5];
        for (i, permutation) in EDGE_PERMUTATIONS.into_iter().enumerate() {
            star[i] = Self::edge(
                marking,
                line.map(|row| permutation.map(|source| row[source])),
            )?;
        }
        Some(star)
    }

    fn based(marking: &Marking, raw: [Point; 5]) -> [Point; 6] {
        let bases = [
            marking.base_a,
            marking.base_a,
            marking.base_b,
            marking.base_b,
            None,
        ];
        let mut out = [None; 6];
        for (i, (point, base)) in raw.into_iter().zip(bases).enumerate() {
            out[i] = Self::add(marking, point, Self::neg(base));
        }
        out
    }

    fn find_line(plus: &Marking, minus: &Marking) -> (Line, [Point; 5], [Point; 5]) {
        let p = i64::from(P);
        let points = |a, b, x| {
            let mut result = Vec::new();
            for y in 0..p {
                for w in 0..p {
                    let point = [a, b, x, y, w];
                    if Self::cubic(plus.t, point) == 0 {
                        result.push(point);
                    }
                }
            }
            result
        };
        for a_slope in 0..p {
            let left = points(1, 0, a_slope);
            for b_slope in 0..p {
                let right = points(0, 1, b_slope);
                for &l in &left {
                    for &r in &right {
                        if [1, 2].into_iter().any(|n| {
                            Self::cubic(plus.t, std::array::from_fn(|j| l[j] + n * r[j])) != 0
                        }) {
                            continue;
                        }
                        let line = [Self::to_coordinates(l), Self::to_coordinates(r)];
                        let Some(raw_plus) = Self::star(plus, line) else {
                            continue;
                        };
                        let gamma_line = Self::permute(line, GAMMA);
                        let Some(raw_minus) = Self::star(minus, gamma_line) else {
                            continue;
                        };
                        let based_minus = Self::based(minus, raw_minus);
                        if based_minus.iter().any(|&point| point != Self::neg(point)) {
                            return (line, raw_plus, raw_minus);
                        }
                    }
                }
            }
        }
        panic!("no sign-discriminating witness for p={P}");
    }

    fn run() {
        let p = i64::from(P);
        let s = (1..p)
            .find(|&value| Self::reduce(value * value + 11) == 0)
            .unwrap();
        for (label, s) in [("z", s), ("w", Self::div(27, s))] {
            let plus = Self::marking(s);
            let minus = Self::marking(Self::reduce(-s));
            let rank_plus = Self::smooth(&plus);
            let rank_minus = Self::smooth(&minus);
            assert_eq!(plus.elliptic_a, minus.elliptic_a);
            assert_eq!(plus.elliptic_b, minus.elliptic_b);
            let (line, raw_plus, raw_minus) = Self::find_line(&plus, &minus);
            let gamma_line = Self::permute(line, GAMMA);
            Self::line_on_cubic(&plus, line);
            Self::line_on_cubic(&minus, gamma_line);
            let mut raw_plus_with_zero = [None; 6];
            raw_plus_with_zero[..5].copy_from_slice(&raw_plus);
            let raw_transported = GAMMA_INVERSE.map(|i| {
                Self::add(
                    &plus,
                    raw_plus_with_zero[i],
                    Self::neg(raw_plus_with_zero[GAMMA_INVERSE[5]]),
                )
            });
            assert_eq!(&raw_minus, &raw_transported.map(Self::neg)[..5]);
            let based_plus = Self::based(&plus, raw_plus);
            let based_minus = Self::based(&minus, raw_minus);
            let transported = GAMMA_INVERSE.map(|i| {
                Self::add(
                    &plus,
                    based_plus[i],
                    Self::neg(based_plus[GAMMA_INVERSE[5]]),
                )
            });
            assert_ne!(based_minus, transported);
            assert_eq!(based_minus, transported.map(Self::neg));
            println!(
                "p={P} source={label} s={s} t=({}, {}) gradient_ranks=({rank_plus}, {rank_minus})",
                plus.t, minus.t
            );
            println!("line={line:?} gamma_line={gamma_line:?}");
            println!("raw={raw_plus:?} gamma_raw={raw_minus:?}");
            println!(
                "based={:?} gamma_based={:?}",
                &based_plus[..5],
                &based_minus[..5]
            );
        }
    }
}

struct Marking {
    t: i64,
    elliptic_a: i64,
    elliptic_b: i64,
    ax: i64,
    bx: i64,
    ay: i64,
    base_a: Point,
    base_b: Point,
}

fn monomials(degree: u8) -> Vec<[u8; 5]> {
    let mut result = Vec::new();
    for a in 0..=degree {
        for b in 0..=degree - a {
            for c in 0..=degree - a - b {
                for d in 0..=degree - a - b - c {
                    result.push([a, b, c, d, degree - a - b - c - d]);
                }
            }
        }
    }
    result
}

fn main() {
    Field::<23>::run();
    Field::<47>::run();
    Field::<53>::run();
}
