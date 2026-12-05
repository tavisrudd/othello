use ergodis::matrix::Matrix;
use std::io::{self, Read};
fn main() {
    let mut s = String::new();
    io::stdin().read_to_string(&mut s).unwrap();
    let entries: Vec<u8> = s.split_whitespace().map(|x| x.parse().unwrap()).collect();
    let basis = Matrix::new::<3>(210, 385, entries).unwrap().canonical_row_basis::<3>().unwrap();
    println!("{}", basis.rows());
}
