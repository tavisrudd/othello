//! Independent orbit representative check using the pilot's scalar Bareiss solver.
//! This function is compiled in the pilot scope by full-control.sh.
fn verify_representative(w: &[Square]) -> Result<(), String> {
    let job = std::fs::read_to_string(std::env::args().nth(1).ok_or("missing job")?)
        .map_err(|e| e.to_string())?;
    let mut words = job.split_whitespace();
    let perm: [usize; 5] = words
        .next()
        .unwrap()
        .bytes()
        .map(|b| usize::from(b - b'0'))
        .collect::<Vec<_>>()
        .try_into()
        .unwrap();
    let mask = words.next().unwrap().parse::<usize>().unwrap();
    let values: Vec<i128> = words.map(|s| s.parse().unwrap()).collect();
    assert_eq!(values.len(), 36);
    let transform = |x: V| {
        std::array::from_fn(|i| {
            if (mask >> i) & 1 == 0 {
                x[perm[i]]
            } else {
                -x[perm[i]]
            }
        })
    };
    let mut actual = [0i128; 31];
    // A separately ordered displacement; every boundary tie that could
    // contribute is checked by the scalar reference.
    let h0 = [4362470401, 16974593, 66049, 257, 1];
    for subset in 1..32 {
        let mut sum: i128 = (0..5)
            .filter(|j| subset >> j & 1 == 1)
            .map(|j| 4 * values[j])
            .sum();
        for sign in 0..32 {
            let deck: V = std::array::from_fn(|i| 1 - 2 * ((sign >> i) & 1) as i64);
            let v = std::array::from_fn(|i| deck[i] * ((subset >> i) & 1) as i64);
            let h = std::array::from_fn(|i| deck[i] * h0[i]);
            for a in w {
                for b in w {
                    let second_origin = transform(b.o);
                    let origin = std::array::from_fn(|i| a.o[i] + second_origin[i]);
                    sum -= count([a.a, a.b, transform(b.a), transform(b.b)], origin, v, h)?.1;
                }
            }
        }
        actual[subset - 1] = sum;
    }
    assert_eq!(
        &actual[..],
        &values[5..],
        "reference disagreement at {perm:?}/{mask}"
    );
    Ok(())
}
