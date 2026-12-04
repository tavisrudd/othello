"""A divisor-side importance sampler for the B,B mean in the algebraic anchor normalization."""
import argparse
from itertools import product
from math import pi
import numpy as np
from ambient_green import green, uniformize
from surface_sampler import sample_surface_mixture, W_MARKING

OMEGA = 3.054069720935874910
BETA = 0.131733450952141295
DEGREES = np.array([100003, 100019, 100043, 100049, 100057])
CENTERS = np.array([-4, -1, 2, 5, 8])


def anchor(rng):
    phase = rng.integers(DEGREES) / DEGREES
    x = CENTERS + np.exp(np.log(2)/DEGREES + 2j*pi*phase)
    y = rng.choice([-1, 1], 5) * np.sqrt(x**3-x**2-77*x+289)
    return uniformize(np.stack([x, y], axis=-1))


def draw(rng, group_count):
    xy, first, _, density1 = sample_surface_mixture(rng.choice([-1, 1])*W_MARKING, rng, OMEGA)
    uv, second, _, density2 = sample_surface_mixture(rng.choice([-1, 1])*W_MARKING, rng, OMEGA)
    z, w, a = uniformize(xy), uniformize(uv), anchor(rng)
    # Integrate the 32 signs exactly for each random permutation.
    if group_count % 32:
        raise ValueError("use a positive multiple of 32 signed permutations")
    perms = np.repeat([rng.permutation(5) for _ in range(group_count//32)], 32, axis=0)
    signs = np.tile(list(product((-1, 1), repeat=5)), (group_count//32, 1))
    inversions = sum(perms[:, i] > perms[:, j] for i in range(5) for j in range(i+1, 5))
    chi = signs.prod(axis=1) * (1-2*(inversions % 2))
    image = z + signs*w[perms]
    jacobian = np.concatenate([np.broadcast_to(first, (group_count,5,2)),
                               signs[...,None]*second[perms]], axis=2)
    # Cauchy-Binet avoids cancellation in the determinant of the Gram matrix.
    volume = sum(np.abs(np.linalg.det(np.delete(jacobian, j, axis=1)))**2 for j in range(5))
    volume *= 1/(density1*density2)
    kernel = (green(a-image) + green(a+image))/2
    # Two signs of each marking and both images under total inversion.
    # The probability over the signed permutations absorbs their group order.
    integral = -8*pi/BETA**5 * np.mean(chi * volume * kernel)
    area = volume.mean()/BETA**4
    return integral, area


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", type=int, default=2048)
    parser.add_argument("--permutations", type=int, default=64)
    parser.add_argument("--seed", type=int, default=133903)
    options = parser.parse_args()
    rng = np.random.default_rng(options.seed)
    print(f"seed={options.seed} surface pairs={options.rows} signed permutations/pair={options.permutations}", flush=True)
    values = np.array([draw(rng, options.permutations) for _ in range(options.rows)])
    print("diagonal, area controls and standard errors (per independent surface pair)")
    for moment, column in zip(("BB_arch", "area"), values.T, strict=True):
        print(moment, f"mean={column.mean():.7g} se={column.std(ddof=1)/np.sqrt(len(column)):.7g}",
              f"median={np.median(column):.7g} max_abs={np.abs(column).max():.7g}")
        print("quarters", *(f"{batch.mean():.7g}" for batch in np.array_split(column,4)))
    # E(sum of squares of four random signs)=4; there are five projections.
    print("exact unsigned area/Beta^4 =", 5*16*(62-2*4))


if __name__ == "__main__":
    main()
