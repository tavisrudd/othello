use ergodis::{matrix::Matrix, FieldElement, Prime};
use std::collections::{BTreeMap, BTreeSet};
type Exp = [usize; 5];
type Poly = BTreeMap<Exp, i64>;
fn r(n: i64) -> i64 {
    n.rem_euclid(29)
}
fn inv(n: i64) -> i64 {
    (1..29).find(|x| r(x * n) == 1).unwrap()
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
fn eval(a: &Poly, x: &[i64]) -> i64 {
    let f = |n: i64| FieldElement::<Prime<29>>::new(r(n) as u8).unwrap();
    let mut result = f(0);
    for (e, c) in a {
        let mut term = f(*c);
        for j in 0..5 {
            for _ in 0..e[j] {
                term = term * f(x[j]);
            }
        }
        result = result + term;
    }
    result.value() as i64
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
    Matrix::new::<29>(
        rows,
        cols,
        a.into_iter().map(|v| r(v) as u8).collect::<Vec<_>>(),
    )
    .unwrap()
    .canonical_row_basis::<29>()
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
    fn div(self, b: Self) -> Self {
        Self::new(self.0 * b.1, self.1 * b.0)
    }
    fn pow(self, n: u32) -> Self {
        Self::new(self.0.pow(n), self.1.pow(n))
    }
    fn val(self, p: i128) -> i32 {
        fn v(mut n: i128, p: i128) -> i32 {
            assert_ne!(n, 0);
            let mut a = 0;
            while n % p == 0 {
                n /= p;
                a += 1;
            }
            a
        }
        v(self.0, p) - v(self.1, p)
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
fn show(name: &str, q: Q) {
    println!("rational,{name},{},{}", q.0, q.1);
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
        last.insert(e, 28);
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
    let mut cubic = p3.clone();
    sum(&mut cubic, &g, -6);
    let quadrics: Vec<_> = (0..5).map(|i| diff(&cubic, i)).collect();
    let columns: Vec<Exp> = mons(6, 5)
        .into_iter()
        .map(|v| v.try_into().unwrap())
        .collect();
    let mut matrix = vec![];
    for q in &quadrics {
        for mon in mons(4, 5) {
            let mut row = vec![0; 210];
            for (e, a) in q {
                let product = std::array::from_fn(|j| e[j] + mon[j]);
                row[columns.binary_search(&product).unwrap()] = *a;
            }
            matrix.push(row);
        }
    }
    let indices: Vec<Vec<usize>> = include_str!("minor-indices.txt")
        .lines()
        .map(|l| l.split_whitespace().map(|s| s.parse().unwrap()).collect())
        .collect();
    let minor: Vec<Vec<_>> = indices[0]
        .iter()
        .map(|&i| indices[1].iter().map(|&j| matrix[i][j]).collect())
        .collect();
    assert_eq!(
        rank(204, 204, minor.iter().flatten().copied().collect()),
        204
    );
    let determinant = det(minor);
    println!("minor,204,{determinant}");
    for family in [6, 10] {
        let nodes: Vec<Vec<i64>> = if family == 6 {
            (0..6)
                .map(|i| (0..6).map(|j| if i == j { -5 } else { 1 }).collect())
                .collect()
        } else {
            let mut n = vec![];
            for a in 1..6 {
                for b in a + 1..6 {
                    n.push(
                        (0..6)
                            .map(|j| if [0, a, b].contains(&j) { 1 } else { -1 })
                            .collect(),
                    );
                }
            }
            n
        };
        let t = if family == 6 { -6 } else { 0 };
        let mut f = p3.clone();
        sum(&mut f, &g, t);
        let dq: Vec<_> = (0..5).map(|i| diff(&f, i)).collect();
        for (index, node) in nodes.iter().enumerate() {
            assert_eq!(eval(&f, node), 0);
            for q in &dq {
                assert_eq!(eval(q, node), 0);
            }
            let h = (0..5)
                .flat_map(|i| {
                    (0..5).map({
                        let dq = &dq;
                        move |j| eval(&diff(&dq[i], j), node)
                    })
                })
                .collect();
            assert_eq!(rank(5, 5, h), 4);
            let smooth = eval(&g, node);
            assert_ne!(smooth, 0);
            let onbase = node[0] == 0
                && node[1] == 0
                && r(node[2] + node[5]) == 0
                && r(node[3] + node[4]) == 0;
            assert!(!onbase);
            println!("node,{family},{index},hessian_rank=4,smoothing={smooth},base_avoided=1");
        }
        let mut secants = 0;
        for i in 0..nodes.len() {
            for j in i + 1..nodes.len() {
                for k in j + 1..nodes.len() {
                    let data = [
                        nodes[i][..5].to_vec(),
                        nodes[j][..5].to_vec(),
                        nodes[k][..5].to_vec(),
                    ]
                    .concat();
                    assert_eq!(rank(3, 5, data), 3);
                }
                for lambda in 0..29 {
                    let point: Vec<_> =
                        (0..6).map(|k| nodes[i][k] + lambda * nodes[j][k]).collect();
                    assert_eq!(eval(&f, &point), 0);
                }
                secants += 1;
                for control in 0..2 {
                    let mut point: Vec<_> = (0..6).map(|k| nodes[i][k] + nodes[j][k]).collect();
                    point[0] += control;
                    point[5] -= control;
                    let residual = eval(&f, &point);
                    println!(
                        "case,{family},{i},{j},{control},{residual},{}",
                        u8::from(residual == 0)
                    );
                }
            }
        }
        assert_eq!(secants, if family == 6 { 15 } else { 45 });
        println!("secants,{family},{secants},no_collinear_triples=1");
    }
    let f = |n: i64| FieldElement::<Prime<29>>::new(r(n) as u8).unwrap();
    let x = f(15);
    assert_eq!((x * x * x + f(-3024) * x + f(-26136)).value(), 0);
    assert_eq!((f(3) * x * x + f(-3024)).value(), 0);
    assert_eq!((f(4) * f(4)).value(), (f(3) * x).value());
    println!("split_target,double_root=15,slopes=4:25");
    for sign in [1, -1] {
        println!(
            "marking,{sign},six_leading={},ten_leading={}",
            r(-6 * sign),
            r(6 * sign * inv(27))
        );
    }
    let u = Q::new(3, 2);
    let z = i(261);
    let w = Q::new(81, 29);
    let scale = i(96);
    let c = i(3).mul(u).div(z);
    assert_eq!(c, Q(1, 58));
    assert_eq!(c.val(29), -1);
    let a = i(-27)
        .mul(z.add(i(-5)).pow(2))
        .mul(z.add(i(27)))
        .mul(z.add(i(243)));
    let b = i(54)
        .mul(z.add(i(-5)).pow(3))
        .mul(z.add(i(27)))
        .mul(z.pow(2).add(i(-486).mul(z)).add(i(-19683)));
    assert_eq!(
        (a.div(scale.pow(4)), b.div(scale.pow(6))),
        (i(-3024), i(-26136))
    );
    let jz = z.add(i(243)).pow(3).mul(z.add(i(27))).div(z.pow(3));
    let jw = w.add(i(243)).pow(3).mul(w.add(i(27))).div(w.pow(3));
    assert_eq!((jz.val(29), jw.val(29)), (-3, -1));
    let zr = i(1).div(w);
    assert_eq!(zr.val(29), 1);
    println!("traits,v29z=1,v29w=-1,v29c=-1,minimal_root_chart=1/w,v29jEz=-3,v29jEw=-1,s_periods=6:2,short_scale=96");
    let ra = i(-27)
        .mul(w.add(i(-5)).pow(2))
        .mul(w.add(i(3)))
        .mul(w.add(i(27)))
        .div(w.pow(4));
    let rb = i(54)
        .mul(w.add(i(-5)).pow(3))
        .mul(w.add(i(27)))
        .mul(w.pow(2).add(i(18).mul(w)).add(i(-27)))
        .div(w.pow(6));
    let rd = i(-16).mul(i(4).mul(ra.pow(3)).add(i(27).mul(rb.pow(2))));
    assert_eq!(
        (ra.residue::<29>(), rb.residue::<29>(), rd.val(29)),
        (2, 25, 3)
    );
    println!("root_infinity_model,A_mod29=2,B_mod29=25,v29Delta=3,scale=w");
    show("jEz", jz);
    show("jEw", jw);
}
