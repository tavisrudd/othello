use ergodis::matrix::Matrix;
use std::collections::BTreeSet;

const P: u8 = 31;
type Permutation = [usize; 6];
type Line = [[i64; 6]; 2];

fn p5(value: i64) -> i64 {
    value.rem_euclid(5)
}

fn f31(value: i64) -> i64 {
    value.rem_euclid(i64::from(P))
}

fn group() -> BTreeSet<Permutation> {
    // Order the six labels as infinity, 0, 1, 4, 3, 2.
    let labels = [5, 0, 1, 4, 3, 2];
    let mut group = BTreeSet::new();
    for a in 0..5 {
        for b in 0..5 {
            for c in 0..5 {
                for d in 0..5 {
                    if p5(a * d - b * c) != 1 {
                        continue;
                    }
                    let permutation = labels.map(|q| {
                        let (x, y) = if q == 5 { (1, 0) } else { (q, 1) };
                        let numerator = p5(a * x + b * y);
                        let denominator = p5(c * x + d * y);
                        let image = if denominator == 0 {
                            5
                        } else {
                            p5(numerator * denominator.pow(3))
                        };
                        labels.iter().position(|&label| label == image).unwrap()
                    });
                    group.insert(permutation);
                }
            }
        }
    }
    group
}

fn cubic(s: i64, triples: &BTreeSet<[usize; 3]>, vector: [i64; 6]) -> i64 {
    let p3: i64 = vector.iter().map(|value| value.pow(3)).sum();
    let g3: i64 = triples
        .iter()
        .map(|triple| triple.iter().map(|&index| vector[index]).product::<i64>())
        .sum();
    f31((s - 1) * p3 + 6 * g3)
}

fn move_line(line: Line, permutation: &Permutation) -> Line {
    line.map(|row| {
        let mut moved = [0; 6];
        for (origin, &image) in permutation.iter().enumerate() {
            moved[image] = row[origin];
        }
        moved
    })
}

fn rank(rows: impl IntoIterator<Item = [i64; 6]>) -> usize {
    let data: Vec<u8> = rows
        .into_iter()
        .flatten()
        .map(|entry| f31(entry) as u8)
        .collect();
    Matrix::new::<P>(data.len() / 6, 6, data)
        .unwrap()
        .canonical_row_basis::<P>()
        .unwrap()
        .rows()
}

fn native_rank(rows: &[Vec<u8>], columns: &[usize]) -> usize {
    if rows.is_empty() || columns.is_empty() {
        return 0;
    }
    let data = rows
        .iter()
        .flat_map(|row| columns.iter().map(|&column| row[column]))
        .collect::<Vec<_>>();
    Matrix::new::<P>(rows.len(), columns.len(), data)
        .unwrap()
        .canonical_row_basis::<P>()
        .unwrap()
        .rows()
}

fn certify_rows(file: &str) {
    let input = std::fs::read_to_string(file).unwrap();
    let mut lines = input.lines();
    let mut actual = None;
    while let Some(header) = lines.next() {
        let parts = header.split_whitespace().collect::<Vec<_>>();
        let rows = parts[2].parse::<usize>().unwrap();
        let columns = parts[3].parse::<usize>().unwrap();
        let samples = (0..rows)
            .map(|_| {
                let row = lines
                    .next()
                    .unwrap()
                    .split_whitespace()
                    .map(|entry| entry.parse::<u8>().unwrap())
                    .collect::<Vec<_>>();
                assert_eq!(row.len(), columns);
                row
            })
            .collect::<Vec<_>>();
        let indices = (0..columns).collect::<Vec<_>>();
        let mut row_indices = Vec::new();
        let mut basis_rows = Vec::new();
        for (i, row) in samples.iter().enumerate() {
            basis_rows.push(row.clone());
            if native_rank(&basis_rows, &indices) == basis_rows.len() {
                row_indices.push(i);
            } else {
                basis_rows.pop();
            }
        }
        let mut column_indices = Vec::new();
        for j in 0..columns {
            column_indices.push(j);
            if native_rank(&basis_rows, &column_indices) != column_indices.len() {
                column_indices.pop();
            }
        }
        assert_eq!(column_indices.len(), row_indices.len());
        println!(
            "{} sheet={} rows={rows} columns={columns} rank={}",
            parts[0],
            parts[1],
            row_indices.len()
        );
        println!("minor rows={row_indices:?} columns={column_indices:?}");
        if parts[0].ends_with("-ambient") {
            let (actual_rows, previous_rank, actual_indices): (Vec<Vec<u8>>, usize, Vec<usize>) =
                actual.take().unwrap();
            if previous_rank == 14 && column_indices.len() == 15 {
                let data = actual_indices
                    .iter()
                    .flat_map(|&i| {
                        let row = &actual_rows[i];
                        column_indices.iter().map(move |&j| row[j])
                    })
                    .collect::<Vec<_>>();
                let kernel = Matrix::new::<P>(14, 15, data)
                    .unwrap()
                    .null_space::<P>()
                    .unwrap();
                assert_eq!(kernel.rows(), 1);
                let coefficients = kernel.as_slice();
                for row in &actual_rows {
                    let dot = column_indices
                        .iter()
                        .zip(coefficients)
                        .map(|(&j, &value)| u32::from(row[j]) * u32::from(value))
                        .sum::<u32>();
                    assert_eq!(dot % u32::from(P), 0);
                }
                println!(
                    "section minor rows={actual_indices:?} basis={column_indices:?} coefficients={coefficients:?}"
                );
            }
        } else {
            actual = Some((samples, row_indices.len(), row_indices));
        }
    }
}

fn main() {
    let args = std::env::args().collect::<Vec<_>>();
    if args.get(1).is_some_and(|flag| flag == "--rank") {
        certify_rows(&args[2]);
        return;
    }
    let group = group();
    assert_eq!(group.len(), 60);
    let triples: BTreeSet<_> = group
        .iter()
        .map(|permutation| {
            let mut triple = [permutation[0], permutation[1], permutation[2]];
            triple.sort_unstable();
            triple
        })
        .collect();
    assert_eq!(triples.len(), 10);
    let marked_root = 12;
    assert_eq!(f31(marked_root * marked_root + 11), 0);
    assert_eq!(f31(marked_root * 10), 27);
    for (source, s) in [("z", marked_root), ("w", 10)] {
        let roots: Vec<_> = (0..i64::from(P))
            .filter(|&c| f31((s - 1) * c.pow(3) - 6 * c * c + 6 * c + (s + 1)) == 0)
            .collect();
        assert_eq!(roots.len(), 1);
        let c = roots[0];
        assert_ne!(f31(3 * (s - 1) * c * c - 12 * c + 6), 0);
        assert_ne!(f31((s * s) * (s * s + 27) * (s * s - 5)), 0);
        let line = [[2, -1, -1, -c, 2 * c, -c], [0, 1, -1, -c, 0, c]];
        assert_eq!(rank(line), 2);
        let mut orbit: Vec<Line> = Vec::new();
        let mut stabilizer = 0;
        for permutation in &group {
            let moved = move_line(line, permutation);
            assert!(moved.iter().all(|row| row.iter().sum::<i64>() == 0));
            for (a, b) in [(1, 0), (0, 1), (1, 1), (1, -1)] {
                let vector = std::array::from_fn(|i| a * moved[0][i] + b * moved[1][i]);
                assert_eq!(cubic(s, &triples, vector), 0);
            }
            if rank(line.into_iter().chain(moved)) == 2 {
                stabilizer += 1;
            }
            if orbit
                .iter()
                .all(|&other| rank(other.into_iter().chain(moved)) > 2)
            {
                orbit.push(moved);
            }
        }
        assert_eq!(stabilizer, 6);
        assert_eq!(orbit.len(), 10);
        println!(
            "{source} p={P} s={s} c={c} orbit={} stabilizer={stabilizer}",
            orbit.len()
        );
        incidence::projected_shift(s, &orbit, &group);
    }
}

mod incidence {
    #![allow(dead_code)]
    include!("../stage4-marking/marking.rs");
    use std::collections::BTreeMap;

    type Star = [Point; 5];

    fn marking_order(mut row: [i64; 6]) -> [i64; 6] {
        row.swap(4, 5);
        row
    }

    fn covered_star(
        marking: &Marking,
        line: Line,
        permutations: &[[[usize; 6]; 6]; 6],
    ) -> Option<Star> {
        let mut reached = [false; 6];
        reached[5] = true;
        let mut raw = [None; 6];
        for _ in 0..5 {
            for i in 0..5 {
                if reached[i] {
                    continue;
                }
                for j in 0..6 {
                    if reached[j] {
                        let chart = line.map(|row| permutations[i][j].map(|k| row[k]));
                        if let Some(edge) = Field::<31>::edge(marking, chart) {
                            raw[i] = Field::<31>::add(marking, edge, raw[j]);
                            reached[i] = true;
                            break;
                        }
                    }
                }
            }
        }
        reached.iter().all(|&known| known).then(|| {
            for (i, neighbours) in permutations.iter().enumerate() {
                for (j, &permutation) in neighbours.iter().enumerate() {
                    if i != j {
                        let chart = line.map(|row| permutation.map(|k| row[k]));
                        if let Some(edge) = Field::<31>::edge(marking, chart) {
                            assert_eq!(
                                edge,
                                Field::<31>::add(marking, raw[i], Field::<31>::neg(raw[j]))
                            );
                        }
                    }
                }
            }
            Field::<31>::based(marking, raw[..5].try_into().unwrap())[..5]
                .try_into()
                .unwrap()
        })
    }

    const AXIS_COLUMNS: [[i64; 5]; 5] = [
        [1, 0, 1, 1, 1],
        [-1, 0, 1, 1, 1],
        [0, 1, 1, -1, 1],
        [0, -1, 1, -1, 1],
        [0, 0, 2, 0, 0],
    ];

    fn product_lift(marking: &Marking, s: i64, target: Star) -> Star {
        let root_order = 1
            + (0..31)
                .flat_map(|x| (0..31).map(move |y| (x, y)))
                .filter(|&(x, y)| {
                    Field::<31>::reduce(
                        y * y - x * x * x - marking.elliptic_a * x - marking.elliptic_b,
                    ) == 0
                })
                .count();
        assert_eq!(root_order, 37);
        let augmented: Vec<_> = AXIS_COLUMNS
            .into_iter()
            .enumerate()
            .flat_map(|(i, row)| {
                row.map(|entry| (2 * entry).rem_euclid(37) as u8)
                    .into_iter()
                    .chain((0..5).map(move |j| u8::from(i == j)))
            })
            .collect();
        let inverse = Matrix::new::<37>(5, 10, augmented)
            .unwrap()
            .canonical_row_basis::<37>()
            .unwrap();
        assert_eq!(inverse.rows(), 5);
        for i in 0..5 {
            for j in 0..5 {
                assert_eq!(inverse.as_slice()[10 * i + j], u8::from(i == j));
            }
        }
        let preimage: Star = std::array::from_fn(|i| {
            linear_combination(
                marking,
                inverse.as_slice()[10 * i + 5..10 * i + 10]
                    .iter()
                    .copied()
                    .map(i64::from)
                    .zip(target),
            )
        });
        for (i, row) in AXIS_COLUMNS.into_iter().enumerate() {
            assert_eq!(
                linear_combination(marking, row.map(|v| 2 * v).into_iter().zip(preimage)),
                target[i]
            );
        }
        let mut lift = preimage;
        let before_velu = linear_combination(marking, [(25, preimage[4])]);
        lift[4] = velu(marking, s, before_velu);
        lift
    }

    fn linear_combination(
        marking: &Marking,
        terms: impl IntoIterator<Item = (i64, Point)>,
    ) -> Point {
        terms
            .into_iter()
            .fold(None, |accumulator, (coefficient, point)| {
                (0..coefficient.rem_euclid(37)).fold(accumulator, |value, _| {
                    Field::<31>::add(marking, value, point)
                })
            })
    }

    fn velu(marking: &Marking, s: i64, point: Point) -> Point {
        point.map(|[x, y]| {
            let z = Field::<31>::reduce(s * s);
            let d = z - 5;
            let r = Field::<31>::reduce(3 * d * (z + 27));
            let derivative = Field::<31>::reduce(3 * r * r + marking.elliptic_a);
            let value =
                Field::<31>::reduce(r * r * r + marking.elliptic_a * r + marking.elliptic_b);
            let delta = x - r;
            let x_image = Field::<31>::reduce(
                x + Field::<31>::div(2 * derivative, delta)
                    + Field::<31>::div(4 * value, delta * delta),
            );
            let y_image = Field::<31>::reduce(
                y * (1
                    - Field::<31>::div(2 * derivative, delta * delta)
                    - Field::<31>::div(8 * value, delta * delta * delta)),
            );
            let a = Field::<31>::reduce(-27 * d * d * (z + 27) * (z + 243));
            let b = Field::<31>::reduce(54 * d * d * d * (z + 27) * (z * z - 486 * z - 19683));
            assert_eq!(
                Field::<31>::reduce(
                    y_image * y_image - x_image * x_image * x_image - a * x_image - b
                ),
                0
            );
            [x_image, y_image]
        })
    }
    fn permutations_for_edges(
        group: &std::collections::BTreeSet<super::Permutation>,
    ) -> [[[usize; 6]; 6]; 6] {
        let mut permutations = [[[0; 6]; 6]; 6];
        for g in group {
            let mark_to_ours = [0, 1, 2, 3, 5, 4];
            let permutation = mark_to_ours.map(|k| mark_to_ours[g[k]]);
            permutations[permutation[4]][permutation[5]] = permutation;
        }
        permutations
    }

    fn generic_lines(marking: &Marking, permutations: &[[[usize; 6]; 6]; 6]) -> Vec<(Line, Star)> {
        let chart_points = |a: i64, b: i64, x: i64| {
            (0..31)
                .flat_map(|y| (0..31).map(move |w| [a, b, x, y, w]))
                .filter(|&row| Field::<31>::cubic(marking.t, row) == 0)
                .collect::<Vec<_>>()
        };
        let mut lines = Vec::new();
        for seed in 0..64 {
            let left = chart_points(1, 0, (13 * seed + 7 + seed / 31) % 31);
            let right = chart_points(0, 1, (17 * seed + 5) % 31);
            'chart: for &p in &left {
                for &q in &right {
                    if [1, 2].iter().any(|&n| {
                        Field::<31>::cubic(marking.t, std::array::from_fn(|j| p[j] + n * q[j])) != 0
                    }) {
                        continue;
                    }
                    let line = [p, q].map(Field::<31>::to_coordinates);
                    if lines.iter().any(|(other, _)| *other == line) {
                        continue;
                    }
                    if let Some(star) = covered_star(marking, line, permutations) {
                        Field::<31>::line_on_cubic(marking, line);
                        lines.push((line, star));
                        break 'chart;
                    }
                }
            }
        }
        assert!(lines.len() >= 20);
        lines
    }

    pub fn projected_shift(
        s: i64,
        orbit: &[super::Line],
        group: &std::collections::BTreeSet<super::Permutation>,
    ) {
        let permutations = permutations_for_edges(group);
        let marking = Field::<31>::marking(s);
        Field::<31>::smooth(&marking);
        let orbit_stars: Option<Vec<_>> = orbit
            .iter()
            .map(|line| covered_star(&marking, line.map(marking_order), &permutations))
            .collect();
        let orbit_stars = orbit_stars.expect("incidence charts cover every reference line");
        let t = marking.t;
        let mut reference = None;
        let mut planes = 0;
        let mut residual_lines = Vec::new();
        for u in 0..31 {
            let v = u * u;
            let m = t * t + 3 * t + 9;
            let a = Field::<31>::div(-3 * v - t - 3, m);
            let b = Field::<31>::div((t + 3) * v + t, m);
            let x = Field::<31>::div(u, t);
            let conic = -Field::<31>::cubic(t, [a, b, x, 0, 0]);
            let Some(r) = (1..31).find(|&r| Field::<31>::reduce(r * r - conic) == 0) else {
                continue;
            };
            let lines = [r, -r]
                .map(|r| [[a, b, x, 0, r], [0, 0, 0, 1, -u]].map(Field::<31>::to_coordinates));
            let stars: Option<Vec<_>> = lines
                .map(|line| {
                    Field::<31>::line_on_cubic(&marking, line);
                    covered_star(&marking, line, &permutations)
                })
                .into_iter()
                .collect();
            let Some(stars) = stars else {
                continue;
            };
            let shift: Star = std::array::from_fn(|i| {
                let orbit_sum = orbit_stars
                    .iter()
                    .fold(None, |sum, star| Field::<31>::add(&marking, sum, star[i]));
                let plane_section = Field::<31>::add(&marking, stars[0][i], stars[1][i]);
                let triple = Field::<31>::add(
                    &marking,
                    Field::<31>::add(&marking, plane_section, plane_section),
                    plane_section,
                );
                let difference = Field::<31>::add(&marking, triple, Field::<31>::neg(orbit_sum));
                Field::<31>::add(&marking, difference, difference)
            });
            if let Some((_, _, first_shift)) = reference {
                assert_eq!(shift, first_shift);
            } else {
                reference = Some((u, r, shift));
            }
            residual_lines.extend(lines.into_iter().zip(stars));
            planes += 1;
        }
        assert!(planes > 1);
        let (u, r, shift) = reference.expect("split plane section");
        println!("projected shift: planes={planes} first u={u} r={r} q(T)={shift:?}");

        let lifted_shift = product_lift(&marking, s, shift);
        println!("product lift of shift: {lifted_shift:?}");
        let mut witnessed_pair = None;
        let mut product_rows = Vec::new();
        for (i, &left) in orbit.iter().enumerate() {
            for (j, &right) in orbit.iter().enumerate().skip(i + 1) {
                if super::rank(left.into_iter().chain(right)) != 4 {
                    continue;
                }
                let target = std::array::from_fn(|k| {
                    Field::<31>::add(&marking, orbit_stars[i][k], orbit_stars[j][k])
                });
                let lift = product_lift(&marking, s, target);
                if witnessed_pair.is_none() && lift.iter().all(Option::is_some) {
                    witnessed_pair = Some((i, j, target, lift));
                }
                let centered_target =
                    std::array::from_fn(|k| Field::<31>::add(&marking, target[k], shift[k]));
                let centered_lift = product_lift(&marking, s, centered_target);
                if let Some(affine) = centered_lift.into_iter().collect::<Option<Vec<_>>>() {
                    // These eleven functions are sections on the affine product chart.
                    let values = [1]
                        .into_iter()
                        .chain(affine.iter().map(|point| point[0]))
                        .chain(affine.iter().map(|point| point[1]));
                    product_rows.extend(values.map(|value| value as u8));
                }
            }
        }
        let (i, j, target, lift) = witnessed_pair.expect("a skew pair with nonzero lift factors");
        println!("skew pair: indices=({i},{j}) q(sum)={target:?} product lift={lift:?}");
        let rows = product_rows.len() / 11;
        let rank = Matrix::new::<31>(rows, 11, product_rows)
            .unwrap()
            .canonical_row_basis::<31>()
            .unwrap()
            .rows();
        println!("affine product restriction: rows={rows} columns=11 rank={rank}");
        if std::env::args().any(|value| value == "--samples" || value == "--generic") {
            let mut pairs = BTreeMap::new();
            let permutations = group
                .iter()
                .map(|g| {
                    let swap = [0, 1, 2, 3, 5, 4];
                    let positions = swap.map(|k| swap[g[k]]);
                    std::array::from_fn(|i| positions.iter().position(|&j| i == j).unwrap())
                })
                .collect::<Vec<[usize; 6]>>();
            let generic = std::env::args().any(|value| value == "--generic");
            let mut candidate_pairs = Vec::new();
            if generic {
                let chosen = generic_lines(&marking, &permutations_for_edges(group));
                for (i, &left) in chosen.iter().enumerate() {
                    for &right in chosen.iter().skip(i + 1) {
                        candidate_pairs.push((left, right));
                    }
                }
            } else {
                for (left, left_star) in orbit.iter().zip(&orbit_stars) {
                    for &right in &residual_lines {
                        candidate_pairs.push(((left.map(marking_order), *left_star), right));
                    }
                }
            }
            for ((left, left_star), (right, right_star)) in candidate_pairs {
                if super::rank(left.into_iter().chain(right)) != 4 {
                    continue;
                }
                let center: [Point; 6] = std::array::from_fn(|i| {
                    if i == 5 {
                        return None;
                    }
                    let sum = Field::<31>::add(&marking, left_star[i], right_star[i]);
                    Field::<31>::add(&marking, sum, shift[i])
                });
                let (canonical, permutation) = permutations
                    .iter()
                    .map(|permutation| {
                        let base = Field::<31>::neg(center[permutation[5]]);
                        let point = std::array::from_fn::<_, 5, _>(|i| {
                            Field::<31>::add(&marking, center[permutation[i]], base)
                        });
                        (point, *permutation)
                    })
                    .min()
                    .unwrap();
                pairs.entry(canonical).or_insert((left, right, permutation));
            }
            println!("sample orbits: {}", pairs.len());
            for (index, (sample, (left, right, permutation))) in pairs.into_iter().enumerate() {
                println!(
                    "sample {s} {:?}",
                    sample.map(|entry| entry.unwrap_or([-1, -1]))
                );
                println!("lift {s} {index} {left:?} {right:?} {permutation:?}");
            }
        }
    }
}
