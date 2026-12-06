use ergodis::{FieldElement, Prime};

fn count<const P: u8>() {
    let p = i32::from(P);
    let f = |n: i32| FieldElement::<Prime<P>>::new(n.rem_euclid(p) as u8).unwrap();
    let mut count = 1;
    let mut markings = Vec::new();
    for i in 0..p {
        let x = f(i);
        if (x*x).value() == f(27).value() {
            markings.push(i);
        }
        let rhs = (x*x + f(-1815))*x + f(-29282);
        for j in 0..p {
            let y = f(j);
            if (y*y).value() == rhs.value() { count += 1; }
        }
    }
    let trace = p+1-count;
    assert_eq!(trace % 2, 0);
    let a = trace/2;
    let b = (1..p).find(|b| a*a + 3*b*b == p).expect("ordinary CM Frobenius");
    println!("prime,{p},{},{},{count},{a},{b}",markings[0],markings[1]);
}

// Contract the two graph tensors in a split CM eigenbasis over F_97.
// The bilinear tensor on one pair has equal off-diagonal entries sqrt(-3).
fn main() {
    count::<13>(); count::<37>(); count::<61>(); count::<73>(); count::<97>();
    count::<109>(); count::<157>(); count::<181>(); count::<193>(); count::<229>(); count::<241>();
    let f = |n: u32| FieldElement::<Prime<97>>::new((n % 97) as u8).unwrap();
    let root = (1..97).find(|&n| (f(n)*f(n)).value() == 94).unwrap();
    for bits in 0u32..32 {
        let mut elt = f(0);
        for a in 0..5 {
            for b in 0..5 {
                for c in 0..5 {
                    for d in 0..5 {
                        for e in 0..5 {
                            let mask = (1<<a)|(1<<b)|(1<<c)|(1<<d)|(1<<e);
                            if mask != 31 {continue}
                            let bit = |i: u32| (bits>>i)&1;
                            if bit(a)!=bit(b) && bit(c)!=bit(d) && bit(e)==0 {
                                elt=elt+f(root)*f(root);
                            }
                        }
                    }
                }
            }
        }
        println!("word,{bits},{},{}",bits.count_ones(),elt.value());
    }
}
