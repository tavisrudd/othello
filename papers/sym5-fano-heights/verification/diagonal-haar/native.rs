use ergodis::matrix::Matrix;
type Poly = [i64; 13];
fn scalar(x: i64, p: i64) -> Poly {
    let mut a = [0; 13];
    a[0] = x.rem_euclid(p);
    a
}
fn add(a: Poly, b: Poly, p: i64) -> Poly {
    std::array::from_fn(|i| (a[i] + b[i]).rem_euclid(p))
}
fn scale(a: Poly, x: i64, p: i64) -> Poly {
    a.map(|v| (v * x).rem_euclid(p))
}
fn mul(a: Poly, b: Poly, p: i64) -> Poly {
    let mut out = [0; 13];
    for i in 0..13 {
        for j in 0..13 - i {
            out[i + j] = (out[i + j] + a[i] * b[j]).rem_euclid(p);
        }
    }
    out
}
fn pow(mut a: Poly, mut n: usize, p: i64) -> Poly {
    let mut out = scalar(1, p);
    while n > 0 {
        if n & 1 == 1 {
            out = mul(out, a, p);
        }
        a = mul(a, a, p);
        n /= 2;
    }
    out
}
fn inv(x: i64, p: i64) -> i64 {
    let mut y = x.rem_euclid(p);
    let mut n = p - 2;
    let mut out = 1;
    while n > 0 {
        if n & 1 == 1 {
            out = out * y % p;
        }
        y = y * y % p;
        n /= 2;
    }
    assert_eq!(out * x.rem_euclid(p) % p, 1);
    out
}
fn div(a: Poly, b: Poly, p: i64) -> Poly {
    let mut out = [0; 13];
    for i in 0..13 {
        let mut r = a[i];
        for k in 1..=i {
            r -= b[k] * out[i - k];
        }
        out[i] = (r * inv(b[0], p)).rem_euclid(p);
    }
    out
}
fn shift(a: Poly, n: usize) -> Poly {
    std::array::from_fn(|i| if i >= n { a[i - n] } else { 0 })
}
fn deriv(a: Poly, p: i64) -> Poly {
    std::array::from_fn(|i| {
        if i < 12 {
            (i as i64 + 1) * a[i + 1] % p
        } else {
            0
        }
    })
}
fn source(x: Poly, p: i64) -> Poly {
    let t = add(x, scalar(-5, p), p);
    let l = add(scale(x, 5, p), scalar(-729, p), p);
    let mut out = [0; 13];
    for (i, c) in [1366875, 1792125, 278550, 13810, 287, 1]
        .into_iter()
        .enumerate()
    {
        out = add(
            out,
            scale(mul(pow(l, i, p), pow(t, 5 - i, p), p), 11664 * c, p),
            p,
        );
    }
    out
}
fn moving(v: [i64; 6], a: i64, b: i64, c: i64, p: i64) -> [i64; 6] {
    let mut r = std::array::from_fn(|k| ((5 - 2 * k as i64) * a * v[k]).rem_euclid(p));
    for k in 0..5 {
        r[k + 1] = (r[k + 1] + (5 - k as i64) * b * v[k]).rem_euclid(p);
        r[k] = (r[k] + (k as i64 + 1) * c * v[k + 1]).rem_euclid(p);
    }
    r
}
fn run<const P: u8>() {
    let p = P as i64;
    let s2 = 1_000_000 % p;
    let s5 = pow(scalar(1000, p), 5, p)[0];
    let mut t = [0; 13];
    t[1] = 1;
    let raw = source(t, p);
    assert_eq!(raw[5], 223948800000i64.rem_euclid(p));
    assert_eq!(
        source(scalar(27, p), p)[0],
        1346200212461322240i64.rem_euclid(p)
    );
    let rho = (1..p).find(|v| v * v % p == 27 % p).unwrap();
    for chart in 0..3 {
        let (den, a, b, c, forcing) = if chart < 2 {
            let sign = if chart == 0 { 1 } else { -1 };
            let u = scale(add(scalar(rho, p), pow(t, 6, p), p), sign, p);
            let eu = scale(u, sign, p);
            let x = mul(u, u, p);
            let tt = add(x, scalar(-5, p), p);
            let l = add(scale(x, 5, p), scalar(-729, p), p);
            let m = scale(add(scalar(2 * rho, p), pow(t, 6, p), p), 32, p);
            let den = mul(mul(tt, l, p), m, p);
            let an = scale(
                mul(
                    eu,
                    add(
                        add(
                            mul(mul(l, pow(t, 6, p), p), m, p),
                            scale(mul(mul(tt, pow(t, 6, p), p), m, p), 15, p),
                            p,
                        ),
                        scale(mul(tt, l, p), 64, p),
                        p,
                    ),
                    p,
                ),
                -inv(6, p),
                p,
            );
            let a0 = add(den, scale(an, 6, p), p);
            assert_eq!(a0[0], 0);
            let a = std::array::from_fn(|i| if i < 12 { a0[i + 1] } else { 0 });
            let b = scale(mul(t, eu, p), s2 * inv(3, p), p);
            let cn = scale(
                mul(mul(m, add(l, scale(tt, 243, p), p), p), eu, p),
                -9 * 704 * 704 * inv(s2 * s2 % p, p) * s2 * inv(18, p),
                p,
            );
            let c = scale(shift(cn, 3), 6, p);
            let f = scale(
                mul(mul(mul(source(x, p), eu, p), tt, p), l, p),
                6 * inv(s5, p),
                p,
            );
            (den, a, b, c, f)
        } else {
            let tt = add(scalar(1, p), scale(pow(t, 2, p), -5, p), p);
            let l = add(scalar(5, p), scale(pow(t, 2, p), -729, p), p);
            let m = add(l, scale(tt, 27, p), p);
            let den = mul(mul(tt, l, p), m, p);
            let a = scale(
                add(
                    add(
                        mul(mul(deriv(tt, p), l, p), m, p),
                        scale(mul(mul(deriv(l, p), tt, p), m, p), 3, p),
                        p,
                    ),
                    scale(mul(mul(deriv(m, p), tt, p), l, p), 2, p),
                    p,
                ),
                -inv(12, p),
                p,
            );
            let b = scale(t, -s2 * inv(18, p), p);
            let c = scale(
                mul(mul(m, add(l, scale(tt, 243, p), p), p), b, p),
                -9 * 704 * 704 * inv(s2 * s2 % p, p),
                p,
            );
            let mut f = [0; 13];
            for i in 0..6 {
                f[10 - 2 * i] = (-raw[i] * inv(s5, p)).rem_euclid(p);
            }
            let forcing = mul(mul(f, tt, p), l, p);
            (den, a, b, c, forcing)
        };
        let aa = div(a, den, p);
        let bb = div(b, den, p);
        let cc = div(c, den, p);
        let ff = div(forcing, den, p);
        let mut g5 = [0; 6];
        g5[0] = ff[0] * inv(5, p) % p;
        let mut g3 = moving(g5, aa[1], bb[1], cc[1], p);
        g3[0] = (g3[0] + ff[2]) % p;
        g3 = g3.map(|x| x * inv(3, p) % p);
        let d1 = moving(g3, aa[1], bb[1], cc[1], p);
        let d3 = moving(g5, aa[3], bb[3], cc[3], p);
        let mut g1: [i64; 6] = std::array::from_fn(|i| (d1[i] + d3[i]) % p);
        g1[0] = (g1[0] + ff[4]) % p;
        assert!(
            g5[1..].iter().all(|&x| x == 0)
                && g3[2..].iter().all(|&x| x == 0)
                && g1[3..].iter().all(|&x| x == 0)
        );
        for control in 0..2 {
            let mut h1 = g1;
            if control == 1 {
                h1[2] = (h1[2] + 1) % p;
            }
            let gs: [Poly; 6] = std::array::from_fn(|i| {
                let mut v = [0; 13];
                v[0] = g5[i];
                v[2] = g3[i];
                v[4] = h1[i];
                v
            });
            let mut conv: [Poly; 6] =
                std::array::from_fn(|k| scale(mul(a, gs[k], p), 5 - 2 * k as i64, p));
            for k in 0..5 {
                conv[k + 1] = add(conv[k + 1], scale(mul(b, gs[k], p), 5 - k as i64, p), p);
                conv[k] = add(conv[k], scale(mul(c, gs[k + 1], p), k as i64 + 1, p), p);
            }
            let mut nums: [Poly; 6] = std::array::from_fn(|i| {
                add(
                    mul(
                        den,
                        add(mul(t, deriv(gs[i], p), p), scale(gs[i], -5, p), p),
                        p,
                    ),
                    mul(t, conv[i], p),
                    p,
                )
            });
            nums[0] = add(nums[0], forcing, p);
            let entries: Vec<u8> = nums
                .iter()
                .flat_map(|row| row[..6].iter().map(|x| *x as u8))
                .collect();
            let rank = Matrix::new::<P>(6, 6, entries)
                .unwrap()
                .canonical_row_basis::<P>()
                .unwrap()
                .rows();
            assert_eq!(rank == 0, control == 0);
            let residue = (1536 * inv(5, p) * h1[2] % p * h1[2] % p * bb[1]).rem_euclid(p);
            let expected = if chart < 2 { -87480i64 } else { -135000 };
            if control == 0 {
                assert_eq!(residue, expected.rem_euclid(p));
            }
            println!("{p} {chart} {control} {rank} {} {} {residue}", bb[1], ff[0]);
        }
    }
}
fn main() {
    run::<23>();
    run::<47>();
}
