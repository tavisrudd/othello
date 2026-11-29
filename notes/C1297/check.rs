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

    pub fn run(path: &str, jobs: usize) {
        assert!(jobs > 0);
        let board = Board::new(29);
        // The three finite conic points have parameters 1, 6 and 7.
        let cells = vec![30, 179, 228];
        assert!(is_legal_position(&board, &cells));
        let (chosen, forbidden) = masks_of(&board, &cells);
        let five = Position {
            cells,
            chosen,
            forbidden,
        };
        assert_eq!(five.moves(&board).len(), 601);
        let six = five.play(&board, 79);
        let menu = six.moves(&board);
        assert_eq!(menu.len(), 480);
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
    verify::run(&path, jobs);
}
