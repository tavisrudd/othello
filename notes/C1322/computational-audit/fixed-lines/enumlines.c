/* Fresh enumerator of the F_p-lines on a cubic threefold in P^4 over F_p.
 * Input (stdin): p, then the 125 entries T[i][j][k] (0<=i,j,k<5, row-major) of the
 * symmetric trilinear form of the cubic, as integers mod p (cubic C(c)=T(c,c,c)).
 * Output (stdout): one line per line of the cubic, "[a0,..,a4,b0,..,b4]" (GP vector syntax) (two spanning vectors).
 * Mode "hyp" (default): hyperplane recursion.  A line in V_d={c_j=0, j>=d} not contained
 *   in V_{d-1} meets V_{d-1} in one point a (normalized: first nonzero coordinate = 1,
 *   index k), and contains one point b with b_{d-1}=1, b_k=0.  Conditions for p>3:
 *   T(a,a,a)=T(a,a,b)=T(a,b,b)=T(b,b,b)=0.  Then recurse into V_{d-1}.
 * Mode "brute": all 2-planes of F_p^5 by reduced echelon basis (10 pivot pairs), same
 *   four conditions.  Used as an independent cross-check at small p.
 * Written for the C1322 audit; shares no code with the archive.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll;
static ll P; static ll T[5][5][5];
static ll md(ll x) { x %= P; return x < 0 ? x + P : x; }
static ll tri(const ll *u, const ll *v, const ll *w) {
  ll s = 0;
  for (int i = 0; i < 5; i++) if (u[i]) for (int j = 0; j < 5; j++) if (v[j]) {
    ll uv = u[i] * v[j] % P, t = 0;
    for (int k = 0; k < 5; k++) t += T[i][j][k] * w[k];
    s = (s + uv * (t % P)) % P;
  }
  return s;
}
static ll inv(ll a) { ll r = 1, e = P - 2; a = md(a); while (e) { if (e & 1) r = r * a % P; a = a * a % P; e >>= 1; } return r; }
static long nlines = 0, nsing = 0;
static void emit(const ll *a, const ll *b) {
  nlines++;
  printf("[");
  for (int i = 0; i < 5; i++) printf("%lld,", a[i]);
  for (int i = 0; i < 5; i++) printf("%lld%s", b[i], i == 4 ? "]\n" : ",");
}
static int online(const ll *a, const ll *b) {
  return tri(a, a, a) == 0 && tri(a, a, b) == 0 && tri(a, b, b) == 0 && tri(b, b, b) == 0;
}
/* Fast path (mode "fast"/"fastcount"): b = c0 + u c1 + v c2 affine in the two remaining
 * free coordinates after the linear condition; for each u solve the quadratic T(a,b,b)=0 in v
 * with a square-root table, then test T(b,b,b)=0.  Cost O(p) per point a instead of O(p^2). */
static int FAST = 0, QUIET = 0; static ll *SQRT = 0;
static void fastpair(const ll *a, const ll *lv, int m, int jl, const int *rest) {
  ll c0[5] = {0}, c1[5] = {0}, c2[5] = {0}, il = inv(lv[jl]);
  c0[m] = 1; c0[jl] = md(-lv[m] * il);
  c1[rest[0]] = 1; c1[jl] = md(-lv[rest[0]] * il);
  c2[rest[1]] = 1; c2[jl] = md(-lv[rest[1]] * il);
  ll q00 = tri(a, c0, c0), q01 = tri(a, c0, c1), q02 = tri(a, c0, c2), q11 = tri(a, c1, c1), q12 = tri(a, c1, c2), q22 = tri(a, c2, c2);
  ll b[5];
  for (ll u = 0; u < P; u++) {
    ll A = q22, B = md(2 * (q02 + u * q12 % P)), C = md(q00 + 2 * u % P * q01 + u * u % P * q11);
    ll vs[2]; int nv = 0, all = 0;
    if (A) { ll D = md(B * B - 4 * A % P * C); if (SQRT[D] < 0) continue; ll r = SQRT[D], i2 = inv(2 * A);
             vs[nv++] = md((-B + r) % P * i2); if (r) vs[nv++] = md((-B - r) % P * i2); }
    else if (B) vs[nv++] = md(-C * inv(B));
    else if (C == 0) all = 1; else continue;
    for (ll k = 0; k < (all ? P : nv); k++) {
      ll v = all ? k : vs[k];
      for (int i = 0; i < 5; i++) b[i] = (c0[i] + u * c1[i] + v * c2[i]) % P;
      if (tri(b, b, b) == 0) { if (QUIET) nlines++; else emit(a, b); }
    }
  }
}
/* enumerate normalized points of P(V_m), m coordinates (rest zero), call f */
static void hyp(int d) {
  if (d == 2) {
    ll a[5] = {1,0,0,0,0}, b[5] = {0,1,0,0,0};
    if (online(a, b)) emit(a, b);
    return;
  }
  int m = d - 1;  /* a lives in V_m: coordinates 0..m-1 */
  ll a[5], b[5];
  for (int k = 0; k < m; k++) {
    /* points with pivot k: a_k=1, a_j=0 j<k, a_j free for k<j<m */
    int nf = m - 1 - k; ll tot = 1; for (int i = 0; i < nf; i++) tot *= P;
    for (ll idx = 0; idx < tot; idx++) {
      memset(a, 0, sizeof a); a[k] = 1; ll r = idx;
      for (int j = k + 1; j < m; j++) { a[j] = r % P; r /= P; }
      if (tri(a, a, a)) continue;
      /* linear form l(b) = T(a,a,b) */
      ll e[5], lv[5];
      for (int j = 0; j < 5; j++) { memset(e, 0, sizeof e); e[j] = 1; lv[j] = tri(a, a, e); }
      int fr[5], nfr = 0; for (int j = 0; j < m; j++) if (j != k) fr[nfr++] = j;
      int j0 = -1; for (int q = 0; q < nfr; q++) if (lv[fr[q]]) { j0 = q; break; }
      int rest[5], nr = 0; for (int q = 0; q < nfr; q++) if (q != j0) rest[nr++] = fr[q];
      if (j0 < 0) { if (lv[m] == 0) nsing++; else continue; }
      if (FAST && j0 >= 0 && nr == 2) { fastpair(a, lv, m, fr[j0], rest); continue; }
      ll tot2 = 1; for (int i = 0; i < nr; i++) tot2 *= P;
      for (ll id2 = 0; id2 < tot2; id2++) {
        memset(b, 0, sizeof b); b[m] = 1; ll r2 = id2;
        for (int q = 0; q < nr; q++) { b[rest[q]] = r2 % P; r2 /= P; }
        if (j0 >= 0) {
          ll s = lv[m]; for (int q = 0; q < nr; q++) s += lv[rest[q]] * b[rest[q]];
          b[fr[j0]] = md(-md(s) * inv(lv[fr[j0]]));
        }
        if (tri(a, b, b) == 0 && tri(b, b, b) == 0 && tri(a, a, b) == 0) emit(a, b);
      }
    }
  }
  hyp(d - 1);
}
static void brute(void) {
  ll a[5], b[5];
  for (int i = 0; i < 5; i++) for (int j = i + 1; j < 5; j++) {
    /* reduced echelon: a_i=1,a_j=0, b_i=0,b_j=1, a_l=b_l=0 for l<i; a_l=0 for i<l<j... */
    /* free: a_l for l>i, l!=j ; b_l for l>j */
    int fa[5], na = 0, fb[5], nb = 0;
    for (int l = i + 1; l < 5; l++) if (l != j) fa[na++] = l;
    for (int l = j + 1; l < 5; l++) fb[nb++] = l;
    ll ta = 1; for (int q = 0; q < na; q++) ta *= P;
    ll tb = 1; for (int q = 0; q < nb; q++) tb *= P;
    for (ll ia = 0; ia < ta; ia++) {
      memset(a, 0, sizeof a); a[i] = 1; ll r = ia;
      for (int q = 0; q < na; q++) { a[fa[q]] = r % P; r /= P; }
      if (tri(a, a, a)) continue;
      for (ll ib = 0; ib < tb; ib++) {
        memset(b, 0, sizeof b); b[j] = 1; ll r2 = ib;
        for (int q = 0; q < nb; q++) { b[fb[q]] = r2 % P; r2 /= P; }
        if (online(a, b)) emit(a, b);
      }
    }
  }
}
int main(int argc, char **argv) {
  if (scanf("%lld", &P) != 1) return 1;
  for (int i = 0; i < 5; i++) for (int j = 0; j < 5; j++) for (int k = 0; k < 5; k++) {
    if (scanf("%lld", &T[i][j][k]) != 1) return 1; T[i][j][k] = md(T[i][j][k]); }
  if (argc > 1 && (!strcmp(argv[1], "fast") || !strcmp(argv[1], "fastcount"))) {
    FAST = 1; QUIET = !strcmp(argv[1], "fastcount");
    SQRT = malloc(sizeof(ll) * P); for (ll i = 0; i < P; i++) SQRT[i] = -1;
    for (ll r = 0; r < P; r++) SQRT[r * r % P] = r;
  }
  if (argc > 1 && !strcmp(argv[1], "brute")) brute(); else hyp(5);
  fprintf(stderr, "lines=%ld singular_flags=%ld\n", nlines, nsing);
  return 0;
}
