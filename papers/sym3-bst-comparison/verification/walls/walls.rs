// Normals of products of two oriented K4 edges, before period reduction.
pub fn audit() {
    let mut roots = Vec::new();
    for fixed in 0..3 {
        for sign in [-1, 1] {
            let mut d = [0i32; 3];
            d[(fixed+1)%3] = 2;
            d[(fixed+2)%3] = 2*sign;
            roots.push(d);
        }
    }
    for (i, d) in roots.iter().enumerate() {
        for (j, e) in roots.iter().enumerate() {
            let c: [i32; 3] = std::array::from_fn(|k|
                d[(k+1)%3]*e[(k+2)%3] - d[(k+2)%3]*e[(k+1)%3]);
            let largest = c.iter().map(|x| x.abs()).max().unwrap();
            let support = c.iter().filter(|&&x| x != 0).count();
            assert!(matches!((largest,support), (0,0) | (8,1) | (4,3)));
            println!("wall,{i},{j},{largest},{support}");
        }
    }
}
