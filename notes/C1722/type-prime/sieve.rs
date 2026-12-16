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
    const LIMIT: u64 = 12_862_610;
    let curve = Curve::new([0, -1, 0, -77, 289]).unwrap();
    let mut ws = TraceWorkspace::new(LIMIT);
    for p in primes_below(LIMIT) {
        if p <= 1000
            || order(p % 29) != 7
            || jacobi_symbol(5, p) != 1
            || jacobi_symbol(p - 33, p) != 1
            || jacobi_symbol(3, p) != 1
        {
            continue;
        }
        let a = (p % 29).pow(4) % 29;
        let ap = ws.trace(&curve, p).unwrap().ap;
        if ap.rem_euclid(29) == 2 * a as i64 % 29 && (ap * ap - 4 * p as i64) % 841 == 0 {
            assert_eq!(a * a % 29, p % 29);
            assert_eq!(order(a), 7);
            if p + 1 == LIMIT {
                let direct: i64 = (0..p)
                    .map(|x| {
                        let rhs = (((x + p - 1) * x % p + p - 77) * x + 289) % p;
                        -(jacobi_symbol(rhs, p) as i64)
                    })
                    .sum();
                assert_eq!(direct, ap);
            }
            println!("{p},{ap},{a}");
        }
    }
}
