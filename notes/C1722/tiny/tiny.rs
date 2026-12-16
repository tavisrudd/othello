use ergodis_modular::primality::jacobi_symbol;
use ergodis_symmetric_power_l::{curve::Curve, sieve::primes_below, trace::TraceWorkspace};

fn order(a: u64) -> u32 {
    let mut x = 1;
    for i in 1..=28 {
        x = x * a % 29;
        if x == 1 {
            return i;
        }
    }
    unreachable!()
}

fn det(p: i64, s: i64) -> i64 {
    let s3 = (s.pow(3) - 3 * p * s).rem_euclid(29);
    let s5 = (s.pow(5) - 5 * p * s.pow(3) + 5 * p * p * s).rem_euclid(29);
    let inv = (1..29).find(|n| (n * p) % 29 == 1).unwrap();
    ((1 + p - s) * (1 + p - s3 * inv) * (1 + p - s5 * inv * inv)).rem_euclid(29)
}
fn main() {
    let c = Curve::new([0, -1, 0, -77, 289]).unwrap();
    let mut ws = TraceWorkspace::new(139);
    println!("prime,trace,order,chi3,det,det_neg,det_twist3,adjoint_fixed,t6_minus1");
    for p in primes_below(139) {
        if [2, 3, 5, 11, 29, 61].contains(&p)
            || jacobi_symbol(5, p) != 1
            || jacobi_symbol(p - 33 % p, p) != 1
            || order(p % 29) <= 6
        {
            continue;
        }
        let ap = ws.trace(&c, p).unwrap().ap;
        assert_eq!(c.trace_by_count(p), ap);
        let chi = jacobi_symbol(3, p) as i64;
        assert_eq!(chi, jacobi_symbol(p - 11 % p, p) as i64);
        let t = (p % 29) as i64;
        let s = ap.rem_euclid(29);
        let delta = (s * s - 4 * t).rem_euclid(29);
        let sqrt = (0..29)
            .find(|u| u * u % 29 == delta)
            .map(|u| (u, 0))
            .unwrap_or_else(|| (0, (0..29).find(|u| 2 * u * u % 29 == delta).unwrap()));
        let x = ((s + sqrt.0) * 15 % 29, sqrt.1 * 15 % 29);
        let y = (
            ((s - sqrt.0) * 15).rem_euclid(29),
            (-sqrt.1 * 15).rem_euclid(29),
        );
        let mul = |(a, b): (i64, i64), (c, d): (i64, i64)| {
            ((a * c + 2 * b * d) % 29, (a * d + b * c) % 29)
        };
        assert_eq!(mul(x, y), (t, 0));
        let mut z = [(0, 0); 6];
        let inv = (1..29).find(|n| n * t * t % 29 == 1).unwrap();
        for i in 0..6 {
            z[i] = (0..5).fold((inv, 0), |v, h| mul(v, if h < i { x } else { y }));
        }
        let dim = z
            .iter()
            .map(|a| z.iter().filter(|b| **b == mul(*a, (t, 0))).count())
            .sum::<usize>();
        let it = (1..29).find(|a| a * t % 29 == 1).unwrap();
        let r = (s * s * it - 2).rem_euclid(29);
        let (mut u, mut v) = (2, r);
        let mut check = 0;
        for h in 1..=5 {
            if v == (t + it) % 29 {
                check += 6 - h;
            }
            (u, v) = (v, (r * v - u).rem_euclid(29));
        }
        assert_eq!(check, dim);
        if delta == 0 {
            assert_eq!(dim, 0);
        }
        for sign in [1i64, -1] {
            let prod = z.iter().fold((1, 0), |v, (a, b)| {
                mul(
                    v,
                    ((1 - sign * a).rem_euclid(29), (-sign * b).rem_euclid(29)),
                )
            });
            assert_eq!(prod, (det(t, sign * s), 0));
        }
        let unit = (t.pow(6) - 1).rem_euclid(29);
        assert_ne!(unit, 0);
        println!(
            "{p},{ap},{},{chi},{},{},{},{dim},{unit}",
            order(p % 29),
            det(t, s),
            det(t, -s),
            det(t, chi * s)
        );
    }
}
