use ergodis::field::SmallField;
use ergodis::matrix::Matrix;
use std::collections::BTreeMap;

type Monomial = [usize; 5];

const TERMS: [(Monomial, i32, i32); 11] = [
    ([3, 0, 0, 0, 0], 1, 0),
    ([2, 1, 0, 0, 0], 1, -3),
    ([1, 2, 0, 0, 0], -2, -3),
    ([0, 3, 0, 0, 0], -1, 0),
    ([1, 0, 2, 0, 0], 0, 3),
    ([0, 1, 2, 0, 0], -1, 0),
    ([1, 0, 0, 2, 0], 1, 0),
    ([0, 1, 0, 2, 0], 1, 3),
    ([0, 0, 1, 1, 1], 2, 0),
    ([1, 0, 0, 0, 2], -1, -3),
    ([0, 1, 0, 0, 2], 0, -3),
];

fn monomials(degree: usize) -> impl Iterator<Item = Monomial> {
    (0..=degree).flat_map(move |a| {
        (0..=degree - a).flat_map(move |b| {
            (0..=degree - a - b).flat_map(move |c| {
                (0..=degree - a - b - c).map(move |d| [a, b, c, d, degree - a - b - c - d])
            })
        })
    })
}

fn matrix(numerator: [i32; 2], denominator: [i32; 2]) -> Vec<i32> {
    let columns: BTreeMap<_, _> = monomials(6)
        .enumerate()
        .map(|(i, term)| (term, i))
        .collect();
    let width = 2 * columns.len();
    let mut data = Vec::with_capacity(700 * width);
    for variable in 0..5 {
        for multiplier in monomials(4) {
            let mut row = vec![0; width];
            for (term, slope, constant) in TERMS {
                let exponent = term[variable];
                if exponent == 0 {
                    continue;
                }
                let mut output = std::array::from_fn(|i| term[i] + multiplier[i]);
                output[variable] -= 1;
                let offset = 2 * columns[&output];
                for coordinate in 0..2 {
                    row[offset + coordinate] += exponent as i32
                        * (slope * numerator[coordinate] + constant * denominator[coordinate]);
                }
            }
            data.extend_from_slice(&row);
            // Multiplication by b in the basis (1,b), using b^2 = b - 3.
            for pair in row.chunks_exact(2) {
                data.extend([-3 * pair[1], pair[0] + pair[1]]);
            }
        }
    }
    data
}

fn main() {
    for (mark, numerator, denominator) in [("A", [0, -1], [1, 0]), ("B", [-3, 6], [14, -1])] {
        let data = matrix(numerator, denominator);
        for prime in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 59] {
            let field = SmallField::new(prime, 1).unwrap();
            let entries: Vec<u8> = data
                .iter()
                .map(|value| value.rem_euclid(i32::from(prime)) as u8)
                .collect();
            let echelon = Matrix::new_with_field(&field, 700, 420, entries)
                .unwrap()
                .canonical_row_basis_with(&field)
                .unwrap();
            println!("{mark} {prime} {}", echelon.rows());
        }
    }
}
