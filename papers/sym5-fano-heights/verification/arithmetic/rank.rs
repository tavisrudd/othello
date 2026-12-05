use ergodis::matrix::Matrix;
use std::io::{self, BufRead};
fn rank<const P: u8>(r: usize, c: usize, d: Vec<u8>) -> usize {
    Matrix::new::<P>(r, c, d)
        .unwrap()
        .canonical_row_basis::<P>()
        .unwrap()
        .rows()
}
fn main() {
    for l in io::stdin().lock().lines() {
        let l = l.unwrap();
        let mut x = l.split_whitespace();
        let p: u8 = x.next().unwrap().parse().unwrap();
        let r = x.next().unwrap().parse().unwrap();
        let c = x.next().unwrap().parse().unwrap();
        let d = x.map(|v| v.parse().unwrap()).collect();
        let n = match p {
            2 => rank::<2>(r, c, d),
            3 => rank::<3>(r, c, d),
            5 => rank::<5>(r, c, d),
            7 => rank::<7>(r, c, d),
            _ => panic!(),
        };
        println!("{n}");
    }
}
