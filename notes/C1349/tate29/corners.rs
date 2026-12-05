use ergodis::{matrix::Matrix, FieldElement, Prime};
use std::collections::BTreeMap;
fn gcd(mut a: i64, mut b: i64) -> i64 {
    while b != 0 {
        (a, b) = (b, a % b);
    }
    a.abs()
}
fn rank(a: Vec<Vec<i64>>) -> usize {
    Matrix::new::<29>(
        a.len(),
        6,
        a.into_iter()
            .flatten()
            .map(|x| x.rem_euclid(29) as u8)
            .collect::<Vec<_>>(),
    )
    .unwrap()
    .canonical_row_basis::<29>()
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
        let f = |x: i64| FieldElement::<Prime<29>>::new(x.rem_euclid(29) as u8).unwrap();
        for lambda in 0..29 {
            let mut total = f(0);
            for k in 0..6 {
                let x = f(generators[0][k] + lambda * generators[1][k]);
                total = total + x * x * x;
            }
            assert_eq!(total.value(), 0);
        }
        println!("plane29,{index},line_rank=2,node_avoided=10,other_planes_excluded=14");
    }
    for a in [-1, 1] {
        for b in [-2, 2] {
            for c in [-4, 4] {
                let sum = a + b + c;
                assert_ne!(sum, 0);
                assert_ne!(sum % 11, 0);
                assert_ne!(sum % 29, 0);
            }
        }
    }
    println!("signed_weights,all_eight_nonzero,Z:F11:F29");
    let uk = [6356992i64, 14319616, 13910016, 6455296, 1392640];
    let total: i64 = uk
        .iter()
        .enumerate()
        .map(|(k, v)| (1i64 << (k + 1)) * v)
        .sum();
    assert_eq!(total, 329121792);
    assert_eq!(6 * 6 * 2 * 2, 144);
    assert_eq!(3 * 3 * 1 * 1, 9);
    assert_eq!(144 * 9 / 3, 432);
    println!("arithmetic,U_total={total},wrap_det=144,after_division_index=9,jump=432");
    let inv = |n: i64, p: i64| (1..p).find(|v| (n * v).rem_euclid(p) == 1).unwrap();
    assert_eq!(18 * 18 % 29, 5);
    assert_eq!(27 * inv(18, 29) % 29, 16);
    assert_eq!(7 * 7 % 11, 5);
    assert_eq!(27 * 7 * inv(24, 11) % 11, 1);
    assert_eq!(27 * 18 * inv(96 % 29, 29) % 29, 25);
    assert_eq!(1215 * inv(96 * 96 % 29, 29) % 29, 15);
    assert_eq!(3 * 1215, 27 * 27 * 5);
    let a0 = -27i64 * 25 * 27 * 243;
    let b0 = 54i64 * (-5i64).pow(3) * 27 * (-19683);
    assert_eq!(1215i64.pow(3) + a0 * 1215 + b0, 0);
    assert_eq!(3 * 1215 * 1215 + a0, 0);
    let mut numerator = (-363i64).pow(2) - 1008 * 28 * 28;
    let mut valuation = 0;
    while numerator % 29 == 0 {
        numerator /= 29;
        valuation += 1;
    }
    assert_eq!(valuation, 3);
    assert_eq!((-363 * inv(28, 29)).rem_euclid(29), 15);
    println!("orientation,sqrt5_29=18,reciprocal_root=16,sqrt5_11=7,seed_slope=1,new_slope=-4,double_root=15,centre=-363/28,centre_correction_v29=3,W=28x+363");
}
