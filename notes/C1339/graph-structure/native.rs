use ergodis::matrix::Matrix;
use std::io::{self, BufRead};

fn main() {
    for line in io::stdin().lock().lines() {
        let line = line.expect("read matrix");
        let mut entries = line.split_whitespace();
        let rows: usize = entries.next().unwrap().parse().unwrap();
        let columns: usize = entries.next().unwrap().parse().unwrap();
        let data: Vec<u8> = entries.map(|entry| entry.parse().unwrap()).collect();
        let matrix = Matrix::new::<7>(rows, columns, data).unwrap();
        let rank = matrix.canonical_row_basis::<7>().unwrap().rows();
        let kernel = matrix.null_space::<7>().unwrap();
        print!("{rank}");
        for row in 0..kernel.rows() {
            print!(" ");
            for value in kernel.row(row) {
                print!("{value}");
            }
        }
        println!();
    }
}
