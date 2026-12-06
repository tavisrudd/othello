// Native Ergodis F_2 linear algebra for the C1362 checker.
// Each input line: MODE ROWS COLS entries... with MODE "rb" (canonical row basis)
// or "ns" (right null space). Output line: number of rows, then the rows flattened.
use ergodis::matrix::Matrix;
use std::io::{self, BufRead, Write};

fn main() {
    let stdout = io::stdout();
    let mut out = stdout.lock();
    for line in io::stdin().lock().lines() {
        let line = line.expect("read line");
        let mut it = line.split_whitespace();
        let mode = it.next().expect("mode");
        let rows: usize = it.next().unwrap().parse().unwrap();
        let cols: usize = it.next().unwrap().parse().unwrap();
        let data: Vec<u8> = it.map(|e| e.parse().unwrap()).collect();
        assert_eq!(data.len(), rows * cols);
        let m = Matrix::new::<2>(rows, cols, data).expect("matrix");
        let r = match mode {
            "rb" => m.canonical_row_basis::<2>().expect("row basis"),
            "ns" => m.null_space::<2>().expect("null space"),
            _ => panic!("unknown mode"),
        };
        let flat: Vec<String> = r.as_slice().iter().map(|v| v.to_string()).collect();
        writeln!(out, "{} {}", r.rows(), flat.join(" ")).unwrap();
    }
}
