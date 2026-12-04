#include <flint/acb.h>
#include <flint/acb_mat.h>
#include <flint/acb_modular.h>
#include <flint/acb_theta.h>

enum { dimension = 5, prec = 100 };
static acb_mat_t omega;
static acb_ptr axis;
static acb_ptr origin;
static acb_mat_t elliptic;
static arb_t imag_tau;
static int initialized = 0;

static void add_real_product(acb_t dst, const acb_t src, double factor)
{
    arb_t scale;
    acb_t term;
    arb_init(scale);
    acb_init(term);
    arb_set_d(scale, factor);
    acb_mul_arb(term, src, scale, prec);
    acb_add(dst, dst, term, prec);
    acb_clear(term);
    arb_clear(scale);
}

int setup(const double *constant, const double *coefficient, const double *real, const double *imag, int use_period_interval)
{
    if (!initialized) {
        acb_mat_init(omega, dimension, dimension);
        acb_mat_init(elliptic, 1, 1);
        axis = _acb_vec_init(dimension);
        origin = _acb_vec_init(dimension);
        arb_init(imag_tau);
        initialized = 1;
    }
    acb_ptr tau = acb_mat_entry(elliptic, 0, 0);
    arb_set_d(acb_realref(tau), 0.5);
    if (arb_set_str(acb_imagref(tau), "0.131733450952141295", prec))
        return 0;
    if (use_period_interval) {
        arb_t radius;
        arb_init(radius);
        arb_set_str(radius, "0.000000000000000001", prec);
        arb_add_error(acb_imagref(tau), radius);
        arb_clear(radius);
    }
    arb_set(imag_tau, acb_imagref(tau));
    for (int i = 0; i < dimension; ++i) {
        acb_set_si(axis + i, i == 0);
        acb_set_d(origin + i, real[i]);
        for (int j = 0; j < dimension; ++j) {
            acb_ptr entry = acb_mat_entry(omega, i, j);
            acb_set_d(entry, constant[i * dimension + j]);
            add_real_product(entry, tau, coefficient[i * dimension + j]);
            add_real_product(origin + i, entry, imag[j]);
        }
    }
    return 1;
}

static double mid(const arb_t value)
{
    return arf_get_d(arb_midref(value), ARF_RND_NEAR);
}

void periods(double *values)
{
    for (int i = 0; i < dimension; ++i) {
        for (int j = 0; j < dimension; ++j) {
            acb_srcptr entry = acb_mat_entry(omega, i, j);
            *values++ = mid(acb_realref(entry));
            *values++ = mid(acb_imagref(entry));
        }
    }
    for (int i = 0; i < dimension; ++i) {
        *values++ = mid(acb_realref(axis + i));
        *values++ = mid(acb_imagref(axis + i));
    }
}

int evaluate(double real, double imag, double *answer)
{
    acb_t parameter, theta;
    acb_init(parameter);
    acb_init(theta);
    acb_set_d_d(parameter, real, imag);
    acb_ptr z = _acb_vec_init(dimension);
    for (int i = 0; i < dimension; ++i)
        acb_addmul(z + i, axis + i, parameter, prec);
    for (int i = 0; i < dimension; ++i)
        acb_add(z + i, z + i, origin + i, prec);
    acb_theta_one(theta, z, omega, 0, prec);
    answer[0] = mid(acb_realref(theta));
    answer[1] = mid(acb_imagref(theta));
    answer[2] = mag_get_d(arb_radref(acb_realref(theta)));
    answer[3] = mag_get_d(arb_radref(acb_imagref(theta)));
    const int finite = acb_is_finite(theta);
    _acb_vec_clear(z, dimension);
    acb_clear(theta);
    acb_clear(parameter);
    return finite;
}

double elliptic_green(double real, double imag)
{
    acb_t z, theta, eta;
    arb_t result, scratch;
    acb_init(z);
    acb_init(theta);
    acb_init(eta);
    arb_init(result);
    arb_init(scratch);
    acb_srcptr tau = acb_mat_entry(elliptic, 0, 0);
    acb_set_d_d(z, real + 0.5, imag);
    acb_mul_2exp_si(eta, tau, -1);
    acb_add(z, z, eta, prec);
    acb_theta_one(theta, z, elliptic, 0, prec);
    acb_abs(result, theta, prec);
    arb_log(result, result, prec);
    arb_const_pi(scratch, prec);
    arb_mul(scratch, scratch, acb_imagref(z), prec);
    arb_mul(scratch, scratch, acb_imagref(z), prec);
    arb_div(scratch, scratch, imag_tau, prec);
    arb_sub(result, result, scratch, prec);
    acb_modular_eta(eta, tau, prec);
    acb_abs(scratch, eta, prec);
    arb_log(scratch, scratch, prec);
    arb_sub(result, result, scratch, prec);
    const double mean_zero = mid(result);
    arb_clear(scratch);
    arb_clear(result);
    acb_clear(eta);
    acb_clear(theta);
    acb_clear(z);
    return mean_zero;
}
