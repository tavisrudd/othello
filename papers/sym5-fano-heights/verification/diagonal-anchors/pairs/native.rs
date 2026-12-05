use ergodis::matrix::Matrix;
use std::{
    env, fs,
    io::{self, BufRead},
};

fn rank(rows: usize, cols: usize, entries: Vec<u8>) -> usize {
    Matrix::new::<7>(rows, cols, entries)
        .unwrap()
        .canonical_row_basis::<7>()
        .unwrap()
        .rows()
}
fn z(e: usize) -> u8 {
    [1, 2, 4][e % 3]
}
fn main() {
    if env::args().nth(1).as_deref() == Some("label") {
        for line in io::stdin().lock().lines() {
            let entries: Vec<u8> = line
                .unwrap()
                .split_whitespace()
                .map(|s| s.parse().unwrap())
                .collect();
            assert_eq!(entries.len(), 4);
            println!("{}", u8::from(rank(2, 2, entries) == 2));
        }
        return;
    }
    let values: Vec<usize> = fs::read_to_string("exponents.txt")
        .unwrap()
        .split_whitespace()
        .map(|s| s.parse().unwrap())
        .collect();
    assert_eq!(values.len(), 36);
    assert!(values[..6].iter().all(|&e| e == 0));
    assert!(values.iter().all(|&e| e < 3));
    let mut rows: Vec<Vec<usize>> = values.chunks(6).skip(1).map(|r| r.to_vec()).collect();
    for row in &mut rows {
        row.swap(4, 5);
    }
    assert_eq!(
        rank(5, 6, rows.iter().flatten().map(|&e| z(e)).collect()),
        5
    );
    for i in 0..5 {
        for j in 0..5 {
            let inner: u16 = (0..6)
                .map(|k| u16::from(z(rows[i][k] + 3 - rows[j][k])))
                .sum();
            assert_eq!(inner % 7, if i == j { 6 } else { 0 });
            let gram: u16 = (0..5)
                .map(|k| u16::from(z(rows[k][j] + 3 - rows[k][i])))
                .sum();
            assert_eq!(gram % 7, if i == j { 5 } else { 6 });
        }
    }
    println!("F7 zeta=2: five-by-six rank=5; row Hermitian Gram=6I; first-five-column Gram=6I-J");
    for conjugate in 0..2 {
        let sign = if conjugate == 0 { 1 } else { 2 };
        let denominator = (8 - z(sign)) % 7;
        let inverse = (1..7).find(|x| (x * denominator) % 7 == 1).unwrap();
        for i in 0..5 {
            for j in i + 1..5 {
                let partners: Vec<usize> = [i, j]
                    .iter()
                    .map(|&r| {
                        let p: Vec<usize> = (0..5).filter(|&c| rows[r][c] == rows[r][5]).collect();
                        assert_eq!(p.len(), 1);
                        p[0]
                    })
                    .collect();
                assert_ne!(partners[0], partners[1]);
                let mut block = Vec::new();
                for r in [i, j] {
                    for &c in &partners {
                        block.push(
                            ((7 + z(sign * rows[r][c])) - z(sign * rows[r][5])) % 7 * inverse % 7,
                        );
                    }
                }
                assert_eq!(rank(2, 2, block), 2);
            }
        }
    }
    println!("F7 normalized partner minors: 10 row pairs x 2 conjugations have rank=2");
    assert_eq!(rank(2, 2, vec![0, 0, 0, 1]), 1);
    println!("failure control: singular block rank=1");
}
