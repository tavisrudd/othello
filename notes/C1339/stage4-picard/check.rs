//! Finite checks for the integral Picard calculation. Matrix reductions use Ergodis.
use ergodis::matrix::Matrix;

mod geometry {
    #![allow(dead_code)]
    include!("../stage4-marking/marking.rs");

    pub(super) fn gradient_ranks<const P: u8>(s: i64) -> [usize; 4] {
        let w = Field::<P>::div(27, s);
        [s, -s, w, -w].map(|parameter| {
            Field::<P>::smooth(&Field::<P>::marking(Field::<P>::reduce(parameter)))
        })
    }
}

// The two equations A T = T B for the upper and lower generators on binary
// forms of degrees 1 and 5. Columns of T are images of X^(5-k) Y^k.
fn intertwiner_rank<const P: u8>() -> usize {
    let mut data = vec![0_u8; 24 * 12];
    for generator in 0..2 {
        for j in 0..2 {
            for k in 0..6 {
                let row = (generator * 2 + j) * 6 + k;
                let coeff = &mut data[12 * row..12 * (row + 1)];
                if generator == 0 {
                    if j == 0 {
                        coeff[6 + k] = 1;
                    }
                    if k > 0 {
                        coeff[6 * j + k - 1] = P - k as u8;
                    }
                } else {
                    if j == 1 {
                        coeff[k] = 1;
                    }
                    if k < 5 {
                        coeff[6 * j + k + 1] = P - (5 - k) as u8;
                    }
                }
            }
        }
    }
    Matrix::new::<P>(24, 12, data)
        .unwrap()
        .canonical_row_basis::<P>()
        .unwrap()
        .rows()
}

fn certify<const P: u8>(expected: usize) {
    let p = i64::from(P);
    let root = (1..p).find(|s| (s * s + 11) % p == 0).unwrap();
    assert_ne!((-256_i64 * 11_i64.pow(3)).rem_euclid(p), 0);
    let ranks = geometry::gradient_ranks::<P>(root);
    assert_eq!(ranks, [210; 4]);
    let rhs = |x: i64| (x.pow(3) - x * x - 77 * x + 289).rem_euclid(p);
    let mut affine = 0;
    let mut two_torsion_x = 0;
    for x in 0..p {
        let value = rhs(x);
        if value == 0 {
            two_torsion_x += 1;
        }
        affine += (0..p).filter(|y| y * y % p == value).count();
    }
    let order = affine + 1;
    assert_eq!(order, expected);
    assert!(order % 2 == 1 && two_torsion_x == 0);
    let rank = intertwiner_rank::<P>();
    assert_eq!(rank, 12);
    println!(
        "p={P} sqrt_minus_11={root} smooth_ranks={ranks:?} hom_rank={rank}/12 affine={affine} E_order={order} affine_two_torsion={two_torsion_x} two_primary_candidates_per_entry=1"
    );
}

fn main() {
    certify::<23>(21);
    certify::<31>(37);
    certify::<59>(63);
}
