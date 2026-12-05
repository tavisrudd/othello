use ergodis::{FieldElement, Prime};

fn seed_sign<const P: u8>(a: u16, b: u16) -> i8 {
    let reduce = |n: u16| FieldElement::<Prime<P>>::new((n % u16::from(P)) as u8).unwrap();
    let rhs = reduce(7) * reduce(b);
    let lhs = reduce(a);
    if rhs.value() == 0 {
        0
    } else if lhs.value() == rhs.value() {
        1
    } else if (lhs + rhs).value() == 0 {
        -1
    } else {
        0
    }
}

fn gcd(mut a: u16, mut b: u16) -> u16 {
    while b != 0 {
        (a, b) = (b, a % b);
    }
    a
}

fn main() {
    for b in 1..=256 {
        for a in 1..=256 {
            if gcd(a, b) == 1 {
                let s = seed_sign::<23>(a, b);
                let t = seed_sign::<97>(a, b);
                if s != 0 && t != 0 {
                    println!("row({a}/{b},{s},{t});");
                }
            }
        }
    }
}
