use ergodis::field::SmallField;
use ergodis::matrix::Matrix;

fn rank(field: &SmallField, size: usize, entries: Vec<u8>) -> usize {
    Matrix::new_with_field(field, size, size, entries)
        .unwrap()
        .canonical_row_basis_with(field)
        .unwrap()
        .rows()
}

// The derivative is padded to the formal degree n - 1 also when p divides n.
fn sylvester_rank(field: &SmallField, prime: u8, polynomial: &[u8]) -> usize {
    let n = polynomial.len() - 1;
    let size = 2 * n - 1;
    let mut entries = vec![0; size * size];
    for i in 0..n - 1 {
        entries[i * size + i..i * size + i + n + 1].copy_from_slice(polynomial);
    }
    for i in 0..n {
        let start = (n - 1 + i) * size + i;
        for j in 1..=n {
            entries[start + j - 1] = field.mul((j as u8) % prime, polynomial[j]);
        }
    }
    rank(field, size, entries)
}

fn main() {
    for prime in [3u8, 7] {
        let modulus = [prime - 1, prime - 1, 1]; // k² - k - 1
        let field = SmallField::from_modulus(prime, &modulus).unwrap();
        let residue = |c: i32| c.rem_euclid(i32::from(prime)) as u8;
        for (mark, k) in [prime, field.sub(1, prime)].into_iter().enumerate() {
            let linear = |a: i32, b: i32| field.add(residue(a), field.mul(residue(b), k));
            let divide = |a, b| field.mul(a, field.inverse(b).unwrap());
            let d = linear(2, 2); // k² + k + 1 at k² = k + 1
            let i = if prime == 3 {
                linear(-1, 2)
            } else {
                linear(-2, 4)
            };
            assert_eq!(field.pow(i, 2), residue(-1));
            let mut matrix = Vec::new();
            // L=1+P², U=i(1-P²), V=2iP in the primitive quartic frame.
            for (l2, u2) in [(1, -1), (0, 0), (2, 2), (0, 0), (1, -1)] {
                matrix.push(divide(linear(-u2 - l2, -l2), d));
            }
            for (l2, u2) in [(1, -1), (0, 0), (2, 2), (0, 0), (1, -1)] {
                matrix.push(divide(linear(u2, u2 + l2), d));
            }
            let i_k = divide(i, k);
            let two_i_k = field.add(i_k, i_k);
            let two_k = divide(residue(2), k);
            matrix.extend([i_k, 0, 0, 0, field.sub(0, i_k)]);
            matrix.extend([0, two_i_k, 0, two_i_k, 0]);
            matrix.extend([0, two_k, 0, field.sub(0, two_k), 0]);
            let quartic_rank = rank(&field, 5, matrix);
            let branch = [
                linear(1, -2),
                0,
                residue(-22),
                0,
                linear(-33, 66),
                0,
                residue(44),
                0,
                linear(-33, 66),
                0,
                residue(-22),
                0,
                linear(1, -2),
            ];
            let incidence = [linear(-4, 3), linear(5, -1), linear(17, -10), linear(4, -3)];
            let branch_rank = sylvester_rank(&field, prime, &branch);
            let incidence_rank = sylvester_rank(&field, prime, &incidence);
            assert_eq!((quartic_rank, branch_rank, incidence_rank), (5, 23, 5));
            assert!(branch[12] != 0 && incidence[0] != 0 && incidence[3] != 0);
            println!(
                "p={prime} mark={mark} frame={quartic_rank} branch={branch_rank} incidence={incidence_rank}"
            );
            // Multiplying by X² gives a repeated zero.
            for (kind, mut input) in [(0, branch.to_vec()), (1, incidence.to_vec())] {
                for repeated in [false, true] {
                    if repeated {
                        input.splice(0..0, [0, 0]);
                    }
                    let dimension = 2 * input.len() - 3;
                    let actual = sylvester_rank(&field, prime, &input);
                    assert_eq!(actual == dimension, !repeated);
                    println!(
                        "test {prime} {mark} {kind} {} {actual} {dimension}",
                        u8::from(repeated)
                    );
                }
            }
        }
    }
}
