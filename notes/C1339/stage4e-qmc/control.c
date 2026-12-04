#include <complex.h>
#include <flint/acb.h>
#include <flint/acb_mat.h>
#include <flint/acb_modular.h>
#include <flint/acb_theta.h>
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

enum { precision = 128, shifts = 8, coordinates = 8 };
static const unsigned sizes[] = {128, 512, 2048};
static const unsigned generator[coordinates] = {1, 151, 457, 619, 73, 207, 337, 811};
static const double imag_tau = 0.131733450952141295;
static const double pi = 3.141592653589793238462643383279502884;

static uint64_t splitmix64(uint64_t *state)
{
    uint64_t v = (*state += UINT64_C(0x9E3779B97F4A7C15));
    v = (v ^ (v >> 30)) * UINT64_C(0xBF58476D1CE4E5B9);
    v = (v ^ (v >> 27)) * UINT64_C(0x94D049BB133111EB);
    return v ^ (v >> 31);
}

static double midpoint(const arb_t value)
{
    if (!arb_is_finite(value) || arb_rel_accuracy_bits(value) < 80) {
        fprintf(stderr, "FLINT returned a non-finite or wide ball\n");
        exit(EXIT_FAILURE);
    }
    return arf_get_d(arb_midref(value), ARF_RND_NEAR);
}

static double theta_metric(double x, double y, const acb_mat_t tau, const arb_t metric)
{
    acb_t z, value;
    arb_t t, log_norm;
    acb_init(z);
    acb_init(value);
    arb_init(t);
    arb_init(log_norm);
    arb_set_d(t, y);
    acb_mul_arb(z, acb_mat_entry(tau, 0, 0), t, precision);
    arb_set_d(t, x);
    arb_add(acb_realref(z), acb_realref(z), t, precision);
    acb_theta_one(value, z, tau, 0, precision);
    acb_abs(log_norm, value, precision);
    arb_log(log_norm, log_norm, precision);
    arb_set_d(t, y);
    arb_sqr(t, t, precision);
    arb_mul(t, t, metric, precision);
    arb_sub(log_norm, log_norm, t, precision);
    const double result = midpoint(log_norm);
    arb_clear(log_norm);
    arb_clear(t);
    acb_clear(value);
    acb_clear(z);
    return result;
}

static double eta_product(void)
{
    const double complex q = -exp(-2 * pi * imag_tau);
    double complex qn = q;
    double result = -pi * imag_tau / 12;
    for (int n = 1; n <= 128; ++n) {
        result += log(cabs(1 - qn));
        qn *= q;
    }
    return result;
}

static double jensen(double y, double log_eta)
{
    const double d = fmin(y, 1 - y);
    return log_eta + pi * imag_tau * (1.0 / 12 - d * d);
}

static double lattice_point(unsigned index, unsigned n, unsigned direction, uint32_t shift)
{
    const double offset = ldexp((double)shift + 0.5, -32);
    const double point = (double)((index * direction) % n) / n + offset;
    return point - floor(point);
}

static double reduced_lattice_error(unsigned n, const uint32_t shift[coordinates])
{
    double error = 0;
    for (int k = 0; k < 4; ++k) {
        const double offset = ldexp((double)shift[k] + 0.5, -32);
        const double grid_position = n * (offset + 0.5);
        const double centered = grid_position - floor(grid_position) - 0.5;
        error -= pi * imag_tau * (centered * centered - 1.0 / 12) / (n * n);
    }
    return error;
}

static void summary(const double means[shifts], double expected)
{
    double mean = 0;
    for (int j = 0; j < shifts; ++j)
        mean += means[j] / shifts;
    double var = 0;
    for (int j = 0; j < shifts; ++j) {
        const double difference = means[j] - mean;
        var += difference * difference / (shifts - 1);
    }
    const double standard_error = sqrt(var / shifts);
    printf("{\"shift_means\":[");
    for (int j = 0; j < shifts; ++j)
        printf("%s%.17g", j ? "," : "", means[j]);
    printf("],\"mean\":%.17g,\"error\":%.17g,\"shift_standard_error\":%.17g,"
           "\"nominal_t95_half_width\":%.17g}",
           mean, mean - expected, standard_error, 2.364624251 * standard_error);
}

int main(void)
{
    acb_mat_t tau;
    acb_mat_init(tau, 1, 1);
    acb_ptr t = acb_mat_entry(tau, 0, 0);
    arb_set_d(acb_realref(t), 0.5);
    if (arb_set_str(acb_imagref(t), "0.131733450952141295", precision))
        return EXIT_FAILURE;
    acb_t eta;
    arb_t log_abs, metric;
    acb_init(eta);
    arb_init(log_abs);
    arb_init(metric);
    arb_const_pi(metric, precision);
    arb_mul(metric, metric, acb_imagref(t), precision);
    acb_modular_eta(eta, t, precision);
    acb_abs(log_abs, eta, precision);
    arb_log(log_abs, log_abs, precision);
    const double log_eta = midpoint(log_abs);
    const double product = eta_product();
    if (fabs(product - log_eta) > 1e-14)
        return EXIT_FAILURE;

    printf("{\n\"flint\":\"%s\",\"precision_bits\":%d,\"seed\":1339,"
           "\"tau_real\":\"0.5\",\"tau_imag\":\"0.131733450952141295\",\n",
           FLINT_VERSION, precision);
    printf("\"log_eta_flint\":%.17g,\"log_eta_triple_product\":%.17g,\"target\":%.17g,\n",
           log_eta, product, 5 * log_eta);
    printf("\"x_average_checks\":[");
    const double check_y[] = {0.125, 0.25, 0.75, 0.875};
    for (unsigned j = 0; j < sizeof(check_y) / sizeof(*check_y); ++j) {
        double average = 0;
        for (unsigned i = 0; i < 128; ++i)
            average += theta_metric((i + 0.5) / 128, check_y[j], tau, metric) / 128;
        const double analytic = jensen(check_y[j], log_eta);
        if (fabs(average - analytic) > 1e-13)
            return EXIT_FAILURE;
        printf("%s{\"y\":%.3f,\"flint_mean\":%.17g,\"jensen\":%.17g}",
               j ? "," : "", check_y[j], average, analytic);
    }
    printf("],\n\"generator\":[");
    for (int k = 0; k < coordinates; ++k)
        printf("%s%u", k ? "," : "", generator[k]);
    printf("],\n\"shift_numerators\":[");
    uint64_t seed = 1339;
    uint32_t shift[shifts][coordinates];
    for (int j = 0; j < shifts; ++j) {
        printf("%s[", j ? "," : "");
        for (int k = 0; k < coordinates; ++k) {
            shift[j][k] = (uint32_t)(splitmix64(&seed) >> 32);
            printf("%s%u", k ? "," : "", shift[j][k]);
        }
        printf("]");
    }
    printf("],\n\"lattices\":[\n");
    for (unsigned size_index = 0; size_index < sizeof(sizes) / sizeof(*sizes); ++size_index) {
        const unsigned n = sizes[size_index];
        double reduced[shifts], direct[shifts];
        for (int j = 0; j < shifts; ++j) {
            reduced[j] = direct[j] = log_eta;
            for (unsigned i = 0; i < n; ++i) {
                for (int k = 0; k < 4; ++k) {
                    const double y = lattice_point(i, n, generator[k], shift[j][k]);
                    const double x = lattice_point(i, n, generator[k + 4], shift[j][k + 4]);
                    reduced[j] += jensen(y, log_eta) / n;
                    direct[j] += theta_metric(x, y, tau, metric) / n;
                }
            }
            if (fabs(reduced[j] - 5 * log_eta - reduced_lattice_error(n, shift[j])) > 4e-14)
                return EXIT_FAILURE;
        }
        printf("%s{\"points_per_shift\":%u,\"jensen_uniform_error_bound\":%.17g,\"jensen\":",
               size_index ? ",\n" : "", n, 4 * pi * imag_tau / (6 * n * n));
        summary(reduced, 5 * log_eta);
        printf(",\"direct_remaining_factors\":");
        summary(direct, 5 * log_eta);
        printf("}");
    }
    printf("\n]}\n");
    arb_clear(metric);
    arb_clear(log_abs);
    acb_clear(eta);
    acb_mat_clear(tau);
    flint_cleanup();
    return EXIT_SUCCESS;
}
