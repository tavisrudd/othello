use ergodis::field::SmallField;
use ergodis::matrix::Matrix;

fn rank(field: &SmallField, rows: usize, columns: usize, entries: Vec<u8>) -> usize {
    Matrix::new_with_field(field, rows, columns, entries)
        .unwrap()
        .canonical_row_basis_with(field)
        .unwrap()
        .rows()
}

fn squarefree_rank(field: &SmallField, polynomial: &[u8]) -> usize {
    let degree = polynomial.len() - 1;
    let size = 2 * degree - 1;
    let mut data = vec![0; size * size];
    for shift in 0..degree - 1 {
        for (power, &value) in polynomial.iter().enumerate() {
            data[shift * size + shift + power] = value;
        }
    }
    for shift in 0..degree {
        let row = degree - 1 + shift;
        for (power, &value) in polynomial.iter().enumerate().skip(1) {
            data[row * size + shift + power - 1] = field.mul((power % 7) as u8, value);
        }
    }
    rank(field, size, size, data)
}

fn main() {
    // The two roots of t² - 3t - 9 in the basis (1,t).
    let field = SmallField::from_modulus(7, &[5, 4, 1]).unwrap();
    let residue = |value: i32| value.rem_euclid(7) as u8;
    for t in [7, field.sub(3, 7)] {
        let linear = |constant, slope| field.add(residue(constant), field.mul(residue(slope), t));
        let divide = |value, divisor| field.mul(value, field.inverse(divisor).unwrap());
        let i = linear(-9, 6);
        assert_eq!(field.mul(i, i), 6);
        assert_eq!(field.pow(divide(linear(6, 1), t), 2), 5);
        let dt_branch = linear(-3, 2);
        let dz_dt = divide(linear(-72, -12), field.pow(t, 3));
        let catalectic = divide(linear(-96, 16), residue(27));
        let m = linear(18, 6);
        assert!(
            [dt_branch, dz_dt, catalectic, m]
                .into_iter()
                .all(|value| value != 0)
        );

        let mut quartic = Vec::new();
        let even = [(1, -1), (0, 0), (2, 2), (0, 0), (1, -1)];
        for (l2, u2) in even {
            let a = linear(-3 * u2 - 3 * l2, -l2);
            quartic.push(divide(a, m));
        }
        for (l2, u2) in even {
            let b = linear(3 * u2, u2 + l2);
            quartic.push(divide(b, m));
        }
        let i_over_t = divide(i, t);
        let two_i_over_t = field.mul(2, i_over_t);
        let two_over_t = divide(2, t);
        quartic.extend([i_over_t, 0, 0, 0, field.sub(0, i_over_t)]);
        quartic.extend([0, two_i_over_t, 0, two_i_over_t, 0]);
        quartic.extend([0, two_over_t, 0, field.sub(0, two_over_t), 0]);

        let g = [
            linear(3, -2),
            0,
            residue(-66),
            0,
            linear(-99, 66),
            0,
            residue(132),
            0,
            linear(-99, 66),
            0,
            residue(-66),
            0,
            linear(3, -2),
        ];
        let incidence = [
            divide(linear(-4, 1), residue(288)),
            divide(linear(15, -1), residue(864)),
            divide(linear(51, -10), residue(864)),
            divide(linear(4, -1), residue(288)),
        ];
        let incidence_discriminant = divide(linear(34, -7), residue(1679616));
        // z³/(z+27)^4 at z=5 on the chordal marked parameter.
        let target_discriminant = divide(field.pow(5, 3), field.pow(residue(32), 4));
        let ranks = [
            rank(&field, 5, 5, quartic),
            squarefree_rank(&field, &g),
            squarefree_rank(&field, &incidence),
        ];
        assert_eq!(ranks, [5, 23, 5]);
        assert!(g[12] != 0 && incidence[0] != 0 && incidence[3] != 0);
        assert!(incidence_discriminant != 0 && target_discriminant != 0);
        println!(
            "t={t} branch_derivative={dt_branch} dz_dt={dz_dt} m={m} catalectic={catalectic} quartic_rank={} smoothing_rank={} incidence_rank={} incidence_discriminant={incidence_discriminant} target_discriminant={target_discriminant}",
            ranks[0], ranks[1], ranks[2]
        );
        println!("G {}", g.map(|value| value.to_string()).join(" "));
    }
}
