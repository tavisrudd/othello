/* Rigorous Taylor coefficient L''(Sym^5(176c2),3)/2. */
#include <flint/acb.h>
#include <flint/arb.h>
#include <flint/fmpz.h>
#include <flint/fmpz_poly.h>
#include <flint/fmpz_vec.h>
#include <pari/pari.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#if PARI_VERSION_CODE != PARI_VERSION(2, 17, 3)
#error The replay requires PARI 2.17.3.
#endif

enum { CONDUCTOR = 659664896 };

typedef struct {
    ulong cutoff;
    slong bits;
    ulong inverse_step, grid_half_width, coefficient_line, taylor_order;
} parameters;

typedef struct {
    arb_t log_center;
    arb_ptr moments;
} log_bin;

static slong affine_trace(slong p)
{
    slong count = 0;
    for (slong x = 0; x < p; x++) {
        slong rhs = x*x*x - x*x - 77*x + 289;
        for (slong y = 0; y < p; y++)
            count += (y*y - rhs) % p == 0;
    }
    return p - count;
}

/* At a good prime the reciprocal polynomial pairs conjugate roots.
 * S_j = alpha^j + beta^j, with alpha * beta = p. */
static void euler_polynomial(fmpz_poly_t denominator, ulong p, slong trace)
{
    fmpz_poly_one(denominator);
    if (p == 11) {
        fmpz_poly_set_coeff_si(denominator, 1, -1);
        return;
    }

    fmpz_t s[6], product, root_sum;
    fmpz_poly_t quadratic;
    fmpz_init(product);
    fmpz_init(root_sum);
    fmpz_poly_init(quadratic);
    for (int j = 0; j < 6; j++)
        fmpz_init(s[j]);
    fmpz_set_ui(s[0], 2);
    fmpz_set_si(s[1], trace);
    for (int j = 2; j < 6; j++) {
        fmpz_mul_si(s[j], s[j-1], trace);
        fmpz_submul_ui(s[j], s[j-2], p);
    }
    fmpz_ui_pow_ui(product, p, 5);
    fmpz_poly_one(quadratic);
    fmpz_poly_set_coeff_fmpz(quadratic, 2, product);
    for (ulong j = 0; j < 3; j++) {
        fmpz_ui_pow_ui(root_sum, p, j);
        fmpz_mul(root_sum, root_sum, s[5-2*j]);
        fmpz_neg(root_sum, root_sum);
        fmpz_poly_set_coeff_fmpz(quadratic, 1, root_sum);
        fmpz_poly_mul(denominator, denominator, quadratic);
    }
    for (int j = 0; j < 6; j++)
        fmpz_clear(s[j]);
    fmpz_poly_clear(quadratic);
    fmpz_clear(root_sum);
    fmpz_clear(product);
}

static fmpz *odd_coefficients(ulong cutoff)
{
    ulong count = (cutoff + 1) / 2;
    uint32_t *smallest = calloc(count, sizeof(*smallest));
    if (smallest == NULL)
        flint_abort();
    fmpz *coeff = _fmpz_vec_init((slong)count);
    fmpz_one(coeff);

    pari_init(16000000, 500000);
    GEN curve = gp_read_str("ellinit([0,-1,0,-77,289])");
    pari_sp mark = avma;
    fmpz_poly_t denominator, local_series;
    fmpz_poly_init(denominator);
    fmpz_poly_init(local_series);

    for (ulong n = 3; n <= cutoff; n += 2) {
        ulong p = smallest[n/2];
        if (p == 0) {
            if (n <= cutoff / n)
                for (ulong k = n*n; k <= cutoff; k += 2*n)
                    if (smallest[k/2] == 0)
                        smallest[k/2] = (uint32_t)n;
            slong trace = n == 11 ? 1 : itos(ellap(curve, utoipos(n)));
            set_avma(mark);
            if (n <= 47 && n != 11 && trace != affine_trace((slong)n))
                flint_abort();
            euler_polynomial(denominator, n, trace);
            ulong power = n;
            slong exponent = 1;
            while (power <= cutoff / n) {
                power *= n;
                exponent++;
            }
            fmpz_poly_inv_series(local_series, denominator, exponent + 1);
            power = n;
            for (slong j = 1; j <= exponent; j++) {
                fmpz_poly_get_coeff_fmpz(coeff + power/2, local_series, j);
                power *= n;
            }
        } else {
            ulong unit = n;
            do {
                unit /= p;
            } while (unit % p == 0);
            if (unit != 1)
                fmpz_mul(coeff + n/2, coeff + unit/2, coeff + (n/unit)/2);
        }
    }

    fmpz_poly_clear(local_series);
    fmpz_poly_clear(denominator);
    pari_close();
    free(smallest);
    return coeff;
}

/* Bin [left, left+width) has log(n/center) in [-1/32, 1/32].
 * Single-integer bins use the integer itself as the center. */
static ulong bin_width(ulong left)
{
    ulong width = 1;
    while (width <= left / 32)
        width *= 2;
    return width;
}

static log_bin *logarithmic_moments(ulong *count, const parameters *p)
{
    fmpz *coeff = odd_coefficients(p->cutoff);
    *count = 0;
    for (ulong left = 1; left <= p->cutoff; left += bin_width(left))
        (*count)++;
    log_bin *bins = flint_malloc(*count * sizeof(*bins));
    arb_t logarithm, x, term;
    fmpz_t fifth_power;
    arb_init(logarithm);
    arb_init(x);
    arb_init(term);
    fmpz_init(fifth_power);
    ulong left = 1;
    for (ulong bin = 0; bin < *count; bin++) {
        ulong width = bin_width(left);
        ulong center = left + width/2;
        bins[bin].moments = _arb_vec_init((slong)p->taylor_order);
        arb_init(bins[bin].log_center);
        arb_log_ui(bins[bin].log_center, center, p->bits);
        for (ulong n = left | 1; n < left + width && n <= p->cutoff; n += 2) {
            if (fmpz_is_zero(coeff + n/2))
                continue;
            fmpz_ui_pow_ui(fifth_power, n, 5);
            arb_set_fmpz(term, coeff + n/2);
            arb_div_fmpz(term, term, fifth_power, p->bits);
            arb_add(bins[bin].moments, bins[bin].moments, term, p->bits);
            if (n == center)
                continue;
            arb_log_ui(logarithm, n, p->bits);
            arb_sub(x, logarithm, bins[bin].log_center, p->bits);
            arb_mul_2exp_si(x, x, 5);
            for (ulong j = 1; j < p->taylor_order; j++) {
                arb_mul(term, term, x, p->bits);
                arb_add(bins[bin].moments + j, bins[bin].moments + j, term, p->bits);
            }
        }
        for (ulong j = 2; j < p->taylor_order; j++) {
            fmpz_fac_ui(fifth_power, j);
            arb_div_fmpz(bins[bin].moments + j, bins[bin].moments + j,
                         fifth_power, p->bits);
        }
        left += width;
    }
    fmpz_clear(fifth_power);
    arb_clear(term);
    arb_clear(x);
    arb_clear(logarithm);
    _fmpz_vec_clear(coeff, (slong)((p->cutoff + 1)/2));
    return bins;
}

/* This evaluates the Taylor polynomial. The error is added to the grid
 * sum from the uniform remainder bound and the sum of absolute weights. */
static void evaluate_series(acb_t result, const log_bin *bins, ulong count,
                            const arb_t time, const parameters *p)
{
    acb_t phase, value;
    arb_t argument, negative_time;
    acb_init(phase);
    acb_init(value);
    arb_init(argument);
    arb_init(negative_time);
    arb_neg(negative_time, time);
    arb_mul_2exp_si(argument, negative_time, -5);
    acb_zero(result);
    for (ulong b = 0; b < count; b++) {
        const arb_ptr moments = bins[b].moments;
        acb_set_arb(value, moments + p->taylor_order - 1);
        for (ulong j = p->taylor_order - 1; j > 0; j--) {
            acb_mul_arb(value, value, argument, p->bits);
            acb_mul_onei(value, value);
            acb_add_arb(value, value, moments + j - 1, p->bits);
        }
        arb_zero(acb_realref(phase));
        arb_mul(acb_imagref(phase), negative_time, bins[b].log_center, p->bits);
        acb_exp(phase, phase, p->bits);
        acb_addmul(result, phase, value, p->bits);
    }
    arb_clear(negative_time);
    arb_clear(argument);
    acb_clear(value);
    acb_clear(phase);
}

/* The sixfold zeta majorant on Re(z)=c, for integral c >= 1. */
static void zeta_majorant(arb_t bound, ulong c, slong bits)
{
    arb_set_ui(bound, 2*c+1);
    arb_div_ui(bound, bound, 2*c-1, bits);
    arb_pow_ui(bound, bound, 6, bits);
}

static void gamma_majorant(arb_t bound, ulong c, ulong power,
                           const arb_t angle, const arb_t scale, slong bits)
{
    arb_t term;
    arb_init(term);
    arb_pow_ui(bound, scale, c, bits);
    for (ulong j = 0; j < 3; j++) {
        arb_fac_ui(term, c+j, bits);
        arb_mul(bound, bound, term, bits);
    }
    arb_set_ui(term, c);
    arb_pow_ui(term, term, power, bits);
    arb_div(bound, bound, term, bits);
    arb_cos(term, angle, bits);
    arb_pow_ui(term, term, 3*c+6, bits);
    arb_div(bound, bound, term, bits);
    arb_clear(term);
}

static void error_budget(arb_ptr errors, ulong power, const arb_t pi,
                         const arb_t scale, const parameters *p)
{
    slong bits = p->bits;
    arb_t angle, decay, other, factor, bound, term;
    arb_init(angle);
    arb_init(decay);
    arb_init(other);
    arb_init(factor);
    arb_init(bound);
    arb_init(term);

    /* Infinite-grid aliasing on the strip 1 <= Re(z) <= 3. */
    arb_div_ui(angle, pi, 6, bits);
    arb_mul_ui(decay, angle, 3, bits);
    gamma_majorant(bound, 1, power, angle, scale, bits);
    zeta_majorant(term, 1, bits);
    arb_mul(bound, bound, term, bits);
    gamma_majorant(other, 3, power, angle, scale, bits);
    zeta_majorant(term, 3, bits);
    arb_addmul(bound, other, term, bits);
    arb_mul_ui(term, pi, 2*p->inverse_step, bits);
    arb_expm1(term, term, bits);
    arb_mul(term, term, decay, bits);
    arb_mul(term, term, pi, bits);
    arb_mul_2exp_si(bound, bound, 1);
    arb_div(errors, bound, term, bits);

    /* Vertical grid tail, with a stronger Gamma rotation. */
    arb_div_ui(angle, pi, 3, bits);
    arb_mul_ui(decay, angle, 3, bits);
    gamma_majorant(bound, 2, power, angle, scale, bits);
    zeta_majorant(term, 2, bits);
    arb_mul(bound, bound, term, bits);
    arb_div_ui(factor, decay, p->inverse_step, bits);
    arb_neg(factor, factor);
    arb_expm1(term, factor, bits);
    arb_neg(term, term);
    arb_mul_ui(term, term, p->inverse_step, bits);
    arb_mul(term, term, pi, bits);
    arb_mul_ui(factor, factor, p->grid_half_width + 1, bits);
    arb_exp(factor, factor, bits);
    arb_mul(bound, bound, factor, bits);
    arb_mul_2exp_si(bound, bound, 1);
    arb_div(errors + 1, bound, term, bits);

    /* Dirichlet tail after moving it to Re(z)=coefficient_line. */
    arb_div_ui(angle, pi, 20, bits);
    gamma_majorant(bound, p->coefficient_line, power, angle, scale, bits);
    arb_mul_ui(bound, bound, 2*729, bits);
    arb_set_ui(term, p->cutoff);
    arb_pow_ui(term, term, p->coefficient_line - 1, bits);
    arb_mul(term, term, pi, bits);
    arb_mul(term, term, angle, bits);
    arb_mul_ui(term, term, 3, bits);
    arb_div(errors + 2, bound, term, bits);

    arb_clear(term);
    arb_clear(bound);
    arb_clear(factor);
    arb_clear(other);
    arb_clear(decay);
    arb_clear(angle);
}

static void central_coefficients(arb_ptr sums, arb_struct errors[2][4],
                                 const arb_t pi, const arb_t scale, const parameters *p)
{
    ulong count;
    log_bin *bins = logarithmic_moments(&count, p);
    slong bits = p->bits;
    acb_t z, z2, gamma, value, term, weight;
    acb_init(z);
    acb_init(z2);
    acb_init(gamma);
    acb_init(value);
    acb_init(term);
    acb_init(weight);
    arb_t time, log_scale, magnitude, factor, remainder;
    arb_init(time);
    arb_init(log_scale);
    arb_init(magnitude);
    arb_init(factor);
    arb_init(remainder);
    arb_ptr total_weight = _arb_vec_init(2);
    arb_log(log_scale, scale, bits);

    for (ulong k = 0; k <= p->grid_half_width; k++) {
        arb_set_ui(time, k);
        arb_div_ui(time, time, p->inverse_step, bits);
        evaluate_series(value, bins, count, time, p);
        arb_set_ui(acb_realref(z), 2);
        arb_set(acb_imagref(z), time);
        acb_mul(z2, z, z, bits);
        acb_mul_arb(gamma, z, log_scale, bits);
        acb_exp(gamma, gamma, bits);
        for (ulong j = 1; j <= 3; j++) {
            acb_add_ui(term, z, j, bits);
            acb_gamma(term, term, bits);
            acb_mul(gamma, gamma, term, bits);
        }
        if (k > 0)
            acb_mul_2exp_si(gamma, gamma, 1);
        acb_div(weight, gamma, z, bits);
        for (int j = 0; j < 2; j++) {
            acb_abs(magnitude, weight, bits);
            arb_add(total_weight + j, total_weight + j, magnitude, bits);
            acb_mul(term, weight, value, bits);
            arb_add(sums + j, sums + j, acb_realref(term), bits);
            acb_div(weight, weight, z2, bits);
        }
    }

    /* On the imaginary axis the Taylor remainder has no exp(|x|) loss. */
    arb_set_ui(remainder, p->grid_half_width);
    arb_div_ui(remainder, remainder, 32*p->inverse_step, bits);
    arb_pow_ui(remainder, remainder, p->taylor_order, bits);
    arb_fac_ui(magnitude, p->taylor_order, bits);
    arb_div(remainder, remainder, magnitude, bits);
    zeta_majorant(magnitude, 2, bits);
    arb_mul(remainder, remainder, magnitude, bits);
    arb_inv(factor, pi, bits);
    arb_div_ui(factor, factor, p->inverse_step, bits);
    for (int j = 0; j < 2; j++) {
        arb_mul(sums + j, sums + j, factor, bits);
        error_budget(errors[j], (ulong)(2*j + 1), pi, scale, p);
        arb_mul(errors[j] + 3, total_weight + j, factor, bits);
        arb_mul(errors[j] + 3, errors[j] + 3, remainder, bits);
        for (int k = 0; k < 4; k++)
            arb_add_error(sums + j, errors[j] + k);
    }

    _arb_vec_clear(total_weight, 2);
    arb_clear(remainder);
    arb_clear(factor);
    arb_clear(magnitude);
    arb_clear(log_scale);
    arb_clear(time);
    acb_clear(weight);
    acb_clear(term);
    acb_clear(value);
    acb_clear(gamma);
    acb_clear(z2);
    acb_clear(z);
    for (ulong b = 0; b < count; b++) {
        _arb_vec_clear(bins[b].moments, (slong)p->taylor_order);
        arb_clear(bins[b].log_center);
    }
    flint_free(bins);
}

static void print_endpoint(const arb_t ball, int upper, slong bits)
{
    arf_t bound;
    fmpz_t denominator, endpoint;
    arb_t scaled;
    arf_init(bound);
    fmpz_init(denominator);
    fmpz_init(endpoint);
    arb_init(scaled);
    fmpz_ui_pow_ui(denominator, 10, 52);
    arb_mul_fmpz(scaled, ball, denominator, bits);
    if (upper)
        arb_get_ubound_arf(bound, scaled, bits);
    else
        arb_get_lbound_arf(bound, scaled, bits);
    arf_get_fmpz(endpoint, bound, upper ? ARF_RND_CEIL : ARF_RND_FLOOR);
    putchar('"');
    fmpz_print(endpoint);
    putchar('"');
    arb_clear(scaled);
    fmpz_clear(endpoint);
    fmpz_clear(denominator);
    arf_clear(bound);
}

static void print_ball(const arb_t ball, slong bits)
{
    if (!arb_is_finite(ball))
        flint_abort();
    putchar('[');
    print_endpoint(ball, 0, bits);
    printf(", ");
    print_endpoint(ball, 1, bits);
    putchar(']');
}

int main(int argc, char **argv)
{
    if (argc != 2)
        return 2;
    parameters p;
    if (strcmp(argv[1], "primary") == 0)
        p = (parameters){9000000, 192, 20, 800, 43, 54};
    else if (strcmp(argv[1], "control") == 0)
        p = (parameters){11000000, 224, 22, 920, 46, 60};
    else if (strcmp(argv[1], "pilot") == 0)
        p = (parameters){320000, 96, 7, 210, 14, 36};
    else
        return 2;

    arb_t pi, scale, slope, curvature, derivative, term;
    arb_init(pi);
    arb_init(scale);
    arb_init(slope);
    arb_init(curvature);
    arb_init(derivative);
    arb_init(term);
    arb_const_pi(pi, p.bits);
    arb_set_ui(scale, CONDUCTOR);
    arb_sqrt(scale, scale, p.bits);
    arb_mul_2exp_si(term, pi, 1);
    arb_pow_ui(term, term, 3, p.bits);
    arb_div(scale, scale, term, p.bits);
    arb_ptr sums = _arb_vec_init(2);
    arb_struct errors[2][4];
    for (int j = 0; j < 2; j++)
        for (int k = 0; k < 4; k++)
            arb_init(errors[j] + k);

    central_coefficients(sums, errors, pi, scale, &p);

    /* Evenness of Phi eliminates L'(3). G(0)=2. */
    arb_log(slope, scale, p.bits);
    arb_const_euler(term, p.bits);
    arb_mul_ui(term, term, 3, p.bits);
    arb_sub(slope, slope, term, p.bits);
    arb_set_ui(term, 5);
    arb_mul_2exp_si(term, term, -1);
    arb_add(slope, slope, term, p.bits);
    arb_mul(curvature, pi, pi, p.bits);
    arb_mul_2exp_si(curvature, curvature, -1);
    arb_set_ui(term, 9);
    arb_mul_2exp_si(term, term, -2);
    arb_sub(curvature, curvature, term, p.bits);
    arb_mul(term, slope, slope, p.bits);
    arb_sub(term, term, curvature, p.bits);
    arb_mul_2exp_si(term, term, -1);
    arb_set(derivative, sums + 1);
    arb_addmul(derivative, term, sums, p.bits);
    arb_mul_2exp_si(derivative, derivative, -1);

    if ((strcmp(argv[1], "pilot") != 0 && arb_rel_accuracy_bits(derivative) < 124)
        || !arb_contains_zero(sums))
        flint_abort();

    printf("{\n  \"schema\": 1,\n");
    printf("  \"conductor\": %d,\n  \"root_number\": 1,\n", CONDUCTOR);
    printf("  \"curve\": [0, -1, 0, -77, 289],\n  \"cutoff\": %lu,\n", p.cutoff);
    printf("  \"bits\": %ld,\n  \"inverse_step\": %lu,\n", p.bits, p.inverse_step);
    printf("  \"grid_half_width\": %lu,\n  \"coefficient_line\": %lu,\n",
           p.grid_half_width, p.coefficient_line);
    printf("  \"log_taylor_order\": %lu,\n  \"denominator_power_of_ten\": 52,\n", p.taylor_order);
    printf("  \"completed_constant\": ");
    print_ball(sums, p.bits);
    printf(",\n  \"completed_quadratic\": ");
    print_ball(sums + 1, p.bits);
    printf(",\n  \"uncompleted_quadratic\": ");
    print_ball(derivative, p.bits);
    printf(",\n  \"absolute_error_upper\": {\n");
    for (int j = 0; j < 2; j++) {
        printf("    \"%d\": {\"aliasing\": ", 2*j + 1);
        print_endpoint(errors[j], 1, p.bits);
        printf(", \"vertical_tail\": ");
        print_endpoint(errors[j] + 1, 1, p.bits);
        printf(", \"coefficient_tail\": ");
        print_endpoint(errors[j] + 2, 1, p.bits);
        printf(", \"log_taylor\": ");
        print_endpoint(errors[j] + 3, 1, p.bits);
        printf("}%s\n", j == 0 ? "," : "");
    }
    printf("  }\n}\n");

    for (int j = 0; j < 2; j++)
        for (int k = 0; k < 4; k++)
            arb_clear(errors[j] + k);
    _arb_vec_clear(sums, 2);
    arb_clear(term);
    arb_clear(derivative);
    arb_clear(curvature);
    arb_clear(slope);
    arb_clear(scale);
    arb_clear(pi);
    flint_cleanup();
    return 0;
}
