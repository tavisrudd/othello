// genera.rs: the Ergodis route to the output of genera.py.
// Independent code: the three coset sets of SL_2(F_l) (P^1(F_l), unordered pairs of distinct
// points, conjugate pairs of P^1(F_{l^2}) - P^1(F_l)) and the Moebius actions are written here
// afresh; fixed points and orbit counts of S, ST and T come from the Ergodis orbit compiler
// (group_action::compile_permutation_orbits; a fixed point is an orbit of size one), not from a
// hand-written cycle walk. The closed-formula values are recomputed from the formulas.
use ergodis::group_action::{compile_permutation_orbits, ExplicitPermutationAction};
use std::collections::HashMap;

fn leg(a: i64, p: i64) -> i64 {
    let a = a.rem_euclid(p);
    if a == 0 { return 0; }
    if powm(a, (p - 1) / 2, p) == 1 { 1 } else { -1 }
}
fn powm(mut b: i64, mut e: i64, p: i64) -> i64 {
    let mut r = 1; b = b.rem_euclid(p);
    while e > 0 { if e & 1 == 1 { r = r * b % p; } b = b * b % p; e >>= 1; }
    r
}
fn inv(a: i64, p: i64) -> i64 { powm(a, p - 2, p) }

// P^1(F_p): code p for infinity, x for (x:1)
fn mob1(m: [i64; 4], z: i64, p: i64) -> i64 {
    let (num, den) = if z == p { (m[0], m[2]) } else { ((m[0] * z + m[1]).rem_euclid(p), (m[2] * z + m[3]).rem_euclid(p)) };
    if den.rem_euclid(p) == 0 { p } else { num.rem_euclid(p) * inv(den, p) % p }
}
// F_{p^2} = F_p[r]/(r^2 - n)
fn mob2(m: [i64; 4], z: (i64, i64), p: i64, n: i64) -> (i64, i64) {
    let num = ((m[0] * z.0 + m[1]).rem_euclid(p), (m[0] * z.1).rem_euclid(p));
    let den = ((m[2] * z.0 + m[3]).rem_euclid(p), (m[2] * z.1).rem_euclid(p));
    let norm = (den.0 * den.0 - n * den.1 * den.1).rem_euclid(p);
    let ni = inv(norm, p);
    let di = (den.0 * ni % p, (-den.1).rem_euclid(p) * ni % p);
    ((num.0 * di.0 + n * num.1 % p * di.1).rem_euclid(p), (num.0 * di.1 + num.1 * di.0).rem_euclid(p))
}

fn stats(images_per_gen: &[Vec<u32>]) -> Vec<(usize, usize)> {
    // for each generator separately: (fixed points, number of orbits)
    images_per_gen.iter().map(|img| {
        let action = ExplicitPermutationAction::new(img.len(), img.clone()).unwrap();
        let orb = compile_permutation_orbits(&action).unwrap();
        let o = orb.point_orbits();
        let mut size: HashMap<u32, usize> = HashMap::new();
        for &x in o.iter() { *size.entry(x).or_insert(0) += 1; }
        (size.values().filter(|&&s| s == 1).count(), size.len())
    }).collect()
}

fn main() {
    let primes: Vec<i64> = (5..62).filter(|&p| (2..p).all(|q| p % q != 0)).collect();
    let mut rows: Vec<String> = Vec::new();
    let mut all = true;
    for &p in &primes {
        let n = (2..p).find(|&x| leg(x, p) == -1).unwrap();
        let s = [0, p - 1, 1, 0]; let st = [0, p - 1, 1, 1]; let t = [1, 1, 0, 1];
        let pts: Vec<i64> = (0..=p).collect();
        let mut pairs: Vec<(i64, i64)> = Vec::new();
        for i in 0..=p { for j in (i + 1)..=p { pairs.push((i, j)); } }
        let pidx: HashMap<(i64, i64), u32> = pairs.iter().enumerate().map(|(k, &q)| (q, k as u32)).collect();
        let mut ns: Vec<(i64, i64)> = Vec::new();
        for x in 0..p { for y in 1..=((p - 1) / 2) { ns.push((x, y)); } }
        let mut nidx: HashMap<(i64, i64), u32> = HashMap::new();
        for (k, &(x, y)) in ns.iter().enumerate() { nidx.insert((x, y), k as u32); nidx.insert((x, (-y).rem_euclid(p)), k as u32); }
        let e1 = leg(-1, p); let e3 = leg(-3, p);
        let formula = [(p - 6 - 3 * e1 - 4 * e3) / 12, (p * p - 8 * p + 11 - 4 * e3) / 24, (p * p - 10 * p + 23 + 6 * e1 + 4 * e3) / 24];
        let mut per_curve: Vec<Vec<Vec<u32>>> = vec![Vec::new(), Vec::new(), Vec::new()];
        for m in [s, st, t] {
            per_curve[0].push(pts.iter().map(|&z| mob1(m, z, p) as u32).collect());
            per_curve[1].push(pairs.iter().map(|&(a, b)| {
                let (x, y) = (mob1(m, a, p), mob1(m, b, p));
                pidx[&(x.min(y), x.max(y))]
            }).collect());
            per_curve[2].push(ns.iter().map(|&z| nidx[&mob2(m, z, p, n)]).collect());
        }
        for (k, name) in ["X0", "Xsp+", "Xns+"].iter().enumerate() {
            let d = per_curve[k][0].len() as i64;
            let st3 = stats(&per_curve[k]);
            let (e2, e3c, einf) = (st3[0].0 as i64, st3[1].0 as i64, st3[2].1 as i64);
            let tg = 12 + d - 3 * e2 - 4 * e3c - 6 * einf;
            assert!(tg % 12 == 0);
            let g = tg / 12;
            let ok = g == formula[k];
            all &= ok;
            rows.push(format!("{{\"agree\":{},\"curve\":\"{}\",\"d\":{},\"e2\":{},\"e3\":{},\"einf\":{},\"formula\":{},\"genus\":{},\"l\":{}}}",
                ok, name, d, e2, e3c, einf, formula[k], g, p));
        }
    }
    println!("{{\"all_agree\":{},\"rows\":[{}]}}", all, rows.join(","));
}
