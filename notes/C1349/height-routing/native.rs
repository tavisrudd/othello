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
    fn val(self, p: i128) -> i32 {
        fn v(mut n: i128, p: i128) -> i32 {
            assert_ne!(n, 0);
            let mut a = 0;
            while n % p == 0 {
                n /= p;
                a += 1;
            }
            a
        }
        v(self.0, p) - v(self.1, p)
    }
    fn residue<const P: u8>(self) -> u8 {
        let e = |n: i128| FieldElement::<Prime<P>>::new(n.rem_euclid(P as i128) as u8).unwrap();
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
fn main() {
    let u = Q::new(3, 2);
    let d = u.pow(2).add(i(-5));
    let n = u.pow(2).mul(i(5)).add(i(-729));
    let q = u.pow(2).add(i(-27));
    let z = n.div(d);
    let w = i(729).div(z);
    let c = i(3).mul(u).div(z);
    for (name, x, expected) in [
        ("u", u, Q(3, 2)),
        ("z", z, i(261)),
        ("w", w, Q(81, 29)),
        ("c", c, Q(1, 58)),
        ("u2-5", d, Q(-11, 4)),
        ("5u2-729", n, Q(-2871, 4)),
        ("u2-27", q, Q(-99, 4)),
        ("z+27", z.add(i(27)), i(288)),
        ("w+27", w.add(i(27)), Q(864, 29)),
    ] {
        assert_eq!(x, expected);
        show(name, x);
    }
    for (p, a, b, ea, eb) in [
        (2, z.add(i(27)), w.add(i(27)), 5, 5),
        (3, z, w, 2, 4),
        (29, z, w, 1, -1),
    ] {
        assert_eq!((a.val(p), b.val(p)), (ea, eb));
        println!("valuation,{p},{ea},{eb}");
    }
    assert_eq!(
        (u.residue::<11>(), z.residue::<11>(), w.residue::<11>()),
        (7, 8, 10)
    );
    println!("residue11,7,8,10");
    let a = i(-3024);
    let b = i(-26136);
    let delta = i(-16).mul(i(4).mul(a.pow(3)).add(i(27).mul(b.pow(2))));
    assert_eq!(delta.val(29), 3);
    show("delta_min", delta);
    println!("delta29,3");
    let jt = i(-48).mul(a).pow(3).div(delta);
    let jc = z.add(i(243)).pow(3).mul(z.add(i(27))).div(z.pow(3));
    let jr = w.add(i(3)).pow(3).mul(w.add(i(27))).div(w);
    assert_eq!(jt, jc);
    assert_eq!(jt, jr);
    show("j_target", jt);
    show("j_Rw_common_target", jr);
    let jw = w.add(i(243)).pow(3).mul(w.add(i(27))).div(w.pow(3));
    let jrz = z.add(i(3)).pow(3).mul(z.add(i(27))).div(z);
    assert_eq!(jw, jrz);
    assert_ne!(jt, jw);
    show("j_Ew", jw);
    for p in [2, 3] {
        assert!(jt.val(p) >= 0 && jr.val(p) >= 0);
        let expected = if p == 2 { (14, 14) } else { (2, 3) };
        assert_eq!((jt.val(p), jw.val(p)), expected);
        println!("jvaluation,{p},{},{}", jt.val(p), jw.val(p));
    }
    for t in 0..2 {
        for j in 0..11 {
            let lift = u.add(i(11 * j + 121 * t));
            let e = lift.pow(2).add(i(-5)).div(i(11));
            let er = e.residue::<11>();
            let zr = if er != 0 {
                i(5).add(i(-64).div(e)).residue::<11>() as i32
            } else {
                -1
            };
            let label = er != 0 && zr == 8;
            assert_eq!(label, er == 8);
            assert_eq!(label, j == 0);
            println!(
                "control,{t},{j},{},{},{er},{zr},{}",
                lift.0,
                lift.1,
                u8::from(label)
            );
        }
    }
    let negative = i(7);
    let ne = negative.pow(2).add(i(-5)).div(i(11));
    let nz = i(5).add(i(-64).div(ne));
    assert_eq!(
        (
            negative.residue::<11>(),
            ne.residue::<11>(),
            nz.residue::<11>()
        ),
        (7, 4, 0)
    );
    println!("same_residue_control,u=7,u_mod11=7,e_mod11=4,z_mod11=0");
}
