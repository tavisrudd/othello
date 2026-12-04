use ergodis::matrix::Matrix;

// The columns of the residual action on the span of 1,Y, minus identity.
fn inertia_control() {
    let wild_difference = Matrix::new::<2>(2, 2, vec![0, 1, 0, 0]).unwrap();
    assert_eq!(
        wild_difference.canonical_row_basis::<2>().unwrap().rows(),
        1
    );
    // Multiplication by zeta minus identity on F4, in the basis 1,zeta.
    let tame_difference = Matrix::new::<2>(2, 2, vec![1, 1, 1, 0]).unwrap();
    assert_eq!(
        tame_difference.canonical_row_basis::<2>().unwrap().rows(),
        2
    );
    // Constant reduction imposes k = 0 mod 3 on the tame character.
    let character = Matrix::new::<3>(1, 1, vec![1]).unwrap();
    assert_eq!(character.canonical_row_basis::<3>().unwrap().rows(), 1);
    println!("residual_ranks wild_minus_identity=1 zeta_minus_identity=2 tame_weight_constraint=1");
    let mut opposite = 0;
    for mask in 0_u8..16 {
        let complement = 31 ^ mask;
        assert_ne!(mask.count_ones() % 2, complement.count_ones() % 2);
        opposite += 1;
    }
    let permutations: usize = (1..=5).product();
    println!(
        "signed_pairs_per_permutation={opposite} permutations={permutations} opposite_weight_pairs={}",
        opposite * permutations
    );
    println!(
        "dyadic_AA_norm_degree={} source_denominator=3",
        3_u32.pow(5)
    );
}

// Count fixed signed permutations in the Burnside calculation. The image of
// +i is encoded by a signed one-based index, and the image of -i is its negative.
fn group_control() {
    let base = [2_i8, 1, 4, 3, 5];
    let identity = [1_i8, 2, 3, 4, 5];
    fn compose(a: [i8; 5], b: [i8; 5]) -> [i8; 5] {
        b.map(|v| v.signum() * a[usize::from(v.unsigned_abs()) - 1])
    }
    let mut counts = [0_usize; 4];
    let mut perm = identity;
    loop {
        for mask in 0..32_u8 {
            let g = std::array::from_fn(|i| {
                if mask & (1 << i) == 0 {
                    perm[i]
                } else {
                    -perm[i]
                }
            });
            let square = compose(g, g);
            counts[0] += 1;
            counts[1] += usize::from(compose(g, base) == compose(base, g));
            counts[2] += usize::from(square == identity);
            counts[3] += usize::from(square == base);
        }
        let Some(i) = (0..4).rev().find(|&i| perm[i] < perm[i + 1]) else {
            break;
        };
        let j = (i + 1..5).rev().find(|&j| perm[i] < perm[j]).unwrap();
        perm.swap(i, j);
        perm[i + 1..].reverse();
    }
    assert_eq!(counts, [3840, 64, 312, 8]);
    let mixed = (counts[0] + counts[1]) / 4;
    let diagonal = (counts[0] + counts[1] + 2 * counts[2] + 2 * counts[3]) / 8;
    println!("Tate summand orbits mixed={mixed} diagonal={diagonal} burnside_counts={counts:?}");
}

fn order_at_eleven(mut value: i64) -> u32 {
    assert!(value != 0);
    let mut order = 0;
    while value % 11 == 0 {
        order += 1;
        value /= 11;
    }
    order
}

// 116 times the two-sheet norm of 116y-W for W=116x-631.
fn norm_control() -> [i64; 4] {
    let a = 631_i64;
    let b = 116_i64;
    let coefficients = [
        -a.pow(3) + b * a.pow(2) + 77 * b * b * a - 289 * b.pow(3),
        -3 * a * a + 2 * b * a + 77 * b * b,
        2 * b - 3 * a,
        -1,
    ];
    // Check the cubic polynomial identity at four distinct rational x.
    for x in [-1_i64, 0, 1, 3] {
        let w = b * x - a;
        let actual = coefficients.iter().rev().fold(0, |sum, &c| sum * w + c);
        assert_eq!(
            actual,
            b * (w * w - b * b * (x * x * x - x * x - 77 * x + 289))
        );
    }
    coefficients
}

fn main() {
    let coefficients = norm_control();
    match std::env::args().nth(1).as_deref() {
        Some("--rows") => {
            println!("1 4");
            for (degree, &coefficient) in coefficients.iter().enumerate() {
                println!("{} {degree}", 2 * order_at_eleven(coefficient));
            }
        }
        None => {
            inertia_control();
            group_control();
            // At 0<s<1 the two determinant matchings tie. Check the
            // residual tangent matrix at every nonzero F_11 unit.
            for unit in 1_u8..11 {
                let square = u16::from(unit).pow(2);
                let data = vec![11 - unit, ((2 * square) % 11) as u8, 6, 11 - unit];
                assert_eq!(
                    Matrix::new::<11>(2, 2, data)
                        .unwrap()
                        .canonical_row_basis::<11>()
                        .unwrap()
                        .rows(),
                    1
                );
            }
            println!("nodal_tangent rank=1 for all 10 nonzero F11 units");
            println!("nodal_control_coefficients={coefficients:?}");
            println!(
                "nodal_control_valuations={:?}",
                coefficients.map(order_at_eleven)
            );
        }
        Some(_) => std::process::exit(2),
    }
}
