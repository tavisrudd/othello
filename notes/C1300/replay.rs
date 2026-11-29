// Reconstruct legal moves with the full-grid board, then test the deadline.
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
    }

    include!("../C80/mixed_check.rs");

    #[derive(Clone, Copy)]
    struct Set<const N: usize>([u64; N]);

    impl<const N: usize> Set<N> {
        fn empty() -> Self {
            Self([0; N])
        }
        fn add(&mut self, i: usize) {
            self.0[i / 64] |= 1 << (i % 64);
        }
        fn is_empty(self) -> bool {
            self.0.iter().all(|&x| x == 0)
        }
        fn degree(self) -> usize {
            self.0.iter().map(|x| x.count_ones() as usize).sum()
        }
        fn iter(self) -> impl Iterator<Item = usize> {
            self.0.into_iter().enumerate().flat_map(|(i, mut x)| {
                std::iter::from_fn(move || {
                    if x == 0 {
                        return None;
                    }
                    let index = x.trailing_zeros() as usize;
                    x &= x - 1;
                    Some(64 * i + index)
                })
            })
        }
        fn after(self, other: Self, chord: Self) -> Self {
            Self(std::array::from_fn(|i| {
                self.0[i] & other.0[i] & !chord.0[i]
            }))
        }
    }

    struct Local<const N: usize> {
        joins: Vec<usize>,
        lines: Vec<Set<N>>,
        count: usize,
    }

    impl<const N: usize> Local<N> {
        fn build(
            board: &Board,
            index: &LineIndex,
            pos: &Position,
            cells: &[u16],
        ) -> (Self, Vec<Set<N>>, Set<N>) {
            let count = cells.len();
            assert!(count <= 64 * N);
            let mut lines = vec![Set::empty(); index.count];
            let mut joins = Vec::with_capacity(count * count);
            let mut edges = vec![Set::empty(); count];
            let mut live = Set::empty();
            for (i, &p) in cells.iter().enumerate() {
                live.add(i);
                for &l in &index.through[p as usize] {
                    lines[l].add(i);
                }
                let child = pos.play(board, p);
                for (j, &r) in cells.iter().enumerate() {
                    if r != p && !bit_is_set(&child.forbidden, r as usize) {
                        edges[i].add(j);
                    }
                    joins.push(index.join[p as usize * board.n + r as usize]);
                }
            }
            (
                Self {
                    joins,
                    lines,
                    count,
                },
                edges,
                live,
            )
        }

        fn pair(&self, edges: &[Set<N>], a: usize, b: usize) -> Set<N> {
            edges[a].after(edges[b], self.lines[self.joins[a * self.count + b]])
        }

        // True if the designated winner's opponent can prevent the claimed
        // win. A terminal or an expired deadline is evaluated before recursion.
        fn escape(
            &self,
            edges: &[Set<N>],
            live: Set<N>,
            left: usize,
            opponent: bool,
            work: &mut [Vec<Set<N>>],
        ) -> bool {
            if live.is_empty() {
                return !opponent;
            }
            if left == 0 {
                return true;
            }
            if left == 2 && opponent {
                return live
                    .iter()
                    .any(|a| edges[a].iter().all(|b| !self.pair(edges, a, b).is_empty()));
            }
            let mut moves = [0u32; 512];
            let mut count = 0;
            for a in live.iter() {
                let n = edges[a].degree();
                if n == 0 {
                    return opponent;
                }
                if left > 1 && n > 1 {
                    moves[count] =
                        ((if opponent && left > 4 { 512 - n } else { n }) * 512 + a) as u32;
                    count += 1;
                }
            }
            if left == 1 {
                return true;
            }
            moves[..count].sort_unstable();
            let (child, rest) = work.split_first_mut().unwrap();
            for &order in &moves[..count] {
                let a = (order % 512) as usize;
                let next = edges[a];
                let mut reply_can_end = false;
                for b in next.iter() {
                    child[b] = self.pair(edges, a, b);
                    if child[b].is_empty() {
                        reply_can_end = true;
                        break;
                    }
                }
                if !reply_can_end && self.escape(child, next, left - 1, !opponent, rest) == opponent
                {
                    return opponent;
                }
            }
            !opponent
        }
    }

    fn check<const N: usize>(
        board: &Board,
        index: &LineIndex,
        pos: &Position,
        menu: &[u16],
        limit: usize,
        choices: Option<&[u16]>,
    ) {
        let (local, edges, live) = Local::<N>::build(board, index, pos, menu);
        let size = pos.cells.len() + 2;
        let left = limit - size;
        let mut work = vec![vec![Set::empty(); menu.len()]; left + 1];
        if let Some(choices) = choices {
            assert_eq!(choices.len(), menu.len());
            for (a, &cell) in choices.iter().enumerate() {
                let b = menu
                    .binary_search(&cell)
                    .expect("response absent at parent");
                assert!(edges[a].iter().any(|j| j == b), "illegal response");
                let next = local.pair(&edges, a, b);
                let mut after = vec![Set::empty(); menu.len()];
                for k in next.iter() {
                    let ak = local.pair(&edges, a, k);
                    after[k] = next.after(ak, local.lines[local.joins[b * menu.len() + k]]);
                }
                assert!(
                    !local.escape(&after, next, left - 2, true, &mut work),
                    "missed upper deadline"
                );
            }
        } else {
            assert!(left % 2 == 1);
            assert!(
                local.escape(&edges, live, left, false, &mut work),
                "failed delay"
            );
        }
    }

    pub fn replay() {
        let args: Vec<_> = std::env::args().skip(1).collect();
        let q = args[0].parse().unwrap();
        let limit = args[1].parse().unwrap();
        let board = Board::new(q);
        let index = LineIndex::new(&board);
        for row in std::io::stdin().lock().lines() {
            let row = row.unwrap();
            let (base, last) = row
                .split_once('|')
                .map_or((row.as_str(), None), |(a, b)| (a, Some(b)));
            let parse = |s: &str| {
                s.split_whitespace()
                    .map(|n| n.parse::<u16>().unwrap())
                    .collect::<Vec<_>>()
            };
            let cells = parse(base);
            assert!(is_legal_position(&board, &cells));
            let (chosen, forbidden) = masks_of(&board, &cells);
            let pos = Position {
                cells,
                chosen,
                forbidden,
            };
            let menu = pos.moves(&board);
            let choices = last.map(parse);
            let choices = choices.as_deref();
            if menu.len() <= 256 {
                check::<4>(&board, &index, &pos, &menu, limit, choices);
            } else if menu.len() <= 384 {
                check::<6>(&board, &index, &pos, &menu, limit, choices);
            } else {
                check::<8>(&board, &index, &pos, &menu, limit, choices);
            }
        }
    }
}

fn main() {
    grid::replay();
}
