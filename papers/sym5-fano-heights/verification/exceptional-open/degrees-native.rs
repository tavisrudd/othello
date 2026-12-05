// Input lines give a square matrix's size followed by its entries modulo 11.
use ergodis::matrix::Matrix;
use std::io::{self, BufRead};

fn main() {
    for line in io::stdin().lock().lines() {
        let line = line.expect("read matrix");
        let mut entries = line.split_whitespace();
        let size: usize = entries.next().unwrap().parse().unwrap();
        let data: Vec<u8> = entries.map(|entry| entry.parse().unwrap()).collect();
        let matrix = Matrix::new::<11>(size, size, data).unwrap();
        println!("{}", matrix.canonical_row_basis::<11>().unwrap().rows());
    }
}
