//! Exact cubic-surface line, root, and monodromy calculations.
use ergodis::matrix::Matrix;
use std::collections::{BTreeMap, BTreeSet, VecDeque};

type Class = [i8; 7];

fn dot(a: Class, b: Class) -> i8 {
    a[0] * b[0] - (1..7).map(|i| a[i] * b[i]).sum::<i8>()
}

fn subtract(a: Class, b: Class) -> Class {
    std::array::from_fn(|i| a[i] - b[i])
}

fn lines() -> Vec<Class> {
    let mut lines = Vec::new();
    for i in 1..7 {
        let mut exceptional = [0; 7];
        exceptional[i] = 1;
        lines.push(exceptional);
        let mut conic = [-1; 7];
        conic[0] = 2;
        conic[i] = 0;
        lines.push(conic);
        for j in i + 1..7 {
            let mut secant = [0; 7];
            secant[0] = 1;
            secant[i] = -1;
            secant[j] = -1;
            lines.push(secant);
        }
    }
    lines.sort_unstable();
    lines
}

fn permutations(classes: &[Class]) -> Vec<Vec<usize>> {
    let mut roots: Vec<Class> = (1..6)
        .map(|i| {
            let mut root = [0; 7];
            root[i] = 1;
            root[i + 1] = -1;
            root
        })
        .collect();
    roots.push([1, -1, -1, -1, 0, 0, 0]);
    roots
        .into_iter()
        .map(|root| {
            assert_eq!(dot(root, root), -2);
            classes
                .iter()
                .map(|&class| {
                    let pairing = dot(class, root);
                    let reflected = std::array::from_fn(|i| class[i] + pairing * root[i]);
                    classes.binary_search(&reflected).unwrap()
                })
                .collect()
        })
        .collect()
}

fn insert(queue: &mut VecDeque<usize>, seen: &mut [bool], index: usize) {
    if !seen[index] {
        seen[index] = true;
        queue.push_back(index);
    }
}

// Transitive closure of the orbit of (0, other) gives the least invariant
// equivalence relation that identifies these two points.
fn block_size(size: usize, generators: &[Vec<usize>], other: usize) -> usize {
    let mut adjacency = vec![Vec::new(); size];
    let mut incidence = Vec::new();
    let mut queue = VecDeque::new();
    let mut seen = vec![false; size * size];
    insert(&mut queue, &mut seen, other);
    while let Some(pair) = queue.pop_front() {
        let (a, b) = (pair / size, pair % size);
        adjacency[a].push(b);
        adjacency[b].push(a);
        let mut row = vec![0; size];
        row[a] = 1;
        row[b] = 6;
        incidence.extend(row);
        for g in generators {
            insert(&mut queue, &mut seen, g[a] * size + g[b]);
        }
    }
    let mut seen = vec![false; size];
    insert(&mut queue, &mut seen, 0);
    while let Some(a) = queue.pop_front() {
        for &b in &adjacency[a] {
            insert(&mut queue, &mut seen, b);
        }
    }
    let component_size = seen.into_iter().filter(|&present| present).count();
    let rank = Matrix::new::<7>(incidence.len() / size, size, incidence)
        .unwrap()
        .canonical_row_basis::<7>()
        .unwrap()
        .rows();
    // Transitivity makes every component the same size. The incidence
    // rank is the number of vertices less the number of components.
    assert_eq!((size - rank) * component_size, size);
    component_size
}

fn check_transitive(size: usize, generators: &[Vec<usize>]) {
    let mut queue = VecDeque::new();
    let mut seen = vec![false; size];
    insert(&mut queue, &mut seen, 0);
    while let Some(a) = queue.pop_front() {
        for g in generators {
            insert(&mut queue, &mut seen, g[a]);
        }
    }
    assert!(seen.into_iter().all(|present| present));
}

fn main() {
    let lines = lines();
    assert_eq!(lines.iter().copied().collect::<BTreeSet<_>>().len(), 27);
    let canonical = [-3, 1, 1, 1, 1, 1, 1];
    let mut counts = BTreeMap::new();
    for &a in &lines {
        assert_eq!(dot(a, a), -1);
        assert_eq!(dot(a, canonical), -1);
        let mut skew = 0;
        for &b in &lines {
            if dot(a, b) == 0 {
                let root = subtract(a, b);
                assert_eq!(dot(root, root), -2);
                assert_eq!(dot(root, canonical), 0);
                *counts.entry(root).or_insert(0) += 1;
                skew += 1;
            }
        }
        assert_eq!(skew, 16);
    }
    let roots: Vec<_> = counts.keys().copied().collect();
    assert_eq!(roots.len(), 72);
    assert!(counts.values().all(|&count| count == 6));

    let line_action = permutations(&lines);
    check_transitive(lines.len(), &line_action);
    for other in 1..lines.len() {
        assert_eq!(block_size(lines.len(), &line_action, other), 27);
    }

    let root_action = permutations(&roots);
    check_transitive(roots.len(), &root_action);
    let opposite = subtract([0; 7], roots[0]);
    for other in 1..roots.len() {
        let expected = if roots[other] == opposite { 2 } else { 72 };
        assert_eq!(block_size(roots.len(), &root_action, other), expected);
    }

    println!("{{\"lines\":27,\"ordered_skew_pairs\":432,\"roots\":72,\"pairs_per_root\":6,\"line_block_sizes\":[1,27],\"root_block_sizes\":[1,2,72]}}");
}
