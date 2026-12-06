const Q: i128 = 504;
const D: i128 = 1000000;
fn bracket(n: i128, d: i128) -> (i128, i128) {
    let (mut lo, mut hi) = (0, 20000000);
    while lo + 1 < hi {
        let mid = (lo + hi) / 2;
        if mid * mid * d <= D * D * n {
            lo = mid
        } else {
            hi = mid
        }
    }
    assert!(lo * lo * d <= D * D * n && hi * hi * d > D * D * n);
    (lo, hi)
}
fn point_distance(a: (i128, i128), b: (i128, i128), p: i128) {
    let (dx, dy) = (b.0 - a.0, b.1 - a.1);
    let (wx, wy) = (p * Q - a.0 * D, -a.1 * D);
    let length = dx * dx + dy * dy;
    assert!(length > 0);
    let dot = wx * dx + wy * dy;
    let (num, den) = if dot <= 0 {
        (wx * wx + wy * wy, Q * Q * D * D)
    } else if dot >= D * length {
        let vx = p * Q - b.0 * D;
        let vy = -b.1 * D;
        (vx * vx + vy * vy, Q * Q * D * D)
    } else {
        ((wx * dy - wy * dx).pow(2), Q * Q * D * D * length)
    };
    assert!(10000 * num > den);
}
fn clearance(a: (i128, i128), b: (i128, i128), interval: (i128, i128)) {
    assert!(a.1 >= 0 && b.1 >= 0 && (a.1 > 0 || b.1 > 0));
    for point in [a, b] {
        let x = point.0 * D;
        let gap = if x < interval.0 * Q {
            interval.0 * Q - x
        } else if x > interval.1 * Q {
            x - interval.1 * Q
        } else {
            0
        };
        assert!(10000 * (gap * gap + (point.1 * D).pow(2)) > Q * Q * D * D);
    }
    point_distance(a, b, interval.0);
    point_distance(a, b, interval.1);
}
fn main() {
    let direct_u = 3 * Q / 2;
    let reciprocal_u = 18 * Q;
    let direct_s = 2 * Q / 3;
    let reciprocal_s = Q / 18;
    assert_eq!(direct_u * reciprocal_u, 27 * Q * Q);
    assert_eq!(direct_s * direct_u, Q * Q);
    assert_eq!(reciprocal_s * reciprocal_u, Q * Q);
    assert_eq!(4 * direct_u.pow(2), 9 * Q * Q);
    assert_eq!(reciprocal_u.pow(2), 324 * Q * Q);
    let mut upoles = vec![(0, 0)];
    for (n, d) in [(5, 1), (27, 1), (729, 5)] {
        let (a, b) = bracket(n, d);
        upoles.extend([(a, b), (-b, -a)]);
    }
    let mut spoles = vec![];
    for (n, d) in [(1, 5), (1, 27), (5, 729)] {
        let (a, b) = bracket(n, d);
        spoles.extend([(a, b), (-b, -a)]);
    }
    let routes = vec![
        (
            "u_rect",
            vec![(3528, 0), (3528, 1512), (direct_u, 1512), (direct_u, 0)],
            false,
        ),
        (
            "u_diag",
            vec![(3528, 0), (2016, 2016), (direct_u, 0)],
            false,
        ),
        (
            "s_A12",
            vec![(72, 0), (72, 42), (direct_s, 42), (direct_s, 0)],
            true,
        ),
        (
            "s_A8",
            vec![(72, 0), (72, 63), (direct_s, 63), (direct_s, 0)],
            true,
        ),
        (
            "s_B12",
            vec![(72, 0), (72, 42), (reciprocal_s, 42), (reciprocal_s, 0)],
            true,
        ),
        (
            "s_B8",
            vec![(72, 0), (72, 63), (reciprocal_s, 63), (reciprocal_s, 0)],
            true,
        ),
    ];
    for (name, vertices, s) in routes {
        let poles = if s { &spoles } else { &upoles };
        for (index, pair) in vertices.windows(2).enumerate() {
            for &pole in poles {
                clearance(pair[0], pair[1], pole);
            }
            let dx = (pair[1].0 - pair[0].0) as i64;
            let dy = (pair[1].1 - pair[0].1) as i64;
            let rank = ergodis::matrix::Matrix::new::<29>(
                1,
                2,
                vec![dx.rem_euclid(29) as u8, dy.rem_euclid(29) as u8],
            )
            .unwrap()
            .canonical_row_basis::<29>()
            .unwrap()
            .rows();
            assert_eq!(rank, 1);
            println!("segment,{name},{index},clearance_gt=1/100,tangent_rank29={rank}");
            println!("control,{},{index},0,1", u8::from(s));
        }
        println!("route,{name},segments={}", vertices.len() - 1);
    }
    assert_eq!(
        upoles
            .iter()
            .filter(|&&(a, b)| a > -20 * D && b < 20 * D)
            .count(),
        7
    );
    assert_eq!(spoles.iter().filter(|&&(a, b)| 0 < a && b < D).count(), 3);
    for (kind, poles) in [("u", upoles), ("s", spoles)] {
        for (index, (a, b)) in poles.iter().enumerate() {
            println!("pole,{kind},{index},{a},{b}");
        }
    }
    println!("control,0,99,7,0");
    println!("control,1,99,3,0");
    assert_eq!(3i64.pow(5), 243);
    println!("reciprocal,uA=3/2,uB=18,XA=9/4,XB=324,det3_sym5_cup=243");
}
