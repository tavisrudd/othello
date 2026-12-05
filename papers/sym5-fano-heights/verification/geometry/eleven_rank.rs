use ergodis::matrix::Matrix;
use std::io::{self, Read};

fn main() {
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).unwrap();
    let mut values = input.split_whitespace().map(|x| x.parse::<u8>().unwrap());
    let rows = 350;
    let cols = 210;
    let matrix: Vec<_> = values.by_ref().collect();
    assert_eq!(matrix.len(), rows * cols);
    let result = Matrix::new::<11>(rows, cols, matrix)
        .unwrap()
        .canonical_row_basis::<11>()
        .unwrap();
    println!("{}", result.rows());
}
