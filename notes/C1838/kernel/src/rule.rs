//! Projectively invariant features of a reply, and lexicographic rules on them.

use crate::board::*;
use rustc_hash::{FxHashMap, FxHashSet};

pub const NAMES: [&str; 17] = [
    "cells",
    "cells odd",
    "pairs",
    "pairs odd",
    "triples",
    "triples odd",
    "isolated",
    "isolated any",
    "degree max",
    "degree min",
    "odd degrees",
    "even degrees",
    "conflicts",
    "overload",
    "longest line",
    "unguarded",
    "unguarded any",
];
pub type Features = [i32; 17];
/// Feature index and sign. The smallest signed value is preferred.
pub type Rule = Vec<(usize, i32)>;

pub fn parse(text: &str) -> Rule {
    text.split(',')
        .map(|t| {
            let (name, sign) = t
                .trim()
                .strip_prefix('-')
                .map_or((t.trim(), 1), |r| (r, -1));
            (
                NAMES
                    .iter()
                    .position(|n| *n == name)
                    .unwrap_or_else(|| panic!("unknown feature {name}")),
                sign,
            )
        })
        .collect()
}
pub fn show(rule: &Rule) -> String {
    rule.iter()
        .map(|&(i, s)| format!("{}{}", if s < 0 { "-" } else { "" }, NAMES[i]))
        .collect::<Vec<_>>()
        .join(",")
}

/// Features of the position `s` that a reply leaves to the opponent.
/// `next` is scratch space for the menu after each further move.
pub fn features(b: &Board, s: &State, next: &mut [Set; MAX]) -> Features {
    let m = &s.menu;
    let n = size(m) as i32;
    let (mut edges, mut odd, mut isolated) = (0, 0, 0);
    let (mut most, mut least) = (0, i32::MAX);
    for x in bits(m) {
        next[x] = b.after(s, x);
        let d = size(&next[x]) as i32;
        edges += d;
        odd += d & 1;
        isolated += (d == 0) as i32;
        most = most.max(d);
        least = least.min(d);
    }
    if n == 0 {
        least = 0;
    }
    edges /= 2;
    let (mut triples, mut overload, mut longest, mut unguarded) = (0i64, 0, 0, 0);
    for x in bits(m) {
        let mut open = true;
        for y in bits(&next[x]) {
            let line = b.on(x, y);
            let rest = minus(&and(&next[x], &next[y]), line);
            let left = size(&rest);
            triples += left as i64;
            open &= left != 0;
            if x < y {
                // Count each empty line once, from its first two legal cells.
                let on = and(line, m);
                let mut first = bits(&on);
                if first.next() == Some(x) && first.next() == Some(y) {
                    let k = size(&on) as i32;
                    overload += (k - 2).max(0);
                    longest = longest.max(k);
                }
            }
        }
        unguarded += open as i32;
    }
    let triples = (triples / 6) as i32;
    [
        n,
        n & 1,
        edges,
        edges & 1,
        triples,
        triples & 1,
        isolated,
        (isolated > 0) as i32,
        most,
        least,
        odd,
        n - odd,
        n * (n - 1) / 2 - edges,
        overload,
        longest,
        unguarded,
        (unguarded > 0) as i32,
    ]
}

/// Keep the first-ranked replies, with ties. Swaps survivors to the front.
pub fn first(rule: &Rule, replies: &mut [(Features, State)]) -> usize {
    let mut n = replies.len();
    for &(f, sign) in rule {
        let low = replies[..n].iter().map(|r| sign * r.0[f]).min().unwrap();
        let mut k = 0;
        for i in 0..n {
            if sign * replies[i].0[f] == low {
                replies.swap(i, k);
                k += 1;
            }
        }
        n = k;
    }
    n
}

pub struct Player {
    pub cache: FxHashMap<u128, Features>,
    next: Box<[Set; MAX]>,
    seen: FxHashSet<u128>,
    todo: Vec<State>,
    replies: Vec<(Features, State)>,
}

pub enum Play {
    Won(usize),
    /// Challenge position with no reply, reached after this many positions.
    Lost(usize, State),
    Capacity,
}

impl Player {
    pub fn new(cap: usize) -> Self {
        Player {
            cache: FxHashMap::with_capacity_and_hasher(cap, Default::default()),
            next: Box::new([EMPTY; MAX]),
            seen: FxHashSet::with_capacity_and_hasher(cap, Default::default()),
            todo: Vec::with_capacity(cap),
            replies: Vec::with_capacity(MAX),
        }
    }
    pub fn features(&mut self, b: &Board, s: &State) -> Features {
        if let Some(f) = self.cache.get(&tag(s)) {
            return *f;
        }
        let f = features(b, s, &mut self.next);
        self.cache.insert(tag(s), f);
        f
    }
    /// Play every challenge and every tied reply, depth first.
    pub fn run(&mut self, b: &Board, root: State, rule: &Rule, limit: usize) -> Play {
        self.seen.clear();
        self.todo.clear();
        self.todo.push(root);
        while let Some(s) = self.todo.pop() {
            if !self.seen.insert(tag(&s)) {
                continue;
            }
            if self.seen.len() > limit {
                return Play::Capacity;
            }
            for x in bits(&s.menu) {
                let t = b.play(&s, x);
                if none(&t.menu) {
                    return Play::Lost(self.seen.len(), t);
                }
                let mut replies = std::mem::take(&mut self.replies);
                replies.clear();
                for y in bits(&t.menu) {
                    let r = b.play(&t, y);
                    replies.push((self.features(b, &r), r));
                }
                let n = first(rule, &mut replies);
                self.todo.extend(replies[..n].iter().map(|r| r.1));
                self.replies = replies;
            }
        }
        Play::Won(self.seen.len())
    }
}
