use ergodis::field::SmallField;

const P: usize = 7;

trait Field {
    fn order(&self) -> usize;
    fn add(&self, left: usize, right: usize) -> usize;
    fn multiply(&self, left: usize, right: usize) -> usize;
}

impl Field for SmallField {
    fn order(&self) -> usize {
        usize::from(SmallField::order(self))
    }

    fn add(&self, left: usize, right: usize) -> usize {
        usize::from(SmallField::add(self, left as u8, right as u8))
    }

    fn multiply(&self, left: usize, right: usize) -> usize {
        usize::from(self.mul(left as u8, right as u8))
    }
}

struct PolynomialField {
    exp: Vec<usize>,
    log: Vec<usize>,
    low_order: usize,
    low_sum: Vec<usize>,
    high_sum: Vec<usize>,
}

fn digit_sum(mut left: usize, mut right: usize) -> usize {
    let mut result = 0;
    let mut place = 1;
    while left != 0 || right != 0 {
        result += (left % P + right % P) % P * place;
        place *= P;
        left /= P;
        right /= P;
    }
    result
}

fn addition_table(q: usize, scale: usize) -> Vec<usize> {
    (0..q)
        .flat_map(|left| (0..q).map(move |right| scale * digit_sum(left, right)))
        .collect()
}

impl PolynomialField {
    fn new(degree: u32) -> (Self, usize) {
        let q = P.pow(degree);
        // Try monic moduli in base-seven encoding. A complete orbit of X
        // through the nonzero residues proves the quotient is a field.
        for modulus in (1..q).filter(|modulus| modulus % P != 0) {
            let mut exp = Vec::with_capacity(2 * (q - 1));
            let mut log = vec![usize::MAX; q];
            let mut value = 1;
            while log[value] == usize::MAX {
                log[value] = exp.len();
                exp.push(value);
                let leading = value / (q / P);
                value = value * P % q;
                let mut terms = modulus;
                let mut place = 1;
                let mut correction = 0;
                while terms != 0 {
                    correction += (P - leading * (terms % P) % P) % P * place;
                    terms /= P;
                    place *= P;
                }
                value = digit_sum(value, correction);
            }
            if exp.len() == q - 1 && value == 1 && log[0] == usize::MAX {
                exp.extend_from_within(..);
                let low_order = P.pow(degree / 2);
                return (
                    Self {
                        exp,
                        log,
                        low_order,
                        low_sum: addition_table(low_order, 1),
                        high_sum: addition_table(q / low_order, low_order),
                    },
                    modulus,
                );
            }
        }
        unreachable!("the finite field has a primitive element")
    }
}

impl Field for PolynomialField {
    fn order(&self) -> usize {
        self.log.len()
    }

    fn add(&self, left: usize, right: usize) -> usize {
        let low = self.low_order;
        let high = self.order() / low;
        self.low_sum[(left % low) * low + right % low]
            + self.high_sum[(left / low) * high + right / low]
    }

    fn multiply(&self, left: usize, right: usize) -> usize {
        if left == 0 || right == 0 {
            0
        } else {
            self.exp[self.log[left] + self.log[right]]
        }
    }
}

fn trace_sum(field: &impl Field) -> i128 {
    let q = field.order();
    let scalar = |x: i32| x.rem_euclid(7) as usize;
    let mul = |a, b| field.multiply(a, b);
    let add = |a, b| field.add(a, b);
    let cubes: Vec<_> = (0..q).map(|x| mul(mul(x, x), x)).collect();
    let mut character = vec![-1i32; q];
    character[0] = 0;
    for x in 1..q {
        character[mul(x, x)] = 1;
    }

    let frobenius: Vec<usize> = (0..q)
        .map(|x| {
            let square = mul(x, x);
            let cube = mul(square, x);
            mul(mul(cube, cube), x)
        })
        .collect();
    let mut seen = vec![false; q];
    let mut sum = 0;
    for z in 0..q {
        // z=0 is a cusp. z=-27 and z=5 have zero invariant stalks.
        if [0, scalar(-27), 5].contains(&z) {
            continue;
        }
        if seen[z] {
            continue;
        }
        let mut orbit_length = 0;
        let mut point = z;
        loop {
            assert!(!seen[point]);
            seen[point] = true;
            orbit_length += 1;
            point = frobenius[point];
            if point == z {
                break;
            }
        }
        let d = add(z, scalar(-5));
        let z27 = add(z, scalar(27));
        let a = mul(scalar(-27), mul(mul(d, d), mul(z27, add(z, scalar(243)))));
        let b = mul(
            scalar(54),
            mul(
                mul(mul(d, d), d),
                mul(
                    z27,
                    add(add(mul(z, z), mul(scalar(-486), z)), scalar(-19683)),
                ),
            ),
        );
        let elliptic_trace: i128 = -i128::from(
            cubes
                .iter()
                .enumerate()
                .map(|(x, cube)| character[add(add(*cube, mul(a, x)), b)])
                .sum::<i32>(),
        );
        let q = q as i128;
        sum += orbit_length
            * (elliptic_trace.pow(5) - 4 * q * elliptic_trace.pow(3) + 3 * q * q * elliptic_trace);
    }
    sum
}

fn main() {
    for degree in 1..=6 {
        if degree <= 2 {
            let field = SmallField::new(7, degree).unwrap();
            let (alternate, encoding) = PolynomialField::new(u32::from(degree));
            let sum = trace_sum(&field);
            assert_eq!(sum, trace_sum(&alternate));
            println!("{} {} {}", degree, encoding, sum);
        } else {
            let (field, encoding) = PolynomialField::new(u32::from(degree));
            println!("{} {} {}", degree, encoding, trace_sum(&field));
        }
    }
}
