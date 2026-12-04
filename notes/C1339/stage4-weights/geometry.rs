// Exact small projection degrees for the two transported positive markings.
use ergodis::Matrix;
type Column = [i64; 5];

fn gram(a: Column, b: Column) -> i64 {
    a.iter().zip(b).map(|(x, y)| x * y).sum::<i64>() + a.iter().sum::<i64>() * b.iter().sum::<i64>()
}
fn degree(c: i64, v: Column, w: Column) -> i64 {
    let matrix = [gram(v, v), gram(v, w), gram(w, v), gram(w, w)];
    let modular = matrix.map(|x| x.rem_euclid(11) as u8);
    assert_eq!(
        Matrix::new::<11>(2, 2, modular.to_vec())
            .unwrap()
            .canonical_row_basis::<11>()
            .unwrap()
            .rows(),
        2
    );
    c * c * (matrix[0] * matrix[3] - matrix[1] * matrix[2])
}
fn main() {
    let plus = degree(6, [1, 0, 0, 0, 0], [0, 1, 1, 0, 0]);
    let minus = degree(6, [1, 0, 0, 0, 0], [0, 1, -1, 0, 0]);
    let last = degree(2, [0, 0, 0, 1, 0], [0, 0, 0, 0, 1]);
    assert_eq!((plus, minus, last), (288, 144, 12));
    let gram4 = Matrix::new::<11>(
        4,
        4,
        (0..16)
            .map(|i| 1 + u8::from(i / 4 == i % 4))
            .collect::<Vec<_>>(),
    )
    .unwrap();
    assert_eq!(gram4.canonical_row_basis::<11>().unwrap().rows(), 4);
    // det(I+11^t)=5. Choose which two rows come from each marked surface.
    let elliptic = 6_i64.pow(2) * 2_i64.pow(2) * 6 * 5;
    let d = 16 * elliptic;
    let max_order = 5 * d - 1;
    let q = 1_000_000;
    assert!(2 * 5 * d < q);
    println!("mixed identity elliptic_degree={elliptic} projected_degree_per_axis={d}");
    println!("z_degrees pair_plus={plus} pair_minus={minus} w_last_pair={last}");
    println!("pilot denominator={q} numerators=1,1,1,1,1");
    println!("hensel_order_lower=2 multidegree_order_upper={max_order}");
}
