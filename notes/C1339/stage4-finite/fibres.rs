use ergodis::matrix::Matrix;

fn check<const P: u8>() {
    let p = P as i64;
    let mut points = 0;
    let mut singular = Vec::new();
    for x in 0..p {
        for y in 0..p {
            if (y*y - x*x*x + x*x + 77*x - 289).rem_euclid(p) != 0 { continue; }
            points += 1;
            let dx = (-3*x*x + 2*x + 77).rem_euclid(p) as u8;
            let dy = (2*y).rem_euclid(p) as u8;
            let dz = (y*y + x*x + 154*x - 867).rem_euclid(p) as u8;
            let matrix = Matrix::new::<P>(1, 3, vec![dx,dy,dz]).unwrap();
            if matrix.canonical_row_basis::<P>().unwrap().rows() == 0 {
                singular.push((x,y));
            }
        }
    }
    // The unique point at infinity [0:1:0] has nonzero z derivative.
    let infinity = Matrix::new::<P>(1, 3, vec![0,0,1]).unwrap();
    assert_eq!(infinity.canonical_row_basis::<P>().unwrap().rows(), 1);
    println!("p={P} affine_points={points} singular={singular:?} infinity_smooth=true");
}
fn main() { check::<2>(); check::<3>(); check::<7>(); check::<11>(); }
