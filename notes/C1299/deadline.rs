// Compute the winner's shortest forced finish on a specified unrestricted tail.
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

    impl Residual {
        fn force_by(
            &self,
            edges: &[u128; 128],
            live: u128,
            left: usize,
            winners_turn: bool,
            stack: &mut [[u128; 128]],
        ) -> bool {
            if live == 0 {
                return !winners_turn;
            }
            if left == 0 {
                return false;
            }
            if winners_turn && members(live).any(|i| edges[i] == 0) {
                return true;
            }
            if !winners_turn && members(live).any(|i| edges[i] == 0) {
                return false;
            }
            if left == 1 {
                return false;
            }
            let mut order = [0_u16; 128];
            let mut n = 0;
            for i in members(live) {
                order[n] = (edges[i].count_ones() as u16) * 128 + i as u16;
                n += 1;
            }
            order[..n].sort_unstable();
            let (child, rest) = stack.split_first_mut().unwrap();
            for entry in &order[..n] {
                let p = (*entry % 128) as usize;
                let next = edges[p];
                for j in members(next) {
                    child[j] = edges[j] & next & !self.chords[p * self.size + j];
                }
                if self.force_by(child, next, left - 1, !winners_turn, rest) == winners_turn {
                    return winners_turn;
                }
            }
            !winners_turn
        }
    }

    pub fn run(q: usize, bound: Option<usize>) {
        let board = Board::new(q);
        let lines = LineIndex::new(&board);
        let mut stack = vec![[0; 128]; q + 2];
        for row in std::io::stdin().lock().lines() {
            let row = row.unwrap();
            let cells: Vec<u16> = row.split_whitespace().map(|s| s.parse().unwrap()).collect();
            assert!(is_legal_position(&board, &cells));
            let selected = cells.len() + 2;
            let (chosen, forbidden) = masks_of(&board, &cells);
            let pos = Position {
                cells,
                chosen,
                forbidden,
            };
            let tail = Residual::from_grid(&board, &lines, &pos);
            let live = if tail.size == 0 {
                0
            } else {
                u128::MAX >> (128 - tail.size)
            };
            if let Some(limit) = bound {
                let by_limit = selected <= limit
                    && tail.force_by(&tail.neighbors, live, limit - selected, false, &mut stack);
                println!("{}", u8::from(by_limit));
                continue;
            }
            let wins = !tail.losing(&mut stack);
            let distance = ((wins as usize)..=q + 2 - selected)
                .step_by(2)
                .find(|&d| tail.force_by(&tail.neighbors, live, d, wins, &mut stack))
                .expect("finite board must admit a deadline for its winner");
            println!(
                "{} {} {}",
                if wins { "N" } else { "P" },
                tail.size,
                selected + distance
            );
        }
    }
}
fn main() {
    let mut args = std::env::args().skip(1);
    let q = args.next().expect("field order").parse().unwrap();
    let bound = args.next().map(|s| s.parse().expect("finish size"));
    grid::run(q, bound)
}
