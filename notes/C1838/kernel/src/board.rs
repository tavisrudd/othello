//! Residual projective cap games on a menu of at most 256 affine cells.
//! Both axis points at infinity are already selected.

pub type Set = [u64; 4];
pub const MAX: usize = 256;
pub const EMPTY: Set = [0; 4];

#[inline(always)]
pub fn and(a: &Set, b: &Set) -> Set {
    [a[0] & b[0], a[1] & b[1], a[2] & b[2], a[3] & b[3]]
}
#[inline(always)]
pub fn minus(a: &Set, b: &Set) -> Set {
    [a[0] & !b[0], a[1] & !b[1], a[2] & !b[2], a[3] & !b[3]]
}
#[inline(always)]
pub fn none(a: &Set) -> bool {
    a[0] | a[1] | a[2] | a[3] == 0
}
#[inline(always)]
pub fn size(a: &Set) -> u32 {
    a[0].count_ones() + a[1].count_ones() + a[2].count_ones() + a[3].count_ones()
}
pub fn put(a: &mut Set, i: usize) {
    a[i >> 6] |= 1 << (i & 63);
}

pub struct Bits(pub Set, pub usize);
impl Iterator for Bits {
    type Item = usize;
    #[inline(always)]
    fn next(&mut self) -> Option<usize> {
        while self.1 < 4 {
            let w = self.0[self.1];
            if w != 0 {
                self.0[self.1] = w & (w - 1);
                return Some(self.1 * 64 + w.trailing_zeros() as usize);
            }
            self.1 += 1;
        }
        None
    }
}
#[inline(always)]
pub fn bits(a: &Set) -> Bits {
    Bits(*a, 0)
}

pub type Cell = (i64, i64);

pub fn collinear(q: i64, a: Cell, b: Cell, c: Cell) -> bool {
    ((b.0 - a.0) * (c.1 - a.1) - (b.1 - a.1) * (c.0 - a.0)) % q == 0
}

/// Cells still legal when `new` joins `arc`, from a list legal for `arc`.
pub fn legal_after(q: i64, arc: &[Cell], cells: &[Cell], new: Cell) -> Vec<Cell> {
    cells
        .iter()
        .copied()
        .filter(|c| c.0 != new.0 && c.1 != new.1 && !arc.iter().any(|&p| collinear(q, p, new, *c)))
        .collect()
}

/// `key` packs the sorted played cells, one byte each, offset by their count.
#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub struct State {
    pub key: u128,
    pub len: u32,
    pub menu: Set,
}

pub struct Board {
    pub arc: Vec<Cell>,
    pub cells: Vec<Cell>,
    pub full: Set,
    pair: Vec<Set>,
    line: Vec<Set>,
}

impl Board {
    pub fn new(q: i64, arc: Vec<Cell>, cells: Vec<Cell>) -> Self {
        let m = cells.len();
        assert!(m <= MAX);
        let mut full = EMPTY;
        (0..m).for_each(|i| put(&mut full, i));
        let mut pair = vec![EMPTY; m];
        let mut line = vec![EMPTY; m * MAX];
        for i in 0..m {
            let kept = legal_after(q, &arc, &cells, cells[i]);
            for (j, c) in cells.iter().enumerate() {
                if kept.contains(c) {
                    put(&mut pair[i], j);
                }
                if i != j {
                    for k in 0..m {
                        if collinear(q, cells[i], cells[j], cells[k]) {
                            put(&mut line[i * MAX + j], k);
                        }
                    }
                }
            }
        }
        Board {
            arc,
            cells,
            full,
            pair,
            line,
        }
    }
    pub fn root(&self) -> State {
        State {
            key: 0,
            len: 0,
            menu: self.full,
        }
    }
    #[inline(always)]
    pub fn on(&self, i: usize, j: usize) -> &Set {
        &self.line[i * MAX + j]
    }
    /// The menu after x is played. The arc never exceeds 16 further cells.
    #[inline(always)]
    pub fn after(&self, s: &State, x: usize) -> Set {
        let mut m = and(&s.menu, &self.pair[x]);
        let mut k = s.key;
        for _ in 0..s.len {
            m = minus(&m, self.on((k & 255) as usize, x));
            k >>= 8;
        }
        m
    }
    #[inline(always)]
    pub fn play(&self, s: &State, x: usize) -> State {
        assert!(s.len < 15, "more than 15 moves from the root");
        let menu = self.after(s, x);
        // Insert x into ascending byte order.
        let mut at = 0;
        while at < s.len && ((s.key >> (8 * at)) & 255) < x as u128 {
            at += 1;
        }
        let low = (1u128 << (8 * at)) - 1;
        let key = (s.key & low) | ((x as u128) << (8 * at)) | ((s.key & !low) << 8);
        State {
            key,
            len: s.len + 1,
            menu,
        }
    }
    pub fn played(&self, s: &State) -> Vec<usize> {
        (0..s.len)
            .map(|i| ((s.key >> (8 * i)) & 255) as usize)
            .collect()
    }
}

/// The length is stored in the top byte, so cell 0 is not lost.
#[inline(always)]
pub fn tag(s: &State) -> u128 {
    s.key | (s.len as u128 + 1) << 120
}

#[derive(Clone, Copy)]
#[repr(C)]
struct Slot {
    key: u128,
    turn: u32,
    value: u32,
    pad: u64,
}
const _: () = assert!(std::mem::size_of::<Slot>() == 32);

#[derive(Debug)]
pub struct Full;

/// Presized outcome table, reused between boards by advancing `turn`.
pub struct Solver {
    slots: Vec<Slot>,
    mask: usize,
    turn: u32,
    pub used: usize,
}

impl Solver {
    pub fn new(log: u32) -> Self {
        let n = 1usize << log;
        Solver {
            slots: vec![
                Slot {
                    key: 0,
                    turn: 0,
                    value: 0,
                    pad: 0
                };
                n
            ],
            mask: n - 1,
            turn: 0,
            used: 0,
        }
    }
    pub fn reset(&mut self) {
        self.turn += 1;
        self.used = 0;
    }
    #[inline(always)]
    fn find(&self, key: u128) -> usize {
        let h =
            (key as u64 ^ ((key >> 64) as u64).rotate_left(23)).wrapping_mul(0x9E37_79B9_7F4A_7C15);
        let mut i = (h ^ h >> 29) as usize & self.mask;
        while self.slots[i].turn == self.turn && self.slots[i].key != key {
            i = (i + 1) & self.mask;
        }
        i
    }
    /// True when the player to move loses.
    pub fn loses(&mut self, b: &Board, s: &State) -> Result<bool, Full> {
        if none(&s.menu) {
            return Ok(true);
        }
        let key = tag(s);
        let at = self.find(key);
        if self.slots[at].turn == self.turn {
            return Ok(self.slots[at].value == 1);
        }
        let mut lost = !bits(&s.menu).any(|x| none(&b.after(s, x)));
        if lost {
            for x in bits(&s.menu) {
                if self.loses(b, &b.play(s, x))? {
                    lost = false;
                    break;
                }
            }
        }
        if self.used * 4 > self.mask * 3 {
            return Err(Full);
        }
        let at = self.find(key);
        self.slots[at] = Slot {
            key,
            turn: self.turn,
            value: lost as u32,
            pad: 0,
        };
        self.used += 1;
        Ok(lost)
    }
}
