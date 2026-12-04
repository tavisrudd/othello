//! Leading forms of the graph-line algebra on the chart x = 0.
use ergodis::matrix::Matrix;

const P: i64 = 23;
type Monomial = [usize; 4];
type Quadrics = [Vec<(Monomial, i64)>; 4];

fn field(value: i64) -> u8 {
    value.rem_euclid(P) as u8
}

fn monomials(degree: usize) -> Vec<Monomial> {
    let mut result = Vec::new();
    for a in 0..=degree {
        for b in 0..=degree - a {
            for c in 0..=degree - a - b {
                result.push([a, b, c, degree - a - b - c]);
            }
        }
    }
    result
}

// Multiply each square by its linear coefficient in (a,b), and sort
// terms by the exponent of b in the resulting binary cubic.
fn leading_forms(t: i64) -> Quadrics {
    let mut forms: Quadrics = std::array::from_fn(|_| Vec::new());
    for (offset, linear) in [(0, [t, t + 3]), (2, [-t - 3, -3])] {
        for (b_from_square, factor) in [1, 2, 1].into_iter().enumerate() {
            let mut powers = [0; 4];
            powers[offset] = 2 - b_from_square;
            powers[offset + 1] = b_from_square;
            for (b_from_linear, coefficient) in linear.into_iter().enumerate() {
                forms[b_from_square + b_from_linear].push((powers, factor * coefficient));
            }
        }
    }
    forms
}

fn rank(degree: usize, forms: &Quadrics) -> usize {
    let columns = monomials(degree);
    let multipliers = monomials(degree - 2);
    let mut entries = vec![0; 4 * multipliers.len() * columns.len()];
    for (i, form) in forms.iter().enumerate() {
        for (j, multiplier) in multipliers.iter().enumerate() {
            let row = i * multipliers.len() + j;
            for (powers, value) in form {
                let product = std::array::from_fn(|k| powers[k] + multiplier[k]);
                let column = columns.binary_search(&product).unwrap();
                let index = row * columns.len() + column;
                entries[index] = field(i64::from(entries[index]) + value);
            }
        }
    }
    Matrix::new::<23>(4 * multipliers.len(), columns.len(), entries)
        .unwrap()
        .canonical_row_basis::<23>()
        .unwrap()
        .rows()
}

fn smoothness_data(t: i64) -> [u8; 4] {
    let [a, b, c, d] = [t, t - 3, -2 * t - 3, -t];
    let discriminant = b * b * c * c - 4 * a * c.pow(3) - 4 * b.pow(3) * d - 27 * a * a * d * d
        + 18 * a * b * c * d;
    let binary = |a_value: i64, b_value: i64| {
        a * a_value.pow(3)
            + b * a_value.pow(2) * b_value
            + c * a_value * b_value.pow(2)
            + d * b_value.pow(3)
    };
    let det = -3 * t + (t + 3).pow(2);
    [
        field(det),
        field(discriminant),
        field(binary(-t - 3, t)),
        field(binary(-3, t + 3)),
    ]
}

fn main() {
    println!("prime=23 hyperplane=x=0");
    for (s, t) in [(9, 18), (3, 3)] {
        assert_eq!(field(t * (s - 1)), 6);
        let forms = leading_forms(t);
        let ranks = [2, 3, 4, 5].map(|degree| rank(degree, &forms));
        let dimensions = [2, 3, 4, 5].map(|degree| monomials(degree).len());
        assert_eq!(ranks, [4, 16, 34, 56]);
        assert_eq!(dimensions, [10, 20, 35, 56]);
        let data = smoothness_data(t);
        assert!(data.iter().all(|&value| value != 0));
        println!(
            "s={s} t={t} dimensions={dimensions:?} ranks={ranks:?} \
             hilbert=[1, 4, 6, 4, 1] length=16 \
             det_ly_lw={} discriminant_p={} p_at_ly_zero={} p_at_lw_zero={}",
            data[0], data[1], data[2], data[3]
        );
    }
}
