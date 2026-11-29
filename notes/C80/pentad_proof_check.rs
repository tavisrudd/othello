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

    pub fn verify_asymmetric(args: &[String]) {
        let [chart, x, y, cx, cy, legal, nodes, path] = args else {
            panic!("expected chart, reply, counter, legal count, position count and stream");
        };
        assert!(chart == "P0" || chart == "E");
        let coord = |s: &str| {
            let v = s.parse::<u16>().unwrap();
            assert!(v < 31);
            v
        };
        let (x, y) = (coord(x), coord(y));
        let cell = 31 * x + y;
        let board = Board::new(31);
        let roots: [u16; 5] = [1, 2, 4, 8, 16];
        let inv = |t| (1..31).find(|u| t * u % 31 == 1).unwrap();
        let cells: Vec<_> = roots
            .iter()
            .map(|&t| {
                if chart == "P0" {
                    31 * t + inv(t)
                } else {
                    31 * (t * t % 31) + t
                }
            })
            .collect();
        assert!(is_legal_position(&board, &cells));
        let (chosen, forbidden) = masks_of(&board, &cells);
        let seven = Position {
            cells,
            chosen,
            forbidden,
        };
        let options = seven.moves(&board);
        assert_eq!(options.len(), if chart == "P0" { 456 } else { 451 });
        let orbit: std::collections::BTreeSet<_> = roots
            .iter()
            .map(|&a| {
                if chart == "P0" {
                    31 * (x * a % 31) + y * inv(a) % 31
                } else {
                    31 * (x * a * a % 31) + y * a % 31
                }
            })
            .collect();
        assert_eq!(orbit.first(), Some(&cell));
        assert_eq!(orbit.len(), if cell == 0 { 1 } else { 5 });
        assert!(orbit.iter().all(|p| options.binary_search(p).is_ok()));
        verify_winning_counter(
            &board,
            &seven,
            cell,
            (coord(cx), coord(cy)),
            legal,
            nodes,
            path,
        );
    }

    fn verify_winning_counter(
        board: &Board,
        seven: &Position,
        cell: u16,
        counter: (u16, u16),
        legal: &str,
        nodes: &str,
        path: &str,
    ) {
        let eight = seven.play(board, cell);
        assert_eq!(eight.moves(board).len(), legal.parse::<usize>().unwrap());
        let nine = eight.play(board, 31 * counter.0 + counter.1);
        let proof = std::fs::read(path).unwrap();
        let mut checker = Checker {
            board,
            stream: &proof,
            deletion: false,
            proved: std::collections::HashMap::new(),
        };
        checker.visit(&nine);
        assert_eq!(checker.proved.len(), nodes.parse::<usize>().unwrap());
        assert!(checker.stream.is_empty());
    }

    pub fn verify_seven(args: &[String], menu_only: bool, affine_cells: bool) {
        assert_eq!(args.len(), if menu_only { 5 } else { 12 });
        let board = Board::new(31);
        let cells = args[..5]
            .iter()
            .map(|s| {
                let t: u16 = s.parse().unwrap();
                if affine_cells {
                    assert!(t < 31 * 31);
                    return t;
                }
                assert!((1..31).contains(&t));
                31 * t + (1..31).find(|u| t * u % 31 == 1).unwrap()
            })
            .collect::<Vec<_>>();
        assert!(is_legal_position(&board, &cells));
        let (chosen, forbidden) = masks_of(&board, &cells);
        let seven = Position {
            cells,
            chosen,
            forbidden,
        };
        if menu_only {
            for id in seven.moves(&board) {
                print!("{id} ");
            }
            println!();
            return;
        }
        let xy: Vec<u16> = args[5..9].iter().map(|s| s.parse().unwrap()).collect();
        assert!(xy.iter().all(|&v| v < 31));
        verify_winning_counter(
            &board,
            &seven,
            31 * xy[0] + xy[1],
            (xy[2], xy[3]),
            &args[9],
            &args[10],
            &args[11],
        );
    }

    include!("mixed_check.rs");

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
    if directory == "--compact-batch" {
        grid::verify_compact(&std::env::args().skip(2).collect::<Vec<_>>());
    } else if directory == "--asymmetric" {
        grid::verify_asymmetric(&std::env::args().skip(2).collect::<Vec<_>>());
    } else if ["--conic", "--conic-menu", "--mixed", "--mixed-menu"].contains(&directory.as_str()) {
        grid::verify_seven(
            &std::env::args().skip(2).collect::<Vec<_>>(),
            directory.ends_with("-menu"),
            directory.starts_with("--mixed"),
        );
    } else {
        grid::verify(std::path::Path::new(&directory));
    }
}
