#[allow(dead_code)]
mod actual {
    include!("../stage4-marking/marking.rs");
    fn check<const P: u8>(s: i64, id: usize, values: &[i64]) {
        for control in 0..2 {
            let mut entries: Vec<i64> = values.to_vec();
            if id == 3 || id == 5 {
                for value in &mut entries {
                    *value += control;
                }
            } else {
                entries[0] += control;
            }
            let rank = Field::<P>::basis(1, entries.len(), entries).rows();
            assert_eq!(rank, control as usize);
            println!("case {P} {s} {id} {control} {rank}");
        }
    }
    pub fn run<const P: u8>() {
        let p = i64::from(P);
        let div = Field::<P>::div;
        let red = Field::<P>::reduce;
        for s in [2i64, 3] {
            let source = Field::<P>::marking(s);
            let z = s * s;
            let d = z - 5;
            let ya = source.base_a.unwrap()[1];
            let yb = source.base_b.unwrap()[1];
            check::<P>(
                s,
                0,
                &[red(div(ya, -108) - ((z + 27) * (z + 8 * s + 3) - 128 * s))],
            );
            check::<P>(s, 1, &[red(div(yb, 108) - (128 + (z + 27) * (z - 5)))]);
            let curves = [
                (source.elliptic_a, source.elliptic_b),
                (
                    red(-27 * d.pow(2) * (z + 27) * (z + 243)),
                    red(54 * d.pow(3) * (z + 27) * (z * z - 486 * z - 19683)),
                ),
            ];
            for (curve, (aa, bb)) in curves.into_iter().enumerate() {
                let delta = red(-16 * (4 * aa.pow(3) + 27 * bb.pow(2)));
                assert_ne!(delta, 0);
                let (u, h, a, b) = (1..p)
                    .find_map(|u| {
                        if red(u.pow(6)) != delta {
                            return None;
                        }
                        let a = div(aa, u * u);
                        let b = div(bb, u.pow(3));
                        (1..p)
                            .find(|h| red(h * h - 4 * b) == 0)
                            .map(|h| (u, h, a, b))
                    })
                    .expect("sixth-root normalization and nonzero translated ordinate");
                assert_eq!(red(u.pow(6)), delta);
                assert_eq!(red(h * h - 4 * b), 0);
                check::<P>(
                    s,
                    2 + 2 * curve,
                    &[
                        red(-16 * (4 * a.pow(3) + 27 * b * b) - 1),
                        red(div(1 + 64 * a.pow(3), -27) - 16 * b * b),
                    ],
                );
                // Compare the substituted curve with the proposed cubic at
                // four distinct T values; both have degree at most three.
                let residuals: [i64; 4] = std::array::from_fn(|k| {
                    let t = k as i64;
                    let xx = div(h * t, 2);
                    let yy = div(-h, 2);
                    let equation = red(yy * yy + h * yy - xx.pow(3) - a * xx);
                    red(div(-8 * equation, h.pow(3))
                        - (t.pow(3) + div(4 * a * t, h * h) + div(2, h)))
                });
                check::<P>(s, 3 + 2 * curve, &residuals);
                if curve == 1 {
                    let x = red(-9 * d * (z + 27));
                    check::<P>(
                        s,
                        6,
                        &[red(3 * x.pow(4) + 6 * aa * x * x + 12 * bb * x - aa * aa)],
                    );
                    assert_ne!(red(x.pow(3) + aa * x + bb), 0);
                }
            }
        }
    }
}
fn main() {
    actual::run::<23>();
    actual::run::<47>();
}
