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
// Laplace expansion of the companion-matrix check, independent of paired traces.
fn minor(m: &[[i64; 6]; 6], rows: u32) -> i64 {
    if rows == 0 {
        return 1;
    }
    let j = rows.count_ones() as usize - 1;
    let mut sum = 0;
    let mut sign = 1;
    for i in (0..6).rev() {
        if rows & (1 << i) != 0 {
            sum += sign * m[i][j] * minor(m, rows ^ (1 << i));
            sign = -sign;
        }
    }
    sum.rem_euclid(29)
}

fn check(p: i64, s: i64) -> i64 {
    let mut m = [[0; 6]; 6];
    let inv = (1..29).find(|n| n * p * p % 29 == 1).unwrap();
    for j in 0..6 {
        let mut bin = 1;
        m[j][j] = 1;
        for i in 0..=j {
            m[5 - i][j] = (m[5 - i][j] - inv * bin * (-p).pow(i as u32) * s.pow((j - i) as u32))
                .rem_euclid(29);
            bin = bin * (j - i) as i64 / (i + 1) as i64;
        }
    }
    minor(&m, 63)
}

// Order of X in the quadratic algebra, an upper bound even for scalar Frobenius.
fn exponent(p: i64, s: i64) -> i64 {
    let (mut u, mut v) = (1, 0);
    for i in 1..=29 * 840 {
        (u, v) = ((-p * v).rem_euclid(29), (u + s * v).rem_euclid(29));
        if (u, v) == (1, 0) {
            return i;
        }
    }
    unreachable!()
}

fn main() {
    const LIMIT: u64 = 50000;
    let curve = Curve::new([0, -1, 0, -77, 289]).unwrap();
    let mut ws = TraceWorkspace::new(LIMIT);
    let mut seen = std::collections::BTreeSet::new();
    println!("field,bound,order,test,p,trace,det,twisted_det,lambda,exponent");
    for p in primes_below(LIMIT) {
        if p <= 21 || p == 29 || jacobi_symbol(5, p) != 1 || jacobi_symbol(p - 33 % p, p) != 1 {
            continue;
        }
        let r = order(p % 29);
        if ![7, 14, 28].contains(&r) {
            continue;
        }
        let l = jacobi_symbol(3, p) == 1;
        let ap = ws.trace(&curve, p).unwrap().ap;
        let s = ap.rem_euclid(29);
        let d = det((p % 29) as i64, s);
        let td = if l { d } else { det((p % 29) as i64, -s) };
        let exp = exponent((p % 29) as i64, s);
        let direct: i64 = (0..p)
            .map(|x| {
                let rhs = (((x + p - 1) * x % p + 4 * p - 77) * x + 289) % p;
                -(jacobi_symbol(rhs, p) as i64)
            })
            .sum();
        assert_eq!(direct, ap);
        assert_eq!(check((p % 29) as i64, s), d);
        assert_eq!(check((p % 29) as i64, if l { s } else { -s }), td);
        let a = (p % 29).pow(4) % 29;
        let rep = r == 7 && 2 * a % 29 == s as u64;
        if rep {
            assert!(d != 0 && order(a) == 7 && a * a % 29 == p % 29);
        }
        for field in ["F", "L"] {
            if field == "L" && !l {
                continue;
            }
            for bound in [21, 77, 1000] {
                if p <= bound {
                    continue;
                }
                for (test, ok) in [
                    ("free", d != 0),
                    ("rep", rep),
                    ("cycle", d != 0 && exp % 2 != 0 && exp % 3 != 0),
                ] {
                    if ok && seen.insert((field, bound, r, test)) {
                        let lambda = if rep { a } else { 0 };
                        println!("{field},{bound},{r},{test},{p},{ap},{d},{td},{lambda},{exp}");
                    }
                }
            }
        }
        if seen.len() == 30 {
            return;
        }
    }
    panic!("incomplete");
}
