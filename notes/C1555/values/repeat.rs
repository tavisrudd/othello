// Card-local consumer. Use the unchanged native AFE with a proved
// root bound for this specific quadratic Euler polynomial at 3.
use ergodis_ball_setup::{ball, certificate, kernel, mesh_build, spectral};
use ergodis_symmetric_power_l::{curve::Curve, local::LocalData};
mod enclosure {
    pub use ergodis_ball_setup::enclosure::{arm_sum, check_accumulator, coefficient_tail};
    pub fn check_bad_roots(data: &super::LocalData) -> Result<(), String> {
        let mut linear = data.clone();
        assert_eq!(data.m,5);
        // 1+243T²=(1-i√243 T)(1+i√243 T), both |α|=3^(5/2).
        // Only the check is split. All coefficients use the original data.
        linear.bad.retain(|b| !(b.p==3 && b.poly==[1,0,243]));
        assert_eq!(linear.bad.len()+1,data.bad.len());
        ergodis_ball_setup::enclosure::check_bad_roots(&linear)
    }
}
#[path="evaluate.rs"]
mod evaluate;
fn main() {
    let args: Vec<_>=std::env::args().collect();
    let (a,b,m)=match args[1].as_str() {
        "24"=>(-84,-121,330000000),
        "-3"=>(-336,968,2640000000),
        _=>panic!("unsupported twist")
    };
    let text=std::fs::read_to_string(format!("../twists/d{}.local",args[1])).unwrap();
    let local=LocalData::parse(&text).unwrap();
    let req=evaluate::Request{curve:Curve::new([0,0,0,a,b]).unwrap(),local,
       cutoff:m,twice_s:6,smoothings:vec![1.0,1.125],bits:3,derivative_order:0};
    if args.get(2).map(String::as_str)==Some("tails") {
        let (arms, pairs)=evaluate::plan_arms(&req);
        assert_eq!((req.local.weight(),req.local.root_number),(6,1));
        let spec=kernel::KernelSpec{shifts:req.local.gamma_shifts.clone(),twice_s:6,moment:0};
        let gamma=spec.gamma_real(&spec.s(),128);
        let tail=|j:usize| enclosure::coefficient_tail(&spec,&req.local,&arms[j].1,m,128);
        for (t,(j,k)) in req.smoothings.iter().zip(pairs) {
            let error=tail(j).add(&tail(k),128).div(&gamma,128).upper_f64();
            println!("d={} t={} normalized_tail_upper={:?}",args[1],t,error);
            assert!(error<0.001);
        }
        return;
    }
    let report=evaluate::run(&req).unwrap();
    assert_eq!(report.sums.terms,m);
    for row in &report.smoothings {
        println!("d={} t={} cutoff={} truncated={} value={}",args[1],row.t0,m,row.truncated.to_string_digits(22),row.value.to_string_digits(22));
    }
    let mut first=report.sums;
    println!("three arms {:?}",first);
    first.sums.truncate(1);
    first.smooth_sums.truncate(1);
    first.bins.truncate(1);
    let old=std::fs::read_to_string(format!("{}.txt",args[1])).unwrap();
    assert_eq!(old.lines().nth(1).unwrap(),format!("sums={:?}",first));
    println!("first arm identical");
}
