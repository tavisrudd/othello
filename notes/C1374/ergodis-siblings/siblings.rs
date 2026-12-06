//! Point counts of the root models at the sibling parameters of the 23-adic
//! tower, over F_529 = F_23[i]/(i^2+1), with the quadratic-character census of
//! native Ergodis over the prime field F_23.
//!
//! For a in F_529, chi_529(a) = chi_23(Norm a), so for f(x) = x^3 + A x + B
//! the sum over x = x0 + x1 i in F_529 of chi_529(f(x)) is the sum over x0 in
//! F_23 of the Ergodis census over x1 of the degree-six F_23-polynomial
//! Norm(f(x0 + x1 i)). Root finding in F_529 is outside Ergodis (its finite
//! fields have order at most 256) and is done here by exhaustion.
use ergodis::PrimeQuadraticCharacter;

const P: i64 = 23;
type G = (i64, i64); // a + b i

fn md(x: i64) -> i64 { x.rem_euclid(P) }
fn c(x: i64) -> G { (md(x), 0) }
fn add(a: G, b: G) -> G { (md(a.0 + b.0), md(a.1 + b.1)) }
fn mul(a: G, b: G) -> G { (md(a.0 * b.0 - a.1 * b.1), md(a.0 * b.1 + a.1 * b.0)) }
fn pow(mut a: G, mut n: u64) -> G {
    let mut r = (1, 0);
    while n > 0 { if n & 1 == 1 { r = mul(r, a); } a = mul(a, a); n >>= 1; }
    r
}
fn inv(a: G) -> G { assert!(a != (0, 0)); pow(a, (P * P - 2) as u64) }
fn horner(cs: &[i64], x: G) -> G { cs.iter().rev().fold((0, 0), |r, &k| add(mul(r, x), c(k))) }

/// Short Weierstrass coefficients of the root model R_t.
fn root_model(t: G) -> (G, G) {
    let d = add(t, c(-5));
    let a = mul(c(-27), mul(mul(d, d), mul(add(t, c(3)), add(t, c(27)))));
    let b = mul(c(54), mul(pow(d, 3), mul(add(t, c(27)), horner(&[-27, 18, 1], t))));
    (a, b)
}

/// Polynomial product with F_529 coefficients, ascending.
fn pmul(u: &[G], v: &[G]) -> Vec<G> {
    let mut r = vec![(0, 0); u.len() + v.len() - 1];
    for (i, &x) in u.iter().enumerate() { for (j, &y) in v.iter().enumerate() { r[i + j] = add(r[i + j], mul(x, y)); } }
    r
}

/// Sum over F_529 of chi_529(x^3 + A x + B), through Ergodis censuses.
fn character_sum(chi: &PrimeQuadraticCharacter, a: G, b: G) -> i64 {
    let mut total = 0;
    for x0 in 0..P {
        // x = x0 + x1 i as a polynomial in x1.
        let x = [(x0, 0), (0, 1)];
        let x3 = pmul(&pmul(&x, &x), &x);
        let mut f = x3.clone();
        let ax = pmul(&[a], &x);
        for k in 0..ax.len() { f[k] = add(f[k], ax[k]); }
        f[0] = add(f[0], b);
        let conj: Vec<G> = f.iter().map(|&(re, im)| (re, md(-im))).collect();
        let norm = pmul(&f, &conj);
        let coeffs: Vec<i128> = norm.iter().map(|&(re, im)| { assert_eq!(im, 0); i128::from(re) }).collect();
        let reduced = chi.reduce_coefficients(&coeffs);
        total += chi.polynomial_census_reduced(&reduced).expect("census").sum();
    }
    total
}

fn show(z: G) -> String {
    match z { (re, 0) => format!("{re}"), (re, im) => format!("{re}+{im}i") }
}

fn main() {
    let chi = PrimeQuadraticCharacter::new(P as u32).expect("odd prime");
    println!("{{");
    println!(" \"field\": \"F_529 = F_23[i]/(i^2+1)\",");
    println!(" \"steps\": [");
    let steps = [9i64, 1, 13];
    for (n, &t) in steps.iter().enumerate() {
        let tt = c(t);
        // J_3(t) = (t+27)(t+3)^3/t; quartic (X+27)(X+243)^3 - J_3(t) X^3.
        let j3 = mul(mul(add(tt, c(27)), pow(add(tt, c(3)), 3)), inv(tt));
        let fricke = mul(c(729), inv(tt));
        let mut roots = Vec::new();
        for re in 0..P { for im in 0..P {
            let x = (re, im);
            let q = add(mul(add(x, c(27)), pow(add(x, c(243)), 3)), mul(c(-1), mul(j3, pow(x, 3))));
            if q == (0, 0) { roots.push(x); }
        } }
        assert_eq!(roots.len(), 4, "squarefree quartic");
        assert!(roots.contains(&fricke));
        let forward: Vec<G> = roots.iter().copied().filter(|&x| x != fricke).collect();
        let rational: Vec<G> = forward.iter().copied().filter(|x| x.1 == 0).collect();
        assert_eq!(rational.len(), 1);
        println!("  {{\"t\": \"{}\", \"fricke\": \"{}\", \"forward_F23\": \"{}\", \"siblings\": [", t, show(fricke), show(rational[0]));
        let siblings: Vec<G> = forward.iter().copied().filter(|x| x.1 != 0).collect();
        for (k, &z) in siblings.iter().enumerate() {
            let (a, b) = root_model(z);
            let disc = add(mul(c(4), pow(a, 3)), mul(c(27), mul(b, b)));
            assert!(disc != (0, 0), "nonsingular");
            let count = P * P + 1 + character_sum(&chi, a, b);
            let comma = if k + 1 < siblings.len() { "," } else { "" };
            println!("   {{\"t\": \"{}\", \"points_F529\": {}, \"trace_F529\": {}}}{}", show(z), count, P * P + 1 - count, comma);
        }
        let comma = if n + 1 < steps.len() { "," } else { "" };
        println!("  ]}}{comma}");
    }
    println!(" ]");
    println!("}}");
}
