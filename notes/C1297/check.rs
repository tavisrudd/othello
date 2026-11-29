// Full-grid replay against the stored choices. Two selected points are at infinity.
#[allow(dead_code)]
mod verify {
    include!("../2026-07-06-grid-cap-solver.rs");

    #[derive(Clone)]
    struct Position {
        cells: Vec<u16>,
        chosen: Mask,
        forbidden: Mask,
    }

    impl Position {
        fn play(&self, board: &Board, p: u16) -> Self {
            let mut after = self.clone();
            assert!(add_move_if_legal(
                board,
                p as usize,
                &mut after.cells,
                &mut after.chosen,
                &mut after.forbidden
            ));
            after
        }
        fn moves(&self, board: &Board) -> Vec<u16> {
            avail_cells(board, &self.chosen, &self.forbidden)
        }
    }

    include!("../C80/mixed_check.rs");

    pub fn run(path: &str, jobs: usize, seed: [u16; 4]) {
        assert!(jobs > 0);
        let board = Board::new(29);
        let cells = seed[..3].to_vec();
        assert!(is_legal_position(&board, &cells));
        let (chosen, forbidden) = masks_of(&board, &cells);
        let five = Position {
            cells,
            chosen,
            forbidden,
        };
        assert_eq!(five.moves(&board).len(), 601);
        let six = five.play(&board, seed[3]);
        let menu = six.moves(&board);
        if seed == [30, 179, 228, 79] {
            assert_eq!(menu.len(), 480);
        }
        let bytes = std::fs::read(path).unwrap();
        assert_eq!(bytes.len() % 2, 0);
        let mut words = bytes
            .chunks_exact(2)
            .map(|w| u16::from_le_bytes([w[0], w[1]]));
        let lines = LineIndex::new(&board);
        let mut rows = Vec::new();
        for a in menu {
            assert_eq!(words.next(), Some(a));
            let b = words.next().unwrap();
            let eight = six.play(&board, a).play(&board, b);
            let choices: Vec<_> = eight
                .moves(&board)
                .into_iter()
                .map(|c| {
                    assert_eq!(words.next(), Some(c));
                    (c, words.next().unwrap())
                })
                .collect();
            rows.push((a, b, eight, choices));
        }
        assert!(words.next().is_none());

        let (total, largest) = std::thread::scope(|scope| {
            let mut workers = Vec::new();
            for chunk in rows.chunks(rows.len().div_ceil(jobs)) {
                let (board, lines) = (&board, &lines);
                workers.push(scope.spawn(move || {
                    let mut stack = vec![[0; 128]; board.q];
                    let (mut count, mut largest) = (0, 0);
                    for (a, b, eight, choices) in chunk {
                        for &(c, d) in choices {
                            let ten = eight.play(board, c).play(board, d);
                            let residual = Residual::from_grid(board, lines, &ten);
                            assert!(
                                residual.losing(&mut stack),
                                "winning tenth position at {a} {b} {c} {d}"
                            );
                            count += 1;
                            largest = largest.max(residual.size);
                        }
                    }
                    (count, largest)
                }));
            }
            workers
                .into_iter()
                .map(|w| w.join().unwrap())
                .fold((0, 0), |(total, largest), (n, m)| {
                    (total + n, largest.max(m))
                })
        });
        println!("{} {total} {largest}", rows.len());
    }
}

fn main() {
    let mut args = std::env::args().skip(1);
    let path = args.next().expect("expanded strategy file");
    let jobs = args.next().expect("number of workers").parse().unwrap();
    let cells: Vec<u16> = args
        .map(|s| s.parse().expect("affine cell index"))
        .collect();
    let seed = if cells.is_empty() {
        [30, 179, 228, 79]
    } else {
        cells.try_into().expect("four finite cells of the six-arc")
    };
    verify::run(&path, jobs, seed);
}
