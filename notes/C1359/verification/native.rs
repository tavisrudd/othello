use ergodis::{FieldElement, Prime};

type F = FieldElement<Prime<29>>;

fn f(n: i64) -> F {
    F::new(n.rem_euclid(29) as u8).unwrap()
}

fn main() {
    println!("a,b,N,D,P,product,discriminant,c4");
    for index in 0..=29 {
        let (a, b) = if index == 29 { (1, 0) } else { (index, 1) };
        let aa = f(a) * f(a);
        let bb = f(b) * f(b);
        let n = f(5) * aa - f(729) * bb;
        let d = aa - f(5) * bb;
        let p = aa - f(27) * bb;
        let r = f(31) * aa - f(243) * bb;
        let s = n * n - f(486) * n * d - f(19683) * d * d;
        let x = f(-27 * 704 * 704 * 256) * p * r;
        let y = f(-54 * 704 * 704 * 704 * 32) * p * s;
        let delta = f(-16) * (f(4) * x * x * x + f(27) * y * y);
        let c4 = f(-48) * x;
        let product = n * d * p;
        assert_eq!(delta.value() == 0, product.value() == 0);
        assert!(delta.value() != 0 || c4.value() != 0);
        println!("{a},{b},{},{},{},{},{},{}", n.value(), d.value(), p.value(),
                 product.value(), delta.value(), c4.value());
    }
}
