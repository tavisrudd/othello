/*
 * Exact Fano-surface fixed-line enumerator and Abel-Jacobi edge-map evaluator
 * over F_q (q = p or p^2) and extensions K = F_{q^n} (n <= 5).
 *
 * Design:
 *   - Enumerates every F_q-rational line on {T(c,c,c)=0} in P^4(F_q) across
 *     all 10 RREF pivot charts (p0, p1), visiting each line exactly once with
 *     zero heap allocations in hot loops.
 *   - Evaluates f_{i5}(L) in R_t(K) via the square-root-free K[eps]/(eps^2 - D)
 *     incidence formula, checking that every evaluated point lies on R_t(K).
 *   - Accumulates sigma_{h,i} = sum_L f_{i5}(L) in Jacobian coordinates on
 *     R_t(K) per OpenMP thread, then reduces and asserts sigma_{h,i} in R_t(F_q).
 */
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>

#define MAX_Q 2048
#define MAX_N 5

/* -------------------- Base field F_q -------------------- */
static int P_MOD, D0, NONRES, Q_SIZE, PRIM;
static uint16_t log_tab[MAX_Q];
static uint16_t exp_tab[2 * MAX_Q];
static uint16_t sqrt_tab[MAX_Q]; /* 0xFFFF if nonsquare */
static uint8_t c0_tab[MAX_Q], c1_tab[MAX_Q];

static inline uint16_t fq_add(uint16_t a, uint16_t b) {
    if (D0 == 1) {
        int s = a + b;
        return (uint16_t)(s >= P_MOD ? s - P_MOD : s);
    }
    int r0 = c0_tab[a] + c0_tab[b];
    if (r0 >= P_MOD) r0 -= P_MOD;
    int r1 = c1_tab[a] + c1_tab[b];
    if (r1 >= P_MOD) r1 -= P_MOD;
    return (uint16_t)(r0 + P_MOD * r1);
}

static inline uint16_t fq_sub(uint16_t a, uint16_t b) {
    if (D0 == 1) {
        int s = a - b;
        return (uint16_t)(s < 0 ? s + P_MOD : s);
    }
    int r0 = c0_tab[a] - c0_tab[b];
    if (r0 < 0) r0 += P_MOD;
    int r1 = c1_tab[a] - c1_tab[b];
    if (r1 < 0) r1 += P_MOD;
    return (uint16_t)(r0 + P_MOD * r1);
}

static inline uint16_t fq_neg(uint16_t a) {
    return fq_sub(0, a);
}

static inline uint16_t fq_mul(uint16_t a, uint16_t b) {
    if (!a || !b) return 0;
    return exp_tab[log_tab[a] + log_tab[b]];
}

static inline uint16_t fq_inv(uint16_t a) {
    assert(a != 0);
    return exp_tab[(Q_SIZE - 1) - log_tab[a]];
}

static inline uint16_t fq_div(uint16_t a, uint16_t b) {
    if (!a) return 0;
    assert(b != 0);
    return exp_tab[log_tab[a] + (Q_SIZE - 1) - log_tab[b]];
}

static uint16_t fq_mul_raw(uint16_t a, uint16_t b) {
    if (D0 == 1) return (uint16_t)((a * b) % P_MOD);
    int a0 = a % P_MOD, a1 = a / P_MOD;
    int b0 = b % P_MOD, b1 = b / P_MOD;
    int r0 = (a0 * b0 + NONRES * a1 * b1) % P_MOD;
    int r1 = (a0 * b1 + a1 * b0) % P_MOD;
    return (uint16_t)(r0 + P_MOD * r1);
}

static void init_fq(void) {
    Q_SIZE = (D0 == 1) ? P_MOD : (P_MOD * P_MOD);
    assert(Q_SIZE < MAX_Q);
    for (int i = 0; i < Q_SIZE; i++) {
        c0_tab[i] = (uint8_t)(i % P_MOD);
        c1_tab[i] = (uint8_t)(i / P_MOD);
        sqrt_tab[i] = 0xFFFF;
    }
    uint16_t cur = 1;
    for (int i = 0; i < Q_SIZE - 1; i++) {
        exp_tab[i] = cur;
        exp_tab[i + Q_SIZE - 1] = cur;
        log_tab[cur] = (uint16_t)i;
        cur = fq_mul_raw(cur, (uint16_t)PRIM);
    }
    assert(cur == 1);
    sqrt_tab[0] = 0;
    for (int i = 1; i < Q_SIZE; i++) {
        uint16_t sq = fq_mul((uint16_t)i, (uint16_t)i);
        if (sqrt_tab[sq] == 0xFFFF) sqrt_tab[sq] = (uint16_t)i;
    }
}

/* -------------------- Extension field K = F_{q^n} -------------------- */
static int KN;
static uint16_t K_MOD[MAX_N + 1];
static uint16_t FROB_MAT[MAX_N][MAX_N];

typedef struct {
    uint16_t c[MAX_N];
} fk_t;

static inline fk_t fk_zero(void) {
    fk_t r = {{0, 0, 0, 0, 0}};
    return r;
}

static inline fk_t fk_const(uint16_t v) {
    fk_t r = {{v, 0, 0, 0, 0}};
    return r;
}

static inline int fk_is_zero(fk_t a) {
    for (int i = 0; i < KN; i++) if (a.c[i]) return 0;
    return 1;
}

static inline int fk_eq(fk_t a, fk_t b) {
    for (int i = 0; i < KN; i++) if (a.c[i] != b.c[i]) return 0;
    return 1;
}

static inline fk_t fk_add(fk_t a, fk_t b) {
    fk_t r = {{0}};
    for (int i = 0; i < KN; i++) r.c[i] = fq_add(a.c[i], b.c[i]);
    return r;
}

static inline fk_t fk_sub(fk_t a, fk_t b) {
    fk_t r = {{0}};
    for (int i = 0; i < KN; i++) r.c[i] = fq_sub(a.c[i], b.c[i]);
    return r;
}

static inline fk_t fk_neg(fk_t a) {
    fk_t r = {{0}};
    for (int i = 0; i < KN; i++) r.c[i] = fq_neg(a.c[i]);
    return r;
}

static inline fk_t fk_smul(uint16_t s, fk_t a) {
    fk_t r = {{0}};
    if (!s) return r;
    for (int i = 0; i < KN; i++) r.c[i] = fq_mul(s, a.c[i]);
    return r;
}

static inline fk_t fk_mul(fk_t a, fk_t b) {
    uint16_t tmp[2 * MAX_N] = {0};
    for (int i = 0; i < KN; i++) {
        uint16_t ai = a.c[i];
        if (!ai) continue;
        for (int j = 0; j < KN; j++) {
            uint16_t bj = b.c[j];
            if (bj) tmp[i + j] = fq_add(tmp[i + j], fq_mul(ai, bj));
        }
    }
    for (int i = 2 * KN - 2; i >= KN; i--) {
        uint16_t ti = tmp[i];
        if (!ti) continue;
        int sh = i - KN;
        for (int j = 0; j < KN; j++) {
            if (K_MOD[j]) tmp[sh + j] = fq_sub(tmp[sh + j], fq_mul(ti, K_MOD[j]));
        }
    }
    fk_t r = {{0}};
    for (int i = 0; i < KN; i++) r.c[i] = tmp[i];
    return r;
}

static inline fk_t fk_sq(fk_t a) {
    return fk_mul(a, a);
}

static inline fk_t fk_frob(fk_t a) {
    fk_t r = {{0}};
    for (int i = 0; i < KN; i++) {
        uint16_t ai = a.c[i];
        if (!ai) continue;
        for (int j = 0; j < KN; j++) {
            uint16_t m = FROB_MAT[i][j];
            if (m) r.c[j] = fq_add(r.c[j], fq_mul(ai, m));
        }
    }
    return r;
}

static inline fk_t fk_inv(fk_t a) {
    if (KN == 1) return fk_const(fq_inv(a.c[0]));
    fk_t cur = fk_frob(a);
    fk_t prod = cur;
    for (int i = 2; i < KN; i++) {
        cur = fk_frob(cur);
        prod = fk_mul(prod, cur);
    }
    fk_t nrm = fk_mul(a, prod);
    assert(nrm.c[0] != 0);
    for (int i = 1; i < KN; i++) assert(nrm.c[i] == 0);
    return fk_smul(fq_inv(nrm.c[0]), prod);
}

static inline fk_t fk_div(fk_t a, fk_t b) {
    return fk_mul(a, fk_inv(b));
}

/* -------------------- Univariate polynomial roots over F_q (deg <= 6) -------------------- */
static inline int poly_deg(const uint16_t *p, int maxd) {
    while (maxd >= 0 && p[maxd] == 0) maxd--;
    return maxd;
}

static void poly_mod(const uint16_t *a, int da, const uint16_t *m, int dm, uint16_t *out, int *dout) {
    uint16_t r[16];
    for (int i = 0; i <= da; i++) r[i] = a[i];
    int dr = poly_deg(r, da);
    uint16_t ilc = fq_inv(m[dm]);
    while (dr >= dm) {
        uint16_t lead = fq_mul(r[dr], ilc);
        int sh = dr - dm;
        for (int i = 0; i <= dm; i++) {
            if (m[i]) r[sh + i] = fq_sub(r[sh + i], fq_mul(lead, m[i]));
        }
        dr = poly_deg(r, dr - 1);
    }
    *dout = dr;
    for (int i = 0; i <= dr; i++) out[i] = r[i];
}

static void poly_mulmod(const uint16_t *a, int da, const uint16_t *b, int db,
                        const uint16_t *m, int dm, uint16_t *out, int *dout) {
    uint16_t tmp[16] = {0};
    if (da < 0 || db < 0) { *dout = -1; return; }
    for (int i = 0; i <= da; i++) {
        if (!a[i]) continue;
        for (int j = 0; j <= db; j++) {
            if (b[j]) tmp[i + j] = fq_add(tmp[i + j], fq_mul(a[i], b[j]));
        }
    }
    poly_mod(tmp, da + db, m, dm, out, dout);
}

static void poly_powmod(const uint16_t *base, int db, int exp,
                        const uint16_t *m, int dm, uint16_t *out, int *dout) {
    uint16_t res[16] = {1};
    int dr = 0;
    uint16_t b[16];
    int dcur;
    poly_mod(base, db, m, dm, b, &dcur);
    while (exp > 0) {
        if (exp & 1) {
            uint16_t nxt[16];
            poly_mulmod(res, dr, b, dcur, m, dm, nxt, &dr);
            for (int i = 0; i <= dr; i++) res[i] = nxt[i];
        }
        exp >>= 1;
        if (exp > 0) {
            uint16_t nxt[16];
            poly_mulmod(b, dcur, b, dcur, m, dm, nxt, &dcur);
            for (int i = 0; i <= dcur; i++) b[i] = nxt[i];
        }
    }
    *dout = dr;
    for (int i = 0; i <= dr; i++) out[i] = res[i];
}

static void poly_gcd(const uint16_t *a, int da, const uint16_t *b, int db, uint16_t *out, int *dout) {
    uint16_t x[16], y[16], r[16];
    int dx = poly_deg(a, da), dy = poly_deg(b, db), dr;
    for (int i = 0; i <= dx; i++) x[i] = a[i];
    for (int i = 0; i <= dy; i++) y[i] = b[i];
    while (dy >= 0) {
        poly_mod(x, dx, y, dy, r, &dr);
        dx = dy;
        for (int i = 0; i <= dx; i++) x[i] = y[i];
        dy = dr;
        for (int i = 0; i <= dy; i++) y[i] = r[i];
    }
    if (dx >= 0) {
        uint16_t ilc = fq_inv(x[dx]);
        for (int i = 0; i <= dx; i++) x[i] = fq_mul(x[i], ilc);
    }
    *dout = dx;
    for (int i = 0; i <= dx; i++) out[i] = x[i];
}

static void poly_divexact(const uint16_t *a, int da, const uint16_t *b, int db, uint16_t *q, int *dq) {
    uint16_t r[16];
    for (int i = 0; i <= da; i++) r[i] = a[i];
    int out_d = da - db;
    for (int i = 0; i <= out_d; i++) q[i] = 0;
    uint16_t ilc = fq_inv(b[db]);
    for (int i = out_d; i >= 0; i--) {
        uint16_t c = fq_mul(r[i + db], ilc);
        q[i] = c;
        if (c) {
            for (int j = 0; j <= db; j++) {
                if (b[j]) r[i + j] = fq_sub(r[i + j], fq_mul(c, b[j]));
            }
        }
    }
    *dq = poly_deg(q, out_d);
}

static void split_squarefree(const uint16_t *g, int dg, uint16_t *roots, int *nroots) {
    if (dg <= 0) return;
    if (dg == 1) {
        roots[(*nroots)++] = fq_neg(fq_div(g[0], g[1]));
        return;
    }
    if (dg == 2) {
        uint16_t a = g[2], b = g[1], c = g[0];
        uint16_t disc = fq_sub(fq_mul(b, b), fq_mul(fq_mul(4, a), c));
        uint16_t sq = sqrt_tab[disc];
        assert(sq != 0xFFFF);
        uint16_t inv2a = fq_inv(fq_mul(2, a));
        uint16_t r1 = fq_mul(fq_sub(sq, b), inv2a);
        uint16_t r2 = fq_mul(fq_sub(fq_neg(sq), b), inv2a);
        roots[(*nroots)++] = r1;
        if (r2 != r1) roots[(*nroots)++] = r2;
        return;
    }
    for (int a = 0; a < Q_SIZE; a++) {
        uint16_t lin[2] = {(uint16_t)a, 1};
        uint16_t pw[16];
        int dp;
        poly_powmod(lin, 1, (Q_SIZE - 1) >> 1, g, dg, pw, &dp);
        if (dp < 0) { pw[0] = fq_neg(1); dp = 0; }
        else { pw[0] = fq_sub(pw[0], 1); dp = poly_deg(pw, dp); }
        uint16_t h[16];
        int dh;
        poly_gcd(g, dg, pw, dp, h, &dh);
        if (dh > 0 && dh < dg) {
            uint16_t q[16];
            int dq;
            poly_divexact(g, dg, h, dh, q, &dq);
            split_squarefree(h, dh, roots, nroots);
            split_squarefree(q, dq, roots, nroots);
            return;
        }
    }
    assert(0 && "Cantor-Zassenhaus failed");
}

static int poly_roots_fq(const uint16_t *f, int maxd, uint16_t *roots) {
    int df = poly_deg(f, maxd);
    if (df <= 0) return 0;
    if (df == 1) {
        roots[0] = fq_neg(fq_div(f[0], f[1]));
        return 1;
    }
    if (df == 2) {
        uint16_t a = f[2], b = f[1], c = f[0];
        uint16_t disc = fq_sub(fq_mul(b, b), fq_mul(fq_mul(4, a), c));
        uint16_t sq = sqrt_tab[disc];
        if (sq == 0xFFFF) return 0;
        uint16_t inv2a = fq_inv(fq_mul(2, a));
        uint16_t r1 = fq_mul(fq_sub(sq, b), inv2a);
        uint16_t r2 = fq_mul(fq_sub(fq_neg(sq), b), inv2a);
        roots[0] = r1;
        if (r2 != r1) { roots[1] = r2; return 2; }
        return 1;
    }
    uint16_t xpoly[2] = {0, 1};
    uint16_t xq[16];
    int dxq;
    poly_powmod(xpoly, 1, Q_SIZE, f, df, xq, &dxq);
    while (dxq < 1) xq[++dxq] = 0;
    xq[1] = fq_sub(xq[1], 1);
    dxq = poly_deg(xq, dxq);
    uint16_t g[16];
    int dg;
    poly_gcd(f, df, xq, dxq, g, &dg);
    int nroots = 0;
    split_squarefree(g, dg, roots, &nroots);
    return nroots;
}

/* -------------------- Problem data -------------------- */
static uint16_t MK_S, MK_TH, MK_K, MK_AL, MK_BE, MK_GA, MK_DE, MK_A, MK_B;
static uint16_t MK_HALF, MK_TH2, MK_K2, MK_K3A, MK_BE3, MK_THP3;
static fk_t BP[5][6];
static uint16_t TENS[5][5][5];
static uint8_t EDGE_GINV[6][6][2][6];

/* -------------------- Elliptic curve R_t(K) -------------------- */
typedef struct {
    fk_t x, y;
    int inf;
} ec_aff_t;

typedef struct {
    fk_t X, Y, Z;
    int inf;
} ec_jac_t;

static inline ec_aff_t ec_aff_inf(void) {
    ec_aff_t p; p.inf = 1; return p;
}

static inline ec_jac_t ec_jac_inf(void) {
    ec_jac_t p; p.inf = 1; return p;
}

static inline int ec_on_curve(ec_aff_t P) {
    if (P.inf) return 1;
    fk_t lhs = fk_sq(P.y);
    fk_t rhs = fk_add(fk_add(fk_mul(fk_sq(P.x), P.x), fk_smul(MK_A, P.x)), fk_const(MK_B));
    return fk_eq(lhs, rhs);
}

static inline ec_aff_t ec_aff_neg(ec_aff_t P) {
    if (P.inf) return P;
    P.y = fk_neg(P.y);
    return P;
}

static ec_aff_t ec_aff_add(ec_aff_t P, ec_aff_t Q) {
    if (P.inf) return Q;
    if (Q.inf) return P;
    fk_t lam;
    if (fk_eq(P.x, Q.x)) {
        if (fk_is_zero(fk_add(P.y, Q.y))) return ec_aff_inf();
        fk_t num = fk_add(fk_smul(3, fk_sq(P.x)), fk_const(MK_A));
        fk_t den = fk_smul(2, P.y);
        lam = fk_div(num, den);
    } else {
        lam = fk_div(fk_sub(Q.y, P.y), fk_sub(Q.x, P.x));
    }
    ec_aff_t R;
    R.inf = 0;
    R.x = fk_sub(fk_sub(fk_sq(lam), P.x), Q.x);
    R.y = fk_sub(fk_mul(lam, fk_sub(P.x, R.x)), P.y);
    return R;
}

static ec_jac_t ec_jac_double(ec_jac_t P) {
    if (P.inf || fk_is_zero(P.Y)) return ec_jac_inf();
    fk_t Y2 = fk_sq(P.Y);
    fk_t S = fk_smul(4, fk_mul(P.X, Y2));
    fk_t Z2 = fk_sq(P.Z);
    fk_t Z4 = fk_sq(Z2);
    fk_t M = fk_add(fk_smul(3, fk_sq(P.X)), fk_smul(MK_A, Z4));
    ec_jac_t R;
    R.inf = 0;
    R.X = fk_sub(fk_sq(M), fk_smul(2, S));
    R.Y = fk_sub(fk_mul(M, fk_sub(S, R.X)), fk_smul(8, fk_sq(Y2)));
    R.Z = fk_smul(2, fk_mul(P.Y, P.Z));
    return R;
}

static ec_jac_t ec_jac_add_mixed(ec_jac_t P, ec_aff_t Q) {
    if (Q.inf) return P;
    if (P.inf) {
        ec_jac_t R; R.X = Q.x; R.Y = Q.y; R.Z = fk_const(1); R.inf = 0;
        return R;
    }
    fk_t Z1Z1 = fk_sq(P.Z);
    fk_t U2 = fk_mul(Q.x, Z1Z1);
    fk_t S2 = fk_mul(Q.y, fk_mul(P.Z, Z1Z1));
    fk_t H = fk_sub(U2, P.X);
    fk_t r = fk_sub(S2, P.Y);
    if (fk_is_zero(H)) {
        if (fk_is_zero(r)) return ec_jac_double(P);
        return ec_jac_inf();
    }
    fk_t HH = fk_sq(H);
    fk_t HHH = fk_mul(H, HH);
    fk_t V = fk_mul(P.X, HH);
    ec_jac_t R;
    R.inf = 0;
    R.X = fk_sub(fk_sub(fk_sq(r), HHH), fk_smul(2, V));
    R.Y = fk_sub(fk_mul(r, fk_sub(V, R.X)), fk_mul(P.Y, HHH));
    R.Z = fk_mul(P.Z, H);
    return R;
}

static ec_aff_t ec_jac_to_aff(ec_jac_t P) {
    if (P.inf) return ec_aff_inf();
    fk_t zi = fk_inv(P.Z);
    fk_t zi2 = fk_sq(zi);
    fk_t zi3 = fk_mul(zi2, zi);
    ec_aff_t R;
    R.inf = 0;
    R.x = fk_mul(P.X, zi2);
    R.y = fk_mul(P.Y, zi3);
    assert(ec_on_curve(R));
    return R;
}

/* -------------------- Edge map f45 via K[eps]/(eps^2 - D) -------------------- */
static inline void abxyw(const fk_t X[6], fk_t out[5]) {
    out[0] = fk_smul(MK_HALF, fk_add(X[0], X[1])); /* a */
    out[1] = fk_smul(MK_HALF, fk_add(X[2], X[3])); /* b */
    out[2] = fk_smul(MK_HALF, fk_sub(X[0], X[1])); /* x */
    out[3] = fk_smul(MK_HALF, fk_sub(X[2], X[3])); /* y */
    out[4] = fk_smul(MK_HALF, fk_sub(X[4], X[5])); /* w */
}

static inline void LyLw(fk_t a, fk_t b, fk_t *Ly, fk_t *Lw) {
    *Ly = fk_add(fk_smul(MK_TH, a), fk_smul(MK_THP3, b));
    *Lw = fk_neg(fk_add(fk_smul(MK_THP3, a), fk_smul(3, b)));
}

static int eval_single_point(const fk_t c1[5], const fk_t c2[5], fk_t mu, fk_t nu, ec_aff_t *out) {
    fk_t a = fk_add(fk_mul(mu, c1[0]), fk_mul(nu, c2[0]));
    fk_t b = fk_add(fk_mul(mu, c1[1]), fk_mul(nu, c2[1]));
    fk_t x = fk_add(fk_mul(mu, c1[2]), fk_mul(nu, c2[2]));
    fk_t y = fk_add(fk_mul(mu, c1[3]), fk_mul(nu, c2[3]));
    fk_t w = fk_add(fk_mul(mu, c1[4]), fk_mul(nu, c2[4]));
    fk_t Ly, Lw;
    LyLw(a, b, &Ly, &Lw);
    if (fk_is_zero(Lw)) return 0;
    fk_t il = fk_inv(Lw);
    fk_t xn = fk_mul(x, il), yn = fk_mul(y, il), wn = fk_mul(w, il);
    fk_t u = fk_smul(MK_TH, xn);
    fk_t r = fk_add(wn, fk_mul(u, yn));
    fk_t u2 = fk_sq(u);
    out->inf = 0;
    out->x = fk_smul(MK_K2, fk_add(fk_smul(MK_AL, u2), fk_const(MK_BE3)));
    out->y = fk_smul(MK_K3A, r);
    assert(ec_on_curve(*out));
    return 1;
}

/* Returns 1 on success, 0 if degenerate. */
static int eval_f45(const fk_t V1[6], const fk_t V2[6], ec_aff_t *out) {
    fk_t c1[5], c2[5];
    abxyw(V1, c1);
    abxyw(V2, c2);
    fk_t m01 = fk_sub(fk_mul(c1[0], c2[1]), fk_mul(c1[1], c2[0]));
    fk_t m02 = fk_sub(fk_mul(c1[0], c2[2]), fk_mul(c1[2], c2[0]));
    fk_t m12 = fk_sub(fk_mul(c1[1], c2[2]), fk_mul(c1[2], c2[1]));
    if (fk_is_zero(m01) && fk_is_zero(m02) && fk_is_zero(m12)) return 0;

    fk_t Ly1, Lw1, Ly2, Lw2;
    LyLw(c1[0], c1[1], &Ly1, &Lw1);
    LyLw(c2[0], c2[1], &Ly2, &Lw2);

    fk_t A = fk_sub(fk_mul(Ly1, Lw1), fk_smul(MK_TH2, fk_sq(c1[2])));
    fk_t C = fk_sub(fk_mul(Ly2, Lw2), fk_smul(MK_TH2, fk_sq(c2[2])));
    fk_t Bq = fk_sub(fk_add(fk_mul(Ly1, Lw2), fk_mul(Ly2, Lw1)),
                     fk_smul(2, fk_smul(MK_TH2, fk_mul(c1[2], c2[2]))));
    fk_t D = fk_sub(fk_sq(Bq), fk_smul(4, fk_mul(A, C)));
    if (fk_is_zero(D)) return 0;

    if (fk_is_zero(A)) {
        ec_aff_t P1, P2;
        if (!eval_single_point(c1, c2, fk_const(1), fk_zero(), &P1)) return 0;
        fk_t mu2 = fk_is_zero(C) ? fk_zero() : C;
        fk_t nu2 = fk_is_zero(C) ? fk_const(1) : fk_neg(Bq);
        if (!eval_single_point(c1, c2, mu2, nu2, &P2)) return 0;
        *out = ec_aff_add(P1, P2);
        return 1;
    }

    /* mu = mu0 + mu1 * eps, eps^2 = D, nu = 1 */
    fk_t inv2A = fk_inv(fk_smul(2, A));
    fk_t mu0 = fk_mul(fk_neg(Bq), inv2A);
    fk_t mu1 = inv2A;

    /* Lw(mu) = w0 + w1 * eps */
    fk_t w0 = fk_add(fk_mul(mu0, Lw1), Lw2);
    fk_t w1 = fk_mul(mu1, Lw1);
    fk_t nrm = fk_sub(fk_sq(w0), fk_mul(D, fk_sq(w1)));
    if (fk_is_zero(nrm)) return 0;
    fk_t inrm = fk_inv(nrm);
    fk_t il0 = fk_mul(w0, inrm);
    fk_t il1 = fk_neg(fk_mul(w1, inrm));

    /* x, y, w in K[eps] */
    fk_t x0 = fk_add(fk_mul(mu0, c1[2]), c2[2]), x1 = fk_mul(mu1, c1[2]);
    fk_t y0 = fk_add(fk_mul(mu0, c1[3]), c2[3]), y1 = fk_mul(mu1, c1[3]);
    fk_t ww0 = fk_add(fk_mul(mu0, c1[4]), c2[4]), ww1 = fk_mul(mu1, c1[4]);

    /* Multiply by il = il0 + il1*eps */
    fk_t xn0 = fk_add(fk_mul(x0, il0), fk_mul(D, fk_mul(x1, il1)));
    fk_t xn1 = fk_add(fk_mul(x0, il1), fk_mul(x1, il0));
    fk_t yn0 = fk_add(fk_mul(y0, il0), fk_mul(D, fk_mul(y1, il1)));
    fk_t yn1 = fk_add(fk_mul(y0, il1), fk_mul(y1, il0));
    fk_t wn0 = fk_add(fk_mul(ww0, il0), fk_mul(D, fk_mul(ww1, il1)));
    fk_t wn1 = fk_add(fk_mul(ww0, il1), fk_mul(ww1, il0));

    /* u = theta * xn */
    fk_t u0 = fk_smul(MK_TH, xn0), u1 = fk_smul(MK_TH, xn1);
    /* r = wn + u * yn */
    fk_t r0 = fk_add(wn0, fk_add(fk_mul(u0, yn0), fk_mul(D, fk_mul(u1, yn1))));
    fk_t r1 = fk_add(wn1, fk_add(fk_mul(u0, yn1), fk_mul(u1, yn0)));
    /* u^2 */
    fk_t u2_0 = fk_add(fk_sq(u0), fk_mul(D, fk_sq(u1)));
    fk_t u2_1 = fk_smul(2, fk_mul(u0, u1));

    /* P = (X0 + X1*eps, Y0 + Y1*eps) */
    fk_t X0 = fk_smul(MK_K2, fk_add(fk_smul(MK_AL, u2_0), fk_const(MK_BE3)));
    fk_t X1 = fk_smul(MK_K2, fk_smul(MK_AL, u2_1));
    fk_t Y0 = fk_smul(MK_K3A, r0);
    fk_t Y1 = fk_smul(MK_K3A, r1);

    if (fk_is_zero(X1)) {
        if (fk_is_zero(Y0)) {
            *out = ec_aff_inf();
            return 1;
        }
        ec_aff_t P = {X0, Y0, 0};
        assert(ec_on_curve(P));
        *out = ec_aff_add(P, P);
        return 1;
    }
    fk_t lam = fk_div(Y1, X1);
    out->inf = 0;
    out->x = fk_sub(fk_sq(lam), fk_smul(2, X0));
    out->y = fk_sub(fk_mul(lam, fk_sub(X0, out->x)), Y0);
    assert(ec_on_curve(*out));
    return 1;
}

static inline void act_perm(const uint8_t g[6], const fk_t V[6], fk_t out[6]) {
    for (int q = 0; q < 6; q++) out[g[q]] = V[q];
}

static int eval_fij(int i, int j, const fk_t V1[6], const fk_t V2[6], ec_aff_t *out,
                    uint64_t *n_direct, uint64_t *n_degen) {
    int pairs[2][3] = {{i, j, 1}, {j, i, -1}};
    for (int p = 0; p < 2; p++) {
        int a = pairs[p][0], b = pairs[p][1], sgn = pairs[p][2];
        for (int k = 0; k < 2; k++) {
            fk_t W1[6], W2[6];
            act_perm(EDGE_GINV[a][b][k], V1, W1);
            act_perm(EDGE_GINV[a][b][k], V2, W2);
            if (eval_f45(W1, W2, out)) {
                if (sgn < 0) *out = ec_aff_neg(*out);
                (*n_direct)++;
                return 1;
            }
            (*n_degen)++;
        }
    }
    return 0;
}

static int eval_fi5(int i, const fk_t V1[6], const fk_t V2[6], ec_aff_t *out,
                    uint64_t *n_direct, uint64_t *n_degen, uint64_t *n_tri) {
    if (eval_fij(i, 5, V1, V2, out, n_direct, n_degen)) return 1;
    for (int j = 0; j < 5; j++) {
        if (j == i) continue;
        ec_aff_t p1, p2;
        if (eval_fij(i, j, V1, V2, &p1, n_direct, n_degen) &&
            eval_fij(j, 5, V1, V2, &p2, n_direct, n_degen)) {
            *out = ec_aff_add(p1, p2);
            (*n_tri)++;
            return 1;
        }
    }
    /* General BFS on K_6 for any non-degenerate path from i to 5 */
    int vis[6] = {0};
    ec_aff_t dist[6];
    int q[6], qh = 0, qt = 0;
    vis[i] = 1;
    dist[i] = ec_aff_inf();
    q[qt++] = i;
    while (qh < qt) {
        int u = q[qh++];
        for (int v = 0; v < 6; v++) {
            if (vis[v]) continue;
            ec_aff_t e;
            if (eval_fij(u, v, V1, V2, &e, n_direct, n_degen)) {
                vis[v] = 1;
                dist[v] = ec_aff_add(dist[u], e);
                if (v == 5) {
                    *out = dist[5];
                    (*n_tri)++;
                    return 1;
                }
                q[qt++] = v;
            }
        }
    }
    return 0;
}

/* -------------------- Cubic tensor helpers -------------------- */
static inline uint16_t eval_T3(const uint16_t P[5], const uint16_t Q[5], const uint16_t R[5]) {
    uint16_t acc = 0;
    for (int a = 0; a < 5; a++) {
        if (!P[a]) continue;
        uint16_t s1 = 0;
        for (int b = 0; b < 5; b++) {
            if (!Q[b]) continue;
            uint16_t s2 = 0;
            for (int c = 0; c < 5; c++) {
                if (R[c] && TENS[a][b][c]) s2 = fq_add(s2, fq_mul(TENS[a][b][c], R[c]));
            }
            if (s2) s1 = fq_add(s1, fq_mul(Q[b], s2));
        }
        if (s1) acc = fq_add(acc, fq_mul(P[a], s1));
    }
    return acc;
}

static inline void lift_vec(const uint16_t P[5], fk_t V[6]) {
    for (int q = 0; q < 6; q++) V[q] = fk_zero();
    for (int j = 0; j < 5; j++) {
        uint16_t pj = P[j];
        if (!pj) continue;
        for (int q = 0; q < 6; q++) {
            V[q] = fk_add(V[q], fk_smul(pj, BP[j][q]));
        }
    }
}

typedef struct {
    uint64_t lines;
    uint64_t direct, degen, tri;
    uint64_t tri_tests, tri_fails;
    ec_jac_t sum[5];
} thread_acc_t;

static int COORD_MASK = 31; /* bitmask of coordinates 0..4 to evaluate */
static int DO_TRI_CHECK = 0;

static void process_line(const uint16_t P[5], const uint16_t Q[5], thread_acc_t *acc) {
    assert(eval_T3(P, P, P) == 0);
    assert(eval_T3(P, P, Q) == 0);
    assert(eval_T3(P, Q, Q) == 0);
    assert(eval_T3(Q, Q, Q) == 0);
    acc->lines++;
    if (!COORD_MASK) return;

    fk_t V1[6], V2[6];
    lift_vec(P, V1);
    lift_vec(Q, V2);
    for (int i = 0; i < 5; i++) {
        if (!(COORD_MASK & (1 << i))) continue;
        ec_aff_t val;
        int ok = eval_fi5(i, V1, V2, &val, &acc->direct, &acc->degen, &acc->tri);
        if (!ok) {
            fprintf(stderr, "UNRESOLVED line for i=%d: P=(%u,%u,%u,%u,%u) Q=(%u,%u,%u,%u,%u)\n",
                    i, P[0], P[1], P[2], P[3], P[4], Q[0], Q[1], Q[2], Q[3], Q[4]);
            assert(0 && "no route for f_{i5}");
        }
        acc->sum[i] = ec_jac_add_mixed(acc->sum[i], val);
    }
    if (DO_TRI_CHECK && acc->tri_tests < 20) {
        ec_aff_t p01, p12, p20;
        uint64_t d1 = 0, d2 = 0;
        if (eval_fij(0, 1, V1, V2, &p01, &d1, &d2) &&
            eval_fij(1, 2, V1, V2, &p12, &d1, &d2) &&
            eval_fij(2, 0, V1, V2, &p20, &d1, &d2)) {
            ec_aff_t s = ec_aff_add(ec_aff_add(p01, p12), p20);
            acc->tri_tests++;
            if (!s.inf) acc->tri_fails++;
        }
    }
}

/* -------------------- Chart (0,1) fast resultant solver -------------------- */
/* Solve q(x,y) = 0, c(x,y) = 0 where:
 *   q(x,y) = A2*y^2 + (A11*x + A10)*y + (A02*x^2 + A01*x + A00)
 *   c(x,y) = B3*y^3 + (B21*x + B20)*y^2 + (B12*x^2 + B11*x + B10)*y + (B03*x^3 + B02*x^2 + B01*x + B00)
 */
static void solve_quad_cubic_2d(
    uint16_t A2, const uint16_t A1[2], const uint16_t A0[3],
    uint16_t B3, const uint16_t B2[2], const uint16_t B1[3], const uint16_t B0[4],
    uint16_t out_x[32], uint16_t out_y[32], int *nsol,
    int *used_fallback,
    /* callback for fallback when R(x) == 0 identically (could have >32 sols) */
    const uint16_t P[5], int x_idx, int y_idx, int z_idx,
    uint16_t cz_x, uint16_t cz_y, uint16_t cz_0, thread_acc_t *acc
) {
    *nsol = 0;
    *used_fallback = 0;

    /* Helper lambda via inline eval: emit (x, y) -> Q */
    #define EMIT_XY(xv, yv) do { \
        uint16_t _Q[5] = {0, 1, 0, 0, 0}; \
        _Q[x_idx] = (xv); _Q[y_idx] = (yv); \
        _Q[z_idx] = fq_add(fq_add(fq_mul(cz_x, (xv)), fq_mul(cz_y, (yv))), cz_0); \
        process_line(P, _Q, acc); \
    } while (0)

    #define EVAL_C_AT(xv, yv) ( \
        fq_add(fq_mul(B3, fq_mul(fq_mul((yv),(yv)), (yv))), \
        fq_add(fq_mul(fq_add(fq_mul(B2[1],(xv)), B2[0]), fq_mul((yv),(yv))), \
        fq_add(fq_mul(fq_add(fq_mul(fq_add(fq_mul(B1[2],(xv)), B1[1]),(xv)), B1[0]), (yv)), \
               fq_add(fq_mul(fq_add(fq_mul(fq_add(fq_mul(B0[3],(xv)), B0[2]),(xv)), B0[1]),(xv)), B0[0])))))

    if (A2 == 0) {
        /* q(x,y) = A1(x)*y + A0(x) */
        if (A1[0] == 0 && A1[1] == 0) {
            if (A0[0] == 0 && A0[1] == 0 && A0[2] == 0) {
                /* q == 0 identically: loop all x in F_q, solve cubic in y */
                *used_fallback = 1;
                for (int x = 0; x < Q_SIZE; x++) {
                    uint16_t xv = (uint16_t)x;
                    uint16_t cy[4] = {
                        fq_add(fq_mul(fq_add(fq_mul(fq_add(fq_mul(B0[3],xv), B0[2]),xv), B0[1]),xv), B0[0]),
                        fq_add(fq_mul(fq_add(fq_mul(B1[2],xv), B1[1]),xv), B1[0]),
                        fq_add(fq_mul(B2[1],xv), B2[0]),
                        B3
                    };
                    if (poly_deg(cy, 3) < 0) {
                        for (int y = 0; y < Q_SIZE; y++) EMIT_XY(xv, (uint16_t)y);
                    } else {
                        uint16_t ys[4];
                        int ny = poly_roots_fq(cy, 3, ys);
                        for (int k = 0; k < ny; k++) EMIT_XY(xv, ys[k]);
                    }
                }
                return;
            }
            /* A0(x) = 0 has <= 2 roots */
            uint16_t xs[3];
            int nx = poly_roots_fq(A0, 2, xs);
            for (int ix = 0; ix < nx; ix++) {
                uint16_t xv = xs[ix];
                uint16_t cy[4] = {
                    fq_add(fq_mul(fq_add(fq_mul(fq_add(fq_mul(B0[3],xv), B0[2]),xv), B0[1]),xv), B0[0]),
                    fq_add(fq_mul(fq_add(fq_mul(B1[2],xv), B1[1]),xv), B1[0]),
                    fq_add(fq_mul(B2[1],xv), B2[0]),
                    B3
                };
                if (poly_deg(cy, 3) < 0) {
                    for (int y = 0; y < Q_SIZE; y++) EMIT_XY(xv, (uint16_t)y);
                } else {
                    uint16_t ys[4];
                    int ny = poly_roots_fq(cy, 3, ys);
                    for (int k = 0; k < ny; k++) EMIT_XY(xv, ys[k]);
                }
            }
            return;
        }
        /* A1(x) != 0: fallback scan over all x is rare (O(q) points P), exact and simple! */
        *used_fallback = 1;
        for (int x = 0; x < Q_SIZE; x++) {
            uint16_t xv = (uint16_t)x;
            uint16_t a1 = fq_add(fq_mul(A1[1], xv), A1[0]);
            uint16_t a0 = fq_add(fq_mul(fq_add(fq_mul(A0[2], xv), A0[1]), xv), A0[0]);
            if (a1 == 0) {
                if (a0 != 0) continue;
                uint16_t cy[4] = {
                    fq_add(fq_mul(fq_add(fq_mul(fq_add(fq_mul(B0[3],xv), B0[2]),xv), B0[1]),xv), B0[0]),
                    fq_add(fq_mul(fq_add(fq_mul(B1[2],xv), B1[1]),xv), B1[0]),
                    fq_add(fq_mul(B2[1],xv), B2[0]),
                    B3
                };
                if (poly_deg(cy, 3) < 0) {
                    for (int y = 0; y < Q_SIZE; y++) EMIT_XY(xv, (uint16_t)y);
                } else {
                    uint16_t ys[4];
                    int ny = poly_roots_fq(cy, 3, ys);
                    for (int k = 0; k < ny; k++) EMIT_XY(xv, ys[k]);
                }
            } else {
                uint16_t yv = fq_neg(fq_div(a0, a1));
                if (EVAL_C_AT(xv, yv) == 0) EMIT_XY(xv, yv);
            }
        }
        return;
    }

    /* Generic case: A2 != 0 (constant).
     * Step 1: c1 = c - (B3/A2)*y*q = C2(x)*y^2 + C1(x)*y + C0(x)
     */
    uint16_t iA2 = fq_inv(A2);
    uint16_t f1 = fq_mul(B3, iA2);
    uint16_t C2[2] = { fq_sub(B2[0], fq_mul(f1, A1[0])), fq_sub(B2[1], fq_mul(f1, A1[1])) };
    uint16_t C1[3] = {
        fq_sub(B1[0], fq_mul(f1, A0[0])),
        fq_sub(B1[1], fq_mul(f1, A0[1])),
        fq_sub(B1[2], fq_mul(f1, A0[2]))
    };
    /* Step 2: r = c1 - (C2(x)/A2)*q = R1(x)*y + R0(x) */
    uint16_t f2[2] = { fq_mul(C2[0], iA2), fq_mul(C2[1], iA2) };
    uint16_t R1[3] = { C1[0], C1[1], C1[2] };
    /* R1 -= f2 * A1 */
    R1[0] = fq_sub(R1[0], fq_mul(f2[0], A1[0]));
    R1[1] = fq_sub(R1[1], fq_add(fq_mul(f2[0], A1[1]), fq_mul(f2[1], A1[0])));
    R1[2] = fq_sub(R1[2], fq_mul(f2[1], A1[1]));

    uint16_t R0[4] = { B0[0], B0[1], B0[2], B0[3] };
    /* R0 -= f2 * A0 */
    R0[0] = fq_sub(R0[0], fq_mul(f2[0], A0[0]));
    R0[1] = fq_sub(R0[1], fq_add(fq_mul(f2[0], A0[1]), fq_mul(f2[1], A0[0])));
    R0[2] = fq_sub(R0[2], fq_add(fq_mul(f2[0], A0[2]), fq_mul(f2[1], A0[1])));
    R0[3] = fq_sub(R0[3], fq_mul(f2[1], A0[2]));

    /* Step 3: Res(x) = A2 * R0^2 - A1 * R1 * R0 + A0 * R1^2 (degree <= 6) */
    uint16_t R0sq[7] = {0}, R1sq[5] = {0}, R01[6] = {0}, Res[7] = {0};
    for (int i = 0; i <= 3; i++) if (R0[i])
        for (int j = 0; j <= 3; j++) if (R0[j])
            R0sq[i + j] = fq_add(R0sq[i + j], fq_mul(R0[i], R0[j]));
    for (int i = 0; i <= 2; i++) if (R1[i])
        for (int j = 0; j <= 2; j++) if (R1[j])
            R1sq[i + j] = fq_add(R1sq[i + j], fq_mul(R1[i], R1[j]));
    for (int i = 0; i <= 3; i++) if (R0[i])
        for (int j = 0; j <= 2; j++) if (R1[j])
            R01[i + j] = fq_add(R01[i + j], fq_mul(R0[i], R1[j]));

    for (int i = 0; i <= 6; i++) Res[i] = fq_mul(A2, R0sq[i]);
    for (int i = 0; i <= 1; i++) if (A1[i])
        for (int j = 0; j <= 5; j++) if (R01[j])
            Res[i + j] = fq_sub(Res[i + j], fq_mul(A1[i], R01[j]));
    for (int i = 0; i <= 2; i++) if (A0[i])
        for (int j = 0; j <= 4; j++) if (R1sq[j])
            Res[i + j] = fq_add(Res[i + j], fq_mul(A0[i], R1sq[j]));

    int dRes = poly_deg(Res, 6);
    if (dRes < 0) {
        /* Shared factor between q and c: rare fallback scan over x in F_q */
        *used_fallback = 1;
        for (int x = 0; x < Q_SIZE; x++) {
            uint16_t xv = (uint16_t)x;
            uint16_t qy[3] = {
                fq_add(fq_mul(fq_add(fq_mul(A0[2], xv), A0[1]), xv), A0[0]),
                fq_add(fq_mul(A1[1], xv), A1[0]),
                A2
            };
            uint16_t ys[2];
            int ny = poly_roots_fq(qy, 2, ys);
            for (int k = 0; k < ny; k++) {
                if (EVAL_C_AT(xv, ys[k]) == 0) EMIT_XY(xv, ys[k]);
            }
        }
        return;
    }

    uint16_t xs[7];
    int nx = poly_roots_fq(Res, dRes, xs);
    for (int ix = 0; ix < nx; ix++) {
        uint16_t xv = xs[ix];
        uint16_t qy[3] = {
            fq_add(fq_mul(fq_add(fq_mul(A0[2], xv), A0[1]), xv), A0[0]),
            fq_add(fq_mul(A1[1], xv), A1[0]),
            A2
        };
        uint16_t ys[2];
        int ny = poly_roots_fq(qy, 2, ys);
        for (int k = 0; k < ny; k++) {
            if (EVAL_C_AT(xv, ys[k]) == 0) EMIT_XY(xv, ys[k]);
        }
    }
    #undef EMIT_XY
    #undef EVAL_C_AT
}

static void solve_chart01_for_P(const uint16_t P[5], thread_acc_t *acc) {
    /* Q = (0, 1, d, e, f).
     * Linear: L(d,e,f) = sum_{c=1..4} l_c Q_c = l1 + l2*d + l3*e + l4*f = 0,
     * where l_c = sum_{a,b} T[a][b][c] P[a] P[b].
     */
    uint16_t lin[5] = {0};
    uint16_t quad[5][5] = {{0}}; /* M[b][c] = sum_a T[a][b][c] P[a] */
    for (int a = 0; a < 5; a++) {
        uint16_t pa = P[a];
        if (!pa) continue;
        for (int b = 0; b < 5; b++) {
            for (int c = 0; c < 5; c++) {
                uint16_t t = TENS[a][b][c];
                if (t) quad[b][c] = fq_add(quad[b][c], fq_mul(pa, t));
            }
        }
    }
    for (int b = 0; b < 5; b++) {
        uint16_t pb = P[b];
        if (!pb) continue;
        for (int c = 1; c < 5; c++) {
            if (quad[b][c]) lin[c] = fq_add(lin[c], fq_mul(pb, quad[b][c]));
        }
    }

    int z_idx = -1;
    for (int c = 4; c >= 2; c--) {
        if (lin[c] != 0) { z_idx = c; break; }
    }
    if (z_idx < 0) {
        if (lin[1] != 0) return;
        assert(0 && "singular point on smooth cubic");
    }
    int x_idx = (z_idx == 2) ? 3 : 2;
    int y_idx = (z_idx == 4) ? 3 : 4;
    if (x_idx == y_idx) y_idx = 3; /* ensure {x_idx, y_idx, z_idx} = {2, 3, 4} */
    /* Explicit clean assignment */
    if (z_idx == 4) { x_idx = 2; y_idx = 3; }
    else if (z_idx == 3) { x_idx = 2; y_idx = 4; }
    else { x_idx = 3; y_idx = 4; }

    /* z = cz_x * x + cz_y * y + cz_0 */
    uint16_t ilz = fq_inv(lin[z_idx]);
    uint16_t cz_x = fq_neg(fq_mul(lin[x_idx], ilz));
    uint16_t cz_y = fq_neg(fq_mul(lin[y_idx], ilz));
    uint16_t cz_0 = fq_neg(fq_mul(lin[1], ilz));

    /* Basis vectors for Q(x, y) = v0 + x*vx + y*vy */
    uint16_t v0[5] = {0, 1, 0, 0, 0}; v0[z_idx] = cz_0;
    uint16_t vx[5] = {0, 0, 0, 0, 0}; vx[x_idx] = 1; vx[z_idx] = cz_x;
    uint16_t vy[5] = {0, 0, 0, 0, 0}; vy[y_idx] = 1; vy[z_idx] = cz_y;

    /* Helper: M(u, v) = sum_{b,c} quad[b][c] u[b] v[c] */
    #define EVAL_M(u, v) ({ \
        uint16_t _s = 0; \
        for (int _b = 1; _b < 5; _b++) if ((u)[_b]) { \
            uint16_t _t = 0; \
            for (int _c = 1; _c < 5; _c++) if ((v)[_c] && quad[_b][_c]) \
                _t = fq_add(_t, fq_mul(quad[_b][_c], (v)[_c])); \
            if (_t) _s = fq_add(_s, fq_mul((u)[_b], _t)); \
        } \
        _s; \
    })

    /* q(x,y) = M(v0 + x*vx + y*vy, v0 + x*vx + y*vy) */
    uint16_t A2 = EVAL_M(vy, vy);
    uint16_t A1[2] = { fq_mul(2, EVAL_M(v0, vy)), fq_mul(2, EVAL_M(vx, vy)) };
    uint16_t A0[3] = { EVAL_M(v0, v0), fq_mul(2, EVAL_M(v0, vx)), EVAL_M(vx, vx) };
    #undef EVAL_M

    /* c(x,y) = T(v0 + x*vx + y*vy, ..., ...) */
    uint16_t B3 = eval_T3(vy, vy, vy);
    uint16_t B2[2] = { fq_mul(3, eval_T3(v0, vy, vy)), fq_mul(3, eval_T3(vx, vy, vy)) };
    uint16_t B1[3] = {
        fq_mul(3, eval_T3(v0, v0, vy)),
        fq_mul(6, eval_T3(v0, vx, vy)),
        fq_mul(3, eval_T3(vx, vx, vy))
    };
    uint16_t B0[4] = {
        eval_T3(v0, v0, v0),
        fq_mul(3, eval_T3(v0, v0, vx)),
        fq_mul(3, eval_T3(v0, vx, vx)),
        eval_T3(vx, vx, vx)
    };

    uint16_t ox[32], oy[32];
    int nsol, fb;
    solve_quad_cubic_2d(A2, A1, A0, B3, B2, B1, B0, ox, oy, &nsol, &fb,
                        P, x_idx, y_idx, z_idx, cz_x, cz_y, cz_0, acc);
}

/* -------------------- Remaining 9 RREF charts (m_Q <= 2) -------------------- */
static void solve_small_chart_for_P(const uint16_t P[5], int p1, thread_acc_t *acc) {
    int mQ = 4 - p1;
    if (mQ == 0) {
        uint16_t Q[5] = {0, 0, 0, 0, 1};
        if (eval_T3(P, P, Q) == 0 && eval_T3(P, Q, Q) == 0 && eval_T3(Q, Q, Q) == 0)
            process_line(P, Q, acc);
        return;
    }
    if (mQ == 1) {
        /* Q = e_3 + u * e_4 */
        uint16_t v0[5] = {0, 0, 0, 1, 0};
        uint16_t vu[5] = {0, 0, 0, 0, 1};
        uint16_t l0 = eval_T3(P, P, v0), l1 = eval_T3(P, P, vu);
        if (l1 != 0) {
            uint16_t u = fq_neg(fq_div(l0, l1));
            uint16_t Q[5] = {0, 0, 0, 1, u};
            if (eval_T3(P, Q, Q) == 0 && eval_T3(Q, Q, Q) == 0) process_line(P, Q, acc);
        } else if (l0 == 0) {
            for (int u = 0; u < Q_SIZE; u++) {
                uint16_t Q[5] = {0, 0, 0, 1, (uint16_t)u};
                if (eval_T3(P, Q, Q) == 0 && eval_T3(Q, Q, Q) == 0) process_line(P, Q, acc);
            }
        }
        return;
    }
    /* mQ == 2: p1 == 2, Q = (0, 0, 1, u, v) */
    uint16_t v0[5] = {0, 0, 1, 0, 0};
    uint16_t vu[5] = {0, 0, 0, 1, 0};
    uint16_t vv[5] = {0, 0, 0, 0, 1};
    uint16_t l0 = eval_T3(P, P, v0), lu = eval_T3(P, P, vu), lv = eval_T3(P, P, vv);
    if (lv != 0 || lu != 0) {
        /* Eliminate one variable, solve quadratic T(P,Q,Q)=0 in the other */
        int elim_v = (lv != 0);
        uint16_t inv_e = fq_inv(elim_v ? lv : lu);
        uint16_t c0 = fq_neg(fq_mul(l0, inv_e));
        uint16_t c1 = fq_neg(fq_mul(elim_v ? lu : lv, inv_e));
        uint16_t b0[5] = {0, 0, 1, 0, 0};
        uint16_t b1[5] = {0, 0, 0, 0, 0};
        if (elim_v) { b0[4] = c0; b1[3] = 1; b1[4] = c1; }
        else        { b0[3] = c0; b1[4] = 1; b1[3] = c1; }
        uint16_t qpoly[3] = {
            eval_T3(P, b0, b0),
            fq_mul(2, eval_T3(P, b0, b1)),
            eval_T3(P, b1, b1)
        };
        if (poly_deg(qpoly, 2) < 0) {
            /* Solve cubic G(b0 + t*b1) = 0 */
            uint16_t cpoly[4] = {
                eval_T3(b0, b0, b0),
                fq_mul(3, eval_T3(b0, b0, b1)),
                fq_mul(3, eval_T3(b0, b1, b1)),
                eval_T3(b1, b1, b1)
            };
            if (poly_deg(cpoly, 3) < 0) {
                for (int t = 0; t < Q_SIZE; t++) {
                    uint16_t Q[5];
                    for (int k = 0; k < 5; k++) Q[k] = fq_add(b0[k], fq_mul((uint16_t)t, b1[k]));
                    process_line(P, Q, acc);
                }
            } else {
                uint16_t ts[4];
                int nt = poly_roots_fq(cpoly, 3, ts);
                for (int k = 0; k < nt; k++) {
                    uint16_t Q[5];
                    for (int c = 0; c < 5; c++) Q[c] = fq_add(b0[c], fq_mul(ts[k], b1[c]));
                    process_line(P, Q, acc);
                }
            }
        } else {
            uint16_t ts[3];
            int nt = poly_roots_fq(qpoly, 2, ts);
            for (int k = 0; k < nt; k++) {
                uint16_t Q[5];
                for (int c = 0; c < 5; c++) Q[c] = fq_add(b0[c], fq_mul(ts[k], b1[c]));
                if (eval_T3(Q, Q, Q) == 0) process_line(P, Q, acc);
            }
        }
    } else if (l0 == 0) {
        /* Rare: brute force (u,v) */
        for (int u = 0; u < Q_SIZE; u++) {
            uint16_t b0[5] = {0, 0, 1, (uint16_t)u, 0};
            uint16_t qpoly[3] = { eval_T3(P, b0, b0), fq_mul(2, eval_T3(P, b0, vv)), eval_T3(P, vv, vv) };
            if (poly_deg(qpoly, 2) < 0) {
                for (int v = 0; v < Q_SIZE; v++) {
                    uint16_t Q[5] = {0, 0, 1, (uint16_t)u, (uint16_t)v};
                    if (eval_T3(Q, Q, Q) == 0) process_line(P, Q, acc);
                }
            } else {
                uint16_t vs[3];
                int nv = poly_roots_fq(qpoly, 2, vs);
                for (int k = 0; k < nv; k++) {
                    uint16_t Q[5] = {0, 0, 1, (uint16_t)u, vs[k]};
                    if (eval_T3(Q, Q, Q) == 0) process_line(P, Q, acc);
                }
            }
        }
    }
}

/* Solve G(v0 + c * vc) = 0 for c in F_q and invoke callback */
static void enum_P_last_coord(uint16_t Pbase[5], int last_col, int p1, int is_chart01, thread_acc_t *acc) {
    uint16_t vc[5] = {0}; vc[last_col] = 1;
    uint16_t cpoly[4] = {
        eval_T3(Pbase, Pbase, Pbase),
        fq_mul(3, eval_T3(Pbase, Pbase, vc)),
        fq_mul(3, eval_T3(Pbase, vc, vc)),
        eval_T3(vc, vc, vc)
    };
    if (poly_deg(cpoly, 3) < 0) {
        for (int c = 0; c < Q_SIZE; c++) {
            Pbase[last_col] = (uint16_t)c;
            if (is_chart01) solve_chart01_for_P(Pbase, acc);
            else solve_small_chart_for_P(Pbase, p1, acc);
        }
    } else {
        uint16_t cs[4];
        int nc = poly_roots_fq(cpoly, 3, cs);
        for (int k = 0; k < nc; k++) {
            Pbase[last_col] = cs[k];
            if (is_chart01) solve_chart01_for_P(Pbase, acc);
            else solve_small_chart_for_P(Pbase, p1, acc);
        }
    }
    Pbase[last_col] = 0;
}

static void load_config(const char *path) {
    FILE *f = fopen(path, "r");
    if (!f) { perror("fopen"); exit(1); }
    assert(fscanf(f, "%d %d %d %d", &P_MOD, &D0, &NONRES, &PRIM) == 4);
    init_fq();
    assert(fscanf(f, "%d", &KN) == 1);
    assert(KN >= 1 && KN <= MAX_N);
    for (int i = 0; i <= KN; i++) assert(fscanf(f, "%hu", &K_MOD[i]) == 1);
    for (int i = 0; i < KN; i++)
        for (int j = 0; j < KN; j++)
            assert(fscanf(f, "%hu", &FROB_MAT[i][j]) == 1);
    assert(fscanf(f, "%hu %hu %hu %hu %hu %hu %hu %hu %hu",
                  &MK_S, &MK_TH, &MK_K, &MK_AL, &MK_BE, &MK_GA, &MK_DE, &MK_A, &MK_B) == 9);

    MK_HALF = fq_inv(2);
    MK_TH2 = fq_mul(MK_TH, MK_TH);
    MK_K2 = fq_mul(MK_K, MK_K);
    MK_K3A = fq_mul(fq_mul(MK_K2, MK_K), MK_AL);
    MK_BE3 = fq_div(MK_BE, 3);
    MK_THP3 = fq_add(MK_TH, 3);

    for (int j = 0; j < 5; j++) {
        for (int q = 0; q < 6; q++) {
            BP[j][q] = fk_zero();
            for (int c = 0; c < KN; c++) assert(fscanf(f, "%hu", &BP[j][q].c[c]) == 1);
        }
    }
    for (int a = 0; a < 5; a++)
        for (int b = 0; b < 5; b++)
            for (int c = 0; c < 5; c++)
                assert(fscanf(f, "%hu", &TENS[a][b][c]) == 1);

    for (int idx = 0; idx < 30; idx++) {
        int i, j;
        assert(fscanf(f, "%d %d", &i, &j) == 2);
        for (int k = 0; k < 2; k++)
            for (int q = 0; q < 6; q++) {
                int v;
                assert(fscanf(f, "%d", &v) == 1);
                EDGE_GINV[i][j][k][q] = (uint8_t)v;
            }
    }
    fclose(f);
}

int main(int argc, char **argv) {
    if (argc < 2) {
        fprintf(stderr, "Usage: %s <config.txt> [coord_mask=31] [threads=1] [sign=1] [tri_check=0]\n", argv[0]);
        return 1;
    }
    load_config(argv[1]);
    if (argc >= 3) COORD_MASK = atoi(argv[2]);
    int nthreads = (argc >= 4) ? atoi(argv[3]) : 1;
    if (nthreads > 12) nthreads = 12;
    if (argc >= 5 && atoi(argv[4]) < 0) MK_K3A = fq_neg(MK_K3A);
    if (argc >= 6) DO_TRI_CHECK = atoi(argv[5]);
    omp_set_num_threads(nthreads);

    thread_acc_t global_acc;
    memset(&global_acc, 0, sizeof(global_acc));
    for (int i = 0; i < 5; i++) global_acc.sum[i] = ec_jac_inf();

    uint64_t chart_counts[10] = {0};

    /* Chart 0: (p0=0, p1=1), parallelized over a in 0..Q-1 */
    thread_acc_t tacc[16];
    for (int t = 0; t < nthreads; t++) {
        memset(&tacc[t], 0, sizeof(tacc[t]));
        for (int i = 0; i < 5; i++) tacc[t].sum[i] = ec_jac_inf();
    }

    #pragma omp parallel for schedule(dynamic, 4)
    for (int a = 0; a < Q_SIZE; a++) {
        int tid = omp_get_thread_num();
        uint16_t P[5] = {1, 0, (uint16_t)a, 0, 0};
        for (int b = 0; b < Q_SIZE; b++) {
            P[3] = (uint16_t)b;
            enum_P_last_coord(P, 4, 1, 1, &tacc[tid]);
        }
    }

    for (int t = 0; t < nthreads; t++) {
        chart_counts[0] += tacc[t].lines;
        global_acc.lines += tacc[t].lines;
        global_acc.direct += tacc[t].direct;
        global_acc.degen += tacc[t].degen;
        global_acc.tri += tacc[t].tri;
        global_acc.tri_tests += tacc[t].tri_tests;
        global_acc.tri_fails += tacc[t].tri_fails;
        for (int i = 0; i < 5; i++) {
            ec_aff_t s = ec_jac_to_aff(tacc[t].sum[i]);
            global_acc.sum[i] = ec_jac_add_mixed(global_acc.sum[i], s);
        }
    }

    /* Remaining 9 charts (p0, p1) != (0, 1) */
    int cidx = 1;
    for (int p0 = 0; p0 < 5; p0++) {
        for (int p1 = p0 + 1; p1 < 5; p1++) {
            if (p0 == 0 && p1 == 1) continue;
            uint64_t before = global_acc.lines;
            int free_cols[4], nf = 0;
            for (int c = p0 + 1; c < 5; c++) if (c != p1) free_cols[nf++] = c;
            uint16_t P[5] = {0};
            P[p0] = 1;
            if (nf == 0) {
                if (eval_T3(P, P, P) == 0) solve_small_chart_for_P(P, p1, &global_acc);
            } else if (nf == 1) {
                enum_P_last_coord(P, free_cols[0], p1, 0, &global_acc);
            } else if (nf == 2) {
                for (int a = 0; a < Q_SIZE; a++) {
                    P[free_cols[0]] = (uint16_t)a;
                    enum_P_last_coord(P, free_cols[1], p1, 0, &global_acc);
                }
            } else if (nf == 3) {
                for (int a = 0; a < Q_SIZE; a++) {
                    P[free_cols[0]] = (uint16_t)a;
                    for (int b = 0; b < Q_SIZE; b++) {
                        P[free_cols[1]] = (uint16_t)b;
                        enum_P_last_coord(P, free_cols[2], p1, 0, &global_acc);
                    }
                }
            }
            chart_counts[cidx++] = global_acc.lines - before;
        }
    }

    /* Final affine sums and F_q-rationality check */
    printf("{\n");
    printf("  \"lines\": %llu,\n", (unsigned long long)global_acc.lines);
    printf("  \"chart_counts\": [");
    for (int i = 0; i < 10; i++) printf("%llu%s", (unsigned long long)chart_counts[i], i < 9 ? ", " : "");
    printf("],\n");
    printf("  \"stats\": {\"direct\": %llu, \"degen\": %llu, \"tri\": %llu, \"tri_tests\": %llu, \"tri_fails\": %llu},\n",
           (unsigned long long)global_acc.direct, (unsigned long long)global_acc.degen,
           (unsigned long long)global_acc.tri, (unsigned long long)global_acc.tri_tests,
           (unsigned long long)global_acc.tri_fails);
    printf("  \"sigma\": [");
    for (int i = 0; i < 5; i++) {
        if (!(COORD_MASK & (1 << i))) {
            printf("\"skipped\"%s", i < 4 ? ", " : "");
            continue;
        }
        ec_aff_t s = ec_jac_to_aff(global_acc.sum[i]);
        if (s.inf) {
            printf("null%s", i < 4 ? ", " : "");
        } else {
            for (int c = 1; c < KN; c++) {
                if (s.x.c[c] != 0 || s.y.c[c] != 0) {
                    fprintf(stderr, "ERROR: sigma[%d] not F_q-rational!\n", i);
                    return 2;
                }
            }
            printf("[%u, %u]%s", s.x.c[0], s.y.c[0], i < 4 ? ", " : "");
        }
    }
    printf("]\n}\n");
    return 0;
}
