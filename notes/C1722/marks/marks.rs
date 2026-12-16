use ergodis_modular::primality::{is_prime_u64, jacobi_symbol};
use ergodis_symmetric_power_l::{
    curve::Curve,
    sieve::primes_below,
    trace::{direct_trace, TraceWorkspace},
};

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

fn ratio_test(p: u64, x: u64, y: u64, d: u64) -> (u64, u64) {
    let mut r = (1, 0);
    let mut a = (x, y);
    let mut n = (p - 1) / 29;
    let mul = |(a, b): (u64, u64), (c, e): (u64, u64)| {
        ((a * c + p - (b * e % p) * d % p) % p, (a * e + b * c) % p)
    };
    while n > 0 {
        if n % 2 == 1 {
            r = mul(r, a);
        }
        n /= 2;
        a = mul(a, a);
    }
    r
}

fn main() {
    const LIMIT: u64 = 67_287_890;
    let curve = Curve::new([0, -1, 0, -77, 289]).unwrap();
    let mut ws = TraceWorkspace::new(LIMIT);
    for p in primes_below(360) {
        if [2, 3, 5, 11, 29, 139, 1181].contains(&p)
            || jacobi_symbol(5, p) != 1
            || jacobi_symbol(p - 33 % p, p) != -1
        {
            continue;
        }
        let a = (1u64..29).find(|a| a.pow(5) % 29 == p % 29).unwrap();
        if order(a) != 28 {
            continue;
        }
        let ap = ws.trace(&curve, p).unwrap().ap;
        if (a.pow(3) + a.pow(2)) % 29 == ap.rem_euclid(29) as u64 {
            assert_eq!(curve.trace_by_count(p), ap);
            let x = (a.pow(3) % 29..841)
                .step_by(29)
                .find(|u| (u * u + p + 841 * 841 - ap as u64 * u) % 841 == 0)
                .unwrap();
            let y = (ap as u64 + 841 - x) % 841;
            let qi = (1..841).find(|i| (i * p * p) % 841 == 1).unwrap();
            let z = (y.pow(5) % 841) * qi % 841;
            assert_eq!((x * y) % 841, p);
            assert_eq!(z % 29, 1);
            assert_ne!(z * z % 841, 1);
            println!("w_lift,{x},{y},{z},{}", z * z % 841);
            println!("w,{p},{ap},{a},{},{}", a.pow(3) % 29, a.pow(2) % 29);
            break;
        }
    }
    let mut first = true;
    for p in (59..LIMIT).step_by(58) {
        if [139, 1181].contains(&p)
            || !is_prime_u64(p)
            || jacobi_symbol(5, p) != 1
            || jacobi_symbol(p - 33, p) != 1
        {
            continue;
        }
        if first {
            let ap = ws.trace(&curve, p).unwrap().ap;
            if ap.rem_euclid(29) == 2 {
                assert_ne!((p as i64 + 1 - ap) % 841, 0, "ambiguous transvection");
                println!(
                    "relaxed,{p},{ap},{},{},{}",
                    (p as i64 + 1 - ap) % 841,
                    (p - 1) % 841,
                    jacobi_symbol(3, p)
                );
                if (p as i64 + 1 - ap) % 841 != 0 {
                    assert_eq!(curve.trace_by_count(p), ap);
                    assert!((2..=p.isqrt()).all(|h| p % h != 0));
                    let (a, b) = ratio_test(p, 4, 5, 33);
                    let (c, d) = ratio_test(p, 26, 1, 165);
                    println!("relaxed_power,{a},{b},{c},{d}");
                    first = false;
                }
            }
        }
        let (u, v) = ratio_test(p, 4, 5, 33);
        if v != 0 {
            continue;
        }
        let (u2, v2) = ratio_test(p, 26, 1, 165);
        if v2 != 0 {
            continue;
        }
        let ap = ws.trace(&curve, p).unwrap().ap;
        if ap.rem_euclid(29) == 2 {
            assert_ne!((p as i64 + 1 - ap) % 841, 0, "ambiguous transvection");
            println!("j,{p},{ap},{u},{u2},{}", (p as i64 + 1 - ap) % 841);
            if (p as i64 + 1 - ap) % 841 != 0 {
                assert!(!first);
                assert!((2..=p.isqrt()).all(|h| p % h != 0));
                assert_eq!(direct_trace(&curve.short_mod(p)), ap);
                let s = (1..p).find(|x| x * x % p == 5).unwrap();
                let r = (1..p).find(|x| x * x % p == p - 33).unwrap();
                let pow = |a: u64| {
                    let mut z = 1;
                    for i in (0..32).rev() {
                        z = z * z % p;
                        if ((p - 1) / 29) >> i & 1 == 1 {
                            z = z * a % p;
                        }
                    }
                    z
                };
                for v in [r, p - r] {
                    assert_eq!(pow((4 + 5 * v) % p), u);
                    for h in [s, p - s] {
                        assert_eq!(pow((26 + h * v) % p), u2);
                    }
                }
                println!(
                    "j_roots,{s},{r},{},{},{}",
                    s * r % p,
                    jacobi_symbol(3, p),
                    (p - 1) % 841
                );
                return;
            }
        }
    }
    panic!("no j");
}
