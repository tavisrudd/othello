use ergodis::matrix::Matrix;
use std::collections::{BTreeSet, VecDeque};

type Class = [i8; 7];
type Permutation = [usize; 27];

fn intersection(left: &Class, right: &Class) -> i8 {
    left[0] * right[0] - (1..7).map(|i| left[i] * right[i]).sum::<i8>()
}

fn line_classes() -> Vec<Class> {
    let mut classes = Vec::new();
    for i in 1..7 {
        let mut exceptional = [0; 7];
        exceptional[i] = 1;
        classes.push(exceptional);
        let mut conic = [-1; 7];
        conic[0] = 2;
        conic[i] = 0;
        classes.push(conic);
        for j in i + 1..7 {
            let mut secant = [0; 7];
            secant[0] = 1;
            secant[i] = -1;
            secant[j] = -1;
            classes.push(secant);
        }
    }
    classes.sort_unstable();
    classes
}

fn reflections(classes: &[Class]) -> Vec<Permutation> {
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
            assert_eq!(intersection(&root, &root), -2);
            std::array::from_fn(|i| {
                let class = &classes[i];
                let pairing = intersection(class, &root);
                let image = std::array::from_fn(|j| class[j] + pairing * root[j]);
                classes.binary_search(&image).unwrap()
            })
        })
        .collect()
}

fn pair_image(g: &Permutation, (a, b): (usize, usize)) -> (usize, usize) {
    (g[a].min(g[b]), g[a].max(g[b]))
}

fn main() {
    let classes = line_classes();
    assert_eq!(classes.len(), 27);
    let generators = reflections(&classes);
    let pairs: Vec<_> = (0..27)
        .flat_map(|a| (a + 1..27).map(move |b| (a, b)))
        .filter(|&(a, b)| intersection(&classes[a], &classes[b]) == 0)
        .collect();
    assert_eq!(pairs.len(), 216);

    let identity = std::array::from_fn(|i| i);
    let mut group = BTreeSet::from([identity]);
    let mut frontier = VecDeque::from([identity]);
    while let Some(g) = frontier.pop_front() {
        for reflection in &generators {
            let next = std::array::from_fn(|i| reflection[g[i]]);
            if group.insert(next) {
                frontier.push_back(next);
            }
        }
    }
    assert_eq!(group.len(), 51840);
    let anchor = pairs[0];
    let stabilizer: Vec<_> = group
        .iter()
        .filter(|g| pair_image(g, anchor) == anchor)
        .collect();
    assert_eq!(stabilizer.len(), 240);
    assert_eq!(group.len(), pairs.len() * stabilizer.len());

    let mut unseen: BTreeSet<_> = pairs.iter().copied().collect();
    let mut sizes = Vec::new();
    let mut incidence = Vec::new();
    while let Some(pair) = unseen.first().copied() {
        let orbit: BTreeSet<_> = stabilizer.iter().map(|g| pair_image(g, pair)).collect();
        let anchor_index = pairs.binary_search(&pair).unwrap();
        for image in &orbit {
            assert!(unseen.remove(image));
            if *image != pair {
                let mut row = vec![0; pairs.len()];
                row[anchor_index] = 1;
                row[pairs.binary_search(image).unwrap()] = 6;
                incidence.extend(row);
            }
        }
        sizes.push(orbit.len());
    }
    let rank = Matrix::new::<7>(incidence.len() / pairs.len(), pairs.len(), incidence)
        .unwrap()
        .canonical_row_basis::<7>()
        .unwrap()
        .rows();
    assert_eq!(pairs.len() - rank, sizes.len());
    sizes.sort_unstable();
    assert_eq!(sizes[0], 1);
    assert!(sizes[1..].iter().all(|&size| size > 2));
    println!(
        "{{\"lines\":27,\"skew_pairs\":216,\"weyl_order\":51840,\"stabilizer_order\":240,\"orbit_sizes\":{sizes:?},\"incidence_rank_mod_7\":{rank}}}"
    );
}
