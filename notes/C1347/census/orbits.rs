use ergodis::group_action::{compile_permutation_orbits, ExplicitPermutationAction};
fn main() {
    let points: Vec<(i32,i32)> = (0..7).flat_map(|x| (0..7).map(move |y| (x,y)))
        .filter(|&(x,y)| x != 0 || y != 0).collect();
    for d in 1_i32..7 { for t in 0_i32..7 {
        let repeated = (t*t - 4*d).rem_euclid(7) == 0;
        for scalar in 0..=if repeated { 1 } else { 0 } {
            let mut images = Vec::new();
            for &(x,y) in &points {
                let (a,b) = if scalar == 1 {
                    let lambda = (t*4).rem_euclid(7);
                    (lambda*x,lambda*y)
                } else { (-d*y,x+t*y) };
                let v = ((d*d*a).rem_euclid(7),(d*d*b).rem_euclid(7));
                images.push(points.iter().position(|&z| z == v).unwrap() as u32);
            }
            let a = ExplicitPermutationAction::new(48, images).unwrap();
            let result = compile_permutation_orbits(&a).unwrap();
            let mut multiplicities = vec![0;result.representatives().len()];
            for &orbit in result.point_orbits() { multiplicities[orbit as usize]+=1; }
            let mut counts=[0;49];
            for n in multiplicities { counts[n]+=1; }
            print!("{d} {t} {scalar}");
            for value in counts.iter().skip(1) {print!(" {value}");}
            println!();
        }
    }}
}
