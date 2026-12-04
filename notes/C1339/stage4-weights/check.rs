//! Independent bounded determinant-expansion certificate checker.
//! Compile with `rustc -O check.rs -o check`; invoke with input and certificate paths.
use std::alloc::{GlobalAlloc, Layout, System};
use std::env;
use std::fs;
use std::io::Read;
use std::sync::atomic::{AtomicUsize, Ordering};

type Exponent = [u32; 5];
struct Counter;
#[global_allocator]
static ALLOCATOR: Counter = Counter;
static ALLOCATIONS: AtomicUsize = AtomicUsize::new(0);
// SAFETY: allocation operations are forwarded with their original arguments.
unsafe impl GlobalAlloc for Counter {
    unsafe fn alloc(&self, layout: Layout) -> *mut u8 {
        ALLOCATIONS.fetch_add(1, Ordering::Relaxed);
        unsafe { System.alloc(layout) }
    }
    unsafe fn dealloc(&self, p: *mut u8, layout: Layout) {
        unsafe { System.dealloc(p, layout) }
    }
}
const MAX_RECORDS: usize = 200_000;
const MAX_INPUT_BYTES: u64 = 32 * 1024 * 1024;
const MAX_EXPANSION_STEPS: u64 = 2_000_000;
const MAX_TERMS: usize = 200_000;
#[derive(Clone, Copy)]
struct Term {
    exponent: [u32; 5],
    coefficient: i128,
}
fn parse<T: std::str::FromStr>(s: Option<&str>, what: &str) -> Result<T, String> {
    s.ok_or_else(|| format!("missing {what}"))?
        .parse()
        .map_err(|_| format!("invalid {what}"))
}
fn expand(
    matrix: &[Vec<Vec<Term>>],
    d: usize,
    strides: &[usize; 5],
    result: &mut [i128],
) -> Result<(), String> {
    let n = matrix.len();
    let mut columns = [0usize; 6];
    let mut terms = [0usize; 6];
    let mut used = [0usize; 7];
    let mut signs = [1i128; 7];
    let mut coefficients = [1i128; 7];
    let mut indices = [0usize; 7];
    let mut row = 0usize;
    let mut steps = 0u64;
    loop {
        if row == n {
            let value = coefficients[row]
                .checked_mul(signs[row])
                .ok_or("coefficient overflow; declined")?;
            result[indices[row]] = result[indices[row]]
                .checked_add(value)
                .ok_or("coefficient overflow; declined")?;
            row -= 1;
            continue;
        }
        if columns[row] == n {
            columns[row] = 0;
            terms[row] = 0;
            if row == 0 {
                break;
            }
            row -= 1;
            continue;
        }
        let col = columns[row];
        if used[row] & (1 << col) != 0 || terms[row] == matrix[row][col].len() {
            columns[row] += 1;
            terms[row] = 0;
            continue;
        }
        let term = matrix[row][col][terms[row]];
        terms[row] += 1;
        steps += 1;
        if steps > MAX_EXPANSION_STEPS {
            return Err("expansion limit exceeded; declined".into());
        }
        used[row + 1] = used[row] | (1 << col);
        signs[row + 1] = if (used[row] >> (col + 1)).count_ones() % 2 == 0 {
            signs[row]
        } else {
            -signs[row]
        };
        coefficients[row + 1] = coefficients[row]
            .checked_mul(term.coefficient)
            .ok_or("coefficient overflow; declined")?;
        let mut index = indices[row];
        for i in 0..d {
            index += term.exponent[i] as usize * strides[i];
        }
        indices[row + 1] = index;
        row += 1;
    }
    Ok(())
}
fn run() -> Result<(), String> {
    let args: Vec<String> = env::args().collect();
    if args.len() != 3 {
        return Err("usage: check <input> <certificate>".into());
    }
    let mut input = String::new();
    fs::File::open(&args[1])
        .map_err(|e| e.to_string())?
        .take(MAX_INPUT_BYTES + 1)
        .read_to_string(&mut input)
        .map_err(|e| e.to_string())?;
    if input.len() as u64 > MAX_INPUT_BYTES {
        return Err("input byte limit exceeded; declined".into());
    }
    let mut t = input.split_whitespace();
    let n: usize = parse(t.next(), "n")?;
    let d: usize = parse(t.next(), "d")?;
    let q: i64 = parse(t.next(), "q")?;
    let k: usize = parse(t.next(), "k")?;
    if !(1..=6).contains(&n)
        || !(1..=5).contains(&d)
        || !(1..=1_000_000).contains(&q)
        || k > MAX_RECORDS
    {
        return Err("unsupported dimensions, denominator or record count; declined".into());
    }
    let mut weights = [0u64; 5];
    for w in weights.iter_mut().take(d) {
        *w = parse(t.next(), "weight numerator")?;
        if *w > 1_500_000 || 2 * *w > 3 * q as u64 {
            return Err("weight outside folded cube".into());
        }
    }
    let mut records = Vec::with_capacity(k);
    let mut counts = [0usize; 36];
    let mut row_max = [[0u32; 5]; 6];
    for _ in 0..k {
        let row: usize = parse(t.next(), "row")?;
        let col: usize = parse(t.next(), "column")?;
        let coefficient: i128 = parse(t.next(), "coefficient")?;
        let mut exponent = [0u32; 5];
        for e in exponent.iter_mut().take(d) {
            *e = parse(t.next(), "exponent")?;
            if *e > 1_500_000 {
                return Err("exponent budget".into());
            }
        }
        if row >= n || col >= n {
            return Err("matrix index out of bounds".into());
        }
        if coefficient != 0 {
            for i in 0..d {
                row_max[row][i] = row_max[row][i].max(exponent[i]);
            }
            counts[row * n + col] += 1;
            records.push((
                row,
                col,
                Term {
                    exponent,
                    coefficient,
                },
            ));
        }
    }
    if t.next().is_some() {
        return Err("extra input tokens".into());
    }
    let mut matrix: Vec<Vec<Vec<Term>>> = (0..n)
        .map(|row| {
            (0..n)
                .map(|col| Vec::with_capacity(counts[row * n + col]))
                .collect()
        })
        .collect();
    for (row, col, term) in records {
        matrix[row][col].push(term);
    }
    let mut widths = [1usize; 5];
    let mut strides = [1usize; 5];
    for i in 0..d {
        for row in row_max.iter().take(n) {
            widths[i] = widths[i]
                .checked_add(row[i] as usize)
                .ok_or("exponent box overflow; declined")?;
        }
    }
    let mut size = 1usize;
    for i in (0..d).rev() {
        strides[i] = size;
        size = size
            .checked_mul(widths[i])
            .ok_or("exponent box overflow; declined")?;
        if size > MAX_TERMS {
            return Err("exponent box limit exceeded; declined".into());
        }
    }
    let mut determinant = vec![0i128; size];
    let before = ALLOCATIONS.load(Ordering::Relaxed);
    expand(&matrix, d, &strides, &mut determinant)?;
    assert_eq!(ALLOCATIONS.load(Ordering::Relaxed), before);
    let mut best: Option<(i64, Exponent, i128)> = None;
    let before = ALLOCATIONS.load(Ordering::Relaxed);
    for (index, &coefficient) in determinant.iter().enumerate() {
        if coefficient == 0 {
            continue;
        }
        let mut exponent: Exponent = [0; 5];
        for i in 0..d {
            exponent[i] = ((index / strides[i]) % widths[i]) as u32;
        }
        let mut weight: i64 = 0;
        for (&e, &w) in exponent.iter().zip(&weights) {
            let part = i128::from(e)
                .checked_mul(i128::from(w))
                .ok_or("weight overflow; declined")?;
            weight = i64::try_from(
                i128::from(weight)
                    .checked_add(part)
                    .ok_or("weight overflow; declined")?,
            )
            .map_err(|_| "weight exceeds i64; declined")?;
        }
        let mut c = coefficient;
        while c % 11 == 0 {
            weight = weight.checked_add(q).ok_or("weight overflow; declined")?;
            c /= 11;
        }
        if best
            .as_ref()
            .map_or(true, |(bw, be, _)| (weight, &exponent) < (*bw, be))
        {
            best = Some((weight, exponent, coefficient));
        }
    }
    assert_eq!(ALLOCATIONS.load(Ordering::Relaxed), before);
    let cert = fs::read_to_string(&args[2]).map_err(|e| e.to_string())?;
    let lines: Vec<_> = cert.lines().collect();
    if lines.len() != 1 {
        return Err("certificate must contain exactly one line".into());
    }
    let fields: Vec<_> = lines[0].split_whitespace().collect();
    if fields == ["zero"] {
        return if best.is_none() {
            Ok(())
        } else {
            Err("false zero certificate".into())
        };
    }
    if fields.len() != 4 {
        return Err("expected four certificate fields".into());
    }
    let field = |i: usize, prefix: &str| {
        fields[i]
            .strip_prefix(prefix)
            .ok_or_else(|| format!("expected {prefix}"))
    };
    let claimed_weight: i64 = parse(Some(field(0, "weight_scaled=")?), "certificate weight")?;
    let claimed_q: i64 = parse(Some(field(1, "denominator=")?), "certificate denominator")?;
    let mut claimed_exp: Exponent = [0; 5];
    let mut exp_parts = field(2, "exponent=")?.split(',');
    for e in claimed_exp.iter_mut().take(d) {
        *e = parse(exp_parts.next(), "certificate exponent")?;
    }
    if exp_parts.next().is_some() {
        return Err("extra certificate exponents".into());
    }
    let claimed_coeff: i128 = parse(Some(field(3, "coefficient=")?), "certificate coefficient")?;
    if claimed_q != q || Some((claimed_weight, claimed_exp, claimed_coeff)) != best {
        return Err("certificate does not match exact determinant minimum".into());
    }
    Ok(())
}
fn main() {
    match run() {
        Ok(()) => println!("valid"),
        Err(e) => {
            eprintln!("invalid or declined: {e}");
            std::process::exit(1);
        }
    }
}
