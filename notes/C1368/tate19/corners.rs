use ergodis::{matrix::Matrix, FieldElement, Prime};
use std::collections::BTreeMap;
fn gcd(mut a: i64, mut b: i64) -> i64 {
    while b != 0 {
        (a, b) = (b, a % b);
    }
    a.abs()
}
fn rank(a: Vec<Vec<i64>>) -> usize {
    Matrix::new::<19>(
        a.len(),
        6,
        a.into_iter()
            .flatten()
            .map(|x| x.rem_euclid(19) as u8)
            .collect::<Vec<_>>(),
    )
    .unwrap()
    .canonical_row_basis::<19>()
    .unwrap()
    .rows()
}
fn matchings(v: Vec<usize>) -> Vec<Vec<(usize, usize)>> {
    if v.is_empty() {
        return vec![vec![]];
    }
    let mut out = vec![];
    for j in 1..v.len() {
        let rest = v
            .iter()
            .enumerate()
            .filter(|(i, _)| *i != 0 && *i != j)
            .map(|(_, x)| *x)
            .collect();
        for mut m in matchings(rest) {
            m.insert(0, (v[0], v[j]));
            out.push(m);
        }
    }
    out
}
fn main() {
    let mut components = BTreeMap::new();
    let mut incidences = vec![];
    for line in include_str!("corners-incidences.txt").lines() {
        let n: Vec<i64> = line
            .split(|c: char| !c.is_ascii_digit())
            .filter(|s| !s.is_empty())
            .map(|s| s.parse().unwrap())
            .collect();
        if line.starts_with("component") {
            components.insert(
                if n[0] == 0 { ('D', n[1]) } else { ('P', n[0]) },
                n[2..].to_vec(),
            );
        } else {
            incidences.push(n);
        }
    }
    assert_eq!(incidences.len(), 45);
    for (index, n) in incidences.iter().enumerate() {
        let u: Vec<i64> = (0..5).map(|i| i64::from(n[0] & (1 << i) != 0)).collect();
        let v: Vec<i64> = (0..5).map(|i| i64::from(n[1] & (1 << i) != 0)).collect();
        let origin = &components[&('P', n[2])];
        let opposite = &components[&('P', n[3])];
        let adjacent = [&components[&('D', n[4])], &components[&('D', n[5])]];
        let mut found = 0;
        let mut index_gcd = 0;
        for i in 0..5 {
            for j in i + 1..5 {
                index_gcd = gcd(index_gcd, u[i] * v[j] - u[j] * v[i]);
            }
        }
        assert_eq!(index_gcd, 1);
        for a in [-1, 1] {
            for b in [-1, 1] {
                let mismatches = (0..5)
                    .filter(|&k| {
                        (origin[k] + 2 * a * u[k] + 2 * b * v[k] - opposite[k]).rem_euclid(6) != 0
                    })
                    .count();
                let valid = mismatches == 0;
                println!("case,{index},{a},{b},{mismatches},{}", u8::from(valid));
                if valid {
                    found += 1;
                    let x: Vec<_> = (0..5)
                        .map(|k| (origin[k] + 2 * a * u[k]).rem_euclid(6))
                        .collect();
                    let y: Vec<_> = (0..5)
                        .map(|k| (origin[k] + 2 * b * v[k]).rem_euclid(6))
                        .collect();
                    assert!(
                        (x == *adjacent[0] && y == *adjacent[1])
                            || (x == *adjacent[1] && y == *adjacent[0])
                    );
                    println!("corner,{index},signs={a}:{b},saturation=1,intermediate=2");
                }
            }
        }
        assert_eq!(found, 1);
    }
    let planes = matchings((0..6).collect());
    assert_eq!(planes.len(), 15);
    for (index, plane) in planes.iter().enumerate() {
        let mut generators = vec![vec![0i64; 6]; 2];
        for (row, coeff) in [[-2, 1, 0], [-4, 0, 1]].iter().enumerate() {
            for (k, &(a, b)) in plane.iter().enumerate() {
                generators[row][a] = coeff[k];
                generators[row][b] = -coeff[k];
            }
        }
        assert_eq!(rank(generators.clone()), 2);
        for a in 1..6 {
            for b in a + 1..6 {
                let node: Vec<_> = (0..6)
                    .map(|i| if [0, a, b].contains(&i) { 1 } else { -1 })
                    .collect();
                let mut rows = generators.clone();
                rows.push(node);
                assert_eq!(rank(rows), 3);
            }
        }
        for (j, other) in planes.iter().enumerate() {
            if j != index {
                assert!(!generators
                    .iter()
                    .all(|g| other.iter().all(|&(a, b)| g[a] + g[b] == 0)));
            }
        }
        let f = |x: i64| FieldElement::<Prime<19>>::new(x.rem_euclid(19) as u8).unwrap();
        for lambda in 0..19 {
            let mut total = f(0);
            for k in 0..6 {
                let x = f(generators[0][k] + lambda * generators[1][k]);
                total = total + x * x * x;
            }
            assert_eq!(total.value(), 0);
        }
        println!("plane19,{index},line_rank=2,node_avoided=10,other_planes_excluded=14");
    }
    for a in [-1, 1] {
        for b in [-2, 2] {
            for c in [-4, 4] {
                let sum = a + b + c;
                assert_ne!(sum, 0);
                assert_ne!(sum % 11, 0);
                assert_ne!(sum % 19, 0);
            }
        }
    }
    println!("signed_weights,all_eight_nonzero,Z:F11:F19");
}
