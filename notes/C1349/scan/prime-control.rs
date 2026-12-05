use ergodis::{FieldElement, Prime};
use std::io::{self, BufRead};

fn trace<const P: u8>(coefficients: &[i64]) -> i32 {
    let element =
        |value: i64| FieldElement::<Prime<P>>::new(value.rem_euclid(i64::from(P)) as u8).unwrap();
    let [a1, a2, a3, a4, a6] = *coefficients else {
        panic!("expected five Weierstrass coefficients");
    };
    let mut affine_points = 0;
    for x in 0..P {
        let x = element(i64::from(x));
        let linear_y = element(a1) * x + element(a3);
        let rhs = ((x + element(a2)) * x + element(a4)) * x + element(a6);
        for y in 0..P {
            let y = element(i64::from(y));
            affine_points += i32::from((y * (y + linear_y)).value() == rhs.value());
        }
    }
    i32::from(P) - affine_points
}

fn main() -> io::Result<()> {
    for model in io::stdin().lock().lines() {
        let model = model?;
        let coefficients: Vec<i64> = model
            .split_whitespace()
            .map(|coefficient| coefficient.parse().unwrap())
            .collect();
        println!(
            "{} {} {} {}",
            trace::<7>(&coefficients),
            trace::<13>(&coefficients),
            trace::<17>(&coefficients),
            trace::<23>(&coefficients),
        );
    }
    Ok(())
}
