#include <flint/acb.h>
#include <flint/acb_mat.h>
#include <flint/acb_theta.h>

enum { dimension = 5, count = 1 << (2 * dimension), prec = 128 };

static void w_period(acb_mat_t omega, const double *constant, const double *linear,
    unsigned long denominator)
{
    acb_t tau, scratch;
    arb_t radius;
    acb_init(tau);
    acb_init(scratch);
    arb_init(radius);
    acb_set_d_d(tau, 0.5, 0);
    arb_set_str(acb_imagref(tau), "0.131733450952141295", prec);
    arb_set_str(radius, "0.000000000000000001", prec);
    arb_add_error(acb_imagref(tau), radius);
    acb_mul_ui(tau, tau, 3, prec);

    for (int i = 0; i < dimension; ++i) {
        for (int j = 0; j < dimension; ++j) {
            acb_ptr entry = acb_mat_entry(omega, i, j);
            acb_set_d(scratch, linear[i * dimension + j]);
            acb_mul(entry, tau, scratch, prec);
            acb_set_d(scratch, constant[i * dimension + j]);
            acb_add(entry, entry, scratch, prec);
            acb_div_ui(entry, entry, denominator, prec);
        }
    }
    arb_clear(radius);
    acb_clear(scratch);
    acb_clear(tau);
}

int candidates(const double *constant, const double *linear, unsigned long denominator, int *survivors)
{
    acb_mat_t omega;
    acb_mat_init(omega, dimension, dimension);
    w_period(omega, constant, linear, denominator);
    const slong jet_size = acb_theta_jet_nb(1, dimension);
    acb_ptr z = _acb_vec_init(dimension);
    acb_ptr jets = _acb_vec_init(count * jet_size);
    acb_theta_jet(jets, z, 1, omega, 1, 0, 1, 0, prec);
    int remaining = 0;
    for (ulong ab = 0; ab < count; ++ab) {
        if (acb_theta_char_is_even(ab, dimension))
            continue;
        int vanishing_possible = 1;
        for (slong k = 1; k < jet_size; ++k) {
            if (!acb_contains_zero(jets + ab * jet_size + k)) {
                vanishing_possible = 0;
                break;
            }
        }
        if (vanishing_possible)
            survivors[remaining++] = ab;
    }
    _acb_vec_clear(jets, count * jet_size);
    _acb_vec_clear(z, dimension);
    acb_mat_clear(omega);
    return remaining;
}

/* Points are row-major pairs of normalized real and imaginary components. */
void batch_theta(const double *constant, const double *linear, unsigned long denominator,
    const double *points, long number, unsigned long ab, double *bounds)
{
    acb_mat_t omega;
    acb_mat_init(omega, dimension, dimension);
    w_period(omega, constant, linear, denominator);
    acb_ptr z = _acb_vec_init(dimension * number);
    acb_ptr theta = _acb_vec_init(number);
    for (slong k = 0; k < dimension * number; ++k)
        acb_set_d_d(z + k, points[2 * k], points[2 * k + 1]);
    acb_theta_jet(theta, z, number, omega, 0, ab, 0, 0, prec);
    arf_t endpoint;
    arb_t absolute;
    arf_init(endpoint);
    arb_init(absolute);
    for (slong k = 0; k < number; ++k) {
        acb_abs(absolute, theta + k, prec);
        arb_get_lbound_arf(endpoint, absolute, prec);
        bounds[2 * k] = arf_get_d(endpoint, ARF_RND_FLOOR);
        arb_get_ubound_arf(endpoint, absolute, prec);
        bounds[2 * k + 1] = arf_get_d(endpoint, ARF_RND_CEIL);
    }
    arb_clear(absolute);
    arf_clear(endpoint);
    _acb_vec_clear(theta, number);
    _acb_vec_clear(z, dimension * number);
    acb_mat_clear(omega);
}
