//! Representative segment/box work only; not a height or mean.
//! Fermi: 14,880 systems, roughly hundreds of tight translation candidates each, 25 small
//! determinant precomputations and five dot products per candidate. At an
//! estimated 100–1000 ns per candidate this is 0.15–15 seconds plus setup.
//! Input is 45 cyclic squares of four vertices of five residues, as intersect.rs.
use std::alloc::{GlobalAlloc, Layout, System};
use std::io::{self, Read};
use std::sync::atomic::{AtomicUsize, Ordering};
struct Counter;
#[global_allocator]
static ALLOCATOR: Counter = Counter;
static ALLOCS: AtomicUsize = AtomicUsize::new(0);
// SAFETY: forwarding the original pointer and layout to the system allocator.
unsafe impl GlobalAlloc for Counter {
    unsafe fn alloc(&self, l: Layout) -> *mut u8 {
        ALLOCS.fetch_add(1, Ordering::Relaxed);
        unsafe { System.alloc(l) }
    }
    unsafe fn dealloc(&self, p: *mut u8, l: Layout) {
        unsafe { System.dealloc(p, l) }
    }
}
use std::time::Instant;
type V = [i64; 5];
#[derive(Clone, Copy)]
#[repr(C)]
struct Square {
    o: V,
    a: V,
    b: V,
}
const _: () = assert!(size_of::<Square>() == 120 && align_of::<Square>() == 8);
fn det(mut m: [[i128; 5]; 5]) -> i128 {
    let mut sign = 1;
    let mut prev = 1;
    for k in 0..4 {
        let Some(p) = (k..5).find(|&i| m[i][k] != 0) else {
            return 0;
        };
        if p != k {
            m.swap(p, k);
            sign = -sign
        }
        let pivot = m[k][k];
        for i in k + 1..5 {
            for j in k + 1..5 {
                m[i][j] = (m[i][j] * pivot - m[i][k] * m[k][j]) / prev;
            }
            m[i][k] = 0;
        }
        prev = pivot;
    }
    sign * m[4][4]
}
fn matrix(cols: [V; 5]) -> [[i128; 5]; 5] {
    std::array::from_fn(|r| std::array::from_fn(|c| cols[c][r] as i128))
}
fn adjugate(cols: [V; 5]) -> ([[i128; 5]; 5], i128) {
    let m = matrix(cols);
    let d = det(m);
    let mut adj = [[0; 5]; 5];
    for i in 0..5 {
        for j in 0..5 {
            let mut q = m;
            for row in 0..5 {
                q[row][i] = if row == j { 1 } else { 0 };
            }
            adj[i][j] = det(q);
        }
    }
    (adj, d)
}
fn dot(a: [i128; 5], b: V) -> i128 {
    (0..5).map(|i| a[i] * b[i] as i128).sum()
}
fn ceil_div(a: i64, b: i64) -> i64 {
    -(-a).div_euclid(b)
}
fn count(a: [V; 4], o: V, v: V, h: V) -> Result<(u64, i128, i128, u64), String> {
    let cols = [a[0], a[1], a[2], a[3], v.map(|x| -x)];
    let (mut adj, mut d) = adjugate(cols);
    if d == 0 {
        return Ok((0, 0, 1, 0));
    }
    if d < 0 {
        d = -d;
        for row in &mut adj {
            for x in row {
                *x = -*x
            }
        }
    }
    let dh128 = adj.map(|row| dot(row, h));
    let mut lo = [0; 5];
    let mut hi = [0; 5];
    for j in 0..5 {
        let min = o[j] + a.iter().map(|x| x[j].min(0)).sum::<i64>() - 2 * v[j].abs();
        let max = o[j] + a.iter().map(|x| x[j].max(0)).sum::<i64>() + 2 * v[j].abs();
        let padding = if cfg!(feature = "wide-control") { 1 } else { 0 };
        lo[j] = ceil_div(min, 6) - padding;
        hi[j] = max.div_euclid(6) + padding;
    }
    // Each 4x4 cofactor is at most 4! * 6^4 = 31,104; with
    // |rhs| <= 54 its dot product is below 8.4 million. The perturbation
    // coordinates are at most 257^4, so their dot products are below
    // 7 * 10^14. Fewer than 10^6 candidates each contribute at most
    // 2 * 5! * 6^4, so all traversal totals fit comfortably in i64.
    let mut small = [[0i64; 5]; 5];
    for i in 0..5 {
        for j in 0..5 {
            small[i][j] = i64::try_from(adj[i][j]).map_err(|_| "cofactor range")?;
        }
    }
    let mut dh = [0i64; 5];
    for i in 0..5 {
        dh[i] = i64::try_from(dh128[i]).map_err(|_| "perturbation range")?;
    }
    let d = i64::try_from(d).map_err(|_| "determinant range")?;
    let (hits, weighted, tested) =
        period_scan(small, dh, o, lo, hi, d).map_err(|_| "nongeneric perturbation")?;
    Ok((hits, weighted as i128, d as i128, tested))
}
#[inline(never)]
fn period_scan(
    adj: [[i64; 5]; 5],
    dh: [i64; 5],
    o: V,
    lo: V,
    hi: V,
    d: i64,
) -> Result<(u64, i64, u64), ()> {
    let mut k = lo;
    let mut hits = 0;
    let mut weighted = 0;
    let mut tested = 0;
    if (0..5).any(|i| lo[i] > hi[i]) {
        return Ok((0, 0, 0));
    }
    loop {
        let rhs: V = std::array::from_fn(|j| 6 * k[j] - o[j]);
        tested += 1;
        let n: [i64; 5] = std::array::from_fn(|i| (0..5).map(|j| adj[i][j] * rhs[j]).sum());
        let inside = (0..4).all(|i| (0..=d).contains(&n[i])) && (-2 * d..=2 * d).contains(&n[4]);
        if inside {
            for i in 0..4 {
                if (n[i] == 0 || n[i] == d) && dh[i] == 0 {
                    return Err(());
                }
            }
            if (n[4] == -2 * d || n[4] == 2 * d) && dh[4] == 0 {
                return Err(());
            }
            let ok = (0..4).all(|i| (n[i] != 0 || dh[i] > 0) && (n[i] != d || dh[i] < 0))
                && (n[4] != -2 * d || dh[4] > 0)
                && (n[4] != 2 * d || dh[4] < 0);
            if ok {
                hits += 1;
                weighted += 2 * d - n[4].abs();
            }
        }
        let mut i = 0;
        while i < 5 {
            k[i] += 1;
            if k[i] <= hi[i] {
                break;
            }
            k[i] = lo[i];
            i += 1
        }
        if i == 5 {
            break;
        }
    }
    Ok((hits, weighted, tested))
}

fn run() -> Result<(), String> {
    let mut input = String::new();
    io::stdin()
        .take(100001)
        .read_to_string(&mut input)
        .map_err(|e| e.to_string())?;
    if input.len() > 100000 {
        return Err("input budget".into());
    }
    let mut x = Vec::with_capacity(900);
    for token in input.split_whitespace() {
        if x.len() == 900 {
            return Err("too many coordinates".into());
        }
        x.push(token.parse::<i64>().map_err(|_| "invalid coordinate")?);
    }
    if x.len() != 900 {
        return Err("expected 45 squares".into());
    }
    let mut w = Vec::with_capacity(45);
    for q in x.chunks_exact(20) {
        if q.iter().any(|&v| !(0..6).contains(&v) || v % 2 != 0) {
            return Err("offset".into());
        }
        let mut o = [0; 5];
        o.copy_from_slice(&q[..5]);
        let mut axes = [[0; 5]; 2];
        for (a, j) in [(0, 1), (1, 3)] {
            for i in 0..5 {
                axes[a][i] = match (q[j * 5 + i] - o[i]).rem_euclid(6) {
                    0 => 0,
                    2 => 2,
                    4 => -2,
                    _ => return Err("axis".into()),
                }
            }
        }
        for i in 0..5 {
            if (o[i] + axes[0][i] + axes[1][i]).rem_euclid(6) != q[10 + i] {
                return Err("opposite corner".into());
            }
        }
        let mod11 = axes
            .into_iter()
            .flatten()
            .map(|c| c.rem_euclid(11) as u8)
            .collect::<Vec<_>>();
        let matrix = ergodis::Matrix::new::<11>(2, 5, mod11).map_err(|_| "square dimensions")?;
        if matrix
            .canonical_row_basis::<11>()
            .map_err(|_| "square rank")?
            .rows()
            != 2
        {
            return Err("dependent node directions".into());
        }
        w.push(Square {
            o,
            a: axes[0],
            b: axes[1],
        });
    }
    let mut z = Vec::with_capacity(15);
    let mut dir = [[0; 5]; 6];
    for i in 0..5 {
        dir[i][i] = 6
    }
    dir[5] = [-6; 5];
    for i in 0..6 {
        for j in i + 1..6 {
            z.push(Square {
                o: [0; 5],
                a: dir[i],
                b: dir[j],
            })
        }
    }
    let known = count(
        [
            [2, 0, 0, 0, 0],
            [0, 2, 0, 0, 0],
            [0, 0, 2, 0, 0],
            [0, 0, 0, 2, 0],
        ],
        [-1, -1, -1, -1, -1],
        [0, 0, 0, 0, 1],
        [1, 17, 289, 4913, 83521],
    )?;
    if known.0 != 1 || known.1 != 16 || known.2 != 16 {
        return Err("interior-hit calibration failed".into());
    }
    let mut calls = 0u64;
    let mut trials = 0u64;
    let mut hits = 0u64;
    let mut checksum = 0i128;
    let start = Instant::now();
    for kind in 0..3 {
        let kind_start = Instant::now();
        let (old_calls, old_trials, old_hits) = (calls, trials, hits);
        let l = if kind == 2 { &w } else { &z };
        let r = if kind == 0 { &z } else { &w };
        let before = ALLOCS.load(Ordering::Relaxed);
        for sample in 0..5 {
            for subset in 1..32 {
                for smask in 0..32 {
                    let p = l[(sample * 7 + subset * 3 + smask) % l.len()];
                    let q = r[(sample * 13 + subset + smask * 7) % r.len()];
                    let mut perm = [0usize; 5];
                    for i in 0..5 {
                        perm[i] = if sample % 2 == 0 {
                            (i + sample) % 5
                        } else {
                            (sample + 5 - i) % 5
                        };
                    }
                    // g acts on the second source. Independently the deck
                    // character acts on the diagonal and on its displacement.
                    let relative = (sample * 11 + subset * 7) % 32;
                    let source_sign: V =
                        std::array::from_fn(|i| 1 - 2 * ((relative >> i) & 1) as i64);
                    let deck: V = std::array::from_fn(|i| 1 - 2 * ((smask >> i) & 1) as i64);
                    let v = std::array::from_fn(|i| deck[i] * ((subset >> i) & 1) as i64);
                    let h0 = [1, 257, 66049, 16974593, 4362470401];
                    let h = std::array::from_fn(|i| deck[i] * h0[i]);
                    let transform = |x: V| std::array::from_fn(|i| source_sign[i] * x[perm[i]]);
                    let cols = [p.a, p.b, transform(q.a), transform(q.b)];
                    let origin = std::array::from_fn(|i| p.o[i] + transform(q.o)[i]);
                    let (n, weight, _den, work) = count(cols, origin, v, h)?;
                    calls += 1;
                    trials += work;
                    hits += n;
                    checksum = checksum.wrapping_add(weight);
                }
            }
        }
        assert_eq!(ALLOCS.load(Ordering::Relaxed), before);
        let n = calls - old_calls;
        println!(
            "type={} calls={} candidates={} hits={} elapsed_ns={} ns_per_call={}",
            ["zz", "zw", "ww"][kind],
            n,
            trials - old_trials,
            hits - old_hits,
            kind_start.elapsed().as_nanos(),
            kind_start.elapsed().as_nanos() / n as u128
        );
    }
    let elapsed = start.elapsed().as_nanos();
    println!(
        "calls={calls} translation_candidates={trials} hits={hits} checksum={checksum} elapsed_ns={elapsed} ns_per_box_sign_direction={}",
        elapsed / calls as u128
    );
    Ok(())
}
fn main() {
    if let Err(e) = run() {
        eprintln!("refused: {e}");
        std::process::exit(1)
    }
}
