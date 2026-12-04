//! Exact diagonal-deformation and specialization check on a six-dimensional algebra.
use ergodis::matrix::Matrix;
use std::collections::BTreeMap;

// Exponents are ordered q=1/t, alpha, beta, T.
type Poly = BTreeMap<[u8; 4], i64>;

fn term(exponents: [u8; 4], coefficient: i64) -> Poly {
    BTreeMap::from([(exponents, coefficient)])
}

fn add(out: &mut Poly, other: &Poly, scale: i64) {
    for (&exponents, &coefficient) in other {
        *out.entry(exponents).or_default() += scale * coefficient;
    }
    out.retain(|_, coefficient| *coefficient != 0);
}

fn multiply(left: &Poly, right: &Poly) -> Poly {
    let mut result = Poly::new();
    for (&a, &x) in left {
        for (&b, &y) in right {
            let exponents = std::array::from_fn(|i| a[i] + b[i]);
            *result.entry(exponents).or_default() += x * y;
        }
    }
    result.retain(|_, coefficient| *coefficient != 0);
    result
}

fn determinant(matrix: &[[Poly; 6]; 6], row: usize, columns: &[usize]) -> Poly {
    if columns.is_empty() {
        return term([0; 4], 1);
    }
    let mut result = Poly::new();
    for (index, &column) in columns.iter().enumerate() {
        let entry = &matrix[row][column];
        if entry.is_empty() {
            continue;
        }
        let mut remaining = columns.to_vec();
        remaining.remove(index);
        let minor = determinant(matrix, row + 1, &remaining);
        add(
            &mut result,
            &multiply(entry, &minor),
            if index % 2 == 0 { 1 } else { -1 },
        );
    }
    result
}

fn characteristic_matrix() -> [[Poly; 6]; 6] {
    let mut matrix: [[Poly; 6]; 6] = std::array::from_fn(|_| std::array::from_fn(|_| Poly::new()));
    for (column, entries) in matrix.iter_mut().enumerate() {
        entries[column] = term([0, 0, 0, 1], 1);
    }
    // Basis 1,u,u²,v,uv,u²v. Substitutions are u³=q(u-u²) and v²=-qv.
    for j in 0..2 {
        for i in 0..3 {
            let source = 3 * j + i;
            if i < 2 {
                add(&mut matrix[source + 1][source], &term([0, 1, 0, 0], -1), 1);
            } else {
                add(&mut matrix[source - 1][source], &term([1, 1, 0, 0], -1), 1);
                add(&mut matrix[source][source], &term([1, 1, 0, 0], 1), 1);
            }
            if j == 0 {
                add(&mut matrix[source + 3][source], &term([0, 0, 1, 0], -1), 1);
            } else {
                add(&mut matrix[source][source], &term([1, 0, 1, 0], 1), 1);
            }
        }
    }
    matrix
}

fn rank(matrix: &[[Poly; 6]; 6], values: [i64; 4]) -> usize {
    let data: Vec<u8> = matrix
        .iter()
        .flatten()
        .map(|p| {
            p.iter()
                .map(|(e, c)| {
                    (0..4).fold(*c, |product, i| product * values[i].pow(u32::from(e[i])))
                })
                .sum::<i64>()
                .rem_euclid(23) as u8
        })
        .collect();
    Matrix::new::<23>(6, 6, data)
        .unwrap()
        .canonical_row_basis::<23>()
        .unwrap()
        .rows()
}

fn factored_characteristic() -> Poly {
    let t_variable = term([0, 0, 0, 1], 1);
    let mut shifted = t_variable.clone();
    add(&mut shifted, &term([1, 0, 1, 0], 1), 1);
    let quadratic_at = |variable: &Poly| {
        let mut result = multiply(variable, variable);
        add(&mut result, &multiply(&term([1, 1, 0, 0], 1), variable), 1);
        add(&mut result, &term([1, 2, 0, 0], -1), 1);
        result
    };
    [
        &t_variable,
        &shifted,
        &quadratic_at(&t_variable),
        &quadratic_at(&shifted),
    ]
    .into_iter()
    .fold(term([0; 4], 1), |product, factor| {
        multiply(&product, factor)
    })
}

fn leading_coefficient(poly: &Poly) -> (u8, Poly) {
    let degree = poly.last_key_value().unwrap().0[0];
    let terms = poly
        .iter()
        .filter(|(exponents, _)| exponents[0] == degree)
        .map(|(&[_, a, b, t], &c)| ([0, a, b, t], c))
        .collect();
    (degree, terms)
}

fn main() {
    let matrix = characteristic_matrix();
    let ranks = [[1, 2, 3, 0], [1, 2, 3, 1], [1, 0, 3, 0]].map(|values| rank(&matrix, values));
    assert_eq!(ranks, [5, 6, 3]);
    let characteristic = determinant(&matrix, 0, &[0, 1, 2, 3, 4, 5]);
    assert_eq!(characteristic, factored_characteristic());
    let mut escape_factor = term([0, 2, 2, 0], 1);
    add(&mut escape_factor, &term([0, 1, 3, 0], 1), 1);
    let mut finite_factor = term([0, 0, 0, 2], 1);
    add(&mut finite_factor, &term([0, 1, 0, 1], -1), 1);
    assert_eq!(
        leading_coefficient(&characteristic),
        (4, multiply(&escape_factor, &finite_factor))
    );
    let early_projection = characteristic
        .into_iter()
        .filter(|(exponents, _)| exponents[1] == 0)
        .collect();
    assert_eq!(
        leading_coefficient(&early_projection),
        (3, term([0, 0, 3, 3], 1))
    );
    println!("mod23_ranks={ranks:?}");
    println!("deformed_length=6 t_valuation=-4 escaping_length=4");
    println!("leading_coefficient=alpha*beta^2*(alpha+beta)*T*(T-alpha)");
    println!("monic_finite=T*(T-alpha) late_projected=T^2");
    println!("early_t_valuation=-3 early_monic_projected=T^3");
}
