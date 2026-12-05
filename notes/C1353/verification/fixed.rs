// The pinned marking implementation supplies the cubic, root curve and native row reduction.
#[allow(dead_code)]
mod marked {
    include!("../../../papers/sym5-fano-heights/verification/stage4-marking/marking.rs");

    impl<const P: u8> Field<P> {
        fn power(a: i64, n: usize) -> i64 {
            (0..n).fold(1, |x, _| Self::reduce(x * a))
        }

        fn multiple(m: &Marking, q: Point, n: i64) -> Point {
            (0..n).fold(None, |v, _| Self::add(m, v, q))
        }

        fn fixed_edge(m: &Marking, line: Line) -> ([i64; 3], Point, Point) {
            let rows = line.map(|v| {
                let [a, b, x, y, w] = Self::from_coordinates(v);
                [
                    m.t * a + (m.t + 3) * b,
                    -(m.t + 3) * a - 3 * b,
                    m.t * x,
                    y,
                    w,
                ]
            });
            let chart = Self::basis(2, 5, rows.into_iter().flatten());
            let entries = chart.as_slice();
            let (l, d, c) = (
                i64::from(entries[1]),
                i64::from(entries[4]),
                i64::from(entries[8]),
            );
            assert_eq!(entries, &[1, l as u8, 0, 0, d as u8, 0, 0, 1, c as u8, 0]);
            assert_ne!(l, 0);
            let r = Self::div(d + c, l);
            assert_ne!(r, 0); // Distinguishes the two residual-conic components.
            let root = Some([
                Self::reduce(Self::div(m.ax, l) + m.bx),
                Self::reduce(m.ay * r),
            ]);
            Self::on_curve(m, root);
            ([l, d, c], root, Self::add(m, root, root))
        }

        pub fn twist_control() {
            // X = x + 1/3 removes the square term on the minimal twist model.
            let shift = Self::div(1, 3);
            let mut twist = Self::marking(52);
            twist.elliptic_a = Self::reduce(-1933 - shift);
            twist.elliptic_b = Self::reduce(32263 + Self::div(1933, 3) + Self::div(2, 27));
            let p = i64::from(P);
            let mut order = 1;
            for x in 0..p {
                let rhs = Self::reduce(x.pow(3) + twist.elliptic_a * x + twist.elliptic_b);
                order += (0..p).filter(|&y| Self::reduce(y * y) == rhs).count() as i64;
            }
            let point = Some([Self::reduce(27 + shift), 22]);
            Self::on_curve(&twist, point);
            assert_eq!(order % 5, 0);
            let scaled = Self::multiple(&twist, point, order / 5);
            assert_eq!(Self::multiple(&twist, scaled, 5), None);
            let [x, y] = scaled.expect("elliptic Selmer generator has nonzero Kummer image here");
            println!(
                "4400s2 prime={P} point=[27,22] order={order} scaled=[{},{}] scaled_order=5",
                Self::reduce(x - shift),
                y
            );
        }

        pub fn fixed() {
            let p = i64::from(P);
            let red = Self::reduce;
            let zeta = (2..p).find(|&a| Self::power(a, 5) == 1).unwrap();
            let labels = [-1, 0, 1, 4, 2, 3]; // -1 denotes infinity.
            let orbit: Vec<_> = (0..5)
                .map(|n| {
                    let image = if n == 0 {
                        -1
                    } else {
                        (3_i64 - (1..5).find(|i| (i * n) % 5 == 1).unwrap()).rem_euclid(5)
                    };
                    labels.iter().position(|&v| v == image).unwrap()
                })
                .collect();
            let eigenvector = |weight: usize| {
                let mut row = [0; 6];
                for (n, &j) in orbit.iter().enumerate() {
                    row[j] = Self::power(zeta, weight * n);
                }
                if weight == 0 {
                    row[5] = red(-5);
                }
                row
            };
            let s_values: Vec<_> = (0..p).filter(|&s| red(s * s + 11) == 0).collect();
            assert_eq!(s_values.len(), 2);
            println!("field={p} root_of_unity={zeta} orbit={orbit:?}");
            let mut trace = 0;
            for s in s_values {
                let m = Self::marking(s);
                let count = 1
                    + (0..p)
                        .map(|x| {
                            (0..p)
                                .filter(|&y| {
                                    red(y * y - x.pow(3) - m.elliptic_a * x - m.elliptic_b) == 0
                                })
                                .count() as i64
                        })
                        .sum::<i64>();
                assert_eq!(count % 5, 0);
                assert_ne!(count % 25, 0);
                println!(
                    "marking={s} parameter={} gradient_rank={} curve=[{},{}] order={count}",
                    m.t,
                    Self::smooth(&m),
                    m.elliptic_a,
                    m.elliptic_b
                );
                let h = Some([68, 123]);
                Self::on_curve(&m, h);
                assert_eq!(Self::multiple(&m, h, 5), None);
                let mut sum = 0;
                let mut fixed_count = 0;
                for k in 0..5 {
                    for j in k + 1..5 {
                        let line = [eigenvector(k), eigenvector(j)];
                        let [a, b] = line.map(Self::from_coordinates);
                        let values: Vec<_> = (0..4)
                            .map(|n| {
                                Self::cubic(m.t, std::array::from_fn(|i| red(a[i] + n * b[i])))
                            })
                            .collect();
                        let on = values.iter().all(|&v| v == 0);
                        println!("pair {s} {k} {j} {} evaluations={values:?}", u8::from(on));
                        if !on {
                            continue;
                        }
                        fixed_count += 1;
                        Self::line_on_cubic(&m, line);
                        let (chart, root, edge) = Self::fixed_edge(&m, line);
                        for perm in EDGE_PERMUTATIONS {
                            let pulled = line.map(|row| perm.map(|i| row[i]));
                            assert_eq!(Self::fixed_edge(&m, pulled), (chart, root, edge));
                        }
                        // Tangent to the Grassmannian minus the cubic section.
                        let mut mult = [0_i32; 5];
                        for source in [k, j] {
                            for dest in (0..5).filter(|&d| d != k && d != j) {
                                mult[(5 + dest - source) % 5] += 1;
                            }
                        }
                        for n in 0..=3 {
                            mult[(15 - (n * k + (3 - n) * j)) % 5] -= 1;
                        }
                        assert!(mult.iter().all(|v| *v >= 0));
                        let weights: Vec<_> = (0..5)
                            .flat_map(|i| std::iter::repeat_n(i, mult[i] as usize))
                            .collect();
                        assert_eq!(weights.len(), 2);
                        let euler = (weights[0] * weights[1]) % 5;
                        let scaled = Self::multiple(&m, edge, count / 5);
                        let log = (0..5)
                            .find(|&n| Self::multiple(&m, h, n) == scaled)
                            .unwrap();
                        let residue = (0..5).find(|&v| (v * euler as i64) % 5 == log).unwrap();
                        sum += residue;
                        println!("fixed {s} {k} chart={chart:?} root={root:?} edge={edge:?} scaled={scaled:?} log={log} weights={weights:?} euler={euler} residue={residue}");
                    }
                }
                assert_eq!(fixed_count, 2);
                println!("weighted_sum {s} {}", sum % 5);
                trace += sum;
            }
            assert_ne!(trace % 5, 0);
            println!("weighted_trace_mod5={}", trace % 5);
        }
    }
    pub fn run() {
        match std::env::args().nth(1).as_deref() {
            Some("--twist-control") => Field::<181>::twist_control(),
            None => Field::<181>::fixed(),
            _ => panic!("expected no option or --twist-control"),
        }
    }
}
fn main() {
    marked::run();
}
