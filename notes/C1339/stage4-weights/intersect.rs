//! Input: 45 lines, each with four cyclic vertices, five even residues per vertex.
//! Outputs a stable local intersection count conditional on those weighted cells.
use std::alloc::{GlobalAlloc, Layout, System};
use std::io::{self, Read};
use std::sync::atomic::{AtomicUsize, Ordering};
struct Counter;
#[global_allocator]
static ALLOCATOR: Counter = Counter;
static ALLOCS: AtomicUsize = AtomicUsize::new(0);
// SAFETY: forward allocator calls with their original layout.
unsafe impl GlobalAlloc for Counter {
    unsafe fn alloc(&self, l: Layout) -> *mut u8 {
        ALLOCS.fetch_add(1, Ordering::Relaxed);
        unsafe { System.alloc(l) }
    }
    unsafe fn dealloc(&self, p: *mut u8, l: Layout) {
        unsafe { System.dealloc(p, l) }
    }
}
type V = [i64; 3];
fn det(a: V, b: V, c: V) -> i64 {
    a[0] * (b[1] * c[2] - b[2] * c[1]) - b[0] * (a[1] * c[2] - a[2] * c[1])
        + c[0] * (a[1] * b[2] - a[2] * b[1])
}
fn project(x: [i64; 5], a: usize, b: usize) -> V {
    let mut rem = [0usize; 4];
    let mut len = 0;
    for i in 0..5 {
        if i != a && (b == 5 || i != b) {
            rem[len] = i;
            len += 1;
        }
    }
    if b == 5 {
        [
            x[rem[0]] - x[rem[3]],
            x[rem[1]] - x[rem[3]],
            x[rem[2]] - x[rem[3]],
        ]
    } else {
        [x[rem[0]], x[rem[1]], x[rem[2]]]
    }
}
#[derive(Clone, Copy)]
#[repr(C)]
struct Square {
    origin: [i64; 5],
    axes: [[i64; 5]; 2],
}
const _: () = assert!(size_of::<Square>() == 120 && align_of::<Square>() == 8);
fn run() -> Result<(), String> {
    let full = match std::env::args().skip(1).collect::<Vec<_>>().as_slice() {
        [] => false,
        [s] if s == "--full" => true,
        _ => return Err("usage: intersect [--full]".into()),
    };
    let mut input = String::new();
    io::stdin()
        .take(100_001)
        .read_to_string(&mut input)
        .map_err(|e| e.to_string())?;
    if input.len() > 100_000 {
        return Err("input byte budget".into());
    }
    let mut vals = Vec::with_capacity(900);
    for s in input.split_whitespace() {
        if vals.len() == 900 {
            return Err("too many offsets".into());
        }
        vals.push(
            s.parse::<i64>()
                .map_err(|_| "invalid coordinate".to_string())?,
        );
    }
    if vals.len() != 45 * 20 {
        return Err("expected 45 cyclic squares of 20 coordinates".into());
    }
    let mut squares = Vec::with_capacity(45);
    let mut labels = Vec::with_capacity(45);
    for c in vals.chunks_exact(20) {
        if c.iter().any(|x| !(0..6).contains(x) || x % 2 != 0) {
            return Err("vertices must be even residues modulo 6".into());
        }
        let mut vertices = [[0; 5]; 4];
        for i in 0..4 {
            vertices[i].copy_from_slice(&c[5 * i..5 * i + 5]);
        }
        let mut axes = [[0; 5]; 2];
        for j in 0..2 {
            for i in 0..5 {
                axes[j][i] = match (vertices[if j == 0 { 1 } else { 3 }][i] - vertices[0][i])
                    .rem_euclid(6)
                {
                    0 => 0,
                    2 => 2,
                    4 => -2,
                    _ => unreachable!(),
                };
            }
        }
        for i in 0..5 {
            if (vertices[0][i] + axes[0][i] + axes[1][i]).rem_euclid(6) != vertices[2][i] {
                return Err("opposite vertex mismatch".into());
            }
        }
        // Each axis is a signed three-subset indicator, up to a global sign.
        let mut pair = [0u8; 2];
        for j in 0..2 {
            let mut mask = 0u8;
            let mut sign = 0;
            for i in 0..5 {
                let x = axes[j][i];
                if x != 0 {
                    if sign == 0 {
                        sign = x
                    } else if sign != x {
                        return Err("axis is not a signed indicator".into());
                    }
                    mask |= 1 << i;
                }
            }
            if mask.count_ones() != 3 {
                return Err("axis is not a three-subset".into());
            }
            pair[j] = mask;
        }
        let mod11 = axes
            .into_iter()
            .flatten()
            .map(|c| c.rem_euclid(11) as u8)
            .collect::<Vec<_>>();
        let lattice = ergodis::Matrix::new::<11>(2, 5, mod11).map_err(|_| "square dimensions")?;
        if lattice
            .canonical_row_basis::<11>()
            .map_err(|_| "square rank")?
            .rows()
            != 2
        {
            return Err("dependent node directions".into());
        }
        pair.sort();
        if pair[0] == pair[1] || labels.contains(&pair) {
            return Err("duplicate axis pair".into());
        }
        labels.push(pair);
        squares.push(Square {
            origin: vertices[0],
            axes,
        });
    }
    let before = ALLOCS.load(Ordering::Relaxed);
    let (totals, histogram) = if full {
        count::<true>(&squares)?
    } else {
        count::<false>(&squares)?
    };
    assert_eq!(ALLOCS.load(Ordering::Relaxed), before);
    for _ in 0..3 {
        let again = if full {
            count::<true>(&squares)?
        } else {
            count::<false>(&squares)?
        };
        assert_eq!(again, (totals, histogram));
        assert_eq!(ALLOCS.load(Ordering::Relaxed), before);
    }

    if totals[0] != totals[1] {
        return Err(format!(
            "opposite perturbations disagree: {} {}",
            totals[0], totals[1]
        ));
    }
    println!(
        "{}={} z_weight=36 allocations=0",
        if full { "full_period" } else { "stable_origin" },
        totals[0]
    );
    for (i, &count) in histogram[0].iter().enumerate() {
        if count != 0 {
            println!("index={i} intersections={count}")
        }
    }
    Ok(())
}
#[inline(never)]
fn count<const FULL: bool>(squares: &[Square]) -> Result<([i64; 2], [[u64; 64]; 2]), String> {
    let mut totals = [0i64; 2];
    let mut histogram = [[0u64; 64]; 2];
    for shift_sign in 0..2 {
        for a in 0..5 {
            for b in a + 1..=5 {
                for sq in squares {
                    for sign in 0..32 {
                        let mut diagonal = [0; 5];
                        let mut perturbation = [0; 5];
                        let ambient = [1, 257, 66049, 16974593, 4362470401_i64];
                        for i in 0..5 {
                            let s = if sign & (1 << i) == 0 { 1 } else { -1 };
                            diagonal[i] = s;
                            perturbation[i] = s * ambient[i] * if shift_sign == 0 { 1 } else { -1 };
                        }
                        let mut r = project(sq.origin, a, b);
                        for z in &mut r {
                            *z = z.rem_euclid(6);
                        }
                        let x = project(sq.axes[0], a, b);
                        let y = project(sq.axes[1], a, b);
                        let nv = project(diagonal, a, b).map(|z| -z);
                        let h = project(perturbation, a, b);
                        let den = det(x, y, nv);
                        if den == 0 {
                            continue;
                        }
                        let abs = den.abs();
                        let mult = abs as usize;
                        if mult >= 64 {
                            return Err("index budget".into());
                        }
                        let hits = period::<FULL>(x, y, nv, r, h, den)
                            .map_err(|_| "nongeneric perturbation")?;
                        histogram[shift_sign][mult] += hits;
                        totals[shift_sign] += 36 * mult as i64 * hits as i64;
                    }
                }
            }
        }
    }
    Ok((totals, histogram))
}
// Projected edge coordinates lie in [-4,4], r in [0,5], and each
// diagonal component lies in [-2,2]. For 0 <= t <= 6, every feasible
// 6k = r + x*a + y*b - v*t lies in [-20,25], so -5..=5 is safe.
#[inline(never)]
fn period<const FULL: bool>(x: V, y: V, nv: V, r: V, h: V, den: i64) -> Result<u64, ()> {
    let abs = den.abs();
    let sign = if den < 0 { -1 } else { 1 };
    let da = sign * det(h, y, nv);
    let db = sign * det(x, h, nv);
    let dt = sign * det(x, y, h);
    let mut hits = 0;
    #[cfg(feature = "wide-control")]
    let bounds = [(-5, 5); 3];
    #[cfg(not(feature = "wide-control"))]
    let bounds: [(i64, i64); 3] = std::array::from_fn(|i| {
        let last = if FULL { 6 * nv[i] } else { 0 };
        let lo = r[i] + x[i].min(0) + y[i].min(0) + last.min(0);
        let hi = r[i] + x[i].max(0) + y[i].max(0) + last.max(0);
        (-(-lo).div_euclid(6), hi.div_euclid(6))
    });
    for i in bounds[0].0..=bounds[0].1 {
        for j in bounds[1].0..=bounds[1].1 {
            for k in bounds[2].0..=bounds[2].1 {
                let rhs = [6 * i - r[0], 6 * j - r[1], 6 * k - r[2]];
                let na = sign * det(rhs, y, nv);
                let nb = sign * det(x, rhs, nv);
                let nt = sign * det(x, y, rhs);
                if !FULL && nt != 0 {
                    continue;
                }
                if FULL && (nt < 0 || nt > 6 * abs) {
                    continue;
                }
                if FULL && (nt == 0 || nt == 6 * abs) && dt == 0 {
                    return Err(());
                }
                if FULL && (nt == 0 && dt < 0 || nt == 6 * abs && dt >= 0) {
                    continue;
                }
                if na < 0 || na > abs || nb < 0 || nb > abs {
                    continue;
                }
                if ((na == 0 || na == abs) && da == 0) || ((nb == 0 || nb == abs) && db == 0) {
                    return Err(());
                }
                if (na == 0 && da < 0)
                    || (na == abs && da > 0)
                    || (nb == 0 && db < 0)
                    || (nb == abs && db > 0)
                {
                    continue;
                }
                hits += 1;
            }
        }
    }
    Ok(hits)
}
fn main() {
    if let Err(e) = run() {
        eprintln!("refused: {e}");
        std::process::exit(1)
    }
}
