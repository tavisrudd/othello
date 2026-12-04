use ergodis::Matrix;
use std::alloc::{GlobalAlloc, Layout, System};
use std::io::{self, Read};
use std::sync::atomic::{AtomicUsize, Ordering};

struct Counter;
#[global_allocator]
static ALLOCATOR: Counter = Counter;
static ALLOCATIONS: AtomicUsize = AtomicUsize::new(0);
// SAFETY: forward each allocation and deallocation with its original layout.
unsafe impl GlobalAlloc for Counter {
    unsafe fn alloc(&self, layout: Layout) -> *mut u8 {
        ALLOCATIONS.fetch_add(1, Ordering::Relaxed);
        unsafe { System.alloc(layout) }
    }
    unsafe fn dealloc(&self, ptr: *mut u8, layout: Layout) {
        unsafe { System.dealloc(ptr, layout) }
    }
}

type Exponent = [u32; 5];
type Error = &'static str;
#[derive(Clone, Copy)]
#[repr(C)]
struct Row {
    exponent: Exponent,
    valuation: u32,
    pad: [u32; 2],
}
const _: () = assert!(size_of::<Row>() == 32 && align_of::<Row>() == 4);

fn unit_part(mut c: i128) -> (u32, i128) {
    debug_assert_ne!(c, 0);
    let mut v = 0;
    while c % 11 == 0 {
        v += 1;
        c /= 11;
    }
    (v, c)
}

// Sorted coefficients break ties by exponent. Sizes and ranges are validated on input.
#[inline(never)]
fn minimum(rows: &[Row], weights: [u64; 5], denominator: u64) -> (u64, usize) {
    let mut best = (u64::MAX, 0);
    for (i, row) in rows.iter().enumerate() {
        let mut value = denominator * u64::from(row.valuation);
        for (exponent, weight) in row.exponent.into_iter().zip(weights) {
            value += u64::from(exponent) * weight;
        }
        if value < best.0 {
            best = (value, i);
        }
    }
    best
}

type Term = (Exponent, i128);
struct Job {
    n: usize,
    d: usize,
    q: u64,
    weights: [u64; 5],
    cells: Vec<Vec<Term>>,
}

fn next<T: std::str::FromStr>(it: &mut std::str::SplitWhitespace<'_>) -> Result<T, Error> {
    it.next()
        .ok_or("truncated input")?
        .parse()
        .map_err(|_| "invalid number")
}

fn load() -> Result<Job, Error> {
    let mut input = String::new();
    io::stdin()
        .take(32_000_001)
        .read_to_string(&mut input)
        .map_err(|_| "input")?;
    if input.len() > 32_000_000 {
        return Err("byte budget");
    }
    let mut it = input.split_whitespace();
    let n = next::<usize>(&mut it)?;
    let d = next::<usize>(&mut it)?;
    let q = next::<u64>(&mut it)?;
    let k = next::<usize>(&mut it)?;
    if !(1..=6).contains(&n)
        || !(1..=5).contains(&d)
        || !(1..=1_000_000).contains(&q)
        || k > 500_000
    {
        return Err("job dimensions");
    }
    let mut weights = [0; 5];
    for w in &mut weights[..d] {
        *w = next(&mut it)?;
        if *w > 1_500_000 || 2 * *w > 3 * q {
            return Err("weight outside folded cube");
        }
    }
    let mut rows = Vec::with_capacity(k);
    for _ in 0..k {
        let i = next::<usize>(&mut it)?;
        let j = next::<usize>(&mut it)?;
        let c = next::<i128>(&mut it)?;
        if i >= n || j >= n {
            return Err("cell index");
        }
        let mut exp = [0; 5];
        for x in &mut exp[..d] {
            *x = next(&mut it)?;
            if *x > 1_500_000 {
                return Err("exponent budget");
            }
        }
        rows.push((i * n + j, exp, c));
    }
    if it.next().is_some() {
        return Err("trailing tokens");
    }
    rows.sort_unstable_by_key(|r| (r.0, r.1));
    let mut counts = [0_usize; 36];
    for row in &rows {
        counts[row.0] += 1
    }
    let mut cells: Vec<Vec<Term>> = counts[..n * n]
        .iter()
        .map(|&c| Vec::with_capacity(c))
        .collect();
    for chunk in rows.chunk_by(|a, b| (a.0, a.1) == (b.0, b.1)) {
        let c = chunk
            .iter()
            .try_fold(0i128, |s, r| s.checked_add(r.2))
            .ok_or("coefficient addition overflow")?;
        if c != 0 {
            cells[chunk[0].0].push((chunk[0].1, c))
        }
    }
    Ok(Job {
        n,
        d,
        q,
        weights,
        cells,
    })
}

// Solve the tiny assignment dual by subset DP and shortest-path potentials.
// Evaluate tight initial entries at residual units all equal to one.
fn initial_rank(job: &Job) -> Result<Option<(u64, usize)>, Error> {
    const INF: i64 = i64::MAX / 4;
    let n = job.n;
    let mut cost = [INF; 36];
    let mut residue = [0i128; 36];
    for (ij, cell) in job.cells.iter().enumerate() {
        for &(exp, c) in cell {
            let (v, u) = unit_part(c);
            let w = (u64::from(v) * job.q
                + exp
                    .into_iter()
                    .zip(job.weights)
                    .map(|(a, b)| u64::from(a) * b)
                    .sum::<u64>()) as i64;
            if w < cost[ij] {
                cost[ij] = w;
                residue[ij] = 0
            }
            if w == cost[ij] {
                residue[ij] = (residue[ij] + u.rem_euclid(11)) % 11
            }
        }
    }
    let full = (1 << n) - 1;
    let mut dp = [INF; 64];
    let mut picked = [0usize; 64];
    dp[0] = 0;
    for mask in 1_usize..=full {
        let i = mask.count_ones() as usize - 1;
        for j in 0..n {
            if mask & (1 << j) == 0 {
                continue;
            }
            let v = dp[mask ^ (1 << j)] + cost[i * n + j];
            if v < dp[mask] {
                dp[mask] = v;
                picked[mask] = j
            }
        }
    }
    if dp[full] == INF {
        return Ok(None);
    }
    let mut matched = [0usize; 6];
    let mut mask = full;
    for i in (0..n).rev() {
        matched[i] = picked[mask];
        mask ^= 1 << matched[i]
    }
    let mut v = [0i64; 6];
    for _ in 0..n {
        for i in 0..n {
            let t = matched[i];
            for j in 0..n {
                v[j] = v[j].min(v[t] + cost[i * n + j] - cost[i * n + t])
            }
        }
    }
    let mut entries = vec![0; n * n];
    for i in 0..n {
        let u = cost[i * n + matched[i]] - v[matched[i]];
        for j in 0..n {
            if u + v[j] > cost[i * n + j] {
                return Err("invalid assignment dual");
            }
            if u + v[j] == cost[i * n + j] {
                entries[i * n + j] = residue[i * n + j] as u8
            }
        }
    }
    let rank = Matrix::new::<11>(n, n, entries)
        .map_err(|_| "matrix")?
        .canonical_row_basis::<11>()
        .map_err(|_| "rank")?
        .rows();
    Ok(Some((dp[full] as u64, rank)))
}

// Each row's sum of absolute coefficients bounds every contribution from that
// row. Products of these sums bound all partial minors and their intermediate
// sums, including before cancellation. Refuse if that proof does not fit i128.
fn minor_arithmetic_bound(job: &Job) -> Result<(), Error> {
    let mut product = 1i128;
    for row in job.cells.chunks_exact(job.n) {
        let mut sum = 0i128;
        for &(_, c) in row.iter().flatten() {
            sum = sum
                .checked_add(c.checked_abs().ok_or("minor arithmetic bound")?)
                .ok_or("minor arithmetic bound")?;
        }
        product = product
            .checked_mul(sum.max(1))
            .ok_or("minor arithmetic bound")?;
    }
    Ok(())
}

// The caller proves the L1 bound for the complete minor computation.
#[inline(never)]
fn shifted_product(dst: &mut [i128], src: &[i128], coefficient: i128) {
    for (d, &s) in dst.iter_mut().zip(src) {
        #[cfg(feature = "checked-control")]
        {
            *d = d
                .checked_add(coefficient.checked_mul(s).expect("L1 product"))
                .expect("L1 sum");
        }
        #[cfg(not(feature = "checked-control"))]
        {
            *d = d.wrapping_add(coefficient.wrapping_mul(s));
        }
    }
}

// Row-subset minors, with a mixed-radix index for each exponent vector.
// The radix bounds sum the coördinate maxima once per row, so no product carries.
fn determinant(job: &mut Job) -> Result<Vec<Term>, Error> {
    let n = job.n;
    if n == 1 {
        return Ok(std::mem::take(&mut job.cells[0]));
    }
    minor_arithmetic_bound(job)?;
    let mut width = [1usize; 5];
    for row in job.cells.chunks_exact(n) {
        for (j, w) in width.iter_mut().enumerate() {
            *w += row
                .iter()
                .flatten()
                .map(|t| t.0[j] as usize)
                .max()
                .unwrap_or(0);
        }
    }
    let mut stride = [1usize; 5];
    let mut block = 1usize;
    for j in (0..5).rev() {
        stride[j] = block;
        block = block.checked_mul(width[j]).ok_or("exponent box overflow")?;
    }
    let subsets = 1usize << n;
    let size = block.checked_mul(subsets).ok_or("table size overflow")?;
    if size > 4_000_000 {
        return Err("minor coefficient box exceeds budget");
    }
    let cells: Vec<Vec<(usize, i128)>> = job
        .cells
        .iter()
        .map(|cell| {
            cell.iter()
                .map(|&(e, c)| {
                    (
                        e.into_iter().zip(stride).map(|(a, b)| a as usize * b).sum(),
                        c,
                    )
                })
                .collect()
        })
        .collect();
    let mut work = 0;
    for mask in 1..subsets {
        let i = mask.count_ones() as usize - 1;
        for j in 0..n {
            if mask & (1 << j) != 0 {
                work += cells[i * n + j].len() as u128 * block as u128;
            }
        }
    }
    if work > 30_000_000 {
        return Err("minor expansion work budget");
    }
    let mut table = vec![0i128; size];
    table[0] = 1;
    for mask in 1..subsets {
        let i = mask.count_ones() as usize - 1;
        let (earlier, here) = table.split_at_mut(mask * block);
        for j in 0..n {
            if mask & (1 << j) == 0 {
                continue;
            }
            let base = (mask ^ (1 << j)) * block;
            let sign = if (mask >> (j + 1)).count_ones() % 2 == 0 {
                1
            } else {
                -1
            };
            for &(offset, c) in &cells[i * n + j] {
                let c = c.wrapping_mul(sign);
                shifted_product(
                    &mut here[offset..block],
                    &earlier[base..base + block - offset],
                    c,
                );
            }
        }
    }
    let result = &table[size - block..];
    let mut out = Vec::with_capacity(result.len());
    for (i, &c) in result.iter().enumerate() {
        if c != 0 {
            out.push((
                std::array::from_fn(|j| ((i / stride[j]) % width[j]) as u32),
                c,
            ))
        }
    }
    Ok(out)
}

fn checked_scan(rows: &[Row], weights: [u64; 5], q: u64) -> (u64, usize) {
    let start = ALLOCATIONS.load(Ordering::Relaxed);
    let answer = minimum(rows, weights, q);
    assert_eq!(ALLOCATIONS.load(Ordering::Relaxed), start);
    answer
}

fn benchmark(iterations: usize, length: usize) -> Result<(), Error> {
    if !(1..=10000).contains(&iterations) || !(1..=1_500_001).contains(&length) {
        return Err("bench budget");
    }
    let rows: Vec<_> = (0..length as u32)
        .map(|i| Row {
            exponent: [i, 0, 0, 0, 0],
            valuation: (i ^ 51) % 7,
            pad: [0; 2],
        })
        .collect();
    let mut checksum = 0;
    let before = ALLOCATIONS.load(Ordering::Relaxed);
    let start = std::time::Instant::now();
    for j in 0..iterations {
        let ans = minimum(
            std::hint::black_box(&rows),
            std::hint::black_box([1 + (j % 3) as u64, 0, 0, 0, 0]),
            1_000_000,
        );
        checksum += ans.0;
    }
    let elapsed = start.elapsed();
    assert_eq!(ALLOCATIONS.load(Ordering::Relaxed), before);
    println!(
        "rows={} iterations={iterations} ns={} checksum={checksum} allocations=0",
        rows.len(),
        elapsed.as_nanos()
    );
    Ok(())
}

fn benchmark_minor(iterations: usize, length: usize) -> Result<(), Error> {
    if !(1..=10_000).contains(&iterations) || !(1..=1_500_001).contains(&length) {
        return Err("bench budget");
    }
    let src = vec![1i128; length];
    let mut dst = vec![0i128; length];
    let before = ALLOCATIONS.load(Ordering::Relaxed);
    let start = std::time::Instant::now();
    for _ in 0..iterations {
        shifted_product(
            std::hint::black_box(&mut dst),
            std::hint::black_box(&src),
            std::hint::black_box(1),
        );
    }
    let elapsed = start.elapsed();
    assert_eq!(ALLOCATIONS.load(Ordering::Relaxed), before);
    assert_eq!(dst[0], iterations as i128);
    println!(
        "minor length={length} iterations={iterations} ns={} checksum={} allocations=0",
        elapsed.as_nanos(),
        dst[0]
    );
    Ok(())
}

fn run() -> Result<(), Error> {
    let mut args = std::env::args().skip(1);
    let mode = args.next();
    if mode.as_deref() == Some("--bench") || mode.as_deref() == Some("--bench-minor") {
        let i = args
            .next()
            .ok_or("iterations")?
            .parse()
            .map_err(|_| "iterations")?;
        let len = args.next().ok_or("length")?.parse().map_err(|_| "length")?;
        if args.next().is_some() {
            return Err("trailing options");
        }
        return if mode.as_deref() == Some("--bench-minor") {
            benchmark_minor(i, len)
        } else {
            benchmark(i, len)
        };
    }
    if mode.is_some() && mode.as_deref() != Some("--trace") || args.next().is_some() {
        return Err("usage");
    }
    let mut job = load()?;
    let rank = initial_rank(&job)?;
    if mode.is_some() {
        eprintln!("assignment_scaled_and_initial_rank={rank:?}")
    }
    let Some((bound, r)) = rank else {
        println!("zero");
        return Ok(());
    };
    let poly = determinant(&mut job)?;
    if poly.is_empty() {
        if r == job.n {
            return Err("rank contradicts zero");
        }
        println!("zero");
        return Ok(());
    }
    let rows: Vec<_> = poly
        .iter()
        .map(|&(exponent, c)| Row {
            exponent,
            valuation: unit_part(c).0,
            pad: [0; 2],
        })
        .collect();
    let (weight, i) = checked_scan(&rows, job.weights, job.q);
    if weight < bound || r == job.n && weight != bound {
        return Err("initial rank inequality");
    }
    let exp = poly[i].0[..job.d]
        .iter()
        .map(u32::to_string)
        .collect::<Vec<_>>()
        .join(",");
    println!(
        "weight_scaled={weight} denominator={} exponent={exp} coefficient={}",
        job.q, poly[i].1
    );
    Ok(())
}
fn main() {
    if let Err(e) = run() {
        eprintln!("refused: {e}");
        std::process::exit(2)
    }
}
