// Independent proof consumer using the existing full-grid board and legal-move operation.
#[allow(dead_code)]
mod grid {
    include!("../2026-07-06-grid-cap-solver.rs");

    #[derive(Clone)]
    struct Position {
        cells: Vec<u16>,
        chosen: Mask,
        forbidden: Mask,
    }

    impl Position {
        fn play(&self, board: &Board, cell: u16) -> Self {
            let mut next = self.clone();
            assert!(add_move_if_legal(
                board,
                cell as usize,
                &mut next.cells,
                &mut next.chosen,
                &mut next.forbidden
            ));
            next
        }
        fn moves(&self, board: &Board) -> Vec<u16> {
            avail_cells(board, &self.chosen, &self.forbidden)
        }
        fn small(&self, board: &Board) -> bool {
            let mut pair = [0; 2];
            let mut count = 0;
            for w in 0..MAXW {
                let mut live = board.all[w] & !(self.chosen[w] | self.forbidden[w]);
                while live != 0 {
                    if count == 2 {
                        return false;
                    }
                    pair[count] = (64 * w + live.trailing_zeros() as usize) as u16;
                    count += 1;
                    live &= live - 1;
                }
            }
            count == 0 || (count == 2 && self.play(board, pair[0]).moves(board).contains(&pair[1]))
        }
        fn defects(&self, board: &Board) -> Vec<u16> {
            self.moves(board)
                .into_iter()
                .filter(|&x| {
                    let half = self.play(board, x);
                    !half
                        .moves(board)
                        .into_iter()
                        .any(|y| half.play(board, y).small(board))
                })
                .collect()
        }
    }

    struct Checker<'a> {
        board: &'a Board,
        stream: &'a [u8],
        deletion: bool,
        proved: std::collections::HashMap<Mask, Vec<u16>>,
    }
    impl Checker<'_> {
        fn visit(&mut self, position: &Position) -> Vec<u16> {
            if let Some(old) = self.proved.get(&position.chosen) {
                return old.clone();
            }
            let defects = position.defects(self.board);
            for &x in &defects {
                let first = self.stream[0] as usize;
                self.stream = &self.stream[1..];
                let index = if first < 128 {
                    first
                } else {
                    let high = self.stream[0] as usize;
                    assert!((1..=2).contains(&high));
                    self.stream = &self.stream[1..];
                    first - 128 + 128 * high
                };
                let half = position.play(self.board, x);
                let mut replies: Vec<_> = half
                    .moves(self.board)
                    .into_iter()
                    .map(|r| (half.play(self.board, r).moves(self.board).len(), r))
                    .collect();
                replies.sort_unstable();
                let target = half.play(self.board, replies[index].1);
                let next = self.visit(&target);
                if self.deletion {
                    assert!(proper_subset(&next, &defects));
                }
            }
            self.proved.insert(position.chosen, defects.clone());
            defects
        }
    }

    fn proper_subset(new: &[u16], old: &[u16]) -> bool {
        new.len() < old.len() && new.iter().all(|p| old.binary_search(p).is_ok())
    }

    pub fn verify(dir: &std::path::Path) {
        let board = Board::new(31);
        let cells: Vec<u16> = [0, 1, 2, 4, 8, 16]
            .iter()
            .map(|&x| {
                let y = if x == 0 {
                    0
                } else {
                    (1..31).find(|y| x * y % 31 == 1).unwrap()
                };
                31 * x + y
            })
            .collect();
        assert!(is_legal_position(&board, &cells));
        let (chosen, forbidden) = masks_of(&board, &cells);
        let root = Position {
            cells,
            chosen,
            forbidden,
        };
        let labels = root.moves(&board);
        assert_eq!(labels.len(), 320);
        let defects = root.defects(&board);
        assert_eq!(defects, labels);
        let mut covered = std::collections::BTreeSet::new();
        let mut response_orbits = 0;
        for line in std::fs::read_to_string(dir.join("rows")).unwrap().lines() {
            let row: Vec<i32> = line
                .split_whitespace()
                .map(|s| s.parse().unwrap())
                .collect();
            let [x, y, replies, rank, rx, ry, nodes]: [i32; 7] = row.try_into().unwrap();
            let cell = (31 * x + y) as u16;
            let orbit: std::collections::BTreeSet<_> = [1, 2, 4, 8, 16]
                .into_iter()
                .flat_map(|a| {
                    let b = (1..31).find(|b| a * b % 31 == 1).unwrap();
                    [
                        ((a * x % 31) * 31 + b * y % 31) as u16,
                        ((a * y % 31) * 31 + b * x % 31) as u16,
                    ]
                })
                .collect();
            assert_eq!(orbit.len(), 10);
            assert_eq!(orbit.first(), Some(&cell));
            for p in orbit {
                assert!(labels.binary_search(&p).is_ok() && covered.insert(p));
            }
            let half = root.play(&board, cell);
            assert_eq!(replies as usize, half.moves(&board).len());
            assert_eq!(rank as usize, defects.len());
            let raw = std::fs::read(dir.join(format!("{x}-{y}.proof"))).unwrap();
            let has_reply = rx >= 0;
            let start = if has_reply {
                assert!((0..31).contains(&rx) && (0..31).contains(&ry));
                response_orbits += 1;
                half.play(&board, (31 * rx + ry) as u16)
            } else {
                assert_eq!((rx, ry), (-1, -1));
                half
            };
            let mut checker = Checker {
                board: &board,
                stream: &raw,
                deletion: has_reply,
                proved: std::collections::HashMap::new(),
            };
            let next = checker.visit(&start);
            if has_reply {
                assert!(proper_subset(&next, &defects));
            }
            assert_eq!(checker.proved.len(), nodes as usize);
            assert!(checker.stream.is_empty());
        }
        assert_eq!(covered.len(), labels.len());
        println!("verified 32 opponent orbits, {response_orbits} with strict-deletion replies");
    }
}

fn main() {
    let directory = std::env::args().nth(1).expect("proof directory");
    grid::verify(std::path::Path::new(&directory));
}
