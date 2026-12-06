//! Census of short Weierstrass curves y^2 = x^3 + A x + B over F_23 with the
//! quadratic-character census of native Ergodis.
//!
//! For each pair (A, B) with 4A^3 + 27B^2 != 0 the trace is
//! a = -sum_{x in F_23} chi(x^3 + A x + B), so #E(F_23) = 24 - a, and
//! j = 1728 * 4A^3 / (4A^3 + 27B^2). Every character sum is one call of
//! `polynomial_census_reduced` on the coefficient vector of the cubic; the
//! curves E and E' are counted directly from their long-form cubics
//! x^3 - x^2 + a4 x + a6 (no a1, a3 terms), so no change of model is needed.
use std::collections::BTreeMap;

use ergodis::PrimeQuadraticCharacter;

const P: i64 = 23;

fn md(x: i64) -> i64 { x.rem_euclid(P) }
fn pw(mut a: i64, mut n: u64) -> i64 {
    let mut r = 1;
    a = md(a);
    while n > 0 { if n & 1 == 1 { r = md(r * a); } a = md(a * a); n >>= 1; }
    r
}
fn inv(a: i64) -> i64 { assert!(md(a) != 0); pw(a, (P - 2) as u64) }

/// Sum over F_23 of chi(c0 + c1 x + c2 x^2 + c3 x^3), through the Ergodis census.
fn character_sum(chi: &PrimeQuadraticCharacter, coeffs: &[i64]) -> i64 {
    let cs: Vec<i128> = coeffs.iter().map(|&k| i128::from(md(k))).collect();
    let reduced = chi.reduce_coefficients(&cs);
    chi.polynomial_census_reduced(&reduced).expect("census").sum()
}

fn disc(a: i64, b: i64) -> i64 { md(4 * pw(a, 3) + 27 * b * b) }

fn hist<K: std::fmt::Display>(h: &BTreeMap<K, u32>) -> String {
    let body: Vec<String> = h.iter().map(|(k, v)| format!("\"{k}\": {v}")).collect();
    format!("{{{}}}", body.join(", "))
}

fn main() {
    let chi = PrimeQuadraticCharacter::new(P as u32).expect("odd prime");
    let mut nonsingular = 0u32;
    let mut traces: BTreeMap<i64, u32> = BTreeMap::new();
    let mut j_plus: BTreeMap<i64, u32> = BTreeMap::new();
    let mut j_minus: BTreeMap<i64, u32> = BTreeMap::new();
    let mut traces_j: BTreeMap<i64, u32> = BTreeMap::new();
    for a in 0..P {
        for b in 0..P {
            let d = disc(a, b);
            if d == 0 { continue; }
            nonsingular += 1;
            let tr = -character_sum(&chi, &[b, a, 0, 1]);
            let j = md(1728 * 4 * pw(a, 3) % P * inv(d));
            *traces.entry(tr).or_default() += 1;
            if tr == 3 { *j_plus.entry(j).or_default() += 1; }
            if tr == -3 { *j_minus.entry(j).or_default() += 1; }
            if [12, 15, 21].contains(&j) { *traces_j.entry(tr).or_default() += 1; }
        }
    }
    let j_set: Vec<String> = j_plus.keys().chain(j_minus.keys()).copied()
        .collect::<std::collections::BTreeSet<i64>>().iter().map(|j| j.to_string()).collect();

    println!("{{");
    println!(" \"field\": \"F_23\",");
    println!(" \"nonsingular_pairs\": {nonsingular},");
    println!(" \"trace_histogram\": {},", hist(&traces));
    println!(" \"j_histogram_trace_plus3\": {},", hist(&j_plus));
    println!(" \"j_histogram_trace_minus3\": {},", hist(&j_minus));
    println!(" \"trace_histogram_j_in_12_15_21\": {},", hist(&traces_j));
    println!(" \"j_values_with_trace_pm3\": [{}],", j_set.join(", "));

    // Root model R_t: A = -27 d^2 (t+3)(t+27), B = 54 d^3 (t+27)(t^2+18t-27), d = t-5.
    println!(" \"root_model\": [");
    let ts = [9i64, 1, 13, 16, 3, 12];
    for (n, &t) in ts.iter().enumerate() {
        let d = t - 5;
        let a = md(-27 * md(d * d) * md((t + 3) * (t + 27)));
        let b = md(54 * pw(d, 3) % P * md(t + 27) % P * md(t * t + 18 * t - 27));
        let comma = if n + 1 < ts.len() { "," } else { "" };
        if disc(a, b) == 0 {
            println!("  {{\"t\": {t}, \"A\": {a}, \"B\": {b}, \"singular\": true}}{comma}");
        } else {
            let tr = -character_sum(&chi, &[b, a, 0, 1]);
            let j = md(1728 * 4 * pw(a, 3) % P * inv(disc(a, b)));
            println!("  {{\"t\": {t}, \"A\": {a}, \"B\": {b}, \"j\": {j}, \"trace\": {tr}}}{comma}");
        }
    }
    println!(" ],");

    // Long-form models with a1 = a3 = 0: y^2 = x^3 + a2 x^2 + a4 x + a6.
    let curves = [("E: y^2 = x^3 - x^2 - 77x + 289", [289i64, -77, -1, 1]),
                  ("E': y^2 = x^3 - x^2 + 3x + 1", [1, 3, -1, 1])];
    println!(" \"curves\": [");
    for (n, (name, cs)) in curves.iter().enumerate() {
        let (d0, c1, b2) = (cs[0], cs[1], cs[2]);
        let cubic_disc = md(b2 * b2 * c1 * c1 - 4 * c1 * c1 * c1 - 4 * b2 * b2 * b2 * d0
            - 27 * d0 * d0 + 18 * b2 * c1 * d0);
        assert!(cubic_disc != 0, "good reduction at 23");
        let tr = -character_sum(&chi, cs);
        let comma = if n + 1 < curves.len() { "," } else { "" };
        println!("  {{\"model\": \"{name}\", \"trace\": {tr}, \"points\": {}}}{comma}", P + 1 - tr);
    }
    println!(" ]");
    println!("}}");
}
