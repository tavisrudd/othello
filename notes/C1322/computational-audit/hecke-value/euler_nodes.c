/* Logarithm of the finite Euler product P_X(w) = prod_{p <= X} prod_orbits (1 - xi^k p^{-f w})^{-1}
 * of L_K(w, psi) at the nodes w = x0 + i j h, |j| <= N, for several cutoffs X.
 * Fresh code for the referee audit; reads the code stream and orbit table of gen_codes.gp.
 *
 * Small primes p < P0 are evaluated exactly (complex log).  For P0 <= p, the logarithm is
 * a(p) p^{-w} + b(p) p^{-2w} with a = sum_{f=1} xi^k, b = sum_{f=1} xi^{2k}/2 + sum_{f=2} xi^k;
 * the b term is dropped for p > P1.  The omitted terms are below 1e-17 in total for x0 = 1.5,
 * P0 = 1e5, P1 = 1e7 (|z|^3 terms and p^{-3x0} beyond P1).
 *
 * Usage: euler_nodes TABLE CODES x0 hden N X1 [X2 ...]     (h = 1/hden; X increasing)
 * Output: for each X and each j = -N..N:  X j Re(logP) Im(logP)
 * Build: cc -O3 -fopenmp -o euler_nodes euler_nodes.c -lm
 */
#include <complex.h>
#include <math.h>
#include <omp.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define P0 100000ULL
#define P1 10000000ULL
#define MAXSEG 8

static int norb[87], orbf[87][8], orbk[87][8];

int main(int argc, char **argv) {
    if (argc < 7) { fprintf(stderr, "usage\n"); return 2; }
    FILE *ft = fopen(argv[1], "r");
    if (!ft) return 1;
    for (int c = 0; c < 87; c++) {
        int code, n;
        if (fscanf(ft, "%d %d", &code, &n) != 2 || code != c || n > 8) return 3;
        norb[c] = n;
        int tot = 0;
        for (int i = 0; i < n; i++) { if (fscanf(ft, "%d %d", &orbf[c][i], &orbk[c][i]) != 2) return 3; tot += orbf[c][i]; }
        if (n && c < 84 && tot != 8) return 4;
    }
    fclose(ft);
    const double x0 = atof(argv[3]), h = 1.0 / atof(argv[4]);
    const int N = atoi(argv[5]);
    const int nseg = argc - 6;
    if (nseg > MAXSEG) return 2;
    uint64_t Xs[MAXSEG];
    for (int s = 0; s < nseg; s++) Xs[s] = strtoull(argv[6 + s], NULL, 10);
    const uint64_t X = Xs[nseg - 1];

    /* sieve of Eratosthenes up to X */
    uint8_t *comp = calloc(X + 1, 1);
    for (uint64_t i = 2; i * i <= X; i++) if (!comp[i]) for (uint64_t k = i * i; k <= X; k += i) comp[k] = 1;
    uint64_t np = 0;
    for (uint64_t i = 2; i <= X; i++) np += !comp[i];
    uint32_t *pr = malloc(np * sizeof *pr);
    uint8_t *cd = malloc(np);
    np = 0;
    for (uint64_t i = 2; i <= X; i++) if (!comp[i]) pr[np++] = (uint32_t)i;
    free(comp);

    /* read the code stream, skipping newlines */
    FILE *fc = fopen(argv[2], "r");
    if (!fc) return 1;
    uint64_t m = 0;
    int ch;
    while ((ch = fgetc(fc)) != EOF) {
        if (ch == '\n') continue;
        if (m >= np) { fprintf(stderr, "more codes than primes\n"); return 5; }
        cd[m++] = (uint8_t)(ch - 33);
    }
    fclose(fc);
    if (m != np) { fprintf(stderr, "codes %llu primes %llu\n", (unsigned long long)m, (unsigned long long)np); return 5; }
    for (uint64_t i = 0; i < np; i++) {
        uint32_t p = pr[i]; int c = cd[i];
        int ok = (p == 2) ? c == 84 : (p == 7) ? c == 85 : (p == 11) ? c == 86
               : (c < 84 && (c % 42) / 7 + 1 == (int)(p % 7) && norb[c] > 0);
        if (!ok) { fprintf(stderr, "bad code at %u\n", p); return 6; }
    }
    fprintf(stderr, "primes up to %llu: %llu\n", (unsigned long long)X, (unsigned long long)np);

    const double complex xi = cexp(I * M_PI / 3);
    double complex xipow[6];
    for (int k = 0; k < 6; k++) xipow[k] = cpow(xi, k);
    const int J = 2 * N + 1;

    /* exact part, p < P0 */
    double complex *small = calloc(J, sizeof *small);
    for (uint64_t i = 0; i < np && pr[i] < P0; i++) {
        int c = cd[i];
        double L = log((double)pr[i]);
        for (int j = -N; j <= N; j++) {
            double complex w = x0 + I * (j * h), acc = 0;
            for (int o = 0; o < norb[c]; o++) acc -= clog(1 - xipow[orbk[c][o]] * cexp(-orbf[c][o] * w * L));
            small[j + N] += acc;
        }
    }

    /* large part: per segment accumulators of sum amp*cos(j h L), sum amp*sin(j h L) */
    const int nth = omp_get_max_threads();
    double complex *acc = calloc((size_t)nth * nseg * 4 * (N + 1), sizeof *acc);
#pragma omp parallel
    {
        int tid = omp_get_thread_num();
        double complex *A = acc + (size_t)tid * nseg * 4 * (N + 1);
#pragma omp for schedule(dynamic, 4096)
        for (uint64_t i = 0; i < np; i++) {
            uint64_t p = pr[i];
            if (p < P0) continue;
            int c = cd[i];
            int s = 0;
            while (p > Xs[s]) s++;
            double complex a = 0, b = 0;
            for (int o = 0; o < norb[c]; o++) {
                if (orbf[c][o] == 1) { a += xipow[orbk[c][o]]; b += 0.5 * xipow[(2 * orbk[c][o]) % 6]; }
                else if (orbf[c][o] == 2) b += xipow[orbk[c][o]];
            }
            double L = log((double)p);
            double complex amp = a * exp(-x0 * L), ampb = (p <= P1) ? b * exp(-2 * x0 * L) : 0;
            double complex *Ca = A + (size_t)s * 4 * (N + 1), *Sa = Ca + (N + 1), *Cb = Sa + (N + 1), *Sb = Cb + (N + 1);
            double c1 = cos(h * L), s1 = sin(h * L), cj = 1, sj = 0;
            for (int j = 0; j <= N; j++) {
                if (j % 64 == 0) { cj = cos(j * h * L); sj = sin(j * h * L); }
                Ca[j] += amp * cj; Sa[j] += amp * sj;
                if (ampb != 0) { Cb[j] += ampb * (cj * cj - sj * sj); Sb[j] += ampb * (2 * cj * sj); }
                double cn = cj * c1 - sj * s1; sj = sj * c1 + cj * s1; cj = cn;
            }
        }
    }
    /* reduce and output prefix sums over segments */
    double complex *run = calloc(J, sizeof *run);
    for (int j = 0; j < J; j++) run[j] = small[j];
    for (int s = 0; s < nseg; s++) {
        for (int j = 0; j <= N; j++) {
            double complex Ca = 0, Sa = 0, Cb = 0, Sb = 0;
            for (int t = 0; t < nth; t++) {
                double complex *B = acc + (size_t)t * nseg * 4 * (N + 1) + (size_t)s * 4 * (N + 1);
                Ca += B[j]; Sa += B[(N + 1) + j]; Cb += B[2 * (N + 1) + j]; Sb += B[3 * (N + 1) + j];
            }
            /* t = +jh: sum amp e^{-i theta} = Ca - i Sa ; t = -jh: Ca + i Sa */
            run[N + j] += (Ca - I * Sa) + (Cb - I * Sb);
            if (j) run[N - j] += (Ca + I * Sa) + (Cb + I * Sb);
        }
        for (int j = -N; j <= N; j++)
            printf("%llu %d %.17e %.17e\n", (unsigned long long)Xs[s], j, creal(run[j + N]), cimag(run[j + N]));
    }
    return 0;
}
