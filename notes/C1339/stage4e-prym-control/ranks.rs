use ergodis::matrix::Matrix;

fn rank(a: &[u8]) -> usize {
    Matrix::new::<23>(3, 3, a.to_vec()).unwrap().canonical_row_basis::<23>().unwrap().rows()
}

fn main() {
    let cases: [(&str, [u8; 9], usize); 4] = [
        ("node_ab", [0, 1, 0, 1, 0, 0, 0, 0, 0], 2),
        ("smooth_ab_plus_c2", [0, 1, 0, 1, 0, 0, 0, 0, 2], 3),
        ("z_fibre_0_8_1", [8, 0, 19, 0, 10, 17, 19, 17, 1], 2),
        ("w_fibre_0_8_1", [17, 12, 20, 12, 4, 10, 20, 10, 4], 2),
    ];
    for (name, matrix, expected) in cases {
        let actual = rank(&matrix);
        assert_eq!(actual, expected);
        println!("{name} rank={actual}");
    }
    let squares: Vec<u8> = (0u8..23).map(|x| (u16::from(x)*u16::from(x)%23) as u8).collect();
    assert!(squares.contains(&12));
    assert!(!squares.contains(&7));
    println!("z fibre split=true; w fibre split=false over F23");
}
