// The same native character census as C1349/central/native_trace.rs.
use ergodis::character_sum::PrimeMultiplicativeCharacter;
fn main() {
    for p in 5u32..=10000 {
        if p == 29 || (2..=p.isqrt()).any(|i| p%i == 0) { continue; }
        let c = PrimeMultiplicativeCharacter::new(p, 2).unwrap();
        let polynomial = c.reduce_coefficients(&[-26136, -3024, 0, 1]);
        let counts = c.polynomial_census_via_recurrence_reduced(&polynomial).unwrap();
        assert_eq!(counts.total(), u64::from(p));
        let a = counts.coefficients();
        println!("{} {}",p,i64::from(a[1])-i64::from(a[0]));
    }
}
