//! Smooth chart witnesses for the 21 components of the Segre Fano surface.
use super::{Ball, Point, equations_on_rows, evaluate, lift};

type Matching = [(usize, usize); 3];
type Offset = [u8; 5];

// The graph pivot columns, its six parameters, the two free s digits, the
// containing-plane and meeting-plane masks, and the five based offsets.
struct Witness([usize; 2], [i128; 6], [i128; 2], [u16; 2], Offset);

const WITNESSES: [Witness; 21] = [
    Witness(
        [0, 2],
        [3, 0, 2, 0, 0, 6],
        [1, 0],
        [0, 5393],
        [2, 2, 4, 4, 0],
    ),
    Witness(
        [0, 1],
        [9, 4, 5, 10, 2, 1],
        [0, 0],
        [0, 6282],
        [2, 0, 2, 0, 2],
    ),
    Witness(
        [0, 2],
        [3, 0, 2, 0, 0, 5],
        [1, 0],
        [0, 8865],
        [4, 4, 2, 2, 0],
    ),
    Witness(
        [0, 1],
        [2, 7, 5, 10, 9, 10],
        [0, 0],
        [0, 10324],
        [4, 0, 0, 4, 4],
    ),
    Witness(
        [0, 1],
        [9, 4, 5, 10, 9, 10],
        [0, 0],
        [0, 17164],
        [0, 2, 0, 2, 2],
    ),
    Witness(
        [0, 1],
        [2, 7, 5, 10, 2, 1],
        [0, 0],
        [0, 17506],
        [0, 4, 4, 0, 4],
    ),
    Witness([2, 4], [0, 0, 0, 0, 7, 0], [0, 1], [1, 0], [0, 0, 0, 0, 0]),
    Witness([1, 2], [0, 0, 10, 7, 1, 4], [0, 0], [2, 0], [4, 2, 0, 0, 0]),
    Witness(
        [1, 2],
        [0, 0, 10, 7, 10, 7],
        [0, 0],
        [4, 0],
        [2, 4, 0, 0, 0],
    ),
    Witness([0, 4], [10, 0, 2, 0, 9, 0], [0, 1], [8, 0], [4, 4, 4, 4, 2]),
    Witness(
        [0, 1],
        [2, 0, 8, 10, 2, 1],
        [0, 0],
        [16, 0],
        [0, 4, 2, 4, 2],
    ),
    Witness(
        [0, 1],
        [2, 0, 8, 10, 9, 10],
        [0, 0],
        [32, 0],
        [2, 4, 0, 4, 2],
    ),
    Witness(
        [0, 4],
        [10, 0, 2, 0, 2, 0],
        [0, 1],
        [64, 0],
        [2, 2, 2, 2, 4],
    ),
    Witness(
        [0, 1],
        [2, 0, 3, 1, 2, 1],
        [0, 0],
        [128, 0],
        [0, 2, 2, 4, 4],
    ),
    Witness(
        [0, 1],
        [2, 0, 3, 1, 9, 10],
        [0, 0],
        [256, 0],
        [4, 2, 2, 0, 4],
    ),
    Witness(
        [0, 1],
        [2, 0, 1, 10, 9, 1],
        [0, 0],
        [512, 0],
        [2, 0, 4, 2, 4],
    ),
    Witness(
        [0, 1],
        [2, 0, 10, 1, 9, 1],
        [0, 0],
        [1024, 0],
        [4, 0, 4, 2, 2],
    ),
    Witness(
        [0, 3],
        [0, 0, 2, 0, 9, 0],
        [0, 1],
        [2048, 0],
        [0, 0, 4, 2, 0],
    ),
    Witness(
        [0, 1],
        [2, 0, 1, 10, 2, 10],
        [0, 0],
        [4096, 0],
        [2, 4, 0, 2, 4],
    ),
    Witness(
        [0, 1],
        [2, 0, 10, 1, 2, 10],
        [0, 0],
        [8192, 0],
        [4, 2, 4, 0, 2],
    ),
    Witness(
        [0, 3],
        [0, 0, 2, 0, 2, 0],
        [0, 1],
        [16384, 0],
        [0, 0, 2, 4, 0],
    ),
];

fn matchings() -> Vec<Matching> {
    fn visit(mask: u8, depth: usize, pairs: &mut Matching, output: &mut Vec<Matching>) {
        if depth == 3 {
            output.push(*pairs);
            return;
        }
        let first = mask.trailing_zeros() as usize;
        let rest = mask ^ (1 << first);
        for second in (first + 1)..6 {
            if rest & (1 << second) != 0 {
                pairs[depth] = (first, second);
                visit(rest ^ (1 << second), depth + 1, pairs, output);
            }
        }
    }
    let mut output = Vec::with_capacity(15);
    visit(63, 0, &mut [(0, 0); 3], &mut output);
    output
}

fn graph<T: Copy>(entries: [T; 6], pivots: [usize; 2], zero: T, one: T) -> [[T; 5]; 2] {
    let mut rows = [[zero; 5]; 2];
    for r in 0..2 {
        rows[r][pivots[r]] = one;
    }
    for (j, k) in (0..5).filter(|k| !pivots.contains(k)).enumerate() {
        rows[0][k] = entries[2 * j];
        rows[1][k] = entries[2 * j + 1];
    }
    rows
}

fn incidence(rows: [[i128; 6]; 2], matchings: &[Matching]) -> [u16; 2] {
    let mut contains = 0;
    let mut meets = 0;
    for (k, matching) in matchings.iter().enumerate() {
        let vectors = matching.map(|(a, b)| rows.map(|row| (row[a] + row[b]).rem_euclid(11)));
        if vectors.iter().flatten().all(|&entry| entry == 0) {
            contains |= 1 << k;
        }
        if (0..3).all(|i| {
            (0..i).all(|j| {
                (vectors[i][0] * vectors[j][1] - vectors[j][0] * vectors[i][1]).rem_euclid(11) == 0
            })
        }) {
            meets |= 1 << k;
        }
    }
    [contains, meets]
}

fn offset([x, y]: Point) -> u8 {
    let w = Ball::integer(116) * x - Ball::integer(631);
    assert!(w.precision > 0);
    if w.order <= 0 {
        // A pole reduces to the origin and a unit W is off the node.
        return 0;
    }
    assert_eq!((w.order, y.order), (4, 4));
    let tangent = (Ball::integer(116) * y).coefficient(4);
    let leading = w.coefficient(4);
    assert_ne!(leading, 0);
    // Normalize the split Tate parameter so the + tangent has offset 2.
    if tangent == leading {
        2
    } else {
        assert_eq!((tangent + leading).rem_euclid(11), 0);
        4
    }
}

fn delta(a: Offset, b: Offset) -> Offset {
    std::array::from_fn(|j| (a[j] + 6 - b[j]) % 6)
}

fn indicator_delta(delta: Offset, node: u8) -> bool {
    [2, 4]
        .into_iter()
        .any(|sign| delta == std::array::from_fn(|j| if node & (1 << j) == 0 { 0 } else { sign }))
}

fn check_node_pairs(matchings: &[Matching]) {
    let mut nodes = Vec::with_capacity(10);
    nodes.extend((0..32u8).filter(|mask| mask.count_ones() == 3));
    let mut planes = Vec::with_capacity(2);
    let mut del_pezzo = Vec::with_capacity(2);
    for (j, &a) in nodes.iter().enumerate() {
        for &b in &nodes[..j] {
            // The complementary triple contains label 5.
            let points = [a, b]
                .map(|node| std::array::from_fn(|j| if node & (1 << j) == 0 { -1 } else { 1 }));
            let [contains, meets] = incidence(points, matchings);
            assert_eq!((contains.count_ones(), meets.count_ones()), (2, 11));
            planes.clear();
            planes.extend(WITNESSES.iter().filter(|w| w.3[0] & contains != 0));
            del_pezzo.clear();
            del_pezzo.extend(
                WITNESSES
                    .iter()
                    .filter(|w| w.3[1] != 0 && w.3[1] & meets == w.3[1]),
            );
            let [first, second] = planes.as_slice() else {
                panic!("expected two plane components")
            };
            let &[mut third, mut fourth] = del_pezzo.as_slice() else {
                panic!("expected two del Pezzo components")
            };
            if !indicator_delta(delta(third.4, first.4), a) {
                std::mem::swap(&mut third, &mut fourth);
            }
            assert!(indicator_delta(delta(third.4, first.4), a));
            assert!(indicator_delta(delta(fourth.4, first.4), b));
            assert_eq!(delta(third.4, first.4), delta(second.4, fourth.4));
            assert_eq!(delta(fourth.4, first.4), delta(second.4, third.4));
            println!(
                "node-pair {b} {a} components {} {} {} {}",
                first.3[0], second.3[0], third.3[1], fourth.3[1]
            );
        }
    }
}

pub(super) fn check() {
    let s = Ball::monomial(1, 2);
    let one = Ball::integer(1);
    let marking = Ball::integer(27) / s;
    let t = Ball::integer(6) / (marking - one);
    assert!(t.order > 0);
    let matchings = matchings();
    assert_eq!(matchings.len(), 15);

    for Witness(pivots, parameters, seed, masks, expected) in WITNESSES {
        let rows = graph(parameters, pivots, 0, 1);
        // In these coordinates twice the t=0 cubic is the Segre equation.
        let ambient =
            rows.map(|[a, b, x, y, w]| [a + x, a - x, b + y, b - y, -a - b + w, -a - b - w]);
        let [contains, meets] = incidence(ambient, &matchings);
        if contains == 0 {
            assert_eq!([0, meets], masks);
            assert_eq!(meets.count_ones(), 5);
        } else {
            assert_eq!([contains, 0], masks);
            assert_eq!(contains.count_ones(), 1);
        }
        let chart = |line| graph(line, pivots, Ball::integer(0), one);
        let equations = |line| equations_on_rows(t, chart(line));
        assert!(
            equations(parameters.map(Ball::integer))
                .iter()
                .all(|x| x.order > 0)
        );
        let line = lift(&equations, parameters, None, seed).expect("smooth residual Fano line");
        let points = evaluate(chart(line), marking, t, true).expect("nonzero edge chart factors");
        let actual = points.map(offset);
        assert_eq!(actual, expected);
        println!("component {masks:?} offsets {actual:?}");
    }
    check_node_pairs(&matchings);
}
