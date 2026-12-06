use ergodis::{FieldElement, Prime};
fn f(x: i128) -> i128 {
    x * x * x - 3024 * x - 26136
}
fn valuation(mut n: i128, p: i128) -> u32 {
    let mut v = 0;
    while n % p == 0 {
        n /= p;
        v += 1;
    }
    v
}
fn finite<const P: u8>() {
    let e = |n: i128| FieldElement::<Prime<P>>::new(n.rem_euclid(P as i128) as u8).unwrap();
    let delta = -16i128 * (4 * (-3024i128).pow(3) + 27 * (-26136i128).pow(2));
    println!(
        "finite,{P},discriminant_zero={}",
        u8::from(e(delta).value() == 0)
    );
}
fn main() {
    let a = -3024i128;
    let b = -26136i128;
    let delta = -16 * (4 * a.pow(3) + 27 * b.pow(2));
    assert_eq!(delta, 1474709566464);
    let c4 = -48 * a;
    let c6 = -864 * b;
    assert_eq!(c4.pow(3) - c6.pow(2), 1728 * delta);
    let mut leftover = delta;
    for p in [2, 3, 29] {
        let v = valuation(delta, p);
        for _ in 0..v {
            leftover /= p;
        }
        println!("bad_prime,{p},vDelta={v},vc4={}", valuation(c4, p));
    }
    assert_eq!(leftover, 1);
    println!("model,A={a},B={b},Delta={delta},c4={c4},c6={c6},real_components=2");
    for (index, (lo, hi)) in [(-60, -48), (-10, 0), (50, 60)].into_iter().enumerate() {
        assert!(f(lo) * f(hi) < 0);
        let derivative_sign = if index == 1 { -1 } else { 1 };
        assert_eq!((3 * lo * lo - 3024).signum(), derivative_sign);
        assert_eq!((3 * hi * hi - 3024).signum(), derivative_sign);
        println!("root,{index},{lo},{hi},{},{}", f(lo), f(hi));
    }
    println!("root_model,e3=(-60:-48),e2=(-10:0),e1=(50:60),span_square=(98:120),m_bounds=(19/60:30/49),complementary_m_bounds=(19/49:41/60)");
    finite::<2>();
    finite::<3>();
    finite::<5>();
    finite::<7>();
    finite::<11>();
    finite::<29>();
    for split in 0..2 {
        for (id, x) in if split == 0 {
            vec![(0, -60), (1, -48), (2, -10), (3, 0)]
        } else {
            vec![(4, 50), (5, 60), (6, 1), (7, -1)]
        } {
            let residual = f(x);
            let e = |n: i128| FieldElement::<Prime<29>>::new(n.rem_euclid(29) as u8).unwrap();
            assert_eq!(e(residual).value(), (residual.rem_euclid(29)) as u8);
            println!(
                "control,{split},{id},{},{}",
                residual.signum(),
                u8::from(residual > 0)
            );
        }
    }
}
