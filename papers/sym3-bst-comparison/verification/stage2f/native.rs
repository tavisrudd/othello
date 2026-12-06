use ergodis::{FieldElement, Prime};

// Check the isogenous cubic against its three rational roots modulo P.
fn period_control<const P: u8>() {
    let p = i32::from(P);
    let f = |n: i32| FieldElement::<Prime<P>>::new(n.rem_euclid(p) as u8).unwrap();
    let inv4 = (1..p).find(|&x| (f(x) * f(4)).value() == 1).unwrap();
    let a = f(5) * f(inv4);
    let target_a = f(-2) * a;
    let target_b = a * a + f(-4);
    for x in 0..p {
        let xx = f(x);
        let rhs = xx * xx * xx + target_a * xx * xx + target_b * xx;
        assert_eq!(
            rhs.value(),
            (xx * (xx + f(-13) * f(inv4)) * (xx + f(3) * f(inv4))).value()
        );
        println!(
            "root,{p},{x},{},{}",
            rhs.value(),
            u8::from(rhs.value() == 0)
        );
    }
}
fn main() {
    period_control::<97>();
    period_control::<101>();
    // Gradients of the two proper dyadic models over the prime residue field.
    let f = |x| FieldElement::<Prime<2>>::new(x).unwrap();
    for b in 0..2 {
        for point in 1..8 {
            let (x, y, z) = (f(point & 1), f((point >> 1) & 1), f((point >> 2) & 1));
            let c = f(b);
            let a = x * x + x * y + y * y;
            let d = x * y * (x + y);
            let equations = [
                (
                    z * z * z * z + a * z * z + d * z + c * a * a,
                    [y * z * (z + y), x * z * (z + x), d],
                    a * a,
                ),
                (
                    (x * x + z * y) * (y * y + z * x) + c * z * z * z * z,
                    [
                        z * (x * x + z * y),
                        z * (y * y + z * x),
                        x * x * x + y * y * y,
                    ],
                    z * z * z * z,
                ),
            ];
            for (model, (q, grad, db)) in equations.iter().enumerate() {
                let singular = q.value() == 0 && grad.iter().all(|v| v.value() == 0);
                if singular {
                    assert_eq!(db.value(), 1);
                }
                println!(
                    "{model},{b},{point},{},{},{}",
                    q.value(),
                    grad.iter().map(|v| u32::from(v.value())).sum::<u32>(),
                    u8::from(singular)
                );
            }
        }
    }
}
