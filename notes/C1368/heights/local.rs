use ergodis::{FieldElement, Prime};

fn val(mut a: i128, p: i128) -> i32 {
    assert_ne!(a, 0);
    let mut n = 0;
    while a % p == 0 { a /= p; n += 1; }
    n
}

fn main() {
    let (u,a,b) = (3i128,26136i128,20555964i128);
    let (n,d) = (5*u*u - 729, u*u - 5);
    assert_eq!(n, -171*d);
    assert_eq!(729*19, -81*(-171));
    assert_eq!(3*u*19, 171);
    let r11 = |n:i128| FieldElement::<Prime<11>>::new(n.rem_euclid(11) as u8).unwrap();
    assert_eq!(r11(-171).value(),r11(5).value());
    assert_eq!(r11(-81).value(),(r11(19)*r11(5)).value());
    assert_ne!(r11(u*u).value(),r11(5).value());
    for (name,x,y) in [("z",-171,1),("w",-81,19)] {
        let t = |k,p| val(x+k*y,p)-val(y,p);
        assert_eq!(t(27,2),4);
        assert_eq!(t(-5,11),1);
        println!("{name} v2(t+27)={} v3(t)={} v11(t-5)={} v19(t)={} v3(j)={}",
                 t(27,2),t(0,3),t(-5,11),t(0,19),3*t(243,3)+t(27,3)-3*t(0,3));
    }
    let delta = -16*(4*a.pow(3)+27*b.pow(2));
    assert!(delta < 0);
    assert_eq!(val(delta,19),3);
    println!("N,D,P {n} {d} {}; minimal Delta {delta}; v2(u-7)={} v3(u)={}",u*u-27,val(u-7,2),val(u,3));
    println!("chordal scale squared on w relative to z is -z/9: {}",-(-171)/9);
    for (name,v,degree) in [("AA",2,1),("BB",4,243)] {
        let raw = 2*537477120i64*v/6/degree;
        assert_eq!(raw%7680,0);
        println!("ternary {name} order={raw} height/log3={}",raw/7680);
    }
}
