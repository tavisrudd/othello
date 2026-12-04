use ergodis::matrix::Matrix;
use std::alloc::{GlobalAlloc, Layout, System};
use std::io::{self, Read};
use std::sync::atomic::{AtomicUsize, Ordering};

struct Counting;
static ALLOCS: AtomicUsize = AtomicUsize::new(0);
#[global_allocator]
static COUNTING: Counting = Counting;
// SAFETY: forward the complete layout and pointer to the system allocator.
unsafe impl GlobalAlloc for Counting {
    unsafe fn alloc(&self, layout: Layout) -> *mut u8 {
        ALLOCS.fetch_add(1, Ordering::Relaxed);
        unsafe { System.alloc(layout) }
    }
    unsafe fn dealloc(&self, ptr: *mut u8, layout: Layout) {
        unsafe { System.dealloc(ptr, layout) }
    }
}

#[derive(Clone, Copy, Debug, Default)]
#[repr(C)]
struct Form {
    intercept: i32,
    slope: [i32; 5],
    pad: [i32; 2],
}
const _: () = assert!(size_of::<Form>() == 32 && align_of::<Form>() == 4);

fn gcd(mut a: i128, mut b: i128) -> i128 {
    while b != 0 {
        (a, b) = (b, a % b);
    }
    a.abs()
}

fn factorial(n: usize) -> i128 {
    (1..=n as i128).product()
}

// Cold vertex reconstruction. Minors of order at most five; entries <= 2000.
fn det(a: &[[i128; 5]; 5], n: usize) -> i128 {
    if n == 0 {
        return 1;
    }
    let mut total = 0;
    for j in 0..n {
        if a[0][j] == 0 {
            continue;
        }
        let mut minor = [[0; 5]; 5];
        for i in 1..n {
            for k in 0..n - 1 {
                minor[i - 1][k] = a[i][k + usize::from(k >= j)];
            }
        }
        let term = a[0][j] * det(&minor, n - 1);
        total += if j % 2 == 0 { term } else { -term };
    }
    total
}

fn form_difference(a: Form, b: Form) -> Form {
    Form {
        intercept: a.intercept - b.intercept,
        slope: std::array::from_fn(|i| a.slope[i] - b.slope[i]),
        pad: [0; 2],
    }
}

// One active set, with all constraints a(x)>=0. Only feasible vertices count.
fn vertex(r: usize, facets: &[Form], active: &[usize]) -> Option<i128> {
    let mut normals = [[0; 5]; 5];
    for (i, &j) in active.iter().enumerate() {
        normals[i] = facets[j].slope.map(i128::from);
    }
    let entries: Vec<u8> = normals[..r]
        .iter()
        .flat_map(|row| row[..r].iter())
        .map(|v| v.rem_euclid(11) as u8)
        .collect();
    let rank = Matrix::new::<11>(r, r, entries)
        .unwrap()
        .canonical_row_basis::<11>()
        .unwrap()
        .rows();
    // Row l1 norms bound the integer determinant. A zero residue only decides
    // singularity when no nonzero multiple of 11 lies in that interval.
    let bound: i128 = normals[..r]
        .iter()
        .map(|row| row.iter().map(|x| x.abs()).sum::<i128>())
        .product();
    if rank < r && bound < 11 {
        return None;
    }
    let den = det(&normals, r);
    if den == 0 {
        return None;
    }
    let mut nums = [0; 5];
    for j in 0..r {
        let mut changed = normals;
        for (i, &f) in active.iter().enumerate() {
            changed[i][j] = -i128::from(facets[f].intercept);
        }
        nums[j] = det(&changed, r) * den.signum();
    }
    let d = den.abs();
    for f in facets {
        let value = d * i128::from(f.intercept)
            + f.slope
                .iter()
                .zip(nums)
                .map(|(&a, b)| i128::from(a) * b)
                .sum::<i128>();
        if value < 0 {
            return None;
        }
    }
    Some(d / nums.iter().fold(d, |g, &v| gcd(g, v)))
}

fn mesh_den(r: usize, forms: &[Form]) -> Result<i128, &'static str> {
    let total = forms.len() - 1 + 2 * r;
    let subsets = (0..r).map(|i| (total - i) as i128).product::<i128>() / factorial(r);
    if subsets * forms.len() as i128 > 200_000 {
        return Err("active-set budget");
    }
    let mut common = 1;
    for (row, &current) in forms.iter().enumerate() {
        let mut facets = Vec::with_capacity(total);
        for (i, &other) in forms.iter().enumerate() {
            if i != row {
                facets.push(form_difference(other, current));
            }
        }
        for i in 0..r {
            let mut low = Form::default();
            low.slope[i] = 1;
            facets.push(low);
            let mut high = Form {
                intercept: 3,
                ..Default::default()
            };
            high.slope[i] = -1;
            facets.push(high);
        }
        let mut ix: Vec<_> = (0..r).collect();
        loop {
            if let Some(d) = vertex(r, &facets, &ix) {
                common = (common / gcd(common, d)) * d;
                if common > 256 {
                    return Err("vertex denominator budget");
                }
            }
            let Some(i) = (0..r).rev().find(|&i| ix[i] < total - r + i) else {
                break;
            };
            ix[i] += 1;
            for j in i + 1..r {
                ix[j] = ix[j - 1] + 1;
            }
        }
    }
    Ok(common)
}

// Scan the innermost grid axis with a fixed-size point and immutable rows.
// Admitted coefficient, mesh and point budgets bound all i64 intermediates.
#[inline(never)]
fn line_sum(forms: &[Form], scale: i64, fixed: [i64; 5], end: i64) -> i64 {
    let mut sum = 0;
    for x in 0..=end {
        let mut least = i64::MAX;
        for f in forms {
            let [a, b, c, d, e] = f.slope;
            let value = scale * i64::from(f.intercept)
                + x * i64::from(a)
                + fixed[1] * i64::from(b)
                + fixed[2] * i64::from(c)
                + fixed[3] * i64::from(d)
                + fixed[4] * i64::from(e);
            least = least.min(value);
        }
        sum += least;
    }
    sum
}

fn sum_mesh(r: usize, forms: &[Form], scale: i64) -> i128 {
    let end = 3 * scale;
    let base = end + 1;
    let mut total = 0_i128;
    for mut k in 0..base.pow((r - 1) as u32) {
        let mut fixed = [0; 5];
        for el in &mut fixed[1..r] {
            *el = k % base;
            k /= base;
        }
        total += i128::from(line_sum(forms, scale, fixed, end));
    }
    total
}

fn read() -> Result<(usize, Vec<Form>), &'static str> {
    let mut input = String::new();
    io::stdin()
        .take(65537)
        .read_to_string(&mut input)
        .map_err(|_| "unreadable input")?;
    if input.len() > 65536 {
        return Err("input byte budget");
    }
    let mut words = input.split_whitespace();
    let mut next = || {
        words
            .next()
            .ok_or("incomplete input")?
            .parse::<i32>()
            .map_err(|_| "integer expected")
    };
    let r = usize::try_from(next()?).map_err(|_| "dimension")?;
    let n = usize::try_from(next()?).map_err(|_| "row count")?;
    if !(1..=5).contains(&r) || !(1..=24).contains(&n) {
        return Err("shape budget");
    }
    let mut forms = Vec::with_capacity(n);
    for _ in 0..n {
        let mut f = Form {
            intercept: next()?,
            ..Default::default()
        };
        for s in &mut f.slope[..r] {
            *s = next()?;
        }
        if f.intercept.unsigned_abs() > 1000 || f.slope.iter().any(|a| a.unsigned_abs() > 1000) {
            return Err("coefficient budget");
        }
        forms.push(f);
    }
    if words.next().is_some() {
        return Err("trailing input");
    }
    Ok((r, forms))
}

fn main() -> Result<(), &'static str> {
    let (r, forms) = read()?;
    if let Some(iterations) = std::env::args().nth(1) {
        let count: i64 = iterations.parse().map_err(|_| "iteration count")?;
        if !(1..=1_000_000).contains(&count) {
            return Err("iteration budget");
        }
        let start = std::time::Instant::now();
        let before = ALLOCS.load(Ordering::Relaxed);
        let mut total = 0;
        for j in 0..count {
            let point = std::hint::black_box([0, j % 64, 3, 2, 1]);
            total += std::hint::black_box(line_sum(&forms, 21, point, 63));
        }
        assert_eq!(ALLOCS.load(Ordering::Relaxed), before);
        println!(
            "points={} sum={total} ns={}",
            count * 64,
            start.elapsed().as_nanos()
        );
        return Ok(());
    }
    let d = mesh_den(r, &forms)?;
    let points = (3 * d * (r as i128 + 2) + 1).pow(r as u32);
    if points * forms.len() as i128 > 40_000_000 {
        return Err("mesh work budget");
    }
    let before = ALLOCS.load(Ordering::Relaxed);
    let sums: [i128; 7] = std::array::from_fn(|i| {
        if i < r + 2 {
            sum_mesh(r, &forms, (d * (i as i128 + 1)) as i64)
        } else {
            0
        }
    });
    assert_eq!(ALLOCS.load(Ordering::Relaxed), before);
    let mut diffs = sums;
    for level in (1..=r + 1).rev() {
        for i in 0..level {
            diffs[i] = diffs[i + 1] - diffs[i];
        }
    }
    let den = factorial(r + 1) * d.pow(r as u32 + 1) * 3_i128.pow(r as u32);
    let divisor = gcd(diffs[0], den);
    println!(
        "dimension={r} rows={} D={d} sums={:?} mean={}/{} mesh_allocations=0",
        forms.len(),
        &sums[..r + 2],
        diffs[0] / divisor,
        den / divisor
    );
    Ok(())
}
