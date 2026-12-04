//! Count distinct recognition centers modulo positive powers and inverse powers of two.
use ergodis::bitset::BitSet;

#[derive(Clone, Copy)]
enum Height {
    ReducedValue,
    SquareRoot,
}

fn gcd(mut a: usize, mut b: usize) -> usize {
    while b != 0 {
        (a, b) = (b, a % b);
    }
    a
}

fn count_centers(height: usize, convention: Height) -> usize {
    let (limit, base, slope) = match convention {
        Height::ReducedValue => (height.isqrt(), 3, 1),
        Height::SquareRoot => (height, 4, 2),
    };
    // u and v have all 2-, 5- and 7-parts removed. The bucket index gives
    // the largest power of five still permitted by the height cap.
    let eligible: Vec<_> = (1..=limit)
        .filter(|&u| gcd(u, 70) == 1)
        .map(|u| {
            let size = match convention {
                Height::ReducedValue => u * u,
                Height::SquareRoot => u,
            };
            (u, (height / size).ilog(5) as usize)
        })
        .collect();
    let buckets: Vec<_> = (0..=height.ilog(5) as usize)
        .map(|i| {
            BitSet::from_indices(limit + 1, eligible.iter().filter(|x| x.1 == i).map(|x| x.0))
                .expect("denominator indices are within the height limit")
        })
        .collect();

    let mut total = 0;
    for &(u, hu) in &eligible {
        let coprime = BitSet::from_indices(limit + 1, (1..=limit).filter(|&v| gcd(u, v) == 1))
            .expect("coprime indices are within the height limit");
        for (hv, bucket) in buckets.iter().enumerate() {
            let pairs = coprime.intersection_count(bucket).expect("common width");
            total += pairs as usize * (base + slope * (hu + hv));
        }
    }
    total
}

fn main() {
    println!("H reduced_x root");
    for height in [10, 100, 1000] {
        println!(
            "{} {} {}",
            height,
            count_centers(height, Height::ReducedValue),
            count_centers(height, Height::SquareRoot)
        );
    }
}
