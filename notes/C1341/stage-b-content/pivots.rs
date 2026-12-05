//! Select independent rows of a quadratic coefficient Macaulay system.
use ergodis::matrix::Matrix;
use std::io::{self, Read};

fn pivots<const P: u8>(entries: Vec<u8>) -> Vec<usize> {
    let echelon = Matrix::new::<P>(420, 700, entries).unwrap()
        .canonical_row_basis::<P>().unwrap();
    (0..echelon.rows()).map(|i| echelon.row(i).iter().position(|v| *v != 0).unwrap()).collect()
}

fn main() {
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).unwrap();
    let entries: Vec<u8> = input.split_whitespace().map(|s| s.parse::<u8>().unwrap()).collect();
    let indices = match std::env::args().nth(1).as_deref() {
        Some("2") => pivots::<2>(entries),
        Some("5") => pivots::<5>(entries),
        Some("7") => pivots::<7>(entries),
        Some("13") => pivots::<13>(entries),
        Some("19") => pivots::<19>(entries),
        _ => pivots::<23>(entries),
    };
    for i in indices {
        println!("{i}");
    }
}
