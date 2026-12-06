use ergodis::{matrix::Matrix, FieldElement, Prime};
use std::collections::{BTreeMap, BTreeSet};
type Exp = [usize; 5];
type Poly = BTreeMap<Exp, i64>;
fn r(n: i64) -> i64 {
    n.rem_euclid(5)
}
fn inv(n: i64) -> i64 {
    (1..5).find(|x| r(x * n) == 1).unwrap()
}
fn mul(a: &Poly, b: &Poly) -> Poly {
    let mut c = Poly::new();
    for (x, u) in a {
        for (y, v) in b {
            let e = std::array::from_fn(|k| x[k] + y[k]);
            *c.entry(e).or_default() += u * v;
        }
    }
    for v in c.values_mut() {
        *v = r(*v);
    }
    c
}
fn sum(c: &mut Poly, a: &Poly, scale: i64) {
    for (e, v) in a {
        *c.entry(*e).or_default() = r(c.get(e).unwrap_or(&0) + scale * v);
    }
}
fn diff(a: &Poly, i: usize) -> Poly {
    a.iter()
        .filter(|(e, _)| e[i] > 0)
        .map(|(e, v)| {
            let mut f = *e;
            f[i] -= 1;
            (f, r(v * e[i] as i64))
        })
        .collect()
}

fn mons(d: usize, n: usize) -> Vec<Vec<usize>> {
    if n == 1 {
        return vec![vec![d]];
    }
    let mut v = vec![];
    for k in 0..=d {
        for t in mons(d - k, n - 1) {
            let mut e = vec![k];
            e.extend(t);
            v.push(e);
        }
    }
    v
}
fn rank(rows: usize, cols: usize, a: Vec<i64>) -> usize {
    Matrix::new::<5>(
        rows,
        cols,
        a.into_iter().map(|v| r(v) as u8).collect::<Vec<_>>(),
    )
    .unwrap()
    .canonical_row_basis::<5>()
    .unwrap()
    .rows()
}
fn det(mut a: Vec<Vec<i64>>) -> i64 {
    let n = a.len();
    let mut d = 1;
    for j in 0..n {
        let k = (j..n).find(|&k| a[k][j] != 0).unwrap();
        if k != j {
            a.swap(k, j);
            d = r(-d);
        }
        let p = a[j][j];
        d = r(d * p);
        for i in j + 1..n {
            let f = r(a[i][j] * inv(p));
            for h in j..n {
                a[i][h] = r(a[i][h] - f * a[j][h]);
            }
        }
    }
    d
}
fn gcd(mut a: i128, mut b: i128) -> i128 {
    while b != 0 {
        (a, b) = (b, a % b);
    }
    a.abs()
}
#[derive(Clone, Copy, Debug, PartialEq)]
struct Q(i128, i128);
impl Q {
    fn new(n: i128, d: i128) -> Self {
        assert_ne!(d, 0);
        let g = gcd(n, d) * d.signum();
        Self(n / g, d / g)
    }
    fn add(self, b: Self) -> Self {
        Self::new(self.0 * b.1 + b.0 * self.1, self.1 * b.1)
    }
    fn mul(self, b: Self) -> Self {
        Self::new(self.0 * b.0, self.1 * b.1)
    }

    fn pow(self, n: u32) -> Self {
        Self::new(self.0.pow(n), self.1.pow(n))
    }

    fn residue<const P: u8>(self) -> u8 {
        let e = |n: i128| FieldElement::<Prime<P>>::new(n.rem_euclid(P as i128) as u8).unwrap();
        assert_ne!(self.1.rem_euclid(P as i128), 0);
        let mut inv = e(1);
        for _ in 0..P - 2 {
            inv = inv * e(self.1);
        }
        (e(self.0) * inv).value()
    }
}
fn i(n: i128) -> Q {
    Q::new(n, 1)
}

#[derive(Clone, Copy)]
struct A(Q, Q);
impl A {
    fn new(n: i128) -> Self {
        Self(i(n), i(0))
    }
    fn add(self, b: Self) -> Self {
        Self(self.0.add(b.0), self.1.add(b.1))
    }
    fn mul(self, b: Self) -> Self {
        Self(
            self.0.mul(b.0).add(i(29).mul(self.1.mul(b.1))),
            self.0.mul(b.1).add(self.1.mul(b.0)),
        )
    }
    fn scale(self, n: i128) -> Self {
        self.mul(Self::new(n))
    }
    fn pow(self, n: u32) -> Self {
        let mut r = Self::new(1);
        for _ in 0..n {
            r = r.mul(self);
        }
        r
    }
    fn norm(self) -> Q {
        self.0.pow(2).add(i(-29).mul(self.1.pow(2)))
    }
}
fn disc(f: &[A]) -> A {
    let (a, b, c, d) = (f[0], f[1], f[2], f[3]);
    a.mul(b)
        .mul(c)
        .mul(d)
        .scale(18)
        .add(b.pow(3).mul(d).scale(-4))
        .add(b.pow(2).mul(c.pow(2)))
        .add(a.mul(c.pow(3)).scale(-4))
        .add(a.pow(2).mul(d.pow(2)).scale(-27))
}
fn invariants(name: &str, s: A) {
    let f = [
        A::new(2),
        A::new(3).add(s.scale(-1)),
        A::new(-3).add(s.scale(-1)),
        A::new(-2),
    ];
    let linear = [
        [s.add(A::new(-1)), A::new(-2)],
        [A::new(2), s.add(A::new(1))],
        [s.scale(-1).add(A::new(-1)), A::new(1).add(s.scale(-1))],
    ];
    let mut p = vec![A::new(1)];
    for l in linear {
        let mut out = vec![A::new(0); p.len() + 1];
        for (j, x) in p.iter().enumerate() {
            for k in 0..2 {
                out[j + k] = out[j + k].add(x.mul(l[k]));
            }
        }
        p = out;
    }
    let k: Vec<_> = f.iter().zip(p).map(|(x, y)| x.scale(4).add(y)).collect();
    for (label, value) in [
        ("discF", disc(&f)),
        ("discK", disc(&k)),
        (
            "resX",
            f[0].mul(linear[0][1].scale(-1).pow(3))
                .add(f[1].mul(linear[0][1].pow(2)).mul(linear[0][0]))
                .add(f[2].mul(linear[0][1].scale(-1)).mul(linear[0][0].pow(2)))
                .add(f[3].mul(linear[0][0].pow(3))),
        ),
        (
            "resY",
            f[0].mul(linear[1][1].scale(-1).pow(3))
                .add(f[1].mul(linear[1][1].pow(2)).mul(linear[1][0]))
                .add(f[2].mul(linear[1][1].scale(-1)).mul(linear[1][0].pow(2)))
                .add(f[3].mul(linear[1][0].pow(3))),
        ),
        (
            "resW",
            f[0].mul(linear[2][1].scale(-1).pow(3))
                .add(f[1].mul(linear[2][1].pow(2)).mul(linear[2][0]))
                .add(f[2].mul(linear[2][1].scale(-1)).mul(linear[2][0].pow(2)))
                .add(f[3].mul(linear[2][0].pow(3))),
        ),
    ] {
        let norm = value.norm();
        assert_ne!(norm.0, 0);
        println!("norm,{name},{label},{},{}", norm.0, norm.1);
    }
}
fn main() {
    let iv5 = |a: i64| (1..5).find(|b| (a * b) % 5 == 1).unwrap();
    let mut triples = BTreeSet::new();
    for a in 0..5 {
        for b in 0..5 {
            for c in 0..5 {
                for d in 0..5 {
                    if (a * d - b * c as i64).rem_euclid(5) != 1 {
                        continue;
                    }
                    let mut v = vec![];
                    for x in [5, 0, 1] {
                        let y = if x == 5 {
                            if c == 0 {
                                5
                            } else {
                                a * iv5(c) % 5
                            }
                        } else {
                            let den = (c * x + d) % 5;
                            if den == 0 {
                                5
                            } else {
                                (a * x + b) * iv5(den) % 5
                            }
                        };
                        v.push(y as usize);
                    }
                    v.sort();
                    triples.insert([v[0], v[1], v[2]]);
                }
            }
        }
    }
    assert_eq!(triples.len(), 10);
    let labels = [5, 0, 1, 2, 3, 4];
    let mut coordinates = vec![];
    for j in 0..5 {
        let mut p = Poly::new();
        let mut e = [0; 5];
        e[j] = 1;
        p.insert(e, 1);
        coordinates.push(p);
    }
    let mut last = Poly::new();
    for j in 0..5 {
        let mut e = [0; 5];
        e[j] = 1;
        last.insert(e, 4);
    }
    coordinates.push(last);
    let mut p3 = Poly::new();
    for p in &coordinates {
        sum(&mut p3, &mul(&mul(p, p), p), 1);
    }
    let mut g = Poly::new();
    for triple in triples {
        let mut p = Poly::from([([0; 5], 1)]);
        for label in triple {
            p = mul(
                &p,
                &coordinates[labels.iter().position(|&x| x == label).unwrap()],
            );
        }
        sum(&mut g, &p, 1);
    }

    for (name, mark) in [("s+", 1), ("s-", -1), ("r+", 2), ("r-", -2)] {
        for control in 0..2 {
            let mut f = Poly::new();
            if control == 0 {
                sum(&mut f, &p3, mark - 1);
                sum(&mut f, &g, 6);
            }
            let columns: Vec<Exp> = mons(6, 5)
                .into_iter()
                .map(|v| v.try_into().unwrap())
                .collect();
            let mut values = vec![];
            for j in 0..5 {
                let q = diff(&f, j);
                for mon in mons(4, 5) {
                    let mut row = vec![0; 210];
                    for (e, a) in &q {
                        let product = std::array::from_fn(|k| e[k] + mon[k]);
                        row[columns.binary_search(&product).unwrap()] = *a;
                    }
                    values.extend(row);
                }
            }
            let result = rank(350, 210, values);
            assert_eq!(result, if control == 0 { 210 } else { 0 });
            println!("case,{name},{control},{result},{}", u8::from(result == 210));
        }
    }
    println!("p5,homogeneous_markings=1:4:2:3,all_four_rank=210,includes_infinity_chart=1");
    invariants("s", A(i(0), i(3)));
    invariants("r", A(i(0), Q::new(9, 29)));
    let u = Q::new(3, 2);
    let z = i(261);
    let w = Q::new(81, 29);
    let c = Q::new(1, 58);
    let delta = i(-16).mul(i(4).mul(i(-3024).pow(3)).add(i(27).mul(i(-26136).pow(2))));
    assert_eq!(
        (
            u.residue::<5>(),
            z.residue::<5>(),
            w.residue::<5>(),
            c.residue::<5>(),
            delta.residue::<5>()
        ),
        (4, 1, 4, 2, 4)
    );
    for t in [z, w] {
        assert_ne!(t.mul(t.add(i(-5))).mul(t.add(i(27))).residue::<5>(), 0);
    }
    for q in [
        u.pow(2).add(i(-5)),
        i(5).mul(u.pow(2)).add(i(-729)),
        u.pow(2).add(i(-27)),
    ] {
        assert_ne!(q.residue::<5>(), 0);
    }
    let coordinate = vec![
        vec![1, 0, 1, 0, 0],
        vec![1, 0, -1, 0, 0],
        vec![0, 1, 0, 1, 0],
        vec![-1, -1, 0, 0, 1],
        vec![-1, -1, 0, 0, -1],
    ];
    assert_eq!(det(coordinate), 1);
    println!("charts5,u=4,z=1,w=4,c=2,Delta_min=4,all_cusp_and_parameter_factors_units=1,coordinate_det_mod5=1");
}
