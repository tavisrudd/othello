//! Test field-independent reply rules for the projective cap game.

mod board;
mod rule;

use board::*;
use clap::{Parser, Subcommand};
use rand::{seq::SliceRandom, SeedableRng};
use rand_chacha::ChaCha8Rng;
use rayon::prelude::*;
use rule::*;
use rustc_hash::FxHashSet;
use serde_json::{json, Value};
use std::time::Instant;

#[derive(Parser)]
struct Cli {
    #[command(subcommand)]
    mode: Mode,
}

#[derive(clap::Args, Clone)]
struct Pick {
    /// Prime field order
    #[arg(short)]
    q: i64,
    /// Root menus have at least this many cells
    #[arg(long)]
    low: u32,
    /// and fewer than this many
    #[arg(long)]
    high: u32,
    #[arg(long, default_value_t = 200)]
    roots: usize,
    #[arg(long, default_value = "test")]
    seed: String,
    /// log2 of outcome table slots for each worker
    #[arg(long, default_value_t = 22)]
    log: u32,
}

#[derive(Subcommand)]
enum Mode {
    /// Reproduce the control numbers of C1837 and the Python draft
    Parents {
        #[arg(long)]
        rule: Vec<String>,
    },
    /// Play rules from random roots won by the replying player
    Test {
        #[command(flatten)]
        pick: Pick,
        #[arg(long)]
        rule: Vec<String>,
        #[arg(long, default_value_t = 5_000_000)]
        limit: usize,
    },
    /// Play rules from a projective frame, which is the whole empty game
    Frame {
        #[arg(short)]
        q: i64,
        #[arg(long)]
        rule: Vec<String>,
        #[arg(long, default_value_t = 50_000_000)]
        limit: usize,
    },
    /// Try every rule of at most `terms` terms on the whole empty game
    Sweep {
        #[arg(short)]
        q: i64,
        #[arg(long, default_value_t = 2)]
        terms: usize,
        #[arg(long, default_value_t = 1_000_000)]
        limit: usize,
        #[arg(long, default_value_t = 8)]
        show: usize,
    },
    /// Rank every rule of a given length on contested obligations
    Search {
        #[command(flatten)]
        pick: Pick,
        #[arg(long, default_value_t = 3)]
        terms: usize,
        /// Use the two C1836 parents instead of random roots
        #[arg(long)]
        parents: bool,
        /// Drop features that look two moves ahead
        #[arg(long)]
        plain: bool,
        #[arg(long, default_value_t = 12)]
        show: usize,
        /// Contested obligations kept from each root
        #[arg(long, default_value_t = 400)]
        keep: usize,
        /// Keep only obligations without a guarded winning reply
        #[arg(long)]
        hard: bool,
    },
}

fn start(q: i64, moves: &[Cell]) -> Board {
    let mut arc: Vec<Cell> = vec![];
    let mut cells: Vec<Cell> = (0..q).flat_map(|x| (0..q).map(move |y| (x, y))).collect();
    for &p in moves {
        assert!(cells.contains(&p));
        cells = legal_after(q, &arc, &cells, p);
        arc.push(p);
    }
    Board::new(q, arc, cells)
}

fn parents() -> Vec<Board> {
    [
        [0, 24, 58, 77, 98, 237, 333, 410],
        [0, 24, 58, 77, 237, 410, 423, 496],
    ]
    .iter()
    .map(|s| start(23, &s.map(|i| (i / 23, i % 23))))
    .collect()
}

/// Root number `i` of a stream, a P position with a menu in range.
fn root(pick: &Pick, i: usize, solver: &mut Solver) -> Option<(Board, State)> {
    let name = format!(
        "C1838/{}/{}/{}/{}/{}",
        pick.seed, pick.q, pick.low, pick.high, i
    );
    let mut seed = [0u8; 32];
    for (k, b) in name.bytes().enumerate() {
        seed[k % 32] = seed[k % 32].rotate_left(3).wrapping_mul(31) ^ b;
    }
    let mut rng = ChaCha8Rng::from_seed(seed);
    let q = pick.q;
    let top = (pick.high as usize * 2).min(MAX);
    for _ in 0..400 {
        let mut arc: Vec<Cell> = vec![];
        let mut cells: Vec<Cell> = (0..q).flat_map(|x| (0..q).map(move |y| (x, y))).collect();
        // Stop at a random size, so parents and children of both parities occur.
        let stop = *[top, top * 3 / 4, pick.high as usize]
            .choose(&mut rng)
            .unwrap();
        while cells.len() > stop {
            let new = *cells.choose(&mut rng).unwrap();
            cells = legal_after(q, &arc, &cells, new);
            arc.push(new);
        }
        if cells.len() < pick.low as usize {
            continue;
        }
        let b = Board::new(q, arc, cells);
        solver.reset();
        let mut s = b.root();
        match solver.loses(&b, &s) {
            Err(Full) => continue,
            Ok(true) => {}
            Ok(false) => {
                let wins: Vec<State> = bits(&s.menu)
                    .map(|x| b.play(&s, x))
                    .filter(|t| solver.loses(&b, t).unwrap_or(false))
                    .collect();
                match wins.choose(&mut rng) {
                    Some(t) => s = *t,
                    None => continue,
                }
            }
        }
        if (pick.low..pick.high).contains(&size(&s.menu)) {
            return Some((b, s));
        }
    }
    None
}

/// Challenges with both winning and losing replies at reachable P positions.
struct Count {
    states: usize,
    obligations: usize,
    contested: Vec<Vec<(Features, State, bool)>>,
    /// Contested obligations where no winning reply has `unguarded` zero.
    hard: usize,
}

fn survey(
    b: &Board,
    root: State,
    solver: &mut Solver,
    player: &mut Player,
    limit: usize,
) -> Option<Count> {
    let mut seen = FxHashSet::default();
    let mut todo = vec![root];
    let mut out = Count {
        states: 0,
        obligations: 0,
        contested: vec![],
        hard: 0,
    };
    while let Some(s) = todo.pop() {
        if !seen.insert(tag(&s)) {
            continue;
        }
        if seen.len() > limit {
            return None;
        }
        let p = solver.loses(b, &s).ok()?;
        for x in bits(&s.menu) {
            let t = b.play(&s, x);
            todo.push(t);
            if !p {
                continue;
            }
            let mut rs = vec![];
            for y in bits(&t.menu) {
                let r = b.play(&t, y);
                rs.push((r, solver.loses(b, &r).ok()?));
            }
            out.obligations += 1;
            if rs.iter().any(|r| r.1) && !rs.iter().all(|r| r.1) {
                let row: Vec<_> = rs
                    .iter()
                    .map(|&(r, w)| (player.features(b, &r), r, w))
                    .collect();
                out.hard += !row.iter().any(|r| r.2 && r.0[15] == 0) as usize;
                out.contested.push(row);
            }
        }
    }
    out.states = seen.len();
    Some(out)
}

/// True if some reply tied for first loses.
fn misses(rule: &Rule, row: &[(Features, State, bool)]) -> bool {
    let mut low = [i32::MAX; 4];
    let mut bad = true;
    for r in row {
        let mut key = [0; 4];
        for (k, &(i, s)) in key.iter_mut().zip(rule) {
            *k = s * r.0[i];
        }
        if key < low {
            low = key;
            bad = !r.2;
        } else if key == low {
            bad |= !r.2;
        }
    }
    bad
}

/// True if every winning reply shares all its features with a losing one, so
/// that no rule on these features can be sure to win here.
fn blind(row: &[(Features, State, bool)], width: usize) -> bool {
    row.iter()
        .filter(|r| r.2)
        .all(|r| row.iter().any(|o| !o.2 && o.0[..width] == r.0[..width]))
}

fn cells(b: &Board, s: &State) -> Value {
    let mut all: Vec<[i64; 2]> = b.arc.iter().map(|c| [c.0, c.1]).collect();
    all.extend(b.played(s).iter().map(|&i| [b.cells[i].0, b.cells[i].1]));
    json!(all)
}

/// Every rule of one to `terms` terms on the first `width` features.
fn every(terms: usize, width: usize) -> Vec<Rule> {
    let signed: Vec<(usize, i32)> = (0..width).flat_map(|i| [(i, 1), (i, -1)]).collect();
    let mut rules: Vec<Rule> = vec![vec![]];
    let mut all: Vec<Rule> = vec![];
    for _ in 0..terms {
        rules = rules
            .iter()
            .flat_map(|r| {
                signed
                    .iter()
                    .filter(|t| r.iter().all(|u| u.0 != t.0))
                    .map(|t| {
                        let mut r = r.clone();
                        r.push(*t);
                        r
                    })
                    .collect::<Vec<_>>()
            })
            .collect();
        all.extend(rules.iter().cloned());
    }
    all
}

fn main() {
    let clock = Instant::now();
    match Cli::parse().mode {
        Mode::Parents { rule } => {
            let mut solver = Solver::new(20);
            let (mut all, mut lost) = (FxHashSet::default(), FxHashSet::default());
            let mut rows = vec![];
            let mut play = vec![];
            for b in parents() {
                solver.reset();
                let mut player = Player::new(1 << 12);
                assert!(solver.loses(&b, &b.root()).unwrap());
                let mut todo = vec![b.root()];
                while let Some(s) = todo.pop() {
                    let mut name: Vec<Cell> = b.arc.clone();
                    name.extend(b.played(&s).iter().map(|&i| b.cells[i]));
                    name.sort();
                    if solver.loses(&b, &s).unwrap() {
                        lost.insert(name.clone());
                    }
                    all.insert(name);
                    todo.extend(bits(&s.menu).map(|x| b.play(&s, x)));
                    todo.sort_by_key(|s| tag(s));
                    todo.dedup();
                }
                let c = survey(&b, b.root(), &mut solver, &mut player, usize::MAX).unwrap();
                rows.push(json!([c.states, c.obligations, c.contested.len(), c.hard]));
                play.push(
                    rule.iter()
                        .map(|r| {
                            let r = parse(r);
                            let m = c.contested.iter().filter(|row| misses(&r, row)).count();
                            json!([
                                show(&r),
                                m,
                                matches!(player.run(&b, b.root(), &r, usize::MAX), Play::Won(_))
                            ])
                        })
                        .collect::<Vec<_>>(),
                );
            }
            println!(
                "{}",
                json!({"states": all.len(), "lost": lost.len(), "boards": rows, "rules": play})
            );
        }
        Mode::Test { pick, rule, limit } => {
            let rules: Vec<Rule> = rule.iter().map(|r| parse(r)).collect();
            let rows: Vec<_> = (0..pick.roots)
                .into_par_iter()
                .map_init(
                    || (Solver::new(pick.log), Player::new(1 << 16)),
                    |(solver, player), i| {
                        let (b, s) = root(&pick, i, solver)?;
                        player.cache.clear();
                        // Share of winning replies, averaged over first challenges.
                        let (mut share, mut worst) = (0.0, 1.0f64);
                        for x in bits(&s.menu) {
                            let t = b.play(&s, x);
                            let w = bits(&t.menu)
                                .filter(|&y| solver.loses(&b, &b.play(&t, y)).unwrap_or(false))
                                .count() as f64
                                / size(&t.menu) as f64;
                            share += w;
                            worst = worst.min(w);
                        }
                        let n = size(&s.menu);
                        if n > 0 {
                            share /= n as f64;
                        }
                        let got: Vec<Play> =
                            rules.iter().map(|r| player.run(&b, s, r, limit)).collect();
                        let bad: Vec<Value> = got
                            .iter()
                            .map(|g| match g {
                                Play::Lost(_, t) => cells(&b, t),
                                _ => Value::Null,
                            })
                            .collect();
                        Some((n, share, worst, got, cells(&b, &s), bad))
                    },
                )
                .collect();
            let ok: Vec<_> = rows.into_iter().flatten().collect();
            let distinct: FxHashSet<String> = ok.iter().map(|r| r.4.to_string()).collect();
            let k = ok.len() as f64;
            let table: Vec<Value> = rules
                .iter()
                .enumerate()
                .map(|(j, r)| {
                    let won = ok.iter().filter(|o| matches!(o.3[j], Play::Won(_))).count();
                    let cap = ok
                        .iter()
                        .filter(|o| matches!(o.3[j], Play::Capacity))
                        .count();
                    let visited = ok
                        .iter()
                        .filter_map(|o| {
                            if let Play::Won(n) = o.3[j] {
                                Some(n)
                            } else {
                                None
                            }
                        })
                        .max();
                    let first = ok.iter().find(|o| matches!(o.3[j], Play::Lost(..)));
                    json!({"rule": show(r), "won": won, "capacity": cap, "largest play": visited,
                        "first loss": first.map(|o| json!({"root": o.4, "stuck": o.5[j]}))})
                })
                .collect();
            println!(
                "{}",
                json!({"q": pick.q, "menu": [pick.low, pick.high], "seed": pick.seed, "roots": ok.len(),
                "distinct": distinct.len(),
                "mean menu": ok.iter().map(|r| r.0 as f64).sum::<f64>() / k.max(1.0),
                "winning reply share": ok.iter().map(|r| r.1).sum::<f64>() / k.max(1.0),
                "least share": ok.iter().map(|r| r.2).sum::<f64>() / k.max(1.0),
                "rules": table})
            );
        }
        Mode::Frame { q, rule, limit } => {
            let b = start(q, &[(0, 0), (1, 1)]);
            let out: Vec<Value> = rule
                .par_iter()
                .map(|r| {
                    let r = parse(r);
                    let mut player = Player::new(1 << 16);
                    let (how, n, at) = match player.run(&b, b.root(), &r, limit) {
                        Play::Won(n) => ("won", n, Value::Null),
                        Play::Lost(n, t) => ("lost", n, cells(&b, &t)),
                        Play::Capacity => ("capacity", limit, Value::Null),
                    };
                    json!({"rule": show(&r), "result": how, "positions": n, "stuck": at})
                })
                .collect();
            println!("{}", json!({"q": q, "menu": b.cells.len(), "rules": out}));
        }
        Mode::Sweep {
            q,
            terms,
            limit,
            show: top,
        } => {
            let b = start(q, &[(0, 0), (1, 1)]);
            let all = every(terms, NAMES.len());
            let got: Vec<Play> = all
                .par_iter()
                .map_init(
                    || Player::new(1 << 16),
                    |player, r| {
                        if player.cache.len() > 4_000_000 {
                            player.cache.clear();
                        }
                        player.run(&b, b.root(), r, limit)
                    },
                )
                .collect();
            let mut won: Vec<(usize, String)> = got
                .iter()
                .zip(&all)
                .filter_map(|(g, r)| {
                    if let Play::Won(n) = g {
                        Some((*n, show(r)))
                    } else {
                        None
                    }
                })
                .collect();
            won.sort();
            let cap = got.iter().filter(|g| matches!(g, Play::Capacity)).count();
            println!(
                "{}",
                json!({"q": q, "menu": b.cells.len(), "terms": terms, "rules": all.len(), "won": won.len(),
                "undecided": cap, "fewest positions": won.iter().take(top).collect::<Vec<_>>(),
                "single terms": won.iter().filter(|w| w.1.matches(',').count() < 1).collect::<Vec<_>>()})
            );
        }
        Mode::Search {
            pick,
            terms,
            parents: fixed,
            plain,
            show: top,
            keep,
            hard,
        } => {
            assert!(terms <= 4);
            let n = if fixed { 2 } else { pick.roots };
            let data: Vec<_> = (0..n)
                .into_par_iter()
                .map_init(
                    || (Solver::new(pick.log), Player::new(1 << 16)),
                    |(solver, player), i| {
                        player.cache.clear();
                        let (b, s) = if fixed {
                            let b = parents().swap_remove(i);
                            solver.reset();
                            let s = b.root();
                            (b, s)
                        } else {
                            root(&pick, i, solver)?
                        };
                        let mut c = survey(&b, s, solver, player, 20_000_000)?;
                        let mut rng = ChaCha8Rng::seed_from_u64(i as u64);
                        let total = c.contested.len();
                        if hard {
                            c.contested
                                .retain(|r| !r.iter().any(|r| r.2 && r.0[15] == 0));
                        }
                        c.contested.shuffle(&mut rng);
                        c.contested.truncate(keep);
                        Some((c, total))
                    },
                )
                .collect::<Vec<_>>()
                .into_iter()
                .flatten()
                .collect();
            let kept: Vec<_> = data.iter().flat_map(|d| &d.0.contested).collect();
            let width = if plain { 15 } else { 17 };
            let all = every(terms, width);
            let mut score: Vec<(usize, usize, usize)> = all
                .par_iter()
                .enumerate()
                .map(|(i, r)| (kept.iter().filter(|row| misses(r, row)).count(), r.len(), i))
                .collect();
            score.sort_unstable();
            println!(
                "{}",
                json!({"roots": data.len(),
                "states": data.iter().map(|d| d.0.states).sum::<usize>(),
                "obligations": data.iter().map(|d| d.0.obligations).sum::<usize>(),
                "contested": data.iter().map(|d| d.1).sum::<usize>(),
                "hard": data.iter().map(|d| d.0.hard).sum::<usize>(),
                "kept": kept.len(),
                "mean replies": kept.iter().map(|r| r.len()).sum::<usize>() as f64 / kept.len().max(1) as f64,
                "kept without a guarded winner": kept.iter().filter(|r| !r.iter().any(|r| r.2 && r.0[15] == 0)).count(),
                "indistinguishable": kept.iter().filter(|r| blind(r, width)).count(),
                "random replies miss": kept.iter().map(|r| r.iter().filter(|r| !r.2).count() as f64 / r.len() as f64).sum::<f64>(), "rules": all.len(),
                "perfect": score.iter().filter(|s| s.0 == 0).count(),
                "best": score.iter().take(top).map(|s| json!([show(&all[s.2]), s.0])).collect::<Vec<_>>()})
            );
        }
    }
    eprintln!("{:.1}s", clock.elapsed().as_secs_f64());
}
