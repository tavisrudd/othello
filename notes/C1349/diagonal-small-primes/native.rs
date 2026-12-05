use ergodis::{FieldElement, Prime};

const C: i64 = 537477120;
const N: i64 = 3840;
const DEGREE: i64 = 3_i64.pow(5);

fn routed_valuations(prime: u32) -> [i64; 2] {
    let prefix = format!("valuation,{prime},");
    let rows = include_str!("../height-routing/native.txt");
    let mut matches = rows.lines().filter_map(|line| line.strip_prefix(&prefix));
    let (direct, reciprocal) = matches.next().unwrap().split_once(',').unwrap();
    assert!(matches.next().is_none());
    [direct.parse().unwrap(), reciprocal.parse().unwrap()]
}

fn ternary_raw(v: i64) -> i64 {
    assert_eq!((2 * C * v) % 6, 0);
    2 * C * v / 6
}

fn valuation(mut n: i128, p: i128) -> i128 {
    assert_ne!(n, 0);
    let mut v = 0;
    while n % p == 0 {
        n /= p;
        v += 1;
    }
    v
}

fn main() {
    assert!(routed_valuations(2).iter().all(|v| *v >= 4));
    let [vz, vw] = routed_valuations(3);
    assert!((1..6).contains(&vz) && (1..6).contains(&vw));
    let direct = ternary_raw(vz);
    let raw_w = ternary_raw(vw);
    assert_eq!(raw_w % DEGREE, 0);
    let reciprocal = raw_w / DEGREE;
    assert_eq!((direct, reciprocal), (358318080, 2949120));
    assert_eq!((direct % (2 * N), reciprocal % (2 * N)), (0, 0));
    let (aa, bb) = (direct / (2 * N), reciprocal / (2 * N));
    assert_eq!(DEGREE * vz * bb, vw * aa);
    println!("orders,2,0,0");
    println!("orders,3,{direct},{reciprocal}");
    println!("coefficients,2,0,0");
    println!("coefficients,3,{aa},{bb}");
    let a = -3024i128;
    let b = -26136i128;
    let delta = -16 * (4 * a.pow(3) + 27 * b.pow(2));
    let (va, v4b, vd) = (valuation(a, 2), valuation(4 * b, 2), valuation(delta, 3));
    assert_eq!((va, v4b, vd), (4, 5, 10));
    let weighted_thirds = 3 * va - 2 * v4b;
    assert_eq!(weighted_thirds, 2);
    println!("model_valuations,v2A={va},v2_4B={v4b},weighted={weighted_thirds}/3,v3Delta={vd}");
    println!(
        "normalizations,direct_at_w={raw_w},degree={DEGREE},height_divisor={}",
        2 * N
    );
    let shifted = [b - 3 * a - 27, a + 27, -9, 1].map(|x| valuation(x, 3));
    assert_eq!(shifted, [4, 4, 2, 0]);
    assert!(3 * shifted[1] > 2 * shifted[0] && 3 * shifted[2] > shifted[0]);
    assert!(2 * shifted[0] < vd);
    println!(
        "ternary_abscissa,shifted_orders={shifted:?},root_thirds={},distance_sixths={vd}",
        shifted[0]
    );
    let residues: Vec<i64> = (0..DEGREE).filter(|r| (6 * r) % DEGREE == 0).collect();
    assert_eq!(residues, [0, 81, 162]);
    println!("ordinary_three,norm_scalar_mod_243={residues:?}");
    let e = |n: i64| FieldElement::<Prime<17>>::new(n.rem_euclid(17) as u8).unwrap();
    for v in 0..8 {
        for divisor in [1, DEGREE] {
            let raw = ternary_raw(v);
            assert_eq!(raw % divisor, 0);
            let candidate = raw / divisor;
            let domain = 0 < v && v < 6;
            let normalization =
                (e(6) * e(candidate) * e(DEGREE)).value() == (e(2) * e(C) * e(v)).value();
            assert_eq!(normalization, divisor == DEGREE || v == 0);
            println!(
                "case,{v},{divisor},{},{},{},{candidate}",
                u8::from(domain),
                u8::from(normalization),
                u8::from(domain && normalization)
            );
        }
    }
    for v in 0..8 {
        let domain = v >= 4;
        println!(
            "dyadic,{v},{},{}",
            u8::from(domain),
            if domain { 0 } else { -1 }
        );
    }
    println!(
        "midpoint,3,raw={},BB={},wrong_missing_243={}",
        C,
        C / DEGREE,
        C
    );
}
