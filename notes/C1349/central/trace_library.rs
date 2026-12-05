use ergodis::character_sum::PrimeMultiplicativeCharacter;

// The caller restricts this routine to small good primes for the pilot curve.
#[unsafe(no_mangle)]
pub extern "C" fn pilot_native_trace(prime: u32) -> i64 {
    let character = PrimeMultiplicativeCharacter::new(prime, 2).unwrap();
    let polynomial = character.reduce_coefficients(&[-26136, -3024, 0, 1]);
    let counts = character
        .polynomial_census_via_recurrence_reduced(&polynomial)
        .unwrap();
    assert_eq!(counts.total(), u64::from(prime));
    let coefficients = counts.coefficients();
    i64::from(coefficients[1]) - i64::from(coefficients[0])
}

// At the stream's limit Hasse gives |a| < 87,000. The products and
// the combined result have magnitude below 2^84.
#[unsafe(no_mangle)]
pub extern "C" fn pilot_sym5_prime(prime: u32, trace: i32) -> f64 {
    let p = i128::from(prime);
    let a = i128::from(trace);
    assert!(p <= 1_890_058_240 && a * a <= 4 * p);
    let a2 = a * a;
    (a * (a2 * a2 - 4 * p * a2 + 3 * p * p)) as f64
}

// This independent check is limited to p <= 47 and p^k <= 5000.
#[unsafe(no_mangle)]
pub extern "C" fn pilot_sym5_prime_power(prime: u32, trace: i32, exponent: u32) -> f64 {
    let p = i128::from(prime);
    let a = i128::from(trace);
    assert!((5..=47).contains(&prime) && a * a <= 4 * p && exponent <= 5);
    assert!(p.pow(exponent) <= 5000);
    let mut root_sums = [2, a, 0, 0, 0, 0];
    for j in 2..=5 {
        root_sums[j] = a * root_sums[j - 1] - p * root_sums[j - 2];
    }
    let mut polynomial = [1, 0, 0, 0, 0, 0, 0];
    for j in 0..3 {
        let linear = -p.pow(j as u32) * root_sums[5 - 2 * j];
        let quadratic = p.pow(5);
        for i in (0..=(2 * j)).rev() {
            polynomial[i + 2] += quadratic * polynomial[i];
            polynomial[i + 1] += linear * polynomial[i];
        }
    }
    let mut local = [1, 0, 0, 0, 0, 0];
    for k in 1..=exponent as usize {
        for i in 1..=k {
            local[k] -= polynomial[i] * local[k - i];
        }
    }
    let exact = local[exponent as usize];
    assert!(exact.abs() <= 1_i128 << 53);
    exact as f64
}
