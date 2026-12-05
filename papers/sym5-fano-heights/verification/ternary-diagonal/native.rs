#[allow(dead_code)]
mod actual {
    include!("../stage4-marking/marking.rs");
    pub fn probe<const P: u8>() {
        for s in 2..=6 {
            let m = Field::<P>::marking(s);
            let z = Field::<P>::reduce(s * s);
            let d = z - 5;
            let delta =
                Field::<P>::reduce(-16 * (4 * m.elliptic_a.pow(3) + 27 * m.elliptic_b.pow(2)));
            let expected = [4096, 3i64.pow(12), z, (z + 27).pow(2), d.pow(6)]
                .into_iter()
                .fold(1, |a, b| Field::<P>::reduce(a * Field::<P>::reduce(b)));
            assert_eq!(delta, expected);
            assert_ne!(delta, 0);
            let c4 = Field::<P>::reduce(-48 * m.elliptic_a);
            let jr = Field::<P>::div(c4.pow(3), delta);
            assert_eq!(jr, Field::<P>::div((z + 3).pow(3) * (z + 27), z));
            let ca = Field::<P>::reduce(-27 * d.pow(2) * (z + 27) * (z + 243));
            let cb = Field::<P>::reduce(54 * d.pow(3) * (z + 27) * (z * z - 486 * z - 19683));
            let cd = Field::<P>::reduce(-16 * (4 * ca.pow(3) + 27 * cb.pow(2)));
            assert_eq!(
                cd,
                [4096, 3i64.pow(12), z.pow(3), (z + 27).pow(2), d.pow(6)]
                    .into_iter()
                    .fold(1, |a, b| Field::<P>::reduce(a * Field::<P>::reduce(b)))
            );
            let cc4 = Field::<P>::reduce(-48 * ca);
            assert_eq!(
                Field::<P>::div(cc4.pow(3), cd),
                Field::<P>::div((z + 243).pow(3) * (z + 27), z.pow(3))
            );
            for (point_id, point) in [m.base_a, m.base_b].into_iter().enumerate() {
                let [x, y] = point.unwrap();
                for control in 0..2 {
                    let residual = Field::<P>::reduce(
                        y * y - x.pow(3) - m.elliptic_a * x - m.elliptic_b - control,
                    );
                    let rank = Field::<P>::basis(1, 1, [residual]).rows();
                    assert_eq!(rank, control as usize);
                    println!("case {P} {s} {point_id} {control} {rank}");
                }
            }
        }
    }
}
fn main() {
    actual::probe::<23>();
    actual::probe::<47>();
    for x in 0i64..3 {
        assert_eq!((x.pow(3) - x).rem_euclid(3), 0);
        assert_ne!((x + 1) % 3, x);
        assert_eq!((x + 3) % 3, x);
    }
    let rank = ergodis::matrix::Matrix::new::<3>(3, 3, vec![0, 0, 1, 1, 0, 0, 0, 1, 0])
        .unwrap()
        .canonical_row_basis::<3>()
        .unwrap()
        .rows();
    assert_eq!(rank, 3);
    println!("F3 rotation: (0,0) -> (1,0) -> (2,0) -> (0,0); permutation rank=3");
}
