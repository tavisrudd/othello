//! Independent nodal specialization check for the positive-marking mixed image.
//! Compile with `rustc --edition=2024 -O node_check.rs -o node_check`.

use std::collections::BTreeSet;
use std::ops::{Add, Mul, Neg, Sub};

const PRIME: i128 = 11;
const PRECISION: u32 = 12;
const MODULUS: i128 = PRIME.pow(PRECISION);

// Pairs represent a + b*s in the integral ring modulo 11^PRECISION, s² = -11.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
struct Residue(i128, i128);

impl Residue {
    fn new(a: i128, b: i128) -> Self {
        Self(a.rem_euclid(MODULUS), b.rem_euclid(MODULUS))
    }

    // The two terms have different valuation parities. If the leading term
    // survives the precision bound, return its s-adic order and residue in F_11.
    fn leading(self) -> (u32, i128) {
        let mut best = (2 * PRECISION, 0);
        for (mut coefficient, parity) in [(self.0, 0), (self.1, 1)] {
            if coefficient == 0 {
                continue;
            }
            let mut order = 0;
            while coefficient % PRIME == 0 {
                coefficient /= PRIME;
                order += 1;
            }
            let sign = if order % 2 == 0 { 1 } else { -1 };
            if 2 * order + parity < best.0 {
                best = (2 * order + parity, (sign * coefficient).rem_euclid(PRIME));
            }
        }
        assert!(best.1 != 0, "insufficient precision for leading term");
        best
    }
}

impl Add for Residue {
    type Output = Self;
    fn add(self, rhs: Self) -> Self {
        Self::new(self.0 + rhs.0, self.1 + rhs.1)
    }
}

impl Mul for Residue {
    type Output = Self;
    fn mul(self, rhs: Self) -> Self {
        Self::new(
            self.0 * rhs.0 - PRIME * self.1 * rhs.1,
            self.0 * rhs.1 + self.1 * rhs.0,
        )
    }
}

// Both representatives are valid modulo 11 to the stored precision.
// Removing a common factor 11 lowers that precision by one digit.
#[derive(Clone, Copy)]
struct Fraction(Residue, Residue, u32);

impl Fraction {
    fn new(a: i128, b: i128, denominator: i128) -> Self {
        Self(Residue::new(a, b), Residue::new(denominator, 0), PRECISION)
    }

    fn integer(value: i128) -> Self {
        Self::new(value, 0, 1)
    }

    fn normalized(mut numerator: Residue, mut denominator: Residue, mut precision: u32) -> Self {
        while [numerator.0, numerator.1, denominator.0, denominator.1]
            .into_iter()
            .all(|coefficient| coefficient % PRIME == 0)
        {
            assert!(
                precision > 1,
                "insufficient precision to remove common factors"
            );
            numerator = Residue(numerator.0 / PRIME, numerator.1 / PRIME);
            denominator = Residue(denominator.0 / PRIME, denominator.1 / PRIME);
            precision -= 1;
        }
        Self(numerator, denominator, precision)
    }

    fn over(self, rhs: Self) -> Self {
        Self::normalized(self.0 * rhs.1, self.1 * rhs.0, self.2.min(rhs.2))
    }

    fn leading(self) -> (i32, i128) {
        let (numerator_order, numerator_unit) = self.0.leading();
        let (denominator_order, denominator_unit) = self.1.leading();
        assert!(numerator_order.max(denominator_order) < 2 * self.2);
        let unit = (1..PRIME)
            .find(|candidate| candidate * denominator_unit % PRIME == numerator_unit)
            .unwrap();
        (numerator_order as i32 - denominator_order as i32, unit)
    }
}

impl Add for Fraction {
    type Output = Self;
    fn add(self, rhs: Self) -> Self {
        Self::normalized(
            self.0 * rhs.1 + self.1 * rhs.0,
            self.1 * rhs.1,
            self.2.min(rhs.2),
        )
    }
}

impl Neg for Fraction {
    type Output = Self;
    fn neg(self) -> Self {
        Self(Residue::new(-self.0.0, -self.0.1), self.1, self.2)
    }
}

impl Sub for Fraction {
    type Output = Self;
    fn sub(self, rhs: Self) -> Self {
        self + -rhs
    }
}

impl Mul for Fraction {
    type Output = Self;
    fn mul(self, rhs: Self) -> Self {
        Self::normalized(self.0 * rhs.0, self.1 * rhs.1, self.2.min(rhs.2))
    }
}

#[derive(Clone, Copy)]
struct Point {
    x: Fraction,
    y: Fraction,
}

impl Point {
    fn curve_check(self) {
        let x2 = self.x * self.x;
        let equation = self.y * self.y - x2 * self.x + x2 + Fraction::integer(77) * self.x
            - Fraction::integer(289);
        let modulus = PRIME.pow(equation.2);
        assert_eq!((equation.0.0 % modulus, equation.0.1 % modulus), (0, 0));
    }

    fn with_slope(self, other: Self, slope: Fraction) -> Self {
        let x = slope * slope + Fraction::integer(1) - self.x - other.x;
        let y = slope * (self.x - x) - self.y;
        Self { x, y }
    }

    fn double(self) -> Self {
        let slope = (Fraction::integer(3) * self.x * self.x
            - Fraction::integer(2) * self.x
            - Fraction::integer(77))
        .over(Fraction::integer(2) * self.y);
        self.with_slope(self, slope)
    }

    fn add(self, other: Self) -> Self {
        self.with_slope(other, (other.y - self.y).over(other.x - self.x))
    }

    fn negate(self) -> Self {
        Self {
            x: self.x,
            y: -self.y,
        }
    }
}

fn check_base_orbit() {
    const INFINITY: i32 = 5;
    const LABELS: [i32; 6] = [INFINITY, 0, 1, 4, 2, 3];
    const RAW_COMPONENTS: [i32; 6] = [2, 2, 1, 1, 0, 0];
    let mut permutations = BTreeSet::new();
    for a in 0i32..5 {
        for b in 0..5 {
            for c in 0..5 {
                for d in 0..5 {
                    if (a * d - b * c).rem_euclid(5) != 1 {
                        continue;
                    }
                    let permutation = LABELS.map(|label| {
                        let (numerator, denominator) = if label == INFINITY {
                            (a, c)
                        } else {
                            (a * label + b, c * label + d)
                        };
                        let reduced = if denominator % 5 == 0 {
                            INFINITY
                        } else {
                            (0..5)
                                .find(|q| (q * denominator - numerator) % 5 == 0)
                                .unwrap()
                        };
                        LABELS.iter().position(|&q| q == reduced).unwrap()
                    });
                    permutations.insert(permutation);
                }
            }
        }
    }
    assert_eq!(permutations.len(), 60);
    let mut zero_coordinate_counts = [0; 6];
    for p in permutations {
        let base = RAW_COMPONENTS[p[5]];
        let zeros = (0..5)
            .filter(|&i| (RAW_COMPONENTS[p[i]] - base - RAW_COMPONENTS[i]) % 3 == 0)
            .count();
        zero_coordinate_counts[zeros] += 1;
    }
    assert_eq!(zero_coordinate_counts[0], 0);
    println!("base-orbit counts by number of zero components: {zero_coordinate_counts:?}");
}

fn main() {
    // The w-marking's transported raw base values in mixed-sum/base.md.
    let a = Point {
        x: Fraction::new(465, -33, 98),
        y: Fraction::new(957, 418, 343),
    };
    let b = Point {
        x: Fraction::new(2032, 0, 441),
        y: Fraction::new(-30437, 0, 9261),
    };
    let twice_b = b.double();
    let a_minus_twice_b = a.add(twice_b.negate());
    let points = [
        b.negate(),
        a.negate(),
        twice_b.negate(),
        a_minus_twice_b,
        b.negate(),
    ];
    // q -> q - 1 has inverse label sequence (0,2,4,1,5,3).
    // Applied to the raw star (A,A,B,B,O,O), the last label subtracts B;
    // subtracting the original raw star then gives the five points above.
    for (index, point) in points.into_iter().enumerate() {
        point.curve_check();
        let w = Fraction::integer(116) * point.x - Fraction::integer(631);
        let (order, unit) = w.leading();
        assert_eq!(order, [2, 2, 2, -2, 2][index], "W{} valuation", index + 1);
        assert_eq!(unit, 8, "W{} leading residue", index + 1);
        println!("W{} s-order={} leading-F11={}", index + 1, order, unit);
    }

    // The first star's two transported raw base values have smooth reduction.
    // Their abscissae reduce to 1 and 0, distinct from the nodal abscissa 8.
    let z_a = Fraction::new(281, -7, 50);
    let z_b = Fraction::integer(0);
    for (x, residue) in [(z_a, 1), (z_b, 0)] {
        if residue == 0 {
            assert_eq!(x.0, Residue::new(0, 0));
        } else {
            assert_eq!(x.leading(), (0, residue));
        }
    }
    // The second star's A and B have Tate distances 1, and A−2B has
    // distance 0. Thus t(B)=±1, t(A)=2t(B) modulo 3, and the common
    // sign has no effect on the number of zero components.
    check_base_orbit();
}
