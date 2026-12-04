mod native {
    #![allow(dead_code)]

    include!("../stage4-marking/marking.rs");

    type Row = [i64; 5];
    type HyperplaneLine = [[i64; 4]; 2];
    type Star = [Point; 5];
    type EdgeTree = [(usize, [usize; 6]); 5];

    #[derive(Clone, Copy)]
    struct Dual<const P: u8>(i64, i64);

    impl<const P: u8> Dual<P> {
        fn value(value: i64) -> Self {
            Self(Field::<P>::reduce(value), 0)
        }

        fn new(value: i64, derivative: i64) -> Self {
            Self(Field::<P>::reduce(value), Field::<P>::reduce(derivative))
        }
    }

    impl<const P: u8> std::ops::Add for Dual<P> {
        type Output = Self;

        fn add(self, rhs: Self) -> Self {
            Self::new(self.0 + rhs.0, self.1 + rhs.1)
        }
    }

    impl<const P: u8> std::ops::Sub for Dual<P> {
        type Output = Self;

        fn sub(self, rhs: Self) -> Self {
            Self::new(self.0 - rhs.0, self.1 - rhs.1)
        }
    }

    impl<const P: u8> std::ops::Mul for Dual<P> {
        type Output = Self;

        fn mul(self, rhs: Self) -> Self {
            Self::new(self.0 * rhs.0, self.0 * rhs.1 + rhs.0 * self.1)
        }
    }

    impl<const P: u8> Dual<P> {
        fn divide(self, rhs: Self) -> Self {
            let value = Field::<P>::div(self.0, rhs.0);
            let derivative = Field::<P>::div(self.1 - value * rhs.1, rhs.0);
            Self(value, derivative)
        }
    }

    impl<const P: u8> Field<P> {
        fn restrict(row: [i64; 4], plane: Row) -> Row {
            let last = -row.into_iter().zip(plane).map(|(x, h)| x * h).sum::<i64>();
            [row[0], row[1], row[2], row[3], last].map(Self::reduce)
        }

        fn gradient(t: i64, [a, b, x, y, w]: Row) -> Row {
            [
                3 * t * a * a + 2 * (t - 3) * a * b + (-2 * t - 3) * b * b + 3 * x * x + t * y * y
                    - (t + 3) * w * w,
                (t - 3) * a * a + 2 * (-2 * t - 3) * a * b - 3 * t * b * b - t * x * x
                    + (t + 3) * y * y
                    - 3 * w * w,
                2 * (3 * a - t * b) * x + 2 * t * y * w,
                2 * (t * a + (t + 3) * b) * y + 2 * t * x * w,
                2 * t * x * y - 2 * ((t + 3) * a + 3 * b) * w,
            ]
            .map(Self::reduce)
        }

        fn section_rank(t: i64, plane: Row) -> usize {
            let monomials4 = |degree| -> Vec<[u8; 4]> {
                monomials(degree)
                    .into_iter()
                    .filter(|powers| powers[4] == 0)
                    .map(|powers| [powers[0], powers[1], powers[2], powers[3]])
                    .collect()
            };
            let gradient = |row| -> [i64; 4] {
                let g = Self::gradient(t, Self::restrict(row, plane));
                std::array::from_fn(|i| Self::reduce(g[i] - plane[i] * g[4]))
            };
            let unit = |i| std::array::from_fn(|j| i64::from(j == i));
            let diagonal = std::array::from_fn::<_, 4, _>(|i| gradient(unit(i)));
            let degree_two = monomials4(2);
            let terms: Vec<_> = degree_two
                .into_iter()
                .map(|powers| {
                    let first = powers.iter().position(|&exponent| exponent != 0).unwrap();
                    let coeff = if powers[first] == 2 {
                        diagonal[first]
                    } else {
                        let second = powers.iter().rposition(|&exponent| exponent != 0).unwrap();
                        let total = gradient(powers.map(i64::from));
                        std::array::from_fn(|i| total[i] - diagonal[first][i] - diagonal[second][i])
                    };
                    (powers, coeff)
                })
                .collect();
            let columns = monomials4(5);
            let multipliers = monomials4(3);
            let rows = 4 * multipliers.len();
            let mut matrix = vec![0; rows * columns.len()];
            for (j, multiplier) in multipliers.iter().enumerate() {
                for &(powers, coeff) in &terms {
                    let product = std::array::from_fn(|k| powers[k] + multiplier[k]);
                    let column = columns.binary_search(&product).unwrap();
                    for i in 0..4 {
                        matrix[(i * multipliers.len() + j) * columns.len() + column] = coeff[i];
                    }
                }
            }
            Self::basis(rows, columns.len(), matrix).rows()
        }

        fn echelon_rows(first: usize, other: usize, t: i64, plane: Row) -> Vec<[i64; 4]> {
            let p = i64::from(P);
            let free: Vec<_> = (first + 1..4).filter(|&j| j != other).collect();
            let mut rows = Vec::with_capacity(p.pow(free.len() as u32) as usize);
            for mut digits in 0..p.pow(free.len() as u32) {
                let mut row = [0; 4];
                row[first] = 1;
                for &column in &free {
                    row[column] = digits % p;
                    digits /= p;
                }
                if Self::cubic(t, Self::restrict(row, plane)) == 0 {
                    rows.push(row);
                }
            }
            rows
        }

        fn section_lines(t: i64, plane: Row) -> Vec<HyperplaneLine> {
            let mut lines = Vec::with_capacity(27);
            for i in 0..4 {
                for j in i + 1..4 {
                    let upper = Self::echelon_rows(i, j, t, plane);
                    let lower = Self::echelon_rows(j, i, t, plane);
                    for &u in &upper {
                        for &v in &lower {
                            if [1, -1].into_iter().all(|sign| {
                                let row = std::array::from_fn(|k| u[k] + sign * v[k]);
                                Self::cubic(t, Self::restrict(row, plane)) == 0
                            }) {
                                lines.push([u, v]);
                            }
                        }
                    }
                }
            }
            lines
        }

        fn projective_points(line: HyperplaneLine) -> Vec<[i64; 4]> {
            let [u, v] = line;
            let normalized = |row: [i64; 4]| {
                let first = row.into_iter().find(|&x| Self::reduce(x) != 0).unwrap();
                row.map(|x| Self::div(x, first))
            };
            std::iter::once(normalized(v))
                .chain(
                    (0..i64::from(P)).map(|a| normalized(std::array::from_fn(|i| u[i] + a * v[i]))),
                )
                .collect()
        }

        fn tangent(t: i64, rows: [Row; 2]) -> ([Row; 2], [[Row; 2]; 2]) {
            let basis = Self::basis(2, 5, rows.into_iter().flatten());
            let canonical: [Row; 2] = std::array::from_fn(|i| {
                std::array::from_fn(|j| i64::from(basis.as_slice()[5 * i + j]))
            });
            let pivots = canonical.map(|row| row.into_iter().position(|x| x != 0).unwrap());
            let free: Vec<_> = (0..5).filter(|j| !pivots.contains(j)).collect();
            let mut equations = Vec::with_capacity(24);
            for (a, b) in [(1, 0), (0, 1), (1, 1), (1, -1)] {
                let point = std::array::from_fn(|i| a * canonical[0][i] + b * canonical[1][i]);
                let gradient = Self::gradient(t, point);
                for coefficient in [a, b] {
                    equations.extend(
                        free.iter()
                            .map(|&j| Self::reduce(coefficient * gradient[j]) as u8),
                    );
                }
            }
            let kernel = Matrix::new::<P>(4, 6, equations)
                .unwrap()
                .null_space::<P>()
                .unwrap();
            assert_eq!(kernel.rows(), 2);
            let directions = std::array::from_fn(|i| {
                let mut out = [[0; 5]; 2];
                for (j, row) in out.iter_mut().enumerate() {
                    for (k, &column) in free.iter().enumerate() {
                        row[column] = i64::from(kernel.as_slice()[6 * i + 3 * j + k]);
                    }
                }
                out
            });
            (canonical, directions)
        }

        fn edge_differential(
            marking: &Marking,
            line: Line,
            direction: Line,
            permutation: [usize; 6],
        ) -> i64 {
            let d = Dual::<P>::value;
            let rows = std::array::from_fn::<_, 2, _>(|i| {
                let coordinates =
                    |basis: Line| Self::from_coordinates(permutation.map(|j| basis[i][j]));
                let point = coordinates(line);
                let velocity = coordinates(direction);
                let [a, b, x, y, w] =
                    std::array::from_fn(|j| Dual::<P>::new(point[j], velocity[j]));
                let t = d(marking.t);
                [
                    t * a + d(marking.t + 3) * b,
                    d(-marking.t - 3) * a - d(3) * b,
                    t * x,
                    y,
                    w,
                ]
            });
            let [[v0, j0, q0, y0, w0], [v1, j1, q1, y1, w1]] = rows;
            let det = v0 * j1 - v1 * j0;
            let solve = |f0: Dual<P>, f1: Dual<P>| {
                (
                    (f0 * j1 - f1 * j0).divide(det),
                    (v0 * f1 - v1 * f0).divide(det),
                )
            };
            let (mu, nu) = solve(q0, q1);
            let (xi, psi) = solve(y0, y1);
            let (rho, sigma) = solve(w0, w1);
            let v_sum = (d(1) - d(2) * mu * nu).divide(mu * mu);
            let m = rho + mu * psi + xi * (d(1).divide(mu) - nu);
            let n = sigma + nu * psi - (xi * nu * nu).divide(mu);
            let slope = (d(marking.ay) * m).divide(d(marking.ax));
            let x = slope * slope - d(marking.ax) * v_sum - d(2 * marking.bx);
            let y = slope * (d(marking.bx) - x) - d(marking.ay) * n;
            let input = line.map(|row| permutation.map(|j| row[j]));
            assert_eq!(Self::edge(marking, input).unwrap(), Some([x.0, y.0]));
            assert_eq!(
                Self::reduce(2 * y.0 * y.1 - (3 * x.0 * x.0 + marking.elliptic_a) * x.1),
                0
            );
            if y.0 == 0 {
                Self::div(y.1, 3 * x.0 * x.0 + marking.elliptic_a)
            } else {
                Self::div(x.1, 2 * y.0)
            }
        }

        fn cover_edges(
            marking: &Marking,
            line: Line,
            permutations: &[[[usize; 6]; 6]; 6],
        ) -> Option<(Star, EdgeTree)> {
            let mut known = [false; 6];
            known[5] = true;
            let mut raw = [None; 6];
            let mut tree = [(5, [0; 6]); 5];
            for _ in 0..5 {
                for i in 0..5 {
                    if known[i] {
                        continue;
                    }
                    for j in 0..6 {
                        if !known[j] {
                            continue;
                        }
                        let permutation = permutations[i][j];
                        let coordinates = line.map(|row| permutation.map(|k| row[k]));
                        if let Some(point) = Self::edge(marking, coordinates) {
                            raw[i] = Self::add(marking, point, raw[j]);
                            tree[i] = (j, permutation);
                            known[i] = true;
                            break;
                        }
                    }
                }
            }
            if known.into_iter().all(|value| value) {
                for (i, neighbours) in permutations.iter().enumerate() {
                    for (j, &permutation) in neighbours.iter().enumerate() {
                        if i != j {
                            let coordinates = line.map(|row| permutation.map(|k| row[k]));
                            if let Some(point) = Self::edge(marking, coordinates) {
                                assert_eq!(point, Self::add(marking, raw[i], Self::neg(raw[j])));
                            }
                        }
                    }
                }
                let raw = raw[..5].try_into().unwrap();
                if let Some(direct) = Self::star(marking, line) {
                    assert_eq!(raw, direct);
                }
                Some((Self::based(marking, raw)[..5].try_into().unwrap(), tree))
            } else {
                None
            }
        }

        fn differential(
            marking: &Marking,
            line: Line,
            direction: Line,
            tree: EdgeTree,
        ) -> [i64; 5] {
            let mut known = [false; 6];
            known[5] = true;
            let mut output = [0; 6];
            for _ in 0..5 {
                for (i, (parent, permutation)) in tree.into_iter().enumerate() {
                    if !known[i] && known[parent] {
                        output[i] = Self::reduce(
                            output[parent]
                                + Self::edge_differential(marking, line, direction, permutation),
                        );
                        known[i] = true;
                    }
                }
            }
            assert!(known.into_iter().all(|value| value));
            output[..5].try_into().unwrap()
        }

        fn joint_rank(marking: &Marking, lines: [[Row; 2]; 2], trees: [EdgeTree; 2]) -> usize {
            let columns = std::array::from_fn::<_, 2, _>(|index| {
                let (basis, tangents) = Self::tangent(marking.t, lines[index]);
                let line = basis.map(Self::to_coordinates);
                tangents.map(|tangent| {
                    let direction = tangent.map(Self::to_coordinates);
                    Self::differential(marking, line, direction, trees[index])
                })
            });
            Self::basis(4, 5, columns.into_iter().flatten().flatten()).rows()
        }

        fn trial(
            marking: &Marking,
            plane: Row,
            label: &str,
            s: i64,
            trial: usize,
            permutations: &[[[usize; 6]; 6]; 6],
        ) -> bool {
            if Self::section_rank(marking.t, plane) != 56 {
                return false;
            }
            let lines = Self::section_lines(marking.t, plane);
            if lines.len() < 3 {
                return false;
            }
            let rows: Vec<_> = lines
                .iter()
                .map(|line| line.map(|row| Self::restrict(row, plane)))
                .collect();
            let values: Option<Vec<_>> = rows
                .iter()
                .map(|line| {
                    Self::cover_edges(marking, line.map(Self::to_coordinates), permutations)
                })
                .collect();
            let Some(values) = values else { return false };
            let (stars, trees): (Vec<_>, Vec<_>) = values.into_iter().unzip();
            let point_sets: Vec<_> = lines.iter().copied().map(Self::projective_points).collect();
            let mut skew = [[false; 27]; 27];
            let mut skew_count = 0;
            for (i, &line) in lines.iter().enumerate() {
                for (j, &other) in lines.iter().enumerate() {
                    skew[i][j] =
                        Self::basis(4, 4, line.into_iter().chain(other).flatten()).rows() == 4;
                    assert_eq!(
                        skew[i][j],
                        !point_sets[i]
                            .iter()
                            .any(|point| point_sets[j].contains(point))
                    );
                    skew_count += usize::from(skew[i][j]);
                }
            }
            if skew_count < 4 {
                return false;
            }
            let sum = |i: usize, j: usize| -> Star {
                std::array::from_fn(|edge| Self::add(marking, stars[i][edge], stars[j][edge]))
            };
            for i in 0..lines.len() {
                for j in i + 1..lines.len() {
                    if !skew[i][j] {
                        continue;
                    }
                    let target = sum(i, j);
                    let mut fibre = Vec::new();
                    for l in 0..lines.len() {
                        for m in 0..lines.len() {
                            let forward = sum(l, m) == target;
                            let reverse = (0..5).all(|edge| {
                                let residual =
                                    Self::add(marking, target[edge], Self::neg(stars[l][edge]));
                                residual == stars[m][edge]
                            });
                            assert_eq!(forward, reverse);
                            if forward {
                                fibre.push((l, m));
                            }
                        }
                    }
                    if fibre != [(i, j), (j, i)]
                        || Self::joint_rank(marking, [rows[i], rows[j]], [trees[i], trees[j]]) != 4
                    {
                        continue;
                    }
                    println!(
                        "p={P} source={label} s={s} t={} trial={trial} H={plane:?} gradient_rank=56",
                        marking.t
                    );
                    println!(
                        "lines={} ordered_pairs={} ordered_skew={} joint_rank=4",
                        lines.len(),
                        lines.len().pow(2),
                        skew_count
                    );
                    for (idx, line) in lines.iter().enumerate() {
                        println!("line[{idx}]={line:?} star={:?}", stars[idx]);
                    }
                    println!("target={target:?} fibre={fibre:?}");
                    return true;
                }
            }
            false
        }

        fn fibres() {
            let p = i64::from(P);
            let s = (1..p)
                .find(|&value| Self::reduce(value * value + 11) == 0)
                .unwrap();
            for (label, s) in [("z", s), ("w", Self::div(27, s))] {
                let marking = Self::marking(s);
                Self::smooth(&marking);
                let mut seed = 20261204_u64;
                let mut next = || {
                    seed = seed.wrapping_mul(6364136223846793005).wrapping_add(1);
                    Self::reduce((seed >> 32) as i64)
                };
                let permutations = permutations();
                let found = (0..256).any(|trial| {
                    let plane = [next(), next(), next(), next(), 1];
                    Self::trial(&marking, plane, label, s, trial, &permutations)
                });
                assert!(found, "no certified fibre at p={P} source={label}");
            }
        }
    }

    fn permutations() -> [[[usize; 6]; 6]; 6] {
        let labels = [5, 0, 1, 4, 2, 3];
        let mut found = [[false; 6]; 6];
        let mut output = [[[0; 6]; 6]; 6];
        for a in 0_i64..5 {
            for b in 0_i64..5 {
                for c in 0_i64..5 {
                    for d in 0_i64..5 {
                        if (a * d - b * c).rem_euclid(5) != 1 {
                            continue;
                        }
                        let permutation = labels.map(|q| {
                            let (n, den) = if q == 5 {
                                (a, c)
                            } else {
                                (a * q + b, c * q + d)
                            };
                            let r = if den % 5 == 0 {
                                5
                            } else {
                                (0..5).find(|&r| (r * den - n).rem_euclid(5) == 0).unwrap()
                            };
                            labels.into_iter().position(|label| label == r).unwrap()
                        });
                        let (i, j) = (permutation[4], permutation[5]);
                        output[i][j] = permutation;
                        found[i][j] = true;
                    }
                }
            }
        }
        assert!((0..6).all(|i| (0..6).all(|j| found[i][j] == (i != j))));
        output
    }

    pub fn run() {
        Field::<23>::fibres();
        Field::<47>::fibres();
        Field::<53>::fibres();
    }
}

fn main() {
    native::run();
}
