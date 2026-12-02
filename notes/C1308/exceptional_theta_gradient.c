/* Enclose the first Taylor jet of every genus-five theta function at zero. */
#include <flint/acb_mat.h>
#include <flint/acb.h>
#include <flint/arb.h>
#include <flint/acb_theta.h>
#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    const slong g = 5, prec = 224, chars = 1024;
    acb_mat_t a, b, tau;
    acb_mat_init(a, g, g);
    acb_mat_init(b, g, g);
    acb_mat_init(tau, g, g);
    arb_t t, magnitude, threshold;
    arb_init(t);
    arb_init(magnitude);
    arb_init(threshold);
    arb_one(threshold);
    arb_mul_2exp_si(threshold, threshold, -80);
    char interval[256];
    if (scanf("%255s", interval) != 1 || arb_set_str(t, interval, prec))
        return 1;
    for (slong j = 0; j < 2*g; j++) {
        for (slong i = 0; i < g; i++) {
            long x, y;
            if (scanf("%ld%ld", &x, &y) != 2)
                return 2;
            acb_ptr z = j < g ? acb_mat_entry(a, i, j) : acb_mat_entry(b, i, j-g);
            arb_set_si(acb_realref(z), x);
            arb_mul_si(acb_imagref(z), t, y, prec);
        }
    }
    if (!acb_mat_solve(tau, a, b, prec))
        return 3;
    for (slong i = 0; i < g; i++)
        for (slong j = 0; j < i; j++) {
            if (!acb_overlaps(acb_mat_entry(tau,i,j), acb_mat_entry(tau,j,i)))
                return 4;
            acb_set(acb_mat_entry(tau,j,i), acb_mat_entry(tau,i,j));
        }
    const slong jet = acb_theta_jet_nb(1,g);
    if (jet != 1+g)
        return 5;
    acb_ptr zero = _acb_vec_init(g);
    acb_ptr values = _acb_vec_init(chars*jet);
    acb_theta_jet(values, zero, 1, tau, 1, 0, 1, 0, prec);
    unsigned odd_count = 0, excluded = 0, separated = 0;
    for (ulong ab = 0; ab < (ulong)chars; ab++) {
        acb_srcptr value = values + ab*jet;
        int seen = 0, large = 0;
        for (slong i = 0; i < jet; i++)
            if (!acb_is_finite(value+i))
                return 6;
        for (slong i = 1; i < jet; i++) {
            seen |= !acb_contains_zero(value+i);
            acb_abs(magnitude, value+i, prec);
            large |= arb_gt(magnitude, threshold);
        }
        if (acb_theta_char_is_even(ab,g)) {
            if (seen)
                return 7;
        } else {
            if (!acb_contains_zero(value))
                return 8;
            odd_count++;
            separated += large;
            if (seen)
                excluded++;
            else
                printf("possible %lu\n", ab);
        }
    }
    printf("odd %u excluded %u separated %u\n", odd_count, excluded, separated);
    _acb_vec_clear(values,chars*jet);
    _acb_vec_clear(zero,g);
    acb_mat_clear(a);
    acb_mat_clear(b);
    acb_mat_clear(tau);
    arb_clear(t);
    arb_clear(magnitude);
    arb_clear(threshold);
    flint_cleanup();
    return odd_count != 496;
}
