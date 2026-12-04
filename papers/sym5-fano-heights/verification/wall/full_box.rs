//! Exact period-six segment weights with shared box cofactors.
type Vector = [i64; 5];

const DISPLACEMENT: Vector = [1, 257, 66_049, 16_974_593, 4_362_470_401];
const NEGATIVE_DECKS: [u32; 5] = [
    0xaaaa_aaaa,
    0xcccc_cccc,
    0xf0f0_f0f0,
    0xff00_ff00,
    0xffff_0000,
];

#[inline(always)]
fn dot(a: Vector, b: Vector) -> i64 {
    a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3] + a[4] * b[4]
}

fn det3([[a, b, c], [d, e, f], [g, h, i]]: [[i64; 3]; 3]) -> i64 {
    a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
}

fn omit<const N: usize>(index: usize) -> [usize; N] {
    std::array::from_fn(|i| i + usize::from(i >= index))
}

fn cofactors(block: &[[i64; 5]; 4], rows: [usize; 4], row: usize) -> [i64; 4] {
    let remaining = omit::<3>(row).map(|i| rows[i]);
    std::array::from_fn(|col| {
        let cols = omit::<3>(col);
        let minor = det3(remaining.map(|r| cols.map(|c| block[c][r])));
        if (row + col) % 2 == 0 { minor } else { -minor }
    })
}

fn gcd(mut x: i64, mut y: i64) -> i64 {
    while y != 0 {
        (x, y) = (y, x % y);
    }
    x
}

/// Returns tent numerators summed over the 32 deck sheets in support-mask
/// order (mask 1 at index 0), the five squared minors in omitted-coordinate
/// order, and their common lattice index squared. Directions and origins use
/// the pilot's units and each box-column coordinate has magnitude at most 6.
pub fn measure(block: &[[i64; 5]; 4], origin: [i64; 5]) -> ([i64; 31], [i64; 5], i64) {
    let normal: Vector = std::array::from_fn(|omitted| {
        let rows = omit::<4>(omitted);
        let cofactor = cofactors(block, rows, 0);
        let minor: i64 = (0..4).map(|i| cofactor[i] * block[i][rows[0]]).sum();
        if omitted % 2 == 0 { minor } else { -minor }
    });
    let pivot = (0..5).max_by_key(|&i| normal[i].abs()).unwrap();
    if normal[pivot] == 0 {
        return ([0; 31], [0; 5], 0);
    }

    // Solve on the four pivot rows first. The normal then recovers the
    // segment parameter and turns the four inverse rows into Cramer rows.
    let rows = omit::<4>(pivot);
    let minor = if pivot % 2 == 0 {
        normal[pivot]
    } else {
        -normal[pivot]
    };
    let mut inverse = [[0; 5]; 4];
    for (row, &coordinate) in rows.iter().enumerate() {
        for (dst, value) in inverse.iter_mut().zip(cofactors(block, rows, row)) {
            dst[coordinate] = value;
        }
    }
    let origin = origin.map(|x| x.rem_euclid(6));
    let lower: Vector =
        std::array::from_fn(|i| origin[i] + block.iter().map(|col| col[i].min(0)).sum::<i64>());
    let upper: Vector =
        std::array::from_fn(|i| origin[i] + block.iter().map(|col| col[i].max(0)).sum::<i64>());

    let weights = std::array::from_fn(|i| {
        let support = (i + 1) as u32;
        let active: Vector = std::array::from_fn(|j| i64::from((support >> j) & 1));
        let low: Vector =
            std::array::from_fn(|j| 6 * ((lower[j] - 2 * active[j] + 5).div_euclid(6)) - origin[j]);
        let high: Vector =
            std::array::from_fn(|j| 6 * ((upper[j] + 2 * active[j]).div_euclid(6)) - origin[j]);
        if (0..5).any(|j| low[j] > high[j]) {
            return 0;
        }

        // A direction and its negative produce the same parameter interval
        // and weight. Also, signs outside the support only affect displacement.
        let variable = support & (support - 1);
        let mut negative = variable;
        let mut sum = 0;
        loop {
            let direction: Vector =
                std::array::from_fn(|j| active[j] - 2 * i64::from((negative >> j) & 1));
            let projected = dot(normal, direction);
            if projected != 0 {
                let d = projected.abs();
                let t = normal.map(|n| -projected.signum() * n);
                // From A x = rhs + v t, divide by the fixed pivot
                // minor to recover integer Cramer rows at denominator d.
                let cramer = inverse.map(|r| {
                    let rv = dot(r, direction);
                    std::array::from_fn(|j| (d * r[j] + rv * t[j]) / minor)
                });
                sum += scan(Scan {
                    t,
                    cramer,
                    low,
                    high,
                    d,
                    deck_sheets: direction_sheets(support, negative),
                    padding: 0,
                });
            }
            if negative == 0 {
                break;
            }
            negative = (negative - 1) & variable;
        }
        sum
    });
    let index = normal.iter().fold(0, |a, n| gcd(a, n.abs()));
    (weights, normal.map(|n| n * n), index * index)
}

#[repr(C)]
struct Scan {
    t: Vector,
    cramer: [Vector; 4],
    low: Vector,
    high: Vector,
    d: i64,
    deck_sheets: u32,
    padding: u32,
}

const _: () = assert!(size_of::<Scan>() == 296 && align_of::<Scan>() == 8);

#[inline(never)]
fn scan(job: Scan) -> i64 {
    let mut rhs = job.low;
    let mut sum = 0;
    // Each row's deck admission depends only on the direction and the face.
    let mut faces = [None; 4];
    loop {
        // Both segment endpoints have zero weight, including after
        // taking the limit of the infinitesimal displacement.
        let weight = 2 * job.d - dot(job.t, rhs).abs();
        if weight > 0 {
            let numerators = job.cramer.map(|row| dot(row, rhs));
            if numerators.iter().all(|&n| (0..=job.d).contains(&n)) {
                let mut sheets = job.deck_sheets;
                for (i, n) in numerators.into_iter().enumerate() {
                    if n == 0 || n == job.d {
                        let plus = *faces[i]
                            .get_or_insert_with(|| positive_sheets(job.cramer[i], job.deck_sheets));
                        sheets &= if n == 0 { plus } else { !plus };
                    }
                }
                sum += weight * i64::from(sheets.count_ones());
            }
        }

        let mut advanced = false;
        for ((coordinate, low), high) in rhs.iter_mut().zip(job.low).zip(job.high) {
            *coordinate += 6;
            if *coordinate <= high {
                advanced = true;
                break;
            }
            *coordinate = low;
        }
        if !advanced {
            return sum;
        }
    }
}

#[inline(always)]
fn direction_sheets(support: u32, negative: u32) -> u32 {
    let mut direct = u32::MAX;
    let mut opposite = u32::MAX;
    for (i, pattern) in NEGATIVE_DECKS.into_iter().enumerate() {
        if support & (1 << i) != 0 {
            let sign = if negative & (1 << i) != 0 {
                pattern
            } else {
                !pattern
            };
            direct &= sign;
            opposite &= !sign;
        }
    }
    direct | opposite
}

#[inline(always)]
fn positive_sheets(row: Vector, deck_sheets: u32) -> u32 {
    let terms: Vector = std::array::from_fn(|i| row[i] * DISPLACEMENT[i]);
    // Deck masks d and 31-d have opposite displacements.
    let mut positive = 0;
    let mut pairs = deck_sheets & 0xffff;
    while pairs != 0 {
        let deck = pairs.trailing_zeros();
        pairs &= pairs - 1;
        let signed: Vector = std::array::from_fn(|i| {
            if deck & (1 << i) == 0 {
                terms[i]
            } else {
                -terms[i]
            }
        });
        let [a, b, c, d, e] = signed;
        let derivative = a + b + c + d + e;
        assert_ne!(derivative, 0, "nongeneric box-face displacement");
        positive |= 1 << if derivative > 0 { deck } else { 31 - deck };
    }
    positive
}
