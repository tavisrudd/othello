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
    const LIMIT: u64 = 50000;
    let c = Curve::new([0, -1, 0, -77, 289]).unwrap();
    let mut ws = TraceWorkspace::new(LIMIT);
    let mut counts = [[0usize; 2]; 2];
    let mut higher = false;
    println!("p,chi,trace,N,order_q,plus,minus,weight,first4,first4_14");
    for p in primes_below(LIMIT) {
        if p <= 5
            || p == 11
            || p == 29
            || jacobi_symbol(5, p) != 1
            || jacobi_symbol(p - 33 % p, p) != -1
        {
            continue;
        }
        let chi = jacobi_symbol(p - 11 % p, p);
        let ap = ws.trace(&c, p).unwrap().ap;
        let n = p as i64 + 1 - ap;
        let t = (p % 29) as i64;
        let o = order((t * t) as u64);
        let s = ap.rem_euclid(29);
        let sums = [
            s * t * t,
            (s.pow(3) - 3 * t * s) * t,
            s.pow(5) - 5 * s.pow(3) * t + 5 * s * t * t,
        ];
        let count = |z: i64| {
            sums.iter()
                .filter(|&&h| (h - z * (1 + t) * t * t).rem_euclid(29) == 0)
                .count()
                * if t == 1 { 2 } else { 1 }
        };
        let (plus, minus) = (count(1), count(-1));
        let special = (s * s - 4 * t).rem_euclid(29) == 0;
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
        let mut direct = [0, 0];
        let mut weight = 0;
        for i in 0..=5i32 {
            let z = (0..5).fold((1, 0), |v, h| mul(v, if h < i { x } else { y }));
            for (k, sign) in [1i64, -1].iter().enumerate() {
                if z == ((sign * t * t).rem_euclid(29), 0) {
                    direct[k] += 1;
                    weight = (5 - 2 * i).abs();
                }
            }
        }
        assert_eq!(direct, [plus, minus]);
        let mut a = false;
        let mut b = false;
        if o >= 7 && n % 29 == 0 && n % 841 != 0 {
            let r = &mut counts[(chi == 1) as usize];
            a = r[0] < 4;
            r[0] += 1;
            if o == 14 {
                b = r[1] < 4;
                r[1] += 1;
            }
        }
        if !higher && minus > 1
            || a
            || b
            || (p < 971 && plus == 1 && minus == 0 && o > 6)
            || (p < 1181 && minus > 0)
        {
            assert!(!special);
            let trace: i64 = (0..p)
                .map(|x| {
                    let rhs = (((x + p - 1) * x % p + 12 * p - 77) * x + 289) % p;
                    -(jacobi_symbol(rhs, p) as i64)
                })
                .sum();
            assert_eq!(trace, ap);
            if a || b {
                assert_eq!((plus, minus, weight), (1, 0, 1));
            }
            println!("{p},{chi},{ap},{n},{o},{plus},{minus},{weight},{a},{b}");
            if minus > 1 && !special {
                higher = true;
            }
        }
        if higher && p >= 1181 && counts.iter().flatten().all(|&x| x >= 4) {
            return;
        }
    }
    panic!("insufficient");
}
