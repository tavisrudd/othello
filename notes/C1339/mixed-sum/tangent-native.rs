use ergodis::matrix::Matrix;
use std::io::{self, BufRead};

fn main() {
    for line in io::stdin().lock().lines() {
        let line = line.expect("read matrix");
        let mut entries = line.split_whitespace();
        let rows: usize = entries.next().unwrap().parse().unwrap();
        let columns: usize = entries.next().unwrap().parse().unwrap();
        let data: Vec<u8> = entries.map(|entry| entry.parse().unwrap()).collect();
        let matrix = Matrix::new::<23>(rows, columns, data).unwrap();
        println!("{}", matrix.canonical_row_basis::<23>().unwrap().rows());
    }
}
