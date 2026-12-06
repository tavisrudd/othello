use ergodis::{FieldElement, Prime};

// Each polynomial is c0+c2*T^2 with T a unit.
type Pair = [i64; 2];

fn add(x: Pair, k: i64, y: Pair) -> Pair {
    [x[0] + k * y[0], x[1] + k * y[1]]
}

fn initial(p: i64, name: &str, f: Pair) -> (i64, Pair) {
    assert_ne!(f, [0, 0]);
    let mut coeff = f;
    let mut order = 0;
    while coeff.iter().all(|x| x % p == 0) {
        coeff = coeff.map(|x| x / p);
        order += 1;
    }
    let residue = coeff.map(|x| x.rem_euclid(p));
    assert_eq!(residue.iter().filter(|&&x| x != 0).count(), 1);
    println!("initial,{p},{name},{order},{},{}", residue[0], residue[1]);
    (order, residue)
}

fn value(p: i64, f: Pair, unit: i64) -> u8 {
    macro_rules! evaluate {
        ($p:literal) => {{
            let fe = |n: i64| FieldElement::<Prime<$p>>::new(n.rem_euclid($p) as u8).unwrap();
            (fe(f[0]) + fe(f[1]) * fe(unit) * fe(unit)).value()
        }};
    }
    match p {
        2 => evaluate!(2),
        3 => evaluate!(3),
        _ => unreachable!(),
    }
}

fn main() {
    for (p, a, b) in [(2, 1, 2), (3, 3, 1)] {
        let z_num = [-729 * b * b, 5 * a * a];
        let z_den = [-5 * b * b, a * a];
        let w_num = z_den.map(|x| 729 * x);
        for (name, num, den) in [("z", z_num, z_den), ("w", w_num, z_num)] {
            let (dn, _) = initial(p, &format!("{name}_den"), den);
            let (nn, _) = initial(p, &format!("{name}_num"), num);
            let (d27, _) = initial(p, &format!("{name}_27num"), add(num, 27, den));
            let (d243, _) = initial(p, &format!("{name}_243num"), add(num, 243, den));
            let val = nn - dn;
            let plus = d27 - dn;
            let j = 3 * (d243 - dn) + plus - 3 * val;
            assert_eq!(
                (val, plus, j),
                match (p, name) {
                    (2, _) => (0, 5, 14),
                    (3, "z") => (2, 2, 2),
                    (3, "w") => (4, 3, 3),
                    _ => unreachable!(),
                }
            );
            println!("chart,{p},{name},{val},{plus},{j}");
        }
        let (order, residue) = initial(p, "z_circle", z_num);
        // Negative controls include nonunits and a wrong claimed order.
        for sign in [1, -1] {
            for t in 1..=6 {
                for claim in [order, order + 1] {
                    let leading = i64::from(value(p, residue, sign * t));
                    let unit = t % p != 0;
                    let accepts = unit && leading != 0 && claim == order;
                    println!(
                        "case,{sign},{p},{t},{},{},{},{}",
                        u8::from(unit),
                        u8::from(leading != 0),
                        claim - order,
                        u8::from(accepts)
                    );
                }
            }
        }
    }
}
