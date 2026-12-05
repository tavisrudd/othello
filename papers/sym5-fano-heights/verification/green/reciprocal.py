"""Isolate the degree-three map on the two elliptic period lattices."""
from flint import acb, arb, arb_mat, ctx
from periods import integrate_path


def main():
    ctx.dps = 120
    ctx.cap = 255
    imaginary = acb(0, 1)
    u = arb(7)
    bases = []
    for parameter in (u, -27/u):
        x = parameter**2
        transfer, _, steps = integrate_path(
            [acb(0), 12*imaginary, x+12*imaginary, acb(x)], 255
        )
        print("period transport steps:", steps)
        bases.append(transfer[0])
    target, source = bases
    source_matrix = arb_mat([[z.real for z in source], [z.imag for z in source]])
    images = [-(u/3)*z for z in target]
    image_matrix = arb_mat([[z.real for z in images], [z.imag for z in images]])
    enclosure = source_matrix.solve(image_matrix)
    integer_matrix = [[enclosure[j, i].unique_fmpz() for j in range(2)]
                      for i in range(2)]
    assert all(value is not None for row in integer_matrix for value in row)
    integer_matrix = [[int(value) for value in row] for row in integer_matrix]
    assert integer_matrix == [[0, -1], [3, -3]]
    assert integer_matrix[0][0]*integer_matrix[1][1] - integer_matrix[0][1]*integer_matrix[1][0] == 3
    print("degree-three pushforward on elliptic evaluations:", integer_matrix)


if __name__ == "__main__":
    main()
