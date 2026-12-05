use ergodis::matrix::Matrix;
use std::io::{self, BufRead};
type Mat = Vec<Vec<i32>>;
fn md(x: i32) -> i32 {
    x.rem_euclid(5)
}
fn pw(mut x: i32, mut n: usize) -> i32 {
    let mut a = 1;
    while n > 0 {
        if n & 1 == 1 {
            a = md(a * x);
        }
        x = md(x * x);
        n /= 2;
    }
    a
}
fn inv(x: i32) -> i32 {
    assert_ne!(md(x), 0);
    pw(x, 3)
}
fn zeros(r: usize, c: usize) -> Mat {
    vec![vec![0; c]; r]
}
fn ident(n: usize) -> Mat {
    let mut a = zeros(n, n);
    for (i, row) in a.iter_mut().enumerate() {
        row[i] = 1;
    }
    a
}
fn trans(a: &Mat) -> Mat {
    (0..a[0].len())
        .map(|j| a.iter().map(|r| r[j]).collect())
        .collect()
}
fn mul(a: &Mat, b: &Mat) -> Mat {
    let mut c = zeros(a.len(), b[0].len());
    for i in 0..a.len() {
        for k in 0..b.len() {
            for j in 0..b[0].len() {
                c[i][j] = md(c[i][j] + a[i][k] * b[k][j]);
            }
        }
    }
    c
}
fn diff(a: &Mat, b: &Mat) -> Mat {
    a.iter()
        .zip(b)
        .map(|(x, y)| x.iter().zip(y).map(|(u, v)| md(u - v)).collect())
        .collect()
}
fn scale(a: &Mat, k: i32) -> Mat {
    a.iter()
        .map(|r| r.iter().map(|v| md(k * v)).collect())
        .collect()
}
fn rank(a: &Mat) -> usize {
    Matrix::new::<5>(
        a.len(),
        a[0].len(),
        a.iter().flatten().map(|&v| md(v) as u8).collect::<Vec<_>>(),
    )
    .unwrap()
    .canonical_row_basis::<5>()
    .unwrap()
    .rows()
}
fn choose(n: usize, k: usize) -> i32 {
    if k > n {
        return 0;
    }
    let mut a = 1;
    for j in 0..k {
        a = a * (n - j) / (j + 1);
    }
    a as i32
}
fn det(g: [i32; 4]) -> i32 {
    md(g[0] * g[3] - g[1] * g[2])
}
fn ginverse(g: [i32; 4]) -> [i32; 4] {
    let d = inv(det(g));
    [md(d * g[3]), md(-d * g[1]), md(-d * g[2]), md(d * g[0])]
}
fn gmul(g: [i32; 4], h: [i32; 4]) -> [i32; 4] {
    [
        md(g[0] * h[0] + g[1] * h[2]),
        md(g[0] * h[1] + g[1] * h[3]),
        md(g[2] * h[0] + g[3] * h[2]),
        md(g[2] * h[1] + g[3] * h[3]),
    ]
}
fn sym(g: [i32; 4], n: usize, twist: i32) -> Mat {
    let mut a = zeros(n + 1, n + 1);
    let factor = pw(det(g), twist.rem_euclid(4) as usize);
    for i in 0..=n {
        for k in 0..=n - i {
            for l in 0..=i {
                let term = choose(n - i, k)
                    * choose(i, l)
                    * pw(g[0], n - i - k)
                    * pw(g[2], k)
                    * pw(g[1], i - l)
                    * pw(g[3], l);
                a[k + l][i] = md(a[k + l][i] + factor * term);
            }
        }
    }
    a
}
fn projection(c: [i32; 4]) -> Mat {
    let mut p = zeros(4, 6);
    for i in 0..4 {
        p[i][i + 1] = c[i];
    }
    p
}
fn generators(conjugate: bool) -> Vec<[i32; 4]> {
    let mut gs = vec![[1, 1, 0, 1], [1, 0, 1, 1], [2, 0, 0, 1]];
    if conjugate {
        let h = [1, 2, 1, 3];
        gs = gs
            .into_iter()
            .map(|g| gmul(gmul(h, g), ginverse(h)))
            .collect();
    }
    gs
}
fn cup(n: usize) -> Mat {
    let mut a = zeros(n + 1, n + 1);
    for i in 0..=n {
        a[i][n - i] = md(if i % 2 == 0 { 1 } else { -1 } * inv(choose(n, i)));
    }
    a
}
fn defects(p: &Mat, twist: i32, conjugate: bool) -> Mat {
    generators(conjugate)
        .iter()
        .flat_map(|&g| diff(&mul(p, &sym(g, 5, -2)), &mul(&sym(g, 3, twist), p)))
        .collect()
}
fn form_constraints(n: usize, reps: &[Mat], characters: &[i32]) -> Mat {
    let pairs: Vec<_> = (0..n)
        .flat_map(|i| (i + 1..n).map(move |j| (i, j)))
        .collect();
    let mut out = Vec::new();
    for (g, &character) in reps.iter().zip(characters) {
        let columns: Vec<_> = pairs
            .iter()
            .map(|&(i, j)| {
                let mut b = zeros(n, n);
                b[i][j] = 1;
                b[j][i] = 4;
                let d = diff(&mul(&mul(&trans(g), &b), g), &scale(&b, character));
                pairs.iter().map(|&(r, s)| d[r][s]).collect::<Vec<_>>()
            })
            .collect();
        for row in 0..pairs.len() {
            out.push(columns.iter().map(|c| c[row]).collect());
        }
    }
    out
}
fn fixed_rank(g: [i32; 4], n: usize, twist: i32) -> usize {
    rank(&diff(&sym(g, n, twist), &ident(n + 1)))
}
fn tensor(g: [i32; 4]) -> Mat {
    let mut r = zeros(32, 32);
    for (i, row) in r.iter_mut().enumerate() {
        for (j, value) in row.iter_mut().enumerate() {
            let mut x = 1;
            for k in 0..5 {
                x = md(x * g[2 * ((i >> k) & 1) + ((j >> k) & 1)]);
            }
            *value = md(x * pw(det(g), 2));
        }
    }
    r
}
fn count(p: i32, a2: i32, a4: i32, a6: i32) -> i32 {
    1 + (0..p)
        .map(|x| {
            (0..p)
                .filter(|&y| (y * y - x * x * x - a2 * x * x - a4 * x - a6).rem_euclid(p) == 0)
                .count() as i32
        })
        .sum::<i32>()
}
fn main() {
    if std::env::args().nth(1).as_deref() == Some("candidate") {
        for line in io::stdin().lock().lines() {
            let a: Vec<i32> = line
                .unwrap()
                .split_whitespace()
                .map(|x| x.parse().unwrap())
                .collect();
            assert_eq!(a.len(), 6);
            println!(
                "{}",
                rank(&defects(
                    &projection([a[0], a[1], a[2], a[3]]),
                    a[4],
                    a[5] != 0
                ))
            );
        }
        return;
    }
    let p = projection([1, 2, 3, 4]);
    let mut w = zeros(6, 2);
    w[0][0] = 1;
    w[5][1] = 1;
    assert_eq!(rank(&p), 4);
    for (name, g) in ["U", "L", "D"].into_iter().zip(generators(false)) {
        let wr = rank(&diff(&mul(&sym(g, 5, -2), &w), &mul(&w, &sym(g, 1, -2))));
        let qr = rank(&diff(&mul(&p, &sym(g, 5, -2)), &mul(&sym(g, 3, -1), &p)));
        assert_eq!((wr, qr), (0, 0));
        println!("generator {name}: W defect={wr}; quotient defect={qr}");
    }
    let mut m_cup = zeros(6, 6);
    for (i, c) in [0, 4, 3, 2, 1, 0].into_iter().enumerate() {
        m_cup[i][5 - i] = c;
    }
    assert_eq!(mul(&mul(&trans(&p), &cup(3)), &p), m_cup);
    assert_eq!(rank(&mul(&m_cup, &w)), 0);
    for (name, n, twist, b) in [
        ("M", 5, -2, m_cup.clone()),
        ("W", 1, -2, cup(1)),
        ("Q", 3, -1, cup(3)),
    ] {
        let gs = generators(false);
        let reps: Vec<_> = gs.iter().map(|&g| sym(g, n, twist)).collect();
        let chars: Vec<_> = gs.iter().map(|&g| det(g)).collect();
        let vars = (n + 1) * n / 2;
        let literal = vars - rank(&form_constraints(n + 1, &reps, &[1, 1, 1]));
        let sim = vars - rank(&form_constraints(n + 1, &reps, &chars));
        let brank = rank(&b);
        assert_eq!((literal, sim), (0, 1));
        for (g, &c) in reps.iter().zip(&chars) {
            assert_eq!(rank(&diff(&mul(&mul(&trans(g), &b), g), &scale(&b, c))), 0);
        }
        println!(
            "forms {name}: literal_dim={literal}; det_dim={sim}; nonzero_rank={brank}; radical_dim={}",
            n + 1 - brank
        );
    }
    println!(
        "five-times cup: rank={}; radical=W; quotient pullback exact",
        rank(&m_cup)
    );
    let f23 = [0, 2, 1, 3];
    for (name, n, t) in [("M", 5, -2), ("W", 1, -2), ("Q", 3, -1)] {
        let r = fixed_rank(f23, n, t);
        assert_eq!(r, n + 1);
        println!("Frob23 {name}: rank(F-I)={r}; fixed_dim=0");
    }
    let dual = scale(&trans(&sym(ginverse(f23), 5, -2)), det(f23));
    assert_eq!(rank(&diff(&dual, &ident(6))), 6);
    assert_eq!(rank(&diff(&tensor(f23), &ident(32))), 32);
    println!("Frob23: dual M fixed_dim=0; twisted tensor rank(F-I)=32");
    for p0 in [17, 23] {
        let e = count(p0, -1, -77, 289);
        let d = count(p0, 1, -1933, 32263);
        assert_eq!((e, d), if p0 == 17 { (12, 24) } else { (21, 27) });
        println!(
            "point counts p={p0}: E={e}; D={d}; traces E={},D={}",
            p0 + 1 - e,
            p0 + 1 - d
        );
    }
    let fw = sym([0, 3, 1, 1], 1, -2);
    let trace = md(fw[0][0] + fw[1][1]);
    let determinant = md(fw[0][0] * fw[1][1] - fw[0][1] * fw[1][0]);
    let discriminant = md(trace * trace - 4 * determinant);
    assert_eq!((trace, determinant, discriminant), (4, 2, 3));
    assert!((0..5).all(|x| md(x * x - trace * x + determinant) != 0));
    println!("Frob17 W: trace=4; determinant=2; discriminant=3; irreducible=true");
    assert_ne!(rank(&defects(&projection([1, 2, 3, 0]), -1, false)), 0);
    assert_ne!(rank(&defects(&p, 0, false)), 0);
    println!("controls: altered map and omitted determinant twist fail equivariance");
}
