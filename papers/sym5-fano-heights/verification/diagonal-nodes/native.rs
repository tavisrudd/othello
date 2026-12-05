use ergodis::matrix::Matrix;
use std::{
    env,
    io::{self, BufRead},
};
fn rank<const P: u8>(entries: &[i32]) -> usize {
    Matrix::new::<P>(
        5,
        2,
        entries
            .iter()
            .map(|v| v.rem_euclid(P as i32) as u8)
            .collect::<Vec<_>>(),
    )
    .unwrap()
    .canonical_row_basis::<P>()
    .unwrap()
    .rows()
}
fn families() -> Vec<Vec<Vec<i32>>> {
    let mut six = Vec::new();
    for i in 0..5 {
        let mut v = vec![0; 5];
        v[i] = 1;
        six.push(v);
    }
    six.push(vec![-1; 5]);
    let mut ten = Vec::new();
    for i in 0..5 {
        for j in i + 1..5 {
            for k in j + 1..5 {
                let mut v = vec![0; 5];
                v[i] = 1;
                v[j] = 1;
                v[k] = 1;
                ten.push(v);
            }
        }
    }
    vec![six, ten]
}
fn main() {
    if env::args().nth(1).as_deref() == Some("label") {
        for line in io::stdin().lock().lines() {
            let a: Vec<i32> = line
                .unwrap()
                .split_whitespace()
                .map(|v| v.parse().unwrap())
                .collect();
            assert_eq!(a.len(), 10);
            println!("{}", u8::from(rank::<7>(&a) == 2));
        }
        return;
    }
    for (name, vs, minor) in ["six", "ten"]
        .into_iter()
        .zip(families())
        .zip([3, 27])
        .map(|((n, v), m)| (n, v, m))
    {
        let mut count = 0;
        for i in 0..vs.len() {
            for j in i + 1..vs.len() {
                let a: Vec<i32> = (0..5).flat_map(|k| [vs[i][k], vs[j][k]]).collect();
                assert_eq!(rank::<2>(&a), 2);
                assert_eq!(rank::<3>(&a), 2);
                assert_eq!(rank::<7>(&a), 2);
                count += 1;
            }
        }
        for i in 0..5 {
            for j in i + 1..5 {
                let gii: i32 = vs.iter().map(|v| v[i] * v[i]).sum();
                let gjj: i32 = vs.iter().map(|v| v[j] * v[j]).sum();
                let gij: i32 = vs.iter().map(|v| v[i] * v[j]).sum();
                assert_eq!(gii * gjj - gij * gij, minor);
            }
        }
        println!(
            "{name}: {count} distinct pairs rank 2 over F2,F3,F7; ten projected Gram minors={minor}"
        );
    }
    assert_eq!(rank::<7>(&[1, 0, 0, 0, 0, 0, 0, 0, 0, 0]), 1);
    println!(
        "zero-second-column control: rank 1 over F7; integer saturation not inferred from these fields"
    );
}
