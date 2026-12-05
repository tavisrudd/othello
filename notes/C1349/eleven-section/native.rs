use ergodis::{FieldElement, Prime};
fn gcd(mut a: i128, mut b: i128) -> i128 {
    while b != 0 {
        (a, b) = (b, a % b);
    }
    a.abs()
}
#[derive(Clone, Copy, Debug, PartialEq)]
struct Q(i128, i128);
impl Q {
    fn new(n: i128, d: i128) -> Self {
        assert_ne!(d, 0);
        let g = gcd(n, d) * d.signum();
        Self(n / g, d / g)
    }
    fn add(self, b: Self) -> Self {
        Self::new(self.0 * b.1 + b.0 * self.1, self.1 * b.1)
    }
    fn mul(self, b: Self) -> Self {
        Self::new(self.0 * b.0, self.1 * b.1)
    }
    fn div(self, b: Self) -> Self {
        Self::new(self.0 * b.1, self.1 * b.0)
    }
    fn pow(self, n: u32) -> Self {
        Self::new(self.0.pow(n), self.1.pow(n))
    }
    fn residue<const P: u8>(self) -> u8 {
        let e = |n: i128| FieldElement::<Prime<P>>::new(n.rem_euclid(P as i128) as u8).unwrap();
        assert_ne!(
            self.1.rem_euclid(P as i128),
            0,
            "nonunit rational denominator"
        );
        let mut inv = e(1);
        for _ in 0..P - 2 {
            inv = inv * e(self.1);
        }
        (e(self.0) * inv).value()
    }
}
fn i(n: i128) -> Q {
    Q::new(n, 1)
}
fn show(name: &str, q: Q) {
    println!("rational,{name},{},{}", q.0, q.1);
}
fn ext_add(a: (u8, u8), b: (u8, u8)) -> (u8, u8) {
    let f = |n| FieldElement::<Prime<11>>::new(n).unwrap();
    ((f(a.0) + f(b.0)).value(), (f(a.1) + f(b.1)).value())
}
fn ext_mul(a: (u8, u8), b: (u8, u8)) -> (u8, u8) {
    let f = |n| FieldElement::<Prime<11>>::new(n).unwrap();
    (
        (f(a.0) * f(b.0) + f(2) * f(a.1) * f(b.1)).value(),
        (f(a.0) * f(b.1) + f(a.1) * f(b.0)).value(),
    )
}
fn ext_pow(mut a: (u8, u8), mut n: u32) -> (u8, u8) {
    let mut r = (1, 0);
    while n > 0 {
        if n % 2 == 1 {
            r = ext_mul(r, a);
        }
        a = ext_mul(a, a);
        n /= 2;
    }
    r
}
fn root(t: u8) -> Vec<(u8, u8)> {
    let f = |n: u8| FieldElement::<Prime<11>>::new(n % 11).unwrap();
    let mut roots = Vec::new();
    for a in 0..11 {
        for b in 0..11 {
            let x = f(a);
            let y = f(b);
            if (x * x + f(2) * y * y).value() == t && (f(2) * x * y).value() == 0 {
                roots.push((a, b));
            }
        }
    }
    roots
}
fn quotient(z: Q) -> (Q, Q) {
    let d = z.add(i(-5));
    (
        i(-27).mul(d.pow(2)).mul(z.add(i(27))).mul(z.add(i(243))),
        i(54)
            .mul(d.pow(3))
            .mul(z.add(i(27)))
            .mul(z.pow(2).add(i(-486).mul(z)).add(i(-19683))),
    )
}
fn main() {
    let u = Q::new(3, 2);
    let e = u.pow(2).add(i(-5)).div(i(11));
    let z = i(5).add(i(-64).div(e));
    let w = i(729).div(z);
    let c = i(3).mul(u).div(z);
    for (name, x) in [
        ("u", u),
        ("e", e),
        ("z", z),
        ("w", w),
        ("c", c),
        ("scale", i(96)),
    ] {
        show(name, x);
        assert_ne!(x.residue::<11>(), 0);
    }
    assert_eq!((e, z, w, c), (Q(-1, 4), i(261), Q(81, 29), Q(1, 58)));
    let (a, b) = quotient(z);
    assert_eq!(
        (a.div(i(96).pow(4)), b.div(i(96).pow(6))),
        (i(-3024), i(-26136))
    );
    println!("model,quotient_A/96^4=-3024,quotient_B/96^6=-26136");
    let delta = -16 * (4 * (-3024i128).pow(3) + 27 * (-26136i128).pow(2));
    assert_eq!(delta, 1474709566464);
    show("discriminant", i(delta));
    assert_ne!(i(delta).residue::<11>(), 0);
    println!(
        "scale_mod11,{},{},{}",
        i(96).residue::<11>(),
        i(96).pow(2).residue::<11>(),
        i(96).pow(3).residue::<11>()
    );
    for (name, t) in [("z", z), ("w", w)] {
        let d = t.mul(t.add(i(-5))).mul(t.add(i(27))).residue::<11>();
        assert_ne!(d, 0);
        println!("domain,{name},{d}");
        let roots = root(t.residue::<11>());
        assert_eq!(roots.len(), 2);
        for (a, b) in roots {
            assert!(a != 0 || b != 0);
            println!("root121,{name},{a},{b},two_root_unit=1");
            let t = ext_mul((6, 0), ext_pow(ext_add((a, b), (10, 0)), 119));
            let tt = ext_mul(t, t);
            let left = ext_add(ext_add(tt, ext_mul((8, 0), t)), (2, 0));
            let right = ext_add(ext_add(ext_mul((7, 0), tt), ext_mul((3, 0), t)), (9, 0));
            let support = ext_mul(ext_mul(t, ext_add(t, (6, 0))), ext_mul(left, right));
            assert_ne!(support, (0, 0));
            let x = ext_add(t, (8, 0));
            let coefficients = include_str!("minor-coefficients.txt")
                .split_whitespace()
                .map(|v| v.parse::<u8>().unwrap())
                .collect::<Vec<_>>();
            let mut witness = (0, 0);
            for coefficient in coefficients.iter().rev() {
                witness = ext_add(ext_mul(witness, x), (*coefficient, 0));
            }
            assert_ne!(witness, (0, 0));
            println!(
                "minor_witness,{name},{a},{b},index=0,value={}:{}",
                witness.0, witness.1
            );

            println!(
                "macaulay,{name},{a},{b},t={}:{},support={}:{}",
                t.0, t.1, support.0, support.1
            );
        }
    }
    let m = 17694720i64;
    let nu = 2 * m / 32;
    assert_eq!(nu, 1105920);
    assert_eq!(nu / 7680, 144);
    println!("normalization,m={m},norm_degree=32,2N=7680,nu={nu},coefficient=144");
    for (sign, t) in [(1, 0), (-1, 1)] {
        for j in 0..11 {
            let lift = u.mul(i(sign)).add(i(11 * j + 121 * t));
            let ee = lift.pow(2).add(i(-5)).div(i(11)).residue::<11>();
            let zz = if ee == 0 {
                -1
            } else {
                i(5).add(i(-64).div(i(ee as i128))).residue::<11>() as i32
            };
            let ww = if zz <= 0 {
                -1
            } else {
                i(729).div(i(zz as i128)).residue::<11>() as i32
            };
            let dz = zz >= 0 && zz != 0 && zz != 5 && zz != 6;
            let dw = ww >= 0 && ww != 0 && ww != 5 && ww != 6;
            for candidate in [1, -1] {
                let actual_sign = match lift.residue::<11>() {
                    7 => 1,
                    4 => -1,
                    _ => panic!("unexpected sheet residue"),
                };
                assert_eq!(actual_sign, sign);
                let signok = candidate == actual_sign;
                assert_eq!(signok, candidate == sign);
                println!(
                    "selector,{sign},{j},{},{},{ee},{zz},{ww},{},{},{},{}",
                    lift.0,
                    lift.1,
                    u8::from(dz),
                    u8::from(dw),
                    u8::from(signok),
                    u8::from(dz && dw && signok)
                );
            }
        }
    }
    assert_eq!(u.mul(i(-1)).pow(2), u.pow(2));
    assert_eq!(c.mul(i(-1)), Q(-1, 58));
    let negative_sign = match u.mul(i(-1)).residue::<11>() {
        4 => -1,
        7 => 1,
        _ => panic!("unexpected signed control"),
    };
    assert_eq!(
        (negative_sign * nu, negative_sign * nu / 7680),
        (-1105920, -144)
    );
    println!("sheet_control,c_negative=-1/58,nu_negative=-1105920");
    let seedz = i(5).add(i(-64).div(i(7).pow(2).add(i(-5)).div(i(11))));
    assert_eq!(seedz, i(-11));
    assert_eq!(seedz.residue::<11>(), 0);
    println!("seed_control,u=7,z_mod11=0,excluded=1");
}
