use ergodis::matrix::Matrix;
use std::env;
use std::io::{self, BufRead};

fn rank<const PRIME: u8>(rows: usize, columns: usize, entries: &[i32]) -> usize {
    let values = entries
        .iter()
        .map(|entry| entry.rem_euclid(i32::from(PRIME)) as u8)
        .collect::<Vec<_>>();
    Matrix::new::<PRIME>(rows, columns, values)
        .unwrap()
        .canonical_row_basis::<PRIME>()
        .unwrap()
        .rows()
}

fn main() {
    match env::args().nth(1).as_deref() {
        Some("geometry") => {
            let slopes = [1, 1, 1, 0, 0, 1, 0, 0, 1, 1];
            let grid_face = [1, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0];
            let signed_chamber_facets = [
                1, -1, 0, 0, 0, // x0 - x1
                0, 1, -1, 0, 0, // x1 - x2
                0, 0, 1, -1, 0, // x2 - x3
                0, 0, 0, 1, -1, // x3 - x4
                0, 0, 0, 1, 1, // x3 + x4
            ];
            let signed_chamber_rays = [
                1, 0, 0, 0, 0, // e0
                1, 1, 0, 0, 0, // e0 + e1
                1, 1, 1, 0, 0, // e0 + e1 + e2
                1, 1, 1, 1, -1, // ray where x3 + x4 is zero
                1, 1, 1, 1, 1, // ray where x3 - x4 is zero
            ];
            println!("slopes rank over F11 = {}", rank::<11>(2, 5, &slopes));
            println!("grid face rank over F11 = {}", rank::<11>(3, 5, &grid_face));
            println!(
                "signed chamber facet ranks over F2 and F11 = {}, {}",
                rank::<2>(5, 5, &signed_chamber_facets),
                rank::<11>(5, 5, &signed_chamber_facets),
            );
            println!(
                "signed chamber ray ranks over F2 and F11 = {}, {}",
                rank::<2>(5, 5, &signed_chamber_rays),
                rank::<11>(5, 5, &signed_chamber_rays),
            );
        }
        Some("activity") => {
            for line in io::stdin().lock().lines() {
                let line = line.unwrap();
                let normal = parse_row(&line);
                assert_eq!(normal.len(), 5);
                let twice_value = normal.iter().sum();
                println!("{}", rank::<2>(1, 1, &[twice_value]));
            }
        }
        Some("type-b-bases") => {
            let mut count = 0;
            for line in io::stdin().lock().lines() {
                let line = line.unwrap();
                let vertices = parse_row(&line);
                assert_eq!(vertices.len(), 25);
                assert_eq!(rank::<2>(5, 5, &vertices), 5);
                assert_eq!(rank::<11>(5, 5, &vertices), 5);
                count += 1;
            }
            println!("{count} type-B simplex edge matrices have rank five over F2 and F11");
        }
        Some("type-b-wall") => {
            for line in io::stdin().lock().lines() {
                let line = line.unwrap();
                let values = parse_row(&line);
                assert!(!values.is_empty());
                let on_wall = rank::<2>(values.len(), 1, &values) == 0
                    && rank::<3>(values.len(), 1, &values) == 0;
                println!("{}", u8::from(on_wall));
            }
        }
        _ => panic!("expected geometry, activity, type-b-bases or type-b-wall"),
    }
}

fn parse_row(line: &str) -> Vec<i32> {
    line.split_whitespace()
        .map(|entry| entry.parse().unwrap())
        .collect()
}
