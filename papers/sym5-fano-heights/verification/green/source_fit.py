"""Replay the independent 18-by-14 Betti-reality source fit."""
import mpmath as mp
from flint import acb, acb_poly, arb, arb_mat, ctx
from periods import (BRANCH_LEADING, BRANCH_VALUE, SOURCE_COEFFICIENTS,
                     candidate, system, trace_loop)


def mp_point(x):
    return mp.mpf(x.mid().str(mp.mp.dps+10, radius=False))


def diagnostics(matrix, right, candidate_right):
    mat = mp.matrix([[mp_point(x) for x in row] for row in matrix])
    _, singular, _ = mp.svd(mat)
    coeffs = candidate()
    enclosure_mat = arb_mat(matrix)
    enclosure_rhs = arb_mat([[value] for value in right])
    transpose = enclosure_mat.transpose()
    normal_matrix = transpose*enclosure_mat
    enclosure = normal_matrix.solve(transpose*enclosure_rhs)
    discrepancy = max(
        abs(acb(enclosure[i, 0]-coeffs[i+1], enclosure[i+4, 0])).abs_upper()
        for i in range(4)
    )
    nonsingular = not normal_matrix.det().contains(0)
    assert nonsingular
    print("smallest singular value (midpoint):", mp.nstr(singular[singular.rows - 1, 0], 10))
    print("normal matrix determinant excludes zero:", nonsingular)
    print("certified least-squares coefficient discrepancy bound:", discrepancy.str(12))
    middle = [acb(enclosure[i, 0], enclosure[i+4, 0]) for i in range(4)]
    for i, value in enumerate(middle, 1):
        print(f"normalized X coefficient {i}:", value.str(32))

    total = arb(BRANCH_VALUE)/(BRANCH_LEADING*27**5)
    p_coeffs = [total-1-sum(middle), *middle, acb(1)]
    z_num = (acb(1)/27)*acb_poly([-729, 5])
    z_den = acb_poly([-5, 1])
    z_polynomial = sum(c*z_num**i*z_den**(5-i) for i, c in enumerate(p_coeffs))
    z_monic = (1/z_polynomial[5])*z_polynomial
    coefficient_error = max(abs(z_monic[i]-c).abs_upper() for i, c in enumerate(SOURCE_COEFFICIENTS))
    print("monic z coefficients (midpoints):", [z_monic[i].real.mid().str(24) for i in range(6)])
    print("certified monic z discrepancy bound:", coefficient_error.str(12))

    integer_columns = [row[8:] for row in matrix]
    candidate_mat = arb_mat(integer_columns)
    candidate_rhs = arb_mat([[value] for value in candidate_right])
    transpose = candidate_mat.transpose()
    candidate_solution = (transpose*candidate_mat).solve(transpose*candidate_rhs)
    fixed_primitive = [candidate_solution[i, 0].mid() for i in range(6)]
    residuals = [
        sum(x*y for x, y in zip(row, fixed_primitive))-value
        for row, value in zip(integer_columns, candidate_right)
    ]
    print("candidate reality residual upper bound:", max(abs(val).abs_upper() for val in residuals).str(12))
    return p_coeffs, [-enclosure[i, 0] for i in range(8, 14)]



def main():
    ctx.dps = 170
    ctx.cap = 360
    mp.mp.dps = 160
    loops = [trace_loop(pole, radius, 360) for pole, radius in
             [(acb(5), 2), (acb(27), 4), (acb(arb(729)/5), 10)]]
    matrices = [mp.matrix(monodromy) for monodromy, _ in loops]
    assert matrices[2]*matrices[1]*matrices[0] == -mp.eye(2)
    matrix, right, candidate_right = system(loops)
    assert len(matrix) == 18 and all(len(row) == 14 for row in matrix)
    diagnostics(matrix, right, candidate_right)


if __name__ == "__main__":
    main()
