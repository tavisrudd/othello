//! Card-local consumer of the Ergodis evaluator for the exact factor 1+32X² at 2.
use ergodis_ball_setup::{ball, certificate, kernel, mesh_build, spectral};
use ergodis_symmetric_power_l::{curve::Curve, local::LocalData};

mod enclosure {
    pub use ergodis_ball_setup::enclosure::{arm_sum, check_accumulator, coefficient_tail};
    use ergodis_symmetric_power_l::local::LocalData;
    pub fn check_bad_roots(local: &LocalData) -> Result<(), String> {
        // The native linear-factor test handles every other bad place.
        // At 2 the two inverse roots are conjugates with norm 32 = 2^5.
        // In particular each has modulus 2^(5/2) and the degree is 2 <= 6.
        let mut linear = local.clone();
        let at_two = linear.bad_factor(2).ok_or("missing 2")?;
        if local.m != 5
            || at_two.poly != [1, 0, 32]
            || local.bad.iter().filter(|b| b.p == 2).count() != 1
        {
            return Err("expected precisely the 176c2 twist by -165 at 2".to_string());
        }
        linear.bad.retain(|b| b.p != 2);
        ergodis_ball_setup::enclosure::check_bad_roots(&linear)
    }
}

#[allow(dead_code)]
mod evaluate;

fn main() {
    let local = LocalData::parse(include_str!("m165.local")).unwrap();
    let cutoff = std::env::args().nth(1).unwrap().parse().unwrap();
    let req = evaluate::Request {
        curve: Curve::new([0, 0, 0, -2105400, -1182593500]).unwrap(),
        local,
        cutoff,
        twice_s: 6,
        smoothings: vec![1.0, 1.125],
        bits: 6,
        derivative_order: 0,
    };
    let r = evaluate::run(&req).unwrap();
    println!(
        "cutoff {} terms {} large primes {}",
        cutoff, r.sums.terms, r.sums.large_primes
    );
    println!("trace {:02x?}", r.sums.large_trace_sha256);
    println!("fixed point {:?}", r.sums.sums);
    for s in &r.smoothings {
        println!("t0 {} value {}", s.t0, s.value.to_string_digits(25));
        assert!(s.value.lower_f64() > 0.0);
    }
}
