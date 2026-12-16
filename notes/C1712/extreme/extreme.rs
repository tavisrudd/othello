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

fn main() {
    const LIMIT: u64 = 4096;
    let curve = Curve::new([0, -1, 0, -77, 289]).unwrap();
    let mut ws = TraceWorkspace::new(LIMIT);
    println!("prime,trace,points,residue_degree,sign,ratio,order,root1,root2");
    for p in primes_below(LIMIT) {
        if p <= 5 || p == 11 || p == 29 || jacobi_symbol(5, p) != 1 {
            continue;
        }
        let split = jacobi_symbol((p - 33 % p) % p, p) == 1;
        let f = if split { 1 } else { 2 };
        let a = (1u64..29).find(|a| a.pow(5) % 29 == p % 29).unwrap();
        if order(a) != 28 && !(split && order(a) == 14) {
            continue;
        }
        let ap = ws.trace(&curve, p).unwrap().ap;
        for sign in [1i64, -1] {
            if split && sign < 0 {
                continue;
            }
            let unit = sign.rem_euclid(29) as u64;
            let x = unit * a.pow(3) % 29;
            let y = unit * a.pow(2) % 29;
            if ap.rem_euclid(29) as u64 != (x + y) % 29 {
                continue;
            }
            assert_eq!(curve.trace_by_count(p), ap);
            assert_ne!(x, y);
            assert_eq!(x * y % 29, p % 29);
            let inv_square = (0..26).fold(1u64, |v, _| v * (p % 29) % 29);
            let roots: Vec<_> = (0..6)
                .map(|i| x.pow(i) * y.pow(5 - i) % 29 * inv_square % 29)
                .collect();
            assert_eq!(roots[0], unit);
            assert_eq!(roots[0].pow(f) % 29, 1);
            assert!((1..6).all(|j| roots[j] == roots[j - 1] * a % 29 && roots[j].pow(f) % 29 != 1));
            println!(
                "{p},{ap},{},{f},{sign},{a},{},{x},{y}",
                p as i64 + 1 - ap,
                order(a)
            );
        }
    }
}
