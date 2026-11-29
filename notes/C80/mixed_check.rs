// Work from the full-grid board's lines. Each eleven-point continuation has
// a small enough legal menu to index its points with a single integer mask.
struct LineIndex {
    through: Vec<Vec<usize>>,
    join: Vec<usize>,
    count: usize,
}

impl LineIndex {
    fn new(board: &Board) -> Self {
        let mut result = Self {
            through: vec![Vec::new(); board.n],
            join: vec![0; board.n * board.n],
            count: 0,
        };
        let mut add = |a, b| {
            let line: &Mask = &board.line_mask[a * board.n + b];
            let cells: Vec<_> = (0..board.n).filter(|&i| bit_is_set(line, i)).collect();
            assert_eq!(cells.len(), board.q);
            for &p in &cells {
                result.through[p].push(result.count);
                for &r in &cells {
                    result.join[p * board.n + r] = result.count;
                }
            }
            result.count += 1;
        };
        for i in 0..board.q {
            add(i * board.q, i * board.q + 1);
            for j in 0..board.q {
                add(i, board.q + j);
            }
        }
        assert!(result
            .through
            .iter()
            .all(|lines| lines.len() == board.q + 1));
        result
    }
}

struct Residual {
    neighbors: [u128; 128],
    chords: Vec<u128>,
    size: usize,
}

fn members(mut set: u128) -> impl Iterator<Item = usize> {
    std::iter::from_fn(move || {
        if set == 0 {
            return None;
        }
        let i = set.trailing_zeros() as usize;
        set &= set - 1;
        Some(i)
    })
}

impl Residual {
    fn from_grid(board: &Board, lines: &LineIndex, position: &Position) -> Self {
        let cells = position.moves(board);
        let size = cells.len();
        assert!(size <= 128, "continuation exceeds local mask width");
        let mut masks = vec![0u128; lines.count];
        for (i, &p) in cells.iter().enumerate() {
            for &line in &lines.through[p as usize] {
                masks[line] |= 1u128 << i;
            }
        }
        let mut chords = vec![0u128; size * size];
        let mut neighbors = [0u128; 128];
        for (i, &p) in cells.iter().enumerate() {
            let after = position.play(board, p);
            for (j, &r) in cells.iter().enumerate() {
                if r != p && !bit_is_set(&after.forbidden, r as usize) {
                    neighbors[i] |= 1u128 << j;
                }
                let line = lines.join[p as usize * board.n + r as usize];
                chords[i * size + j] = masks[line];
            }
        }
        Self {
            neighbors,
            chords,
            size,
        }
    }

    fn wins(&self, edges: &[u128; 128], live: u128, stack: &mut [[u128; 128]]) -> bool {
        let mut moves = [0u16; 128];
        let mut count = 0;
        for p in members(live) {
            let next = edges[p];
            if next == 0 {
                return true;
            }
            moves[count] = next.count_ones() as u16 * 128 + p as u16;
            count += 1;
        }
        moves[..count].sort_unstable();
        for &entry in &moves[..count] {
            let p = (entry % 128) as usize;
            let next = edges[p];
            let (child, rest) = stack.split_first_mut().unwrap();
            let chord = &self.chords[p * self.size..];
            let can_finish = members(next).any(|r| {
                child[r] = edges[r] & next & !chord[r];
                child[r] == 0
            });
            if !can_finish && !self.wins(child, next, rest) {
                return true;
            }
        }
        false
    }

    fn losing(&self, stack: &mut [[u128; 128]]) -> bool {
        let live = if self.size == 0 {
            0
        } else {
            u128::MAX >> (128 - self.size)
        };
        !self.wins(&self.neighbors, live, stack)
    }
}

pub fn verify_compact(args: &[String]) {
    assert_eq!(args.len(), 6);
    let board = Board::new(31);
    let cells: Vec<u16> = args[..5].iter().map(|s| s.parse().unwrap()).collect();
    assert!(is_legal_position(&board, &cells));
    let (chosen, forbidden) = masks_of(&board, &cells);
    let seven = Position {
        cells,
        chosen,
        forbidden,
    };
    let lines = LineIndex::new(&board);
    let mut stack = vec![[0; 128]; board.q];
    for row in std::fs::read_to_string(&args[5]).unwrap().lines() {
        let fields: Vec<_> = row.splitn(4, ' ').collect();
        let [a, b, count, path] = fields.as_slice() else {
            panic!("invalid strategy row")
        };
        let eight = seven.play(&board, a.parse().unwrap());
        assert_eq!(eight.moves(&board).len(), count.parse::<usize>().unwrap());
        let nine = eight.play(&board, b.parse().unwrap());
        let menu = nine.moves(&board);
        let raw = std::fs::read(path).unwrap();
        assert_eq!(2 * menu.len(), raw.len());
        for (x, word) in menu.into_iter().zip(raw.chunks_exact(2)) {
            let r = u16::from_le_bytes([word[0], word[1]]);
            let eleven = nine.play(&board, x).play(&board, r);
            let residual = Residual::from_grid(&board, &lines, &eleven);
            assert!(
                residual.losing(&mut stack),
                "winning continuation at {a} {b} {x} {r}"
            );
        }
    }
}
