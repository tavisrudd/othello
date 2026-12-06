// Test the singular-locus formulas over the two-element residue field.
use ergodis::{FieldElement, Prime};
pub fn audit() {
    let f = |n| FieldElement::<Prime<2>>::new(n).unwrap();
    for model in 0..2 {
        for b in 0..2 {
            let mut singular = 0;
            for mask in 1..8 {
                let (x,y,z) = (f(mask&1), f((mask>>1)&1), f((mask>>2)&1));
                let c = f(b);
                let (poly,partials) = if model == 0 {
                    let a = x*x+x*y+y*y;
                    let d = x*y*(x+y);
                    (z*z*z*z+a*z*z+d*z+c*a*a,[y*z*(z+y),x*z*(z+x),d])
                } else {
                    // Here x,y are the two Fourier slots, z is the third.
                    ((x*x+z*y)*(y*y+z*x)+c*z*z*z*z,
                     [z*(x*x+z*y), z*(y*y+z*x), x*x*x+y*y*y])
                };
                if poly.value()==0 && partials.iter().all(|q|q.value()==0) {singular+=1;}
            }
            assert_eq!(singular == 0, b != 0);
            println!("dyadic,{model},{b},{singular}");
        }
    }
}
