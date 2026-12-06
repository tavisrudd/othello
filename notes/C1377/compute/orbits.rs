// C1377: orbit counts of the local affine monodromy elements on V = Sym^5 F_7^2
// (7^6 points), and of sample global affine groups, by the Ergodis orbit
// compiler.  Independent of genus.py: Sym^5 is recomputed here and orbits are
// found by explicit enumeration, not by Burnside's lemma.
use ergodis::group_action::{compile_permutation_orbits, ExplicitPermutationAction};

const P: i64 = 7;
const N: usize = 117649;

fn pmul(a: &[i64], b: &[i64]) -> Vec<i64> {
    let mut r = vec![0; a.len() + b.len() - 1];
    for (i, x) in a.iter().enumerate() { for (j, y) in b.iter().enumerate() {
        r[i + j] = (r[i + j] + x * y).rem_euclid(P);
    }}
    r
}

// matrix of g = [[a,b],[c,d]] on quintics, basis x^(5-i) y^i, (g.f)(x,y) = f((x,y)g)
fn sym5(g: [[i64; 2]; 2]) -> [[i64; 6]; 6] {
    let mut m = [[0; 6]; 6];
    for i in 0..6 {
        let mut p = vec![1];
        for _ in 0..(5 - i) { p = pmul(&p, &[g[0][0], g[1][0]]); }
        for _ in 0..i { p = pmul(&p, &[g[0][1], g[1][1]]); }
        for j in 0..6 { m[j][i] = p[j].rem_euclid(P); }
    }
    m
}

fn images(m: &[[i64; 6]; 6], v: &[i64; 6]) -> Vec<u32> {
    let mut out = Vec::with_capacity(N);
    for x in 0..N {
        let mut d = [0i64; 6];
        let mut y = x;
        for k in 0..6 { d[k] = (y % 7) as i64; y /= 7; }
        let mut code = 0usize;
        let mut pw = 1usize;
        for i in 0..6 {
            let mut s = v[i];
            for j in 0..6 { s += m[i][j] * d[j]; }
            code += (s.rem_euclid(P) as usize) * pw;
            pw *= 7;
        }
        out.push(code as u32);
    }
    out
}

fn gcd(a: u64, b: u64) -> u64 { if b == 0 { a } else { gcd(b, a % b) } }

fn main() {
    let tuple: [(&str, [[i64; 2]; 2]); 4] = [
        ("t=0", [[1, 1], [0, 1]]),
        ("t=inf", [[1, 0], [-3, 1]]),
        ("t=-27", [[-1, 1], [-3, 2]]),
        ("t=5", [[-1, 0], [0, -1]]),
    ];
    for (name, g) in tuple.iter() {
        let m = sym5(*g);
        for i in 0..6 { for lam in 0..7 {
            if lam == 0 && i > 0 { continue; }
            let mut v = [0i64; 6];
            v[i] = lam;
            let a = ExplicitPermutationAction::new(N, images(&m, &v)).unwrap();
            let r = compile_permutation_orbits(&a).unwrap();
            let mut sizes = vec![0u64; r.representatives().len()];
            for &o in r.point_orbits() { sizes[o as usize] += 1; }
            let order = sizes.iter().fold(1u64, |l, &s| l / gcd(l, s) * s);
            println!("{} {} {} {} {}", name, i, lam, order, sizes.len());
        }}
    }
    // global groups <(lam e_i, g_0), (0, g_inf), (0, g_-27)>: one orbit exactly
    // when the cocycle is not a coboundary, i.e. lam e_i is not in (g_0 - 1)V
    for i in 0..6 { for lam in 0..2 {
        if lam == 0 && i > 0 { continue; }
        let mut v = [0i64; 6];
        v[i] = lam;
        let mut im = images(&sym5(tuple[0].1), &v);
        im.extend(images(&sym5(tuple[1].1), &[0; 6]));
        im.extend(images(&sym5(tuple[2].1), &[0; 6]));
        let a = ExplicitPermutationAction::new(N, im).unwrap();
        let r = compile_permutation_orbits(&a).unwrap();
        println!("group {} {} {}", i, lam, r.representatives().len());
    }}
}
