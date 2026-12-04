//! Independent intersection checker. Input is 15 plane offsets, in matching order.
use std::io::{self, Read};

type Axis = [i64; 5];
type Triple = [i64; 3];

#[derive(Clone, Copy, Default)]
#[repr(C)]
struct Projected {
    base: Triple,
    a: Triple,
    b: Triple,
}
const _: () = assert!(size_of::<Projected>() == 72 && align_of::<Projected>() == 8);

fn cross(a: Triple, b: Triple) -> Triple {
    [
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ]
}
fn dot(a: Triple, b: Triple) -> i64 {
    a.into_iter().zip(b).map(|(x, y)| x * y).sum()
}
fn gcd(mut a: i64, mut b: i64) -> i64 {
    while b != 0 {
        (a, b) = (b, a % b);
    }
    a.abs()
}
fn indicator(mask: u8) -> Axis {
    std::array::from_fn(|i| i64::from((mask >> i) & 1))
}
fn corner(o: Axis, a: Axis, b: Axis) -> Axis {
    std::array::from_fn(|i| (o[i] + a[i] + b[i]).rem_euclid(6))
}
fn matchings() -> [[(usize, usize); 3]; 15] {
    let mut all = [[(0, 0); 3]; 15];
    let mut n = 0;
    for partner in 1..6 {
        let mut rem = [0usize; 4];
        for (slot, label) in rem.iter_mut().zip((1..6).filter(|j| *j != partner)) {
            *slot = label;
        }
        for i in 1..4 {
            let mut rest = (1..4).filter(|j| *j != i).map(|j| rem[j]);
            all[n] = [
                (0, partner),
                (rem[0], rem[i]),
                (rest.next().unwrap(), rest.next().unwrap()),
            ];
            n += 1;
        }
    }
    all
}
fn projection(e: Axis, kept: [usize; 3], reference: usize) -> Triple {
    let pivot = e.get(reference).copied().unwrap_or(0);
    kept.map(|i| e[i] - pivot)
}
// Reverse lexicographic positive infinitesimals, independent of any finite shift.
fn perturbation_sign(normal: Triple, kept: [usize; 3], reference: usize) -> i64 {
    for i in (0..5).rev() {
        let mut unit = [0; 5];
        unit[i] = 1;
        let coeff = dot(normal, projection(unit, kept, reference));
        if coeff != 0 {
            return coeff.signum();
        }
    }
    panic!("zero transverse normal");
}
// The gcd of the minors bounds both denominators by Cramer's rule on every
// independent pair of coordinate rows. Each candidate appears exactly once.
#[inline(never)]
fn count_grid(square: Projected, lower_a: bool, lower_b: bool) -> i64 {
    const G: i64 = 4;
    let period = 6 * G;
    let mut count = 0;
    // The symbolic perturbation selects one of each pair of endpoints.
    let start_a = i64::from(!lower_a);
    let start_b = i64::from(!lower_b);
    for i in start_a..start_a + G {
        let origin: Triple = std::array::from_fn(|k| square.base[k] * G + square.a[k] * i);
        for j in start_b..start_b + G {
            let test: Triple = std::array::from_fn(|k| origin[k] + j * square.b[k]);
            if test.into_iter().all(|coord| coord % period == 0) {
                count += 1;
            }
        }
    }
    count
}
fn main() {
    let emit = std::env::args().nth(1).as_deref() == Some("--squares");
    let mut text = String::new();
    io::stdin().take(8193).read_to_string(&mut text).unwrap();
    assert!(text.len() < 8193);
    let mut it = text.split_whitespace();
    let offsets: [Axis; 15] = std::array::from_fn(|_| {
        std::array::from_fn(|_| {
            let v = it.next().unwrap().parse::<i64>().unwrap();
            assert!(matches!(v, 0 | 2 | 4));
            v
        })
    });
    assert!(it.next().is_none());
    let planes = matchings();
    let nodes: Vec<_> = (0..32u8).filter(|x| x.count_ones() == 3).collect();
    let mut total = 0;
    let mut jobs = 0;
    let mut grid_tests = 0;
    for (k, &u) in nodes.iter().enumerate() {
        for &v in &nodes[k + 1..] {
            let contains = |mask: u8, p: &[(usize, usize); 3]| {
                p.iter().all(|&(i, j)| ((mask >> i) ^ (mask >> j)) & 1 == 1)
            };
            let mut opposite = planes
                .iter()
                .zip(offsets)
                .filter(|(plane, _)| contains(u, plane) && contains(v, plane))
                .map(|(_, off)| off);
            let o = opposite.next().unwrap();
            let target = opposite.next().unwrap();
            assert!(opposite.next().is_none());
            let mut axes = None;
            for sa in [-2, 2] {
                for sb in [-2, 2] {
                    let a = indicator(u).map(|x| sa * x);
                    let b = indicator(v).map(|x| sb * x);
                    if corner(o, a, b) == target {
                        assert!(axes.replace((a, b)).is_none());
                    }
                }
            }
            let (a, b) = axes.expect("opposite plane direction");
            if emit {
                for (j, coord) in [o, corner(o, a, [0; 5]), target, corner(o, [0; 5], b)]
                    .into_iter()
                    .flatten()
                    .enumerate()
                {
                    if j > 0 {
                        print!(" ");
                    }
                    print!("{coord}");
                }
                println!();
                continue;
            }
            for zi in 0..5 {
                for zj in zi + 1..6 {
                    let mut kept_indices = (0..5).filter(|i| *i != zi && *i != zj);
                    let kept = std::array::from_fn(|_| kept_indices.next().unwrap());
                    let reference = kept_indices.next().unwrap_or(5);
                    let base = projection(o, kept, reference);
                    let x = projection(a, kept, reference);
                    let y = projection(b, kept, reference);
                    let normal = cross(x, y);
                    let g = gcd(gcd(normal[0], normal[1]), normal[2]);
                    if g == 0 {
                        continue;
                    }
                    let square = Projected { base, a: x, b: y };
                    for mask in 0..32u32 {
                        let v = projection(
                            std::array::from_fn(|i| 1 - 2 * i64::from((mask >> i) & 1)),
                            kept,
                            reference,
                        );
                        let det = dot(normal, v);
                        if det == 0 {
                            continue;
                        }
                        // Each signed divisor may be perturbed independently when
                        // intersecting with a line. A generic shift is also required
                        // to evaluate the SUM when some signed cycles are unbalanced
                        // in isolation; here each complete signed D is balanced.
                        let lower_a =
                            perturbation_sign(cross(y, v), kept, reference) == det.signum();
                        let lower_b =
                            perturbation_sign(cross(v, x), kept, reference) == det.signum();
                        assert_eq!(g, 4, "denominator of this transverse node pair");
                        let roots = count_grid(square, lower_a, lower_b);
                        total += 36 * det.abs() * roots;
                        grid_tests += g * g;
                        jobs += 1;
                    }
                }
            }
        }
    }
    if !emit {
        let twice = 10 * 69120 - total;
        assert!(twice >= 0 && twice % 2 == 0);
        println!(
            "gcd_grid transverse_systems={jobs} grid_tests={grid_tests} I0={total} twice_m={twice} m={}",
            twice / 2
        );
    }
}
