fn red(x: i128, p: i128) -> i128 {
    x.rem_euclid(p)
}
fn pow(mut x: i128, mut n: u32, p: i128) -> i128 {
    let mut r = 1;
    while n > 0 {
        if n % 2 == 1 {
            r = red(r * x, p);
        }
        x = red(x * x, p);
        n /= 2;
    }
    r
}
fn div(x: i128, y: i128, p: i128) -> i128 {
    assert_ne!(red(y, p), 0);
    red(x * pow(red(y, p), (p - 2) as u32, p), p)
}
fn model(z: i128, p: i128) -> (i128, i128) {
    let d = z - 5;
    (
        red(-27 * d * d * (z + 27) * (z + 243), p),
        red(54 * d * d * d * (z + 27) * (z * z - 486 * z - 19683), p),
    )
}
fn count<const P: u8>(z: i128, expected: i128) -> i128 {
    let p = P as i128;
    let (a, b) = model(z, p);
    let element =
        |v: i128| ergodis::FieldElement::<ergodis::Prime<P>>::new(red(v, p) as u8).unwrap();
    let mut n = 1;
    for x in 0..P {
        let x = element(i128::from(x));
        let rhs = (x * x + element(a)) * x + element(b);
        for y in 0..P {
            let y = element(i128::from(y));
            if (y * y).value() == rhs.value() {
                n += 1;
            }
        }
    }
    assert_eq!(n, expected);
    println!("count {P} {a} {b} {n}");
    n
}
fn valuation(mut n: i128) -> u32 {
    let mut v = 0;
    while n % 11 == 0 {
        n /= 11;
        v += 1;
    }
    v
}
fn main() {
    for index in 0..8 {
        let (a, b) = if index < 7 { (index, 1) } else { (1, 0) };
        let d = red(a * a - 5 * b * b, 7);
        let n = red(5 * a * a - 729 * b * b, 7);
        let q = red(a * a - 27 * b * b, 7);
        assert!(d * n * q != 0);
        println!("projective7 {a} {b} {d} {n} {q}");
    }

    let z = |p| div(5 * 78 * 78 - 729 * 625, 78 * 78 - 5 * 625, p);
    count::<7>(z(7), 9);
    count::<11>(red(5 - div(64, div(269, 625, 11), 11), 11), 18);
    count::<23>(z(23), 21);
    count::<97>(z(97), 105);
    let trace = 11 + 1 - 18;
    let mut s = [0i128; 6];
    s[0] = 2;
    s[1] = trace;
    for k in 2..6 {
        s[k] = trace * s[k - 1] - 11 * s[k - 2];
    }
    let mut det = 1;
    for j in 0..3 {
        let factor = if j < 2 {
            div(1, pow(11, (2 - j) as u32, 7), 7)
        } else {
            1
        };
        det = red(det * (1 + 11 - factor * s[5 - 2 * j]), 7);
    }
    assert_eq!(det, 4);
    println!("det11 {det}");
    assert_eq!(div(78, 25, 23), 16);
    assert_eq!(div(78, 25, 97), 7);
    let rank = ergodis::matrix::Matrix::new::<7>(2, 2, vec![0, 6, 3, 0])
        .unwrap()
        .canonical_row_basis::<7>()
        .unwrap()
        .rows();
    assert_eq!(rank, 2);
    println!("imported rows: (0,-1),(3,0); rank={rank}; u residues=-7,7");
    println!("disk,j,t,v,d,z,a,b,defined,seed");
    for j in 0..11 {
        for t in 0..11 {
            let n = 78 + 275 * j + 3025 * t;
            assert_eq!((n * n - 3125) % 11, 0);
            let v = valuation(n * n - 3125);
            let d = div((n * n - 3125) / 11, 625, 11);
            let defined = d != 0;
            let (z, a, b) = if defined {
                let z = red(5 - div(64, d, 11), 11);
                let (a, b) = model(z, 11);
                (z, a, b)
            } else {
                (-1, -1, -1)
            };
            let seed = defined && z == 2;
            if j == 0 {
                assert_eq!((v, d, z, a, b), (1, 3, 2, 1, 3));
            }
            if j == 1 {
                assert!(v > 1);
                assert!(!defined);
            }
            assert_eq!(seed, j == 0);
            println!(
                "disk,{j},{t},{v},{d},{z},{a},{b},{},{}",
                u8::from(defined),
                u8::from(seed)
            );
        }
    }
}
