mod dyadic;
mod walls;
use ergodis::{FieldElement, Prime};

// Cross-multiply the residue identity, including its values at the poles.
// Keep the three factors separately for the independent support check.
fn check<const P: u8>() {
    let f = |n: i32| FieldElement::<Prime<P>>::new(n.rem_euclid(i32::from(P)) as u8).unwrap();
    for n in 0..i32::from(P) {
        let a = f(n);
        let x = a + f(1);
        let y = a + f(2);
        let z = a + f(-2);
        let numerator = f(288)*y*z + f(-216)*x*z + f(-72)*x*y;
        assert_eq!(numerator.value(), f(-864).value());
        let pole = (x*y*z).value() == 0;
        println!("{P},{n},{},{},{},{}",x.value(),y.value(),z.value(),u8::from(pole));
    }
}

fn main() {
    check::<97>();
    check::<101>();
    walls::audit();
    dyadic::audit();
}
