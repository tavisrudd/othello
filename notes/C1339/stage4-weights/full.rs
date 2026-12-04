//! Exact aggregation over the five labelled elliptic coordinates.
mod full_box;
use ergodis::Matrix;
use std::collections::BTreeMap;
use std::io::{self, BufWriter, Read, Write};

type Point = [i64; 5];

#[derive(Clone, Copy, PartialEq, Eq, PartialOrd, Ord)]
#[repr(C)]
struct Square {
    origin: Point,
    sides: [Point; 2],
}
const _: () = assert!(size_of::<Square>() == 120 && align_of::<Square>() == 8);

impl Square {
    fn canonical(mut self) -> Self {
        for side in &mut self.sides {
            if side.iter().find(|&&x| x != 0).unwrap() < &0 {
                for j in 0..5 {
                    self.origin[j] += side[j];
                    side[j] = -side[j];
                }
            }
        }
        self.sides.sort();
        self.origin = self.origin.map(|x| x.rem_euclid(6));
        self
    }
}

fn surfaces() -> [Vec<Square>; 2] {
    let mut dirs = [[0; 5]; 6];
    for i in 0..5 {
        dirs[i][i] = 6;
    }
    dirs[5] = [-6; 5];
    let mut z = Vec::with_capacity(15);
    for i in 0..6 {
        for j in i + 1..6 {
            z.push(
                Square {
                    origin: [0; 5],
                    sides: [dirs[i], dirs[j]],
                }
                .canonical(),
            );
        }
    }
    let mut input = String::new();
    io::stdin()
        .take(100_000)
        .read_to_string(&mut input)
        .unwrap();
    let mut w = Vec::with_capacity(45);
    for line in input.lines() {
        let c: Vec<i64> = line
            .split_whitespace()
            .map(|s| s.parse().unwrap())
            .collect();
        assert_eq!(c.len(), 20);
        assert!(c.iter().all(|x| [0, 2, 4].contains(x)));
        let origin: Point = c[..5].try_into().unwrap();
        let sides = [1, 3].map(|k| {
            std::array::from_fn(|i| match (c[k * 5 + i] - origin[i]).rem_euclid(6) {
                0 => 0,
                2 => 2,
                4 => -2,
                _ => unreachable!(),
            })
        });
        for i in 0..5 {
            assert_eq!(
                (origin[i] + sides[0][i] + sides[1][i]).rem_euclid(6),
                c[10 + i]
            );
        }
        let entries: Vec<u8> = sides
            .iter()
            .flatten()
            .map(|x| x.rem_euclid(11) as u8)
            .collect();
        assert_eq!(
            Matrix::new::<11>(2, 5, entries)
                .unwrap()
                .canonical_row_basis::<11>()
                .unwrap()
                .rows(),
            2
        );
        w.push(Square { origin, sides }.canonical());
    }
    assert_eq!(w.len(), 45);
    [z, w]
}

fn permutations() -> Vec<[usize; 5]> {
    let mut rows = Vec::with_capacity(120);
    let mut p = [0, 1, 2, 3, 4];
    loop {
        rows.push(p);
        let Some(i) = (0..4).rev().find(|&i| p[i] < p[i + 1]) else {
            break;
        };
        let j = (i + 1..5).rev().find(|&j| p[j] > p[i]).unwrap();
        p.swap(i, j);
        p[i + 1..].reverse();
    }
    rows
}

fn transform(s: Square, p: [usize; 5], mask: u32) -> Square {
    let apply = |x: Point| {
        std::array::from_fn(|j| {
            if mask >> j & 1 == 0 {
                x[p[j]]
            } else {
                -x[p[j]]
            }
        })
    };
    Square {
        origin: apply(s.origin),
        sides: s.sides.map(apply),
    }
    .canonical()
}

#[derive(Clone, Copy)]
#[repr(C, align(64))]
struct Weights {
    tents: [i64; 31],
    minors: Point,
    index_square: i64,
}
const _: () = assert!(size_of::<Weights>() == 320 && align_of::<Weights>() == 64);
impl Weights {
    const ZERO: Self = Self {
        tents: [0; 31],
        minors: [0; 5],
        index_square: 0,
    };
    fn add(&mut self, other: &Self) {
        for i in 0..31 {
            self.tents[i] += other.tents[i];
        }
        for j in 0..5 {
            self.minors[j] += other.minors[j];
        }
        self.index_square += other.index_square;
    }
}

fn entry(name: &str, left: &[Square], right: &[Square], workers: usize, out: &mut impl Write) {
    let perms = permutations();
    let mut lookup = BTreeMap::new();
    let mut indices = Vec::with_capacity(3840 * right.len());
    let mut keys = Vec::new();
    for p in &perms {
        for mask in 0..32 {
            for &square in right {
                let key = transform(square, *p, mask);
                let id = *lookup.entry(key).or_insert_with(|| {
                    keys.push(key);
                    keys.len() - 1
                });
                indices.push(id);
            }
        }
    }
    let mut values = vec![Weights::ZERO; keys.len()];
    let chunk = keys.len().div_ceil(workers);
    std::thread::scope(|scope| {
        for (targets, results) in keys.chunks(chunk).zip(values.chunks_mut(chunk)) {
            scope.spawn(move || {
                for (q, value) in targets.iter().zip(results) {
                    for p in left {
                        let cols = [p.sides[0], p.sides[1], q.sides[0], q.sides[1]];
                        let origin =
                            std::array::from_fn(|i| (p.origin[i] + q.origin[i]).rem_euclid(6));
                        let (tents, minors, index_square) = full_box::measure(&cols, origin);
                        value.add(&Weights {
                            tents,
                            minors,
                            index_square,
                        });
                    }
                }
            });
        }
    });
    let mut rows = indices.chunks_exact(right.len());
    for p in &perms {
        let parity = (0..5)
            .map(|i| (i + 1..5).filter(|&j| p[i] > p[j]).count())
            .sum::<usize>();
        let digits: String = p.iter().map(|&v| char::from(b'0' + v as u8)).collect();
        for mask in 0_u32..32 {
            let sign = if (parity + mask.count_ones() as usize) % 2 == 0 {
                1
            } else {
                -1
            };
            let mut v = Weights::ZERO;
            for &id in rows.next().unwrap() {
                v.add(&values[id]);
            }
            assert!(v.minors.iter().all(|m| m % 81 == 0));
            let degrees = v.minors.map(|m| m / 81);
            write!(out, "g {name} {digits} {mask} {sign}").unwrap();
            for d in degrees {
                write!(out, " {d}").unwrap();
            }
            write!(out, " {}", v.index_square).unwrap();
            for support in 1..32 {
                let poles: i64 = (0..5)
                    .filter(|j| support >> j & 1 == 1)
                    .map(|j| 4 * degrees[j])
                    .sum();
                let anchor = poles - v.tents[support - 1];
                assert!(
                    anchor >= 0 && anchor % 2 == 0,
                    "{name} {digits} {mask} {support}: {anchor}"
                );
                write!(out, " {anchor}").unwrap();
            }
            writeln!(out).unwrap();
        }
    }
    assert!(rows.next().is_none());
    eprintln!(
        "{name} complete: {} distinct right squares, {} box evaluations, 3840 signed permutations",
        keys.len(),
        keys.len() * left.len()
    );
}

fn main() {
    let workers: usize = std::env::args().nth(1).unwrap().parse().unwrap();
    assert!((1..=12).contains(&workers));
    let [z, w] = surfaces();
    let mut output = BufWriter::new(io::stdout().lock());
    for (name, left, right) in [("ZZ", &z, &z), ("ZW", &z, &w), ("WW", &w, &w)] {
        entry(name, left, right, workers, &mut output);
    }
    output.flush().unwrap();
}
