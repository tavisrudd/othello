use ergodis::matrix::Matrix;
use std::io::{self, BufRead};

fn basis<const P: u8>(rows: usize, cols: usize, entries: Vec<u8>, null: bool) -> Matrix {
    let matrix = Matrix::new::<P>(rows, cols, entries).unwrap();
    if null {
        matrix.null_space::<P>().unwrap()
    } else {
        matrix.canonical_row_basis::<P>().unwrap()
    }
}

fn main() {
    for line in io::stdin().lock().lines() {
        let line = line.unwrap();
        let mut input = line.split_whitespace();
        let prime: u8 = input.next().unwrap().parse().unwrap();
        let null = input.next().unwrap() == "null";
        let rows = input.next().unwrap().parse().unwrap();
        let cols = input.next().unwrap().parse().unwrap();
        let entries = input.map(|entry| entry.parse().unwrap()).collect();
        let result = match prime {
            7 => basis::<7>(rows, cols, entries, null),
            11 => basis::<11>(rows, cols, entries, null),
            _ => unreachable!(),
        };
        print!("{}", result.rows());
        for index in 0..result.rows() {
            for entry in result.row(index) {
                print!(" {entry}");
            }
        }
        println!();
    }
}
