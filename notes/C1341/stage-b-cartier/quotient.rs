//! Return the canonical kernel basis for a six-column constraint matrix.
use ergodis::matrix::Matrix;
use std::io::{self, BufRead};

fn kernel<const P: u8>(data: Vec<u8>) -> Matrix {
    Matrix::new::<P>(data.len() / 6, 6, data)
        .unwrap()
        .null_space::<P>()
        .unwrap()
        .canonical_row_basis::<P>()
        .unwrap()
}

macro_rules! dispatch {
    ($p:expr, $data:expr; $($prime:literal),+) => {
        match $p { $($prime => kernel::<$prime>($data),)+ _ => panic!("unsupported prime") }
    };
}

fn main() {
    for line in io::stdin().lock().lines() {
        let line = line.unwrap();
        let mut fields = line.split_whitespace().map(|s| s.parse::<u8>().unwrap());
        let p = fields.next().unwrap();
        let result = dispatch!(p, fields.collect(); 7,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211,223,227,229,233,239,241,251);
        println!("{:?}", (0..result.rows()).map(|i| result.row(i)).collect::<Vec<_>>());
    }
}
