/*
 * Independent Rust verifier for the p = 43 (F_{43^2}) period-one Fano fixed-line detector.
 *
 * Independent from notes/C1399/fano_enum.c on all axes:
 *   1. Pure Rust (std::thread, zero crates).
 *   2. Direct (u8, u8) arithmetic in F_{43^2} = F_43[s]/(s^2 - 8) (no log/exp tables).
 *   3. Permuted homogeneous coordinates pi = [4, 2, 0, 3, 1] on P^4(F_{43^2}), so every
 *      RREF chart slices a different hyperplane of the twisted cubic.
 *   4. Resultant of q(x,y) and c(x,y) via 5x5 Sylvester determinant evaluated at x = 0..6
 *      and Newton/Lagrange interpolation (not the polynomial-remainder formula).
 *   5. Literal geometry.py incidence recipe in the quadratic extension K_2 = K[sqrt(D)]:
 *      computes D_1, D_2 separately, asserts both lie on r^2 = Phi_s(u^2), applies rho_s
 *      separately, asserts both lie on R_8(K_2), adds rho_s(D_1) + rho_s(D_2) in R_8(K_2),
 *      and asserts the sqrt(D)-component vanishes.
 *   6. Standard affine elliptic-curve summation on R_8(K) (not Jacobian coordinates).
 */
use std::env;
use std::fs;
use std::sync::Arc;
use std::thread;

const P: u32 = 43;
const NONRES: u32 = 8;
const Q: usize = 1849;
const MAX_N: usize = 5;
const PI: [usize; 5] = [4, 2, 0, 3, 1];

/* -------------------- Direct F_{43^2} = F_43[s]/(s^2 - 8) arithmetic -------------------- */
#[derive(Copy, Clone, PartialEq, Eq, Debug, Default)]
struct Fq(u8, u8); // a0 + a1*s

const FQ_ZERO: Fq = Fq(0, 0);
const FQ_ONE: Fq = Fq(1, 0);

#[inline]
fn fq_from_id(id: u16) -> Fq {
    Fq((id % 43) as u8, (id / 43) as u8)
}

#[inline]
fn fq_to_id(a: Fq) -> u16 {
    (a.0 as u16) + 43 * (a.1 as u16)
}

#[inline]
fn fq_c(v: u32) -> Fq {
    Fq((v % P) as u8, 0)
}

#[inline]
fn fq_add(a: Fq, b: Fq) -> Fq {
    let mut r0 = a.0 + b.0;
    if r0 >= 43 { r0 -= 43; }
    let mut r1 = a.1 + b.1;
    if r1 >= 43 { r1 -= 43; }
    Fq(r0, r1)
}

#[inline]
fn fq_sub(a: Fq, b: Fq) -> Fq {
    let r0 = if a.0 >= b.0 { a.0 - b.0 } else { a.0 + 43 - b.0 };
    let r1 = if a.1 >= b.1 { a.1 - b.1 } else { a.1 + 43 - b.1 };
    Fq(r0, r1)
}

#[inline]
fn fq_neg(a: Fq) -> Fq {
    Fq(if a.0 == 0 { 0 } else { 43 - a.0 }, if a.1 == 0 { 0 } else { 43 - a.1 })
}

#[inline]
fn fq_mul(a: Fq, b: Fq) -> Fq {
    let a0 = a.0 as u32;
    let a1 = a.1 as u32;
    let b0 = b.0 as u32;
    let b1 = b.1 as u32;
    let r0 = (a0 * b0 + NONRES * a1 * b1) % P;
    let r1 = (a0 * b1 + a1 * b0) % P;
    Fq(r0 as u8, r1 as u8)
}

#[inline]
fn fq_smul(k: u32, a: Fq) -> Fq {
    Fq(((k * a.0 as u32) % P) as u8, ((k * a.1 as u32) % P) as u8)
}

const INV_43: [u8; 43] = {
    let mut t = [0u8; 43];
    let mut i = 1usize;
    while i < 43 {
        let mut x = 1usize;
        while (i * x) % 43 != 1 { x += 1; }
        t[i] = x as u8;
        i += 1;
    }
    t
};

#[inline]
fn fq_inv(a: Fq) -> Fq {
    let a0 = a.0 as u32;
    let a1 = a.1 as u32;
    let nrm = (a0 * a0 + P * P * NONRES - NONRES * a1 * a1) % P;
    debug_assert!(nrm != 0);
    let inrm = INV_43[nrm as usize] as u32;
    let r0 = (a0 * inrm) % P;
    let r1 = ((P - a1) * inrm) % P;
    Fq(r0 as u8, r1 as u8)
}

#[inline]
fn fq_div(a: Fq, b: Fq) -> Fq {
    fq_mul(a, fq_inv(b))
}

fn fq_pow(mut base: Fq, mut e: u32) -> Fq {
    let mut res = FQ_ONE;
    while e > 0 {
        if (e & 1) != 0 { res = fq_mul(res, base); }
        base = fq_mul(base, base);
        e >>= 1;
    }
    res
}

fn fq_sqrt(a: Fq) -> Option<Fq> {
    if a == FQ_ZERO { return Some(FQ_ZERO); }
    // Legendre check: a^{(q-1)/2} == 1, q = 1849, (q-1)/2 = 924
    if fq_pow(a, 924) != FQ_ONE { return None; }
    // Tonelli-Shanks for q - 1 = 1848 = 8 * 231 (s = 3, m = 231)
    // Find a fixed quadratic non-residue z in F_{43^2}: s = Fq(0,1) has s^2 = 8, s^924 = 8^462 = (8^21)^22 = (-1)^22 = 1.
    // Let's check Fq(1,1): norm = 1 - 8 = 36 = 6^2 (square). Fq(2,1): norm = 4 - 8 = 39; 39^21 mod 43 = 42 (-1) => nonsquare!
    let z = Fq(2, 1);
    let mut c = fq_pow(z, 231);
    let mut r = fq_pow(a, 116); // (231 + 1) / 2 = 116
    let mut t = fq_pow(a, 231);
    let mut m = 3u32;
    while t != FQ_ONE {
        let mut i = 1u32;
        let mut t2i = fq_mul(t, t);
        while t2i != FQ_ONE {
            t2i = fq_mul(t2i, t2i);
            i += 1;
        }
        let mut b = c;
        for _ in 0..(m - i - 1) { b = fq_mul(b, b); }
        r = fq_mul(r, b);
        c = fq_mul(b, b);
        t = fq_mul(t, c);
        m = i;
    }
    debug_assert_eq!(fq_mul(r, r), a);
    Some(r)
}

/* -------------------- Extension field K = F_{q^n} (n <= 5) -------------------- */
#[derive(Copy, Clone, PartialEq, Eq, Debug, Default)]
struct Fk {
    c: [Fq; MAX_N],
}

#[inline]
fn fk_zero() -> Fk { Fk { c: [FQ_ZERO; MAX_N] } }

#[inline]
fn fk_const(v: Fq) -> Fk {
    let mut r = fk_zero();
    r.c[0] = v;
    r
}

struct Cfg {
    kn: usize,
    k_mod: [Fq; MAX_N + 1],
    frob_mat: [[Fq; MAX_N]; MAX_N],
    mk_th: Fq,
    mk_th2: Fq,
    mk_thp3: Fq,
    mk_half: Fq,
    mk_k2: Fq,
    mk_k3a: Fq,
    mk_al: Fq,
    mk_be: Fq,
    mk_ga: Fq,
    mk_de: Fq,
    mk_be3: Fq,
    mk_a: Fq,
    mk_b: Fq,
    bp: [[Fk; 6]; 5],
    tens: [[[Fq; 5]; 5]; 5], // already permuted by PI!
    edge_ginv: [[[[usize; 6]; 2]; 6]; 6],
    lagrange_w: [[Fq; 7]; 7], // precomputed Lagrange interpolation coeffs for x = 0..6
}

impl Cfg {
    #[inline]
    fn fk_is_zero(&self, a: Fk) -> bool {
        (0..self.kn).all(|i| a.c[i] == FQ_ZERO)
    }
    #[inline]
    fn fk_add(&self, a: Fk, b: Fk) -> Fk {
        let mut r = fk_zero();
        for i in 0..self.kn { r.c[i] = fq_add(a.c[i], b.c[i]); }
        r
    }
    #[inline]
    fn fk_sub(&self, a: Fk, b: Fk) -> Fk {
        let mut r = fk_zero();
        for i in 0..self.kn { r.c[i] = fq_sub(a.c[i], b.c[i]); }
        r
    }
    #[inline]
    fn fk_neg(&self, a: Fk) -> Fk {
        let mut r = fk_zero();
        for i in 0..self.kn { r.c[i] = fq_neg(a.c[i]); }
        r
    }
    #[inline]
    fn fk_smul(&self, s: Fq, a: Fk) -> Fk {
        let mut r = fk_zero();
        if s == FQ_ZERO { return r; }
        for i in 0..self.kn { r.c[i] = fq_mul(s, a.c[i]); }
        r
    }
    #[inline]
    fn fk_mul(&self, a: Fk, b: Fk) -> Fk {
        let mut tmp = [FQ_ZERO; 2 * MAX_N];
        for i in 0..self.kn {
            if a.c[i] == FQ_ZERO { continue; }
            for j in 0..self.kn {
                if b.c[j] != FQ_ZERO {
                    tmp[i + j] = fq_add(tmp[i + j], fq_mul(a.c[i], b.c[j]));
                }
            }
        }
        for i in (self.kn..(2 * self.kn - 1)).rev() {
            let ti = tmp[i];
            if ti == FQ_ZERO { continue; }
            let sh = i - self.kn;
            for j in 0..self.kn {
                if self.k_mod[j] != FQ_ZERO {
                    tmp[sh + j] = fq_sub(tmp[sh + j], fq_mul(ti, self.k_mod[j]));
                }
            }
        }
        let mut r = fk_zero();
        for i in 0..self.kn { r.c[i] = tmp[i]; }
        r
    }
    #[inline]
    fn fk_frob(&self, a: Fk) -> Fk {
        let mut r = fk_zero();
        for i in 0..self.kn {
            if a.c[i] == FQ_ZERO { continue; }
            for j in 0..self.kn {
                let m = self.frob_mat[i][j];
                if m != FQ_ZERO {
                    r.c[j] = fq_add(r.c[j], fq_mul(a.c[i], m));
                }
            }
        }
        r
    }
    #[inline]
    fn fk_inv(&self, a: Fk) -> Fk {
        if self.kn == 1 { return fk_const(fq_inv(a.c[0])); }
        let mut cur = self.fk_frob(a);
        let mut prod = cur;
        for _ in 2..self.kn {
            cur = self.fk_frob(cur);
            prod = self.fk_mul(prod, cur);
        }
        let nrm = self.fk_mul(a, prod);
        debug_assert!(nrm.c[0] != FQ_ZERO);
        for i in 1..self.kn { debug_assert_eq!(nrm.c[i], FQ_ZERO); }
        self.fk_smul(fq_inv(nrm.c[0]), prod)
    }
    #[inline]
    fn fk_div(&self, a: Fk, b: Fk) -> Fk { self.fk_mul(a, self.fk_inv(b)) }
}

/* -------------------- Quadratic extension K_2 = K[e]/(e^2 - D) for literal geometry.py -------------------- */
#[derive(Copy, Clone, PartialEq, Eq)]
struct K2(Fk, Fk); // u + v * sqrt(D)

impl Cfg {
    #[inline]
    fn k2_add(&self, a: K2, b: K2) -> K2 { K2(self.fk_add(a.0, b.0), self.fk_add(a.1, b.1)) }
    #[inline]
    fn k2_sub(&self, a: K2, b: K2) -> K2 { K2(self.fk_sub(a.0, b.0), self.fk_sub(a.1, b.1)) }
    #[inline]
    fn k2_neg(&self, a: K2) -> K2 { K2(self.fk_neg(a.0), self.fk_neg(a.1)) }
    #[inline]
    fn k2_smul(&self, s: Fq, a: K2) -> K2 { K2(self.fk_smul(s, a.0), self.fk_smul(s, a.1)) }
    #[inline]
    fn k2_mul(&self, a: K2, b: K2, d: Fk) -> K2 {
        let r0 = self.fk_add(self.fk_mul(a.0, b.0), self.fk_mul(d, self.fk_mul(a.1, b.1)));
        let r1 = self.fk_add(self.fk_mul(a.0, b.1), self.fk_mul(a.1, b.0));
        K2(r0, r1)
    }
    #[inline]
    fn k2_inv(&self, a: K2, d: Fk) -> Option<K2> {
        let nrm = self.fk_sub(self.fk_mul(a.0, a.0), self.fk_mul(d, self.fk_mul(a.1, a.1)));
        if self.fk_is_zero(nrm) { return None; }
        let inrm = self.fk_inv(nrm);
        Some(K2(self.fk_mul(a.0, inrm), self.fk_neg(self.fk_mul(a.1, inrm))))
    }
    #[inline]
    fn k2_is_zero(&self, a: K2) -> bool { self.fk_is_zero(a.0) && self.fk_is_zero(a.1) }
}

/* -------------------- Elliptic curve R_8(K) and R_8(K_2) -------------------- */
#[derive(Copy, Clone, PartialEq, Eq)]
enum EcK { Inf, Pt(Fk, Fk) }

#[derive(Copy, Clone, PartialEq, Eq)]
enum EcK2 { Inf, Pt(K2, K2) }

impl Cfg {
    fn ec_k_neg(&self, p: EcK) -> EcK {
        match p { EcK::Inf => EcK::Inf, EcK::Pt(x, y) => EcK::Pt(x, self.fk_neg(y)) }
    }
    fn ec_k_add(&self, p: EcK, q: EcK) -> EcK {
        match (p, q) {
            (EcK::Inf, r) | (r, EcK::Inf) => r,
            (EcK::Pt(x1, y1), EcK::Pt(x2, y2)) => {
                let lam = if x1 == x2 {
                    if self.fk_is_zero(self.fk_add(y1, y2)) { return EcK::Inf; }
                    let num = self.fk_add(self.fk_smul(fq_c(3), self.fk_mul(x1, x1)), fk_const(self.mk_a));
                    let den = self.fk_smul(fq_c(2), y1);
                    self.fk_div(num, den)
                } else {
                    self.fk_div(self.fk_sub(y2, y1), self.fk_sub(x2, x1))
                };
                let x3 = self.fk_sub(self.fk_sub(self.fk_mul(lam, lam), x1), x2);
                let y3 = self.fk_sub(self.fk_mul(lam, self.fk_sub(x1, x3)), y1);
                EcK::Pt(x3, y3)
            }
        }
    }
    fn ec_k2_on(&self, p: EcK2, d: Fk) -> bool {
        match p {
            EcK2::Inf => true,
            EcK2::Pt(x, y) => {
                let lhs = self.k2_mul(y, y, d);
                let x2 = self.k2_mul(x, x, d);
                let x3 = self.k2_mul(x2, x, d);
                let rhs = self.k2_add(self.k2_add(x3, self.k2_smul(self.mk_a, x)), K2(fk_const(self.mk_b), fk_zero()));
                lhs == rhs
            }
        }
    }
    fn ec_k2_add(&self, p: EcK2, q: EcK2, d: Fk) -> EcK2 {
        match (p, q) {
            (EcK2::Inf, r) | (r, EcK2::Inf) => r,
            (EcK2::Pt(x1, y1), EcK2::Pt(x2, y2)) => {
                let lam = if x1 == x2 {
                    if self.k2_is_zero(self.k2_add(y1, y2)) { return EcK2::Inf; }
                    let num = self.k2_add(self.k2_smul(fq_c(3), self.k2_mul(x1, x1, d)), K2(fk_const(self.mk_a), fk_zero()));
                    let den = self.k2_smul(fq_c(2), y1);
                    self.k2_mul(num, self.k2_inv(den, d).unwrap(), d)
                } else {
                    self.k2_mul(self.k2_sub(y2, y1), self.k2_inv(self.k2_sub(x2, x1), d).unwrap(), d)
                };
                let x3 = self.k2_sub(self.k2_sub(self.k2_mul(lam, lam, d), x1), x2);
                let y3 = self.k2_sub(self.k2_mul(lam, self.k2_sub(x1, x3), d), y1);
                EcK2::Pt(x3, y3)
            }
        }
    }

    /* Literal geometry.py f45: evaluate BOTH roots D1, D2 in K_2 = K[sqrt(D)], assert on D and R_8, add! */
    fn eval_f45(&self, v1: &[Fk; 6], v2: &[Fk; 6]) -> Option<EcK> {
        let abxyw = |v: &[Fk; 6]| -> [Fk; 5] {
            [
                self.fk_smul(self.mk_half, self.fk_add(v[0], v[1])),
                self.fk_smul(self.mk_half, self.fk_add(v[2], v[3])),
                self.fk_smul(self.mk_half, self.fk_sub(v[0], v[1])),
                self.fk_smul(self.mk_half, self.fk_sub(v[2], v[3])),
                self.fk_smul(self.mk_half, self.fk_sub(v[4], v[5])),
            ]
        };
        let c1 = abxyw(v1);
        let c2 = abxyw(v2);
        let m01 = self.fk_sub(self.fk_mul(c1[0], c2[1]), self.fk_mul(c1[1], c2[0]));
        let m02 = self.fk_sub(self.fk_mul(c1[0], c2[2]), self.fk_mul(c1[2], c2[0]));
        let m12 = self.fk_sub(self.fk_mul(c1[1], c2[2]), self.fk_mul(c1[2], c2[1]));
        if self.fk_is_zero(m01) && self.fk_is_zero(m02) && self.fk_is_zero(m12) { return None; }

        let lylw = |a: Fk, b: Fk| -> (Fk, Fk) {
            (
                self.fk_add(self.fk_smul(self.mk_th, a), self.fk_smul(self.mk_thp3, b)),
                self.fk_neg(self.fk_add(self.fk_smul(self.mk_thp3, a), self.fk_smul(fq_c(3), b))),
            )
        };
        let (ly1, lw1) = lylw(c1[0], c1[1]);
        let (ly2, lw2) = lylw(c2[0], c2[1]);
        let a = self.fk_sub(self.fk_mul(ly1, lw1), self.fk_smul(self.mk_th2, self.fk_mul(c1[2], c1[2])));
        let c = self.fk_sub(self.fk_mul(ly2, lw2), self.fk_smul(self.mk_th2, self.fk_mul(c2[2], c2[2])));
        let bq = self.fk_sub(
            self.fk_add(self.fk_mul(ly1, lw2), self.fk_mul(ly2, lw1)),
            self.fk_smul(fq_c(2), self.fk_smul(self.mk_th2, self.fk_mul(c1[2], c2[2]))),
        );
        let disc = self.fk_sub(self.fk_mul(bq, bq), self.fk_smul(fq_c(4), self.fk_mul(a, c)));
        if self.fk_is_zero(disc) { return None; }

        let roots: [(K2, K2); 2] = if self.fk_is_zero(a) {
            let r1 = (K2(fk_const(FQ_ONE), fk_zero()), K2(fk_zero(), fk_zero()));
            let r2 = if self.fk_is_zero(c) {
                (K2(fk_zero(), fk_zero()), K2(fk_const(FQ_ONE), fk_zero()))
            } else {
                (K2(c, fk_zero()), K2(self.fk_neg(bq), fk_zero()))
            };
            [r1, r2]
        } else {
            let inv2a = self.fk_inv(self.fk_smul(fq_c(2), a));
            let neg_b_2a = self.fk_mul(self.fk_neg(bq), inv2a);
            [
                (K2(neg_b_2a, inv2a), K2(fk_const(FQ_ONE), fk_zero())),
                (K2(neg_b_2a, self.fk_neg(inv2a)), K2(fk_const(FQ_ONE), fk_zero())),
            ]
        };

        let mut pts = [EcK2::Inf; 2];
        for idx in 0..2 {
            let (mu, nu) = roots[idx];
            let lin = |u1: Fk, u2: Fk| -> K2 {
                self.k2_add(self.k2_mul(mu, K2(u1, fk_zero()), disc), self.k2_mul(nu, K2(u2, fk_zero()), disc))
            };
            let aa = lin(c1[0], c2[0]);
            let bb = lin(c1[1], c2[1]);
            let xx = lin(c1[2], c2[2]);
            let yy = lin(c1[3], c2[3]);
            let ww = lin(c1[4], c2[4]);
            let lw = self.k2_neg(self.k2_add(self.k2_smul(self.mk_thp3, aa), self.k2_smul(fq_c(3), bb)));
            let ilw = self.k2_inv(lw, disc)?;
            let xn = self.k2_mul(xx, ilw, disc);
            let yn = self.k2_mul(yy, ilw, disc);
            let wn = self.k2_mul(ww, ilw, disc);
            let u = self.k2_smul(self.mk_th, xn);
            let r = self.k2_add(wn, self.k2_mul(u, yn, disc));
            let u2 = self.k2_mul(u, u, disc);
            // Assert (u, r) lies on D: r^2 = Phi(u^2)
            let phi = self.k2_add(
                self.k2_mul(
                    self.k2_add(
                        self.k2_mul(
                            self.k2_add(self.k2_smul(self.mk_al, u2), K2(fk_const(self.mk_be), fk_zero())),
                            u2, disc,
                        ),
                        K2(fk_const(self.mk_ga), fk_zero()),
                    ),
                    u2, disc,
                ),
                K2(fk_const(self.mk_de), fk_zero()),
            );
            assert!(self.k2_mul(r, r, disc) == phi, "incidence point not on D");
            let px = self.k2_smul(self.mk_k2, self.k2_add(self.k2_smul(self.mk_al, u2), K2(fk_const(self.mk_be3), fk_zero())));
            let py = self.k2_smul(self.mk_k3a, r);
            let pt = EcK2::Pt(px, py);
            assert!(self.ec_k2_on(pt, disc), "rho(D_k) not on R_8");
            pts[idx] = pt;
        }
        let sum = self.ec_k2_add(pts[0], pts[1], disc);
        match sum {
            EcK2::Inf => Some(EcK::Inf),
            EcK2::Pt(sx, sy) => {
                assert!(self.fk_is_zero(sx.1) && self.fk_is_zero(sy.1), "sum not in R_8(K)");
                Some(EcK::Pt(sx.0, sy.0))
            }
        }
    }

    fn eval_fij(&self, i: usize, j: usize, v1: &[Fk; 6], v2: &[Fk; 6]) -> Option<EcK> {
        for &(a, b, neg) in &[(i, j, false), (j, i, true)] {
            for k in 0..2 {
                let g = &self.edge_ginv[a][b][k];
                let mut w1 = [fk_zero(); 6];
                let mut w2 = [fk_zero(); 6];
                for q in 0..6 {
                    w1[g[q]] = v1[q];
                    w2[g[q]] = v2[q];
                }
                if let Some(p) = self.eval_f45(&w1, &w2) {
                    return Some(if neg { self.ec_k_neg(p) } else { p });
                }
            }
        }
        None
    }

    fn eval_fi5(&self, i: usize, v1: &[Fk; 6], v2: &[Fk; 6]) -> EcK {
        if let Some(p) = self.eval_fij(i, 5, v1, v2) { return p; }
        let mut vis = [false; 6];
        let mut dist = [EcK::Inf; 6];
        let mut q = [0usize; 6];
        let (mut qh, mut qt) = (0, 0);
        vis[i] = true;
        q[qt] = i; qt += 1;
        while qh < qt {
            let u = q[qh]; qh += 1;
            for v in 0..6 {
                if vis[v] { continue; }
                if let Some(e) = self.eval_fij(u, v, v1, v2) {
                    vis[v] = true;
                    dist[v] = self.ec_k_add(dist[u], e);
                    if v == 5 { return dist[5]; }
                    q[qt] = v; qt += 1;
                }
            }
        }
        panic!("no non-degenerate path for f_{}5", i);
    }
}

/* -------------------- Univariate polynomial roots over F_{43^2} -------------------- */
fn poly_deg(p: &[Fq]) -> isize {
    let mut d = p.len() as isize - 1;
    while d >= 0 && p[d as usize] == FQ_ZERO { d -= 1; }
    d
}

fn poly_mod(a: &[Fq], da: isize, m: &[Fq], dm: isize, out: &mut [Fq; 16]) -> isize {
    let mut r = [FQ_ZERO; 16];
    for i in 0..=(da as usize) { r[i] = a[i]; }
    let mut dr = poly_deg(&r[..=(da as usize)]);
    let ilc = fq_inv(m[dm as usize]);
    while dr >= dm {
        let lead = fq_mul(r[dr as usize], ilc);
        let sh = (dr - dm) as usize;
        for i in 0..=(dm as usize) {
            if m[i] != FQ_ZERO { r[sh + i] = fq_sub(r[sh + i], fq_mul(lead, m[i])); }
        }
        dr = poly_deg(&r[..(dr as usize)]);
    }
    if dr >= 0 { for i in 0..=(dr as usize) { out[i] = r[i]; } }
    dr
}

fn poly_mulmod(a: &[Fq], da: isize, b: &[Fq], db: isize, m: &[Fq], dm: isize, out: &mut [Fq; 16]) -> isize {
    if da < 0 || db < 0 { return -1; }
    let mut tmp = [FQ_ZERO; 16];
    for i in 0..=(da as usize) {
        if a[i] == FQ_ZERO { continue; }
        for j in 0..=(db as usize) {
            if b[j] != FQ_ZERO { tmp[i + j] = fq_add(tmp[i + j], fq_mul(a[i], b[j])); }
        }
    }
    poly_mod(&tmp, da + db, m, dm, out)
}

fn poly_powmod(base: &[Fq], db: isize, mut exp: u32, m: &[Fq], dm: isize, out: &mut [Fq; 16]) -> isize {
    let mut res = [FQ_ZERO; 16]; res[0] = FQ_ONE;
    let mut dr = 0isize;
    let mut b = [FQ_ZERO; 16];
    let mut dcur = poly_mod(base, db, m, dm, &mut b);
    while exp > 0 {
        if (exp & 1) != 0 {
            let mut nxt = [FQ_ZERO; 16];
            dr = poly_mulmod(&res, dr, &b, dcur, m, dm, &mut nxt);
            res = nxt;
        }
        exp >>= 1;
        if exp > 0 {
            let mut nxt = [FQ_ZERO; 16];
            dcur = poly_mulmod(&b, dcur, &b, dcur, m, dm, &mut nxt);
            b = nxt;
        }
    }
    if dr >= 0 { for i in 0..=(dr as usize) { out[i] = res[i]; } }
    dr
}

fn poly_gcd(a: &[Fq], da: isize, b: &[Fq], db: isize, out: &mut [Fq; 16]) -> isize {
    let mut x = [FQ_ZERO; 16];
    let mut y = [FQ_ZERO; 16];
    let mut dx = if da >= 0 { poly_deg(&a[..=(da as usize)]) } else { -1 };
    let mut dy = if db >= 0 { poly_deg(&b[..=(db as usize)]) } else { -1 };
    if dx >= 0 { for i in 0..=(dx as usize) { x[i] = a[i]; } }
    if dy >= 0 { for i in 0..=(dy as usize) { y[i] = b[i]; } }
    while dy >= 0 {
        let mut r = [FQ_ZERO; 16];
        let dr = poly_mod(&x, dx, &y, dy, &mut r);
        dx = dy; x = y;
        dy = dr; y = r;
    }
    if dx >= 0 {
        let ilc = fq_inv(x[dx as usize]);
        for i in 0..=(dx as usize) { out[i] = fq_mul(x[i], ilc); }
    }
    dx
}

fn poly_divexact(a: &[Fq], da: isize, b: &[Fq], db: isize, q: &mut [Fq; 16]) -> isize {
    let mut r = [FQ_ZERO; 16];
    for i in 0..=(da as usize) { r[i] = a[i]; }
    let out_d = (da - db) as usize;
    *q = [FQ_ZERO; 16];
    let ilc = fq_inv(b[db as usize]);
    for i in (0..=out_d).rev() {
        let c = fq_mul(r[i + db as usize], ilc);
        q[i] = c;
        if c != FQ_ZERO {
            for j in 0..=(db as usize) {
                if b[j] != FQ_ZERO { r[i + j] = fq_sub(r[i + j], fq_mul(c, b[j])); }
            }
        }
    }
    poly_deg(&q[..=out_d])
}

fn split_sqfree(g: &[Fq], dg: isize, roots: &mut [Fq; 8], nr: &mut usize) {
    if dg <= 0 { return; }
    if dg == 1 {
        roots[*nr] = fq_neg(fq_div(g[0], g[1]));
        *nr += 1;
        return;
    }
    if dg == 2 {
        let disc = fq_sub(fq_mul(g[1], g[1]), fq_smul(4, fq_mul(g[2], g[0])));
        let sq = fq_sqrt(disc).unwrap();
        let inv2a = fq_inv(fq_smul(2, g[2]));
        let r1 = fq_mul(fq_sub(sq, g[1]), inv2a);
        let r2 = fq_mul(fq_sub(fq_neg(sq), g[1]), inv2a);
        roots[*nr] = r1; *nr += 1;
        if r2 != r1 { roots[*nr] = r2; *nr += 1; }
        return;
    }
    for a_id in 0..Q {
        let lin = [fq_from_id(a_id as u16), FQ_ONE];
        let mut pw = [FQ_ZERO; 16];
        let mut dp = poly_powmod(&lin, 1, 924, g, dg, &mut pw);
        if dp < 0 { pw[0] = fq_neg(FQ_ONE); dp = 0; }
        else { pw[0] = fq_sub(pw[0], FQ_ONE); dp = poly_deg(&pw[..=(dp as usize)]); }
        let mut h = [FQ_ZERO; 16];
        let dh = poly_gcd(g, dg, &pw, dp, &mut h);
        if dh > 0 && dh < dg {
            let mut q = [FQ_ZERO; 16];
            let dq = poly_divexact(g, dg, &h, dh, &mut q);
            split_sqfree(&h, dh, roots, nr);
            split_sqfree(&q, dq, roots, nr);
            return;
        }
    }
    panic!("Cantor-Zassenhaus failed");
}

fn poly_roots(f: &[Fq], roots: &mut [Fq; 8]) -> usize {
    let df = poly_deg(f);
    if df <= 0 { return 0; }
    if df == 1 {
        roots[0] = fq_neg(fq_div(f[0], f[1]));
        return 1;
    }
    if df == 2 {
        let disc = fq_sub(fq_mul(f[1], f[1]), fq_smul(4, fq_mul(f[2], f[0])));
        let Some(sq) = fq_sqrt(disc) else { return 0; };
        let inv2a = fq_inv(fq_smul(2, f[2]));
        let r1 = fq_mul(fq_sub(sq, f[1]), inv2a);
        let r2 = fq_mul(fq_sub(fq_neg(sq), f[1]), inv2a);
        roots[0] = r1;
        if r2 != r1 { roots[1] = r2; return 2; }
        return 1;
    }
    let xp = [FQ_ZERO, FQ_ONE];
    let mut xq = [FQ_ZERO; 16];
    let mut dxq = poly_powmod(&xp, 1, Q as u32, f, df, &mut xq);
    while dxq < 1 { dxq += 1; xq[dxq as usize] = FQ_ZERO; }
    xq[1] = fq_sub(xq[1], FQ_ONE);
    dxq = poly_deg(&xq[..=(dxq as usize)]);
    let mut g = [FQ_ZERO; 16];
    let dg = poly_gcd(f, df, &xq, dxq, &mut g);
    let mut nr = 0;
    split_sqfree(&g, dg, roots, &mut nr);
    nr
}

/* 5x5 Sylvester determinant over F_{43^2} */
fn det5(mut m: [[Fq; 5]; 5]) -> Fq {
    let mut det = FQ_ONE;
    for col in 0..5 {
        let mut piv = col;
        while piv < 5 && m[piv][col] == FQ_ZERO { piv += 1; }
        if piv == 5 { return FQ_ZERO; }
        if piv != col {
            m.swap(col, piv);
            det = fq_neg(det);
        }
        let d = m[col][col];
        det = fq_mul(det, d);
        let id = fq_inv(d);
        for row in (col + 1)..5 {
            if m[row][col] != FQ_ZERO {
                let fac = fq_mul(m[row][col], id);
                for k in (col + 1)..5 {
                    m[row][k] = fq_sub(m[row][k], fq_mul(fac, m[col][k]));
                }
            }
        }
    }
    det
}

struct Acc {
    lines: u64,
    sum: [EcK; 5],
}

impl Cfg {
    #[inline]
    fn eval_t3(&self, p: &[Fq; 5], q: &[Fq; 5], r: &[Fq; 5]) -> Fq {
        let mut acc = FQ_ZERO;
        for a in 0..5 {
            if p[a] == FQ_ZERO { continue; }
            let mut s1 = FQ_ZERO;
            for b in 0..5 {
                if q[b] == FQ_ZERO { continue; }
                let mut s2 = FQ_ZERO;
                for c in 0..5 {
                    if r[c] != FQ_ZERO && self.tens[a][b][c] != FQ_ZERO {
                        s2 = fq_add(s2, fq_mul(self.tens[a][b][c], r[c]));
                    }
                }
                if s2 != FQ_ZERO { s1 = fq_add(s1, fq_mul(q[b], s2)); }
            }
            if s1 != FQ_ZERO { acc = fq_add(acc, fq_mul(p[a], s1)); }
        }
        acc
    }

    fn process_line(&self, p_perm: &[Fq; 5], q_perm: &[Fq; 5], acc: &mut Acc) {
        debug_assert_eq!(self.eval_t3(p_perm, p_perm, p_perm), FQ_ZERO);
        debug_assert_eq!(self.eval_t3(p_perm, p_perm, q_perm), FQ_ZERO);
        debug_assert_eq!(self.eval_t3(p_perm, q_perm, q_perm), FQ_ZERO);
        debug_assert_eq!(self.eval_t3(q_perm, q_perm, q_perm), FQ_ZERO);
        acc.lines += 1;

        // Unpermute back to original basis for lifting via BP
        let mut v1 = [fk_zero(); 6];
        let mut v2 = [fk_zero(); 6];
        for j_perm in 0..5 {
            let j_orig = PI[j_perm];
            let pj = p_perm[j_perm];
            let qj = q_perm[j_perm];
            if pj != FQ_ZERO {
                for q in 0..6 { v1[q] = self.fk_add(v1[q], self.fk_smul(pj, self.bp[j_orig][q])); }
            }
            if qj != FQ_ZERO {
                for q in 0..6 { v2[q] = self.fk_add(v2[q], self.fk_smul(qj, self.bp[j_orig][q])); }
            }
        }
        for i in 0..5 {
            let val = self.eval_fi5(i, &v1, &v2);
            acc.sum[i] = self.ec_k_add(acc.sum[i], val);
        }
    }

    fn solve_chart01_p(&self, p: &[Fq; 5], acc: &mut Acc) {
        let mut quad = [[FQ_ZERO; 5]; 5];
        for a in 0..5 {
            if p[a] == FQ_ZERO { continue; }
            for b in 0..5 {
                for c in 0..5 {
                    let t = self.tens[a][b][c];
                    if t != FQ_ZERO { quad[b][c] = fq_add(quad[b][c], fq_mul(p[a], t)); }
                }
            }
        }
        let mut lin = [FQ_ZERO; 5];
        for b in 0..5 {
            if p[b] == FQ_ZERO { continue; }
            for c in 1..5 {
                if quad[b][c] != FQ_ZERO { lin[c] = fq_add(lin[c], fq_mul(p[b], quad[b][c])); }
            }
        }
        let z_idx = if lin[4] != FQ_ZERO { 4 } else if lin[3] != FQ_ZERO { 3 } else if lin[2] != FQ_ZERO { 2 } else {
            assert!(lin[1] != FQ_ZERO, "singular point");
            return;
        };
        let (x_idx, y_idx) = match z_idx { 4 => (2, 3), 3 => (2, 4), _ => (3, 4) };
        let ilz = fq_inv(lin[z_idx]);
        let cz_x = fq_neg(fq_mul(lin[x_idx], ilz));
        let cz_y = fq_neg(fq_mul(lin[y_idx], ilz));
        let cz_0 = fq_neg(fq_mul(lin[1], ilz));

        let mut v0 = [FQ_ZERO; 5]; v0[1] = FQ_ONE; v0[z_idx] = cz_0;
        let mut vx = [FQ_ZERO; 5]; vx[x_idx] = FQ_ONE; vx[z_idx] = cz_x;
        let mut vy = [FQ_ZERO; 5]; vy[y_idx] = FQ_ONE; vy[z_idx] = cz_y;

        let eval_m = |u: &[Fq; 5], v: &[Fq; 5]| -> Fq {
            let mut s = FQ_ZERO;
            for b in 1..5 {
                if u[b] == FQ_ZERO { continue; }
                let mut t = FQ_ZERO;
                for c in 1..5 {
                    if v[c] != FQ_ZERO && quad[b][c] != FQ_ZERO { t = fq_add(t, fq_mul(quad[b][c], v[c])); }
                }
                if t != FQ_ZERO { s = fq_add(s, fq_mul(u[b], t)); }
            }
            s
        };

        let a2 = eval_m(&vy, &vy);
        let a1 = [fq_smul(2, eval_m(&v0, &vy)), fq_smul(2, eval_m(&vx, &vy))];
        let a0 = [eval_m(&v0, &v0), fq_smul(2, eval_m(&v0, &vx)), eval_m(&vx, &vx)];

        let b3 = self.eval_t3(&vy, &vy, &vy);
        let b2 = [fq_smul(3, self.eval_t3(&v0, &vy, &vy)), fq_smul(3, self.eval_t3(&vx, &vy, &vy))];
        let b1 = [
            fq_smul(3, self.eval_t3(&v0, &v0, &vy)),
            fq_smul(6, self.eval_t3(&v0, &vx, &vy)),
            fq_smul(3, self.eval_t3(&vx, &vx, &vy)),
        ];
        let b0 = [
            self.eval_t3(&v0, &v0, &v0),
            fq_smul(3, self.eval_t3(&v0, &v0, &vx)),
            fq_smul(3, self.eval_t3(&v0, &vx, &vx)),
            self.eval_t3(&vx, &vx, &vx),
        ];

        let emit = |xv: Fq, yv: Fq, acc: &mut Acc| {
            let mut qv = [FQ_ZERO; 5];
            qv[1] = FQ_ONE;
            qv[x_idx] = xv;
            qv[y_idx] = yv;
            qv[z_idx] = fq_add(fq_add(fq_mul(cz_x, xv), fq_mul(cz_y, yv)), cz_0);
            self.process_line(p, &qv, acc);
        };
        let eval_c = |xv: Fq, yv: Fq| -> Fq {
            let c0 = fq_add(fq_mul(fq_add(fq_mul(fq_add(fq_mul(b0[3], xv), b0[2]), xv), b0[1]), xv), b0[0]);
            let c1 = fq_add(fq_mul(fq_add(fq_mul(b1[2], xv), b1[1]), xv), b1[0]);
            let c2 = fq_add(fq_mul(b2[1], xv), b2[0]);
            fq_add(fq_mul(fq_add(fq_mul(fq_add(fq_mul(b3, yv), c2), yv), c1), yv), c0)
        };

        if a2 == FQ_ZERO {
            // Fallback scan over all x in F_q
            for x_id in 0..Q {
                let xv = fq_from_id(x_id as u16);
                let l1 = fq_add(fq_mul(a1[1], xv), a1[0]);
                let l0 = fq_add(fq_mul(fq_add(fq_mul(a0[2], xv), a0[1]), xv), a0[0]);
                if l1 == FQ_ZERO {
                    if l0 != FQ_ZERO { continue; }
                    let cy = [
                        fq_add(fq_mul(fq_add(fq_mul(fq_add(fq_mul(b0[3], xv), b0[2]), xv), b0[1]), xv), b0[0]),
                        fq_add(fq_mul(fq_add(fq_mul(b1[2], xv), b1[1]), xv), b1[0]),
                        fq_add(fq_mul(b2[1], xv), b2[0]),
                        b3,
                    ];
                    if poly_deg(&cy) < 0 {
                        for y_id in 0..Q { emit(xv, fq_from_id(y_id as u16), acc); }
                    } else {
                        let mut ys = [FQ_ZERO; 8];
                        let ny = poly_roots(&cy, &mut ys);
                        for k in 0..ny { emit(xv, ys[k], acc); }
                    }
                } else {
                    let yv = fq_neg(fq_div(l0, l1));
                    if eval_c(xv, yv) == FQ_ZERO { emit(xv, yv, acc); }
                }
            }
            return;
        }

        // Evaluate 5x5 Sylvester determinant at x = 0..6 and interpolate R(x) of degree <= 6!
        let mut rvals = [FQ_ZERO; 7];
        for xi in 0..7 {
            let xv = fq_c(xi as u32);
            let q1 = fq_add(fq_mul(a1[1], xv), a1[0]);
            let q0 = fq_add(fq_mul(fq_add(fq_mul(a0[2], xv), a0[1]), xv), a0[0]);
            let c2 = fq_add(fq_mul(b2[1], xv), b2[0]);
            let c1 = fq_add(fq_mul(fq_add(fq_mul(b1[2], xv), b1[1]), xv), b1[0]);
            let c0 = fq_add(fq_mul(fq_add(fq_mul(fq_add(fq_mul(b0[3], xv), b0[2]), xv), b0[1]), xv), b0[0]);
            let syl = [
                [a2, q1, q0, FQ_ZERO, FQ_ZERO],
                [FQ_ZERO, a2, q1, q0, FQ_ZERO],
                [FQ_ZERO, FQ_ZERO, a2, q1, q0],
                [b3, c2, c1, c0, FQ_ZERO],
                [FQ_ZERO, b3, c2, c1, c0],
            ];
            rvals[xi] = det5(syl);
        }
        let mut res = [FQ_ZERO; 7];
        for k in 0..7 {
            if rvals[k] == FQ_ZERO { continue; }
            for d in 0..7 {
                res[d] = fq_add(res[d], fq_mul(rvals[k], self.lagrange_w[k][d]));
            }
        }
        if poly_deg(&res) < 0 {
            for x_id in 0..Q {
                let xv = fq_from_id(x_id as u16);
                let qy = [
                    fq_add(fq_mul(fq_add(fq_mul(a0[2], xv), a0[1]), xv), a0[0]),
                    fq_add(fq_mul(a1[1], xv), a1[0]),
                    a2,
                ];
                let mut ys = [FQ_ZERO; 8];
                let ny = poly_roots(&qy, &mut ys);
                for k in 0..ny { if eval_c(xv, ys[k]) == FQ_ZERO { emit(xv, ys[k], acc); } }
            }
            return;
        }
        let mut xs = [FQ_ZERO; 8];
        let nx = poly_roots(&res, &mut xs);
        for ix in 0..nx {
            let xv = xs[ix];
            let qy = [
                fq_add(fq_mul(fq_add(fq_mul(a0[2], xv), a0[1]), xv), a0[0]),
                fq_add(fq_mul(a1[1], xv), a1[0]),
                a2,
            ];
            let mut ys = [FQ_ZERO; 8];
            let ny = poly_roots(&qy, &mut ys);
            for k in 0..ny { if eval_c(xv, ys[k]) == FQ_ZERO { emit(xv, ys[k], acc); } }
        }
    }

    fn solve_small_chart_p(&self, p: &[Fq; 5], p1: usize, acc: &mut Acc) {
        let mq = 4 - p1;
        if mq == 0 {
            let q = [FQ_ZERO, FQ_ZERO, FQ_ZERO, FQ_ZERO, FQ_ONE];
            if self.eval_t3(p, p, &q) == FQ_ZERO && self.eval_t3(p, &q, &q) == FQ_ZERO && self.eval_t3(&q, &q, &q) == FQ_ZERO {
                self.process_line(p, &q, acc);
            }
            return;
        }
        if mq == 1 {
            let v0 = [FQ_ZERO, FQ_ZERO, FQ_ZERO, FQ_ONE, FQ_ZERO];
            let vu = [FQ_ZERO, FQ_ZERO, FQ_ZERO, FQ_ZERO, FQ_ONE];
            let l0 = self.eval_t3(p, p, &v0);
            let l1 = self.eval_t3(p, p, &vu);
            if l1 != FQ_ZERO {
                let u = fq_neg(fq_div(l0, l1));
                let q = [FQ_ZERO, FQ_ZERO, FQ_ZERO, FQ_ONE, u];
                if self.eval_t3(p, &q, &q) == FQ_ZERO && self.eval_t3(&q, &q, &q) == FQ_ZERO {
                    self.process_line(p, &q, acc);
                }
            } else if l0 == FQ_ZERO {
                for u_id in 0..Q {
                    let q = [FQ_ZERO, FQ_ZERO, FQ_ZERO, FQ_ONE, fq_from_id(u_id as u16)];
                    if self.eval_t3(p, &q, &q) == FQ_ZERO && self.eval_t3(&q, &q, &q) == FQ_ZERO {
                        self.process_line(p, &q, acc);
                    }
                }
            }
            return;
        }
        // mq == 2: p1 == 2, Q = (0, 0, 1, u, v)
        let v0 = [FQ_ZERO, FQ_ZERO, FQ_ONE, FQ_ZERO, FQ_ZERO];
        let vu = [FQ_ZERO, FQ_ZERO, FQ_ZERO, FQ_ONE, FQ_ZERO];
        let vv = [FQ_ZERO, FQ_ZERO, FQ_ZERO, FQ_ZERO, FQ_ONE];
        let l0 = self.eval_t3(p, p, &v0);
        let lu = self.eval_t3(p, p, &vu);
        let lv = self.eval_t3(p, p, &vv);
        if lv != FQ_ZERO || lu != FQ_ZERO {
            let elim_v = lv != FQ_ZERO;
            let inv_e = fq_inv(if elim_v { lv } else { lu });
            let c0 = fq_neg(fq_mul(l0, inv_e));
            let c1 = fq_neg(fq_mul(if elim_v { lu } else { lv }, inv_e));
            let mut b0 = [FQ_ZERO, FQ_ZERO, FQ_ONE, FQ_ZERO, FQ_ZERO];
            let mut b1 = [FQ_ZERO; 5];
            if elim_v { b0[4] = c0; b1[3] = FQ_ONE; b1[4] = c1; }
            else      { b0[3] = c0; b1[4] = FQ_ONE; b1[3] = c1; }
            let qpoly = [
                self.eval_t3(p, &b0, &b0),
                fq_smul(2, self.eval_t3(p, &b0, &b1)),
                self.eval_t3(p, &b1, &b1),
            ];
            if poly_deg(&qpoly) < 0 {
                let cpoly = [
                    self.eval_t3(&b0, &b0, &b0),
                    fq_smul(3, self.eval_t3(&b0, &b0, &b1)),
                    fq_smul(3, self.eval_t3(&b0, &b1, &b1)),
                    self.eval_t3(&b1, &b1, &b1),
                ];
                if poly_deg(&cpoly) < 0 {
                    for t_id in 0..Q {
                        let tv = fq_from_id(t_id as u16);
                        let mut q = [FQ_ZERO; 5];
                        for k in 0..5 { q[k] = fq_add(b0[k], fq_mul(tv, b1[k])); }
                        self.process_line(p, &q, acc);
                    }
                } else {
                    let mut ts = [FQ_ZERO; 8];
                    let nt = poly_roots(&cpoly, &mut ts);
                    for k in 0..nt {
                        let mut q = [FQ_ZERO; 5];
                        for c in 0..5 { q[c] = fq_add(b0[c], fq_mul(ts[k], b1[c])); }
                        self.process_line(p, &q, acc);
                    }
                }
            } else {
                let mut ts = [FQ_ZERO; 8];
                let nt = poly_roots(&qpoly, &mut ts);
                for k in 0..nt {
                    let mut q = [FQ_ZERO; 5];
                    for c in 0..5 { q[c] = fq_add(b0[c], fq_mul(ts[k], b1[c])); }
                    if self.eval_t3(&q, &q, &q) == FQ_ZERO { self.process_line(p, &q, acc); }
                }
            }
        } else if l0 == FQ_ZERO {
            for u_id in 0..Q {
                let uv = fq_from_id(u_id as u16);
                let b0 = [FQ_ZERO, FQ_ZERO, FQ_ONE, uv, FQ_ZERO];
                let qpoly = [self.eval_t3(p, &b0, &b0), fq_smul(2, self.eval_t3(p, &b0, &vv)), self.eval_t3(p, &vv, &vv)];
                if poly_deg(&qpoly) < 0 {
                    for v_id in 0..Q {
                        let q = [FQ_ZERO, FQ_ZERO, FQ_ONE, uv, fq_from_id(v_id as u16)];
                        if self.eval_t3(&q, &q, &q) == FQ_ZERO { self.process_line(p, &q, acc); }
                    }
                } else {
                    let mut vs = [FQ_ZERO; 8];
                    let nv = poly_roots(&qpoly, &mut vs);
                    for k in 0..nv {
                        let q = [FQ_ZERO, FQ_ZERO, FQ_ONE, uv, vs[k]];
                        if self.eval_t3(&q, &q, &q) == FQ_ZERO { self.process_line(p, &q, acc); }
                    }
                }
            }
        }
    }

    fn enum_p_last(&self, pbase: &mut [Fq; 5], last_col: usize, p1: usize, is_01: bool, acc: &mut Acc) {
        let mut vc = [FQ_ZERO; 5]; vc[last_col] = FQ_ONE;
        let cpoly = [
            self.eval_t3(pbase, pbase, pbase),
            fq_smul(3, self.eval_t3(pbase, pbase, &vc)),
            fq_smul(3, self.eval_t3(pbase, &vc, &vc)),
            self.eval_t3(&vc, &vc, &vc),
        ];
        if poly_deg(&cpoly) < 0 {
            for c_id in 0..Q {
                pbase[last_col] = fq_from_id(c_id as u16);
                if is_01 { self.solve_chart01_p(pbase, acc); } else { self.solve_small_chart_p(pbase, p1, acc); }
            }
        } else {
            let mut cs = [FQ_ZERO; 8];
            let nc = poly_roots(&cpoly, &mut cs);
            for k in 0..nc {
                pbase[last_col] = cs[k];
                if is_01 { self.solve_chart01_p(pbase, acc); } else { self.solve_small_chart_p(pbase, p1, acc); }
            }
        }
        pbase[last_col] = FQ_ZERO;
    }
}

fn build_lagrange_7() -> [[Fq; 7]; 7] {
    let mut out = [[FQ_ZERO; 7]; 7];
    for k in 0..7 {
        let mut poly = [FQ_ZERO; 7];
        poly[0] = FQ_ONE;
        let mut den = FQ_ONE;
        let xk = fq_c(k as u32);
        for j in 0..7 {
            if j == k { continue; }
            let xj = fq_c(j as u32);
            den = fq_mul(den, fq_sub(xk, xj));
            let mut nxt = [FQ_ZERO; 7];
            for d in 0..6 {
                nxt[d + 1] = fq_add(nxt[d + 1], poly[d]);
                nxt[d] = fq_sub(nxt[d], fq_mul(xj, poly[d]));
            }
            poly = nxt;
        }
        let iden = fq_inv(den);
        for d in 0..7 { out[k][d] = fq_mul(poly[d], iden); }
    }
    out
}

fn load_cfg(path: &str) -> Cfg {
    let txt = fs::read_to_string(path).expect("read config");
    let mut it = txt.split_whitespace().map(|s| s.parse::<u32>().unwrap());
    let p = it.next().unwrap();
    let d0 = it.next().unwrap();
    let nr = it.next().unwrap();
    let _prim = it.next().unwrap();
    assert!(p == 43 && d0 == 2 && nr == 8, "Rust verifier is specialized for p=43, d0=2, nonres=8");
    let kn = it.next().unwrap() as usize;
    let mut k_mod = [FQ_ZERO; MAX_N + 1];
    for i in 0..=kn { k_mod[i] = fq_from_id(it.next().unwrap() as u16); }
    let mut frob_mat = [[FQ_ZERO; MAX_N]; MAX_N];
    for i in 0..kn { for j in 0..kn { frob_mat[i][j] = fq_from_id(it.next().unwrap() as u16); } }
    let _mk_s = fq_from_id(it.next().unwrap() as u16);
    let mk_th = fq_from_id(it.next().unwrap() as u16);
    let mk_k = fq_from_id(it.next().unwrap() as u16);
    let mk_al = fq_from_id(it.next().unwrap() as u16);
    let mk_be = fq_from_id(it.next().unwrap() as u16);
    let mk_ga = fq_from_id(it.next().unwrap() as u16);
    let mk_de = fq_from_id(it.next().unwrap() as u16);
    let mk_a = fq_from_id(it.next().unwrap() as u16);
    let mk_b = fq_from_id(it.next().unwrap() as u16);

    let mut bp = [[fk_zero(); 6]; 5];
    for j in 0..5 {
        for q in 0..6 {
            for c in 0..kn { bp[j][q].c[c] = fq_from_id(it.next().unwrap() as u16); }
        }
    }
    let mut tens_orig = [[[FQ_ZERO; 5]; 5]; 5];
    for a in 0..5 { for b in 0..5 { for c in 0..5 { tens_orig[a][b][c] = fq_from_id(it.next().unwrap() as u16); } } }
    // Permute tensor by PI so every RREF chart slices a different hyperplane!
    let mut tens = [[[FQ_ZERO; 5]; 5]; 5];
    for a in 0..5 {
        for b in 0..5 {
            for c in 0..5 {
                tens[a][b][c] = tens_orig[PI[a]][PI[b]][PI[c]];
            }
        }
    }
    let mut edge_ginv = [[[[0usize; 6]; 2]; 6]; 6];
    for _ in 0..30 {
        let i = it.next().unwrap() as usize;
        let j = it.next().unwrap() as usize;
        for k in 0..2 {
            for q in 0..6 { edge_ginv[i][j][k][q] = it.next().unwrap() as usize; }
        }
    }
    let mk_k2 = fq_mul(mk_k, mk_k);
    Cfg {
        kn, k_mod, frob_mat, mk_th,
        mk_th2: fq_mul(mk_th, mk_th),
        mk_thp3: fq_add(mk_th, fq_c(3)),
        mk_half: fq_inv(fq_c(2)),
        mk_k2,
        mk_k3a: fq_mul(fq_mul(mk_k2, mk_k), mk_al),
        mk_al, mk_be, mk_ga, mk_de,
        mk_be3: fq_div(mk_be, fq_c(3)),
        mk_a, mk_b, bp, tens, edge_ginv,
        lagrange_w: build_lagrange_7(),
    }
}

fn main() {
    let args: Vec<String> = env::args().collect();
    if args.len() < 2 {
        eprintln!("Usage: {} <config.txt> [threads=12]", args[0]);
        std::process::exit(1);
    }
    let cfg = Arc::new(load_cfg(&args[1]));
    let nthreads: usize = args.get(2).and_then(|s| s.parse().ok()).unwrap_or(12).min(12);

    // Chart (0, 1) parallelized across threads
    let mut handles = Vec::new();
    for tid in 0..nthreads {
        let c = Arc::clone(&cfg);
        handles.push(thread::spawn(move || {
            let mut acc = Acc { lines: 0, sum: [EcK::Inf; 5] };
            let mut a_id = tid;
            while a_id < Q {
                let mut p = [FQ_ONE, FQ_ZERO, fq_from_id(a_id as u16), FQ_ZERO, FQ_ZERO];
                for b_id in 0..Q {
                    p[3] = fq_from_id(b_id as u16);
                    c.enum_p_last(&mut p, 4, 1, true, &mut acc);
                }
                a_id += nthreads;
            }
            acc
        }));
    }
    let mut global = Acc { lines: 0, sum: [EcK::Inf; 5] };
    for h in handles {
        let t = h.join().unwrap();
        global.lines += t.lines;
        for i in 0..5 { global.sum[i] = cfg.ec_k_add(global.sum[i], t.sum[i]); }
    }

    // Remaining 9 charts
    for p0 in 0..5 {
        for p1 in (p0 + 1)..5 {
            if p0 == 0 && p1 == 1 { continue; }
            let mut free = Vec::new();
            for c in (p0 + 1)..5 { if c != p1 { free.push(c); } }
            let mut p = [FQ_ZERO; 5];
            p[p0] = FQ_ONE;
            match free.len() {
                0 => if cfg.eval_t3(&p, &p, &p) == FQ_ZERO { cfg.solve_small_chart_p(&p, p1, &mut global); },
                1 => cfg.enum_p_last(&mut p, free[0], p1, false, &mut global),
                2 => for a_id in 0..Q {
                    p[free[0]] = fq_from_id(a_id as u16);
                    cfg.enum_p_last(&mut p, free[1], p1, false, &mut global);
                },
                3 => for a_id in 0..Q {
                    p[free[0]] = fq_from_id(a_id as u16);
                    for b_id in 0..Q {
                        p[free[1]] = fq_from_id(b_id as u16);
                        cfg.enum_p_last(&mut p, free[2], p1, false, &mut global);
                    }
                },
                _ => unreachable!(),
            }
        }
    }

    print!("{{\"lines\": {}, \"sigma\": [", global.lines);
    for i in 0..5 {
        match global.sum[i] {
            EcK::Inf => print!("null"),
            EcK::Pt(sx, sy) => {
                for c in 1..cfg.kn {
                    assert!(sx.c[c] == FQ_ZERO && sy.c[c] == FQ_ZERO, "sigma[{}] not F_q-rational", i);
                }
                print!("[{}, {}]", fq_to_id(sx.c[0]), fq_to_id(sy.c[0]));
            }
        }
        if i < 4 { print!(", "); }
    }
    println!("]}}");
}
