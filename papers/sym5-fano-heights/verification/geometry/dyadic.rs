use std::io::{self, Read};
use std::alloc::{GlobalAlloc, Layout, System};
use std::sync::atomic::{AtomicUsize, Ordering};
use ergodis::matrix::Matrix;

struct CountingAllocator;
static ALLOCATIONS: AtomicUsize = AtomicUsize::new(0);
// SAFETY: delegate all allocation operations and layouts to the system allocator.
unsafe impl GlobalAlloc for CountingAllocator {
    unsafe fn alloc(&self, layout: Layout) -> *mut u8 {
        ALLOCATIONS.fetch_add(1, Ordering::Relaxed);
        unsafe { System.alloc(layout) }
    }
    unsafe fn dealloc(&self, ptr: *mut u8, layout: Layout) { unsafe { System.dealloc(ptr, layout) } }
    unsafe fn realloc(&self, ptr: *mut u8, layout: Layout, size: usize) -> *mut u8 {
        ALLOCATIONS.fetch_add(1, Ordering::Relaxed);
        unsafe { System.realloc(ptr, layout, size) }
    }
}
#[global_allocator]
static ALLOCATOR: CountingAllocator = CountingAllocator;

const MAX_ROWS: usize = 64;
const MAX_COEFF: i128 = 1_000_000_000_000_000_000;
#[derive(Clone)]
struct Row { alpha: [u8; 5], c: [i128; 32] }

fn powers() -> Result<[(i128, i128); 6], &'static str> {
    let mut out = [(0_i128, 0_i128); 6];
    out[0] = (1, 0);
    for k in 1..6 {
        let (a, b) = out[k-1];
        out[k] = (b.checked_mul(36).ok_or("overflow")?,
                  a.checked_mul(2).and_then(|x| b.checked_mul(4).and_then(|y| x.checked_sub(y))).ok_or("overflow")?);
    }
    Ok(out)
}
fn valuation(x: i128) -> Option<i32> {
    if x == 0 { None } else { Some(x.unsigned_abs().trailing_zeros() as i32) }
}
// Result is sixths of v_2, plus the row and Y-basis mask attaining the minimum.
#[inline(never)]
fn solve(rows: &[Row]) -> Result<Option<(i32, usize, usize)>, &'static str> {
    let power = powers()?;
    let mut best: Option<(i32, usize, usize)> = None;
    for (r, row) in rows.iter().enumerate() {
        let degree: i32 = row.alpha.iter().map(|&x| i32::from(x)).sum();
        for j in 0_usize..32 {
            let mut a = 0_i128;
            let mut b = 0_i128;
            for i in 0_usize..32 {
                if i & j != j { continue; }
                let k = (i.count_ones() - j.count_ones()) as usize;
                a = a.checked_add(row.c[i].checked_mul(power[k].0).ok_or("overflow")?).ok_or("overflow")?;
                b = b.checked_add(row.c[i].checked_mul(power[k].1).ok_or("overflow")?).ok_or("overflow")?;
            }
            let va = valuation(a).map(|v| 6*v);
            let vb = valuation(b).map(|v| 6*v+3);
            let v = match (va, vb) { (Some(x),Some(y)) => x.min(y), (Some(x),None)|(None,Some(x)) => x, _ => continue };
            let candidate = (8*degree + 12*j.count_ones() as i32 + v, r, j);
            if best.is_none_or(|old| candidate < old) { best = Some(candidate); }
        }
    }
    Ok(best)
}
// Over each X-monomial, independently reduce the selected minimum terms to
// their distinct Y basis vectors and check their independence over F_2.
fn certify(rows: &[Row], minimum: (i32, usize, usize)) -> Result<(), String> {
    let power = powers().map_err(str::to_owned)?;
    let mut found = false;
    for (r, row) in rows.iter().enumerate() {
        let mut basis = Vec::new();
        let degree: i32 = row.alpha.iter().map(|&x| i32::from(x)).sum();
        for j in 0_usize..32 {
            let mut a = 0_i128;
            let mut b = 0_i128;
            for i in 0_usize..32 {
                if i & j != j { continue; }
                let k = (i.count_ones()-j.count_ones()) as usize;
                a = a.checked_add(row.c[i].checked_mul(power[k].0).ok_or("overflow")?).ok_or("overflow")?;
                b = b.checked_add(row.c[i].checked_mul(power[k].1).ok_or("overflow")?).ok_or("overflow")?;
            }
            let v = match (valuation(a), valuation(b)) {
                (Some(x), Some(y)) => (6*x).min(6*y+3),
                (Some(x), None) => 6*x, (None, Some(y)) => 6*y+3,
                _ => continue,
            } + 8*degree + 12*j.count_ones() as i32;
            if v < minimum.0 { return Err("witness is not minimal".into()); }
            if v == minimum.0 {
                if (r,j) == (minimum.1,minimum.2) { found = true; }
                let mut vector = [0_u8;32];
                vector[j] = 1;
                basis.extend_from_slice(&vector);
            }
        }
        if !basis.is_empty() {
            let n = basis.len()/32;
            let m = Matrix::new::<2>(n,32,basis).map_err(|e| format!("matrix: {e:?}"))?;
            if m.canonical_row_basis::<2>().map_err(|e| format!("rank: {e:?}"))?.rows() != n {
                return Err("dependent reduced terms".into());
            }
        }
    }
    if !found { return Err("witness not found".into()); }
    Ok(())
}
fn bench() -> Result<(), String> {
    let mut row = Row { alpha: [0;5], c: [0;32] };
    for i in 0..32 { row.c[i] = (i as i128 + 1) * if i % 2 == 0 { 1 } else { -1 }; }
    let rows = [row];
    let witness = solve(&rows).map_err(str::to_owned)?.ok_or("zero")?;
    certify(&rows, witness)?;
    let iterations: usize = std::env::args().nth(2).unwrap_or_else(|| "100000".into()).parse().map_err(|_| "invalid benchmark iterations")?;
    if iterations == 0 || iterations > 1_000_000 { return Err("invalid benchmark iterations".into()); }
    let before = ALLOCATIONS.load(Ordering::Relaxed);
    let start = std::time::Instant::now();
    for _ in 0..iterations {
        std::hint::black_box(solve(std::hint::black_box(&rows)).map_err(str::to_owned)?);
    }
    let elapsed = start.elapsed();
    let allocations = ALLOCATIONS.load(Ordering::Relaxed) - before;
    if allocations != 0 { return Err("evaluation allocated".into()); }
    println!("evaluations={iterations} allocations={allocations} elapsed_ns={} ns_per_evaluation={:.2}", elapsed.as_nanos(), elapsed.as_nanos() as f64 / iterations as f64);
    Ok(())
}
fn witness_test() -> Result<(), String> {
    let mut row = Row { alpha: [0;5], c: [0;32] };
    row.c[1] = 1;
    let rows = [row];
    let witness = solve(&rows).map_err(str::to_owned)?.ok_or("zero")?;
    certify(&rows, witness)?;
    if certify(&rows, (witness.0 + 1, witness.1, witness.2)).is_ok()
        || certify(&rows, (witness.0, witness.1, 31)).is_ok() {
        return Err("invalid witness accepted".into());
    }
    println!("witness_acceptance=pass witness_rejections=2");
    Ok(())
}
fn run() -> Result<(), String> {
    if std::env::args().nth(1).as_deref() == Some("--witness-test") { return witness_test(); }
    if std::env::args().nth(1).as_deref() == Some("--bench") { return bench(); }
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).map_err(|_| "read error")?;
    if input.len() > 200_000 { return Err("input too large".into()); }
    let mut rows: [Vec<Row>; 2] = [Vec::new(), Vec::new()];
    for line in input.lines() {
        let mut words = line.split_whitespace();
        let side = match words.next() { Some("N") => 0, Some("D") => 1, _ => return Err("invalid side".into()) };
        if rows[side].len() == MAX_ROWS { return Err("too many rows".into()); }
        let mut alpha = [0_u8; 5];
        for x in &mut alpha {
            *x = words.next().ok_or("missing alpha")?.parse().map_err(|_| "invalid alpha")?;
            if *x > 32 { return Err("alpha exceeds 32".into()); }
        }
        if rows[side].last().is_some_and(|r| r.alpha >= alpha) { return Err("alphas must be strictly increasing per side".into()); }
        let mut c = [0_i128; 32];
        for x in &mut c {
            *x = words.next().ok_or("missing coefficient")?.parse().map_err(|_| "invalid coefficient")?;
            if x.unsigned_abs() > MAX_COEFF as u128 { return Err("coefficient exceeds bound".into()); }
        }
        if words.next().is_some() { return Err("trailing input".into()); }
        rows[side].push(Row { alpha, c });
    }
    let n = solve(&rows[0]).map_err(str::to_owned)?.ok_or("zero numerator")?;
    let d = solve(&rows[1]).map_err(str::to_owned)?.ok_or("zero denominator")?;
    certify(&rows[0], n)?;
    certify(&rows[1], d)?;
    println!("numerator_v6={} row={} mask={}", n.0,n.1,n.2);
    println!("denominator_v6={} row={} mask={}", d.0,d.1,d.2);
    println!("quotient_v6={}",n.0-d.0);
    Ok(())
}
fn main() { if let Err(e) = run() { eprintln!("refused: {e}"); std::process::exit(2); } }
