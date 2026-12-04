"""Check sampled fibers, elliptic targets and pullback derivatives."""

import json

import numpy as np

from surface_sampler import (
    W_MARKING,
    _FRAMES,
    _FRAME_INVERSES,
    _PENCIL_TO_LABELS,
    _draw_graph,
    _edge_stars,
    _equations,
    _frame_densities,
    _separation,
    graph_lines,
)


def check(seed=1339, draws=128):
    rng = np.random.default_rng(seed)
    evaluations = {
        "seed": seed,
        "draws_per_embedding": draws,
        "largest_base_norm": 0,
        "max_graph_residual": 0,
        "max_curve_residual": 0,
        "min_sheet_separation": np.inf,
        "max_differential_residual": 0,
        "max_conjugation_residual": 0,
        "max_continuation_disagreement": 0,
    }
    for index in range(draws):
        coefficients = rng.standard_normal(3) + 1j*rng.standard_normal(3)
        base = coefficients[:2]/coefficients[2]
        evaluations["largest_base_norm"] = max(
            evaluations["largest_base_norm"], float(np.linalg.norm(base)),
        )
        sols, gradients = graph_lines(base, W_MARKING)
        reflected, conjugate_gradients = graph_lines(base.conjugate(), W_MARKING.conjugate())
        assert len(sols) == len(reflected) == 16
        if index < 16:
            continued, _ = graph_lines(base, W_MARKING, continuation=True)
            distances = np.linalg.norm(sols[:, None]-continued[None, :], axis=2)
            assert len(np.unique(np.argmin(distances, axis=1))) == 16
            error = np.max(np.min(distances, axis=1)/(1+np.linalg.norm(sols, axis=1)))
            evaluations["max_continuation_disagreement"] = max(
                evaluations["max_continuation_disagreement"], float(error),
            )
        sheet = index % 16
        conjugate_distances = np.linalg.norm(reflected-sols[sheet].conjugate(), axis=1)
        conjugate_sheet = np.argmin(conjugate_distances)
        endpoints = []
        for s, parameters, roots, partials, selected in (
            (W_MARKING, base, sols, gradients, sheet),
            (W_MARKING.conjugate(), base.conjugate(), reflected, conjugate_gradients, conjugate_sheet),
        ):
            values, _, _, scale = _equations(parameters, roots, 6/(s-1))
            evaluations["max_graph_residual"] = max(
                evaluations["max_graph_residual"], float(np.max(np.abs(values)/scale)),
            )
            relative_separation = np.min(_separation(roots)/(1+np.linalg.norm(roots, axis=1)))
            evaluations["min_sheet_separation"] = min(
                evaluations["min_sheet_separation"], float(relative_separation),
            )
            points, dz = _edge_stars(parameters, roots[selected], partials[selected], s, 1)
            endpoints.append(points)
            x, y = points.T
            terms = np.stack((y*y, -x**3, x*x, 77*x, np.full(5, -289)))
            residual = np.max(np.abs(np.sum(terms, axis=0))/np.sum(np.abs(terms), axis=0))
            evaluations["max_curve_residual"] = max(evaluations["max_curve_residual"], float(residual))

            if index < 8:
                # Move the input and solve the neighboring line independently.
                # Test both real and imaginary perturbations of the complex chart.
                for axis in np.eye(2):
                    for h in (1e-5, 1e-5j):
                        moved = []
                        for direction in (-1, 1):
                            neighbor = parameters + direction*h*axis
                            candidates, tangents = graph_lines(neighbor, s)
                            nearest = np.argmin(np.linalg.norm(candidates-roots[selected], axis=1))
                            limits, _ = _edge_stars(neighbor, candidates[nearest], tangents[nearest], s, 1)
                            moved.append(limits[:, 0])
                        finite = (moved[1]-moved[0])/(4*h*y)
                        analytic = dz @ axis
                        error = np.max(np.abs(finite-analytic)/(1+np.abs(analytic)))
                        evaluations["max_differential_residual"] = max(
                            evaluations["max_differential_residual"], float(error),
                        )
        reference, conjugate = endpoints
        error = np.max(np.abs(reference.conjugate()-conjugate)/(1+np.abs(reference)))
        evaluations["max_conjugation_residual"] = max(
            evaluations["max_conjugation_residual"], float(error),
        )

    assert evaluations["max_graph_residual"] < 1e-12, evaluations
    assert evaluations["max_curve_residual"] < 2e-7, evaluations
    assert evaluations["min_sheet_separation"] > 1e-6, evaluations
    assert evaluations["max_differential_residual"] < 2e-6, evaluations
    assert evaluations["max_conjugation_residual"] < 1e-6, evaluations
    assert evaluations["max_continuation_disagreement"] < 1e-9, evaluations
    evaluations.update(check_mixture(seed, 2*draws))
    print(json.dumps(evaluations, indent=2))


def check_mixture(seed, draws):
    rng = np.random.default_rng(seed+1)
    inverse_indices = {tuple(permutation): i for i, permutation in enumerate(_FRAMES)}
    labels_to_pencil = np.array([
        [1, 1, 0, 0, 0, 0],
        [0, 0, 1, 1, 0, 0],
        [1, -1, 0, 0, 0, 0],
        [0, 0, 1, -1, 0, 0],
        [0, 0, 0, 0, 1, -1],
    ]) / 2
    identity_density_errors, weights, point_errors, dz_errors, density_errors = [], [], [], [], []
    for draw in range(draws):
        s, base, graph, gradient = _draw_graph(W_MARKING, rng, False)
        inverse = _FRAME_INVERSES[rng.integers(len(_FRAMES))]
        densities = _frame_densities(base, graph, gradient)
        mean = np.mean(densities)
        fs = (2/np.pi**2)/(1+np.sum(np.abs(base)**2))**3
        identity_density_errors.append(abs(densities[0]/fs-1))
        weights.append(densities[inverse_indices[tuple(inverse)]]/mean)
        if draw >= 16:
            continue
        # Change the sampled graph back to the fixed global chart. Compute
        # the coordinates and their differentials using a separate linear solve.
        transformation = labels_to_pencil @ _PENCIL_TO_LABELS[inverse]
        a, b = base
        c, d, e, f = graph
        dc, dd, de, df = gradient
        rows = np.array([[1, 0, a, c, e], [0, 1, b, d, f]]) @ transformation.T
        row_partials = np.array([
            [[0, 0], [0, 0], [1, 0], dc, de],
            [[0, 0], [0, 0], [0, 1], dd, df],
        ])
        row_partials = np.einsum("jv,lvk->klj", transformation, row_partials)
        leading = rows[:, :2]
        normalized = np.linalg.solve(leading, rows)
        normalized_partials = np.linalg.solve(leading, row_partials-row_partials[:, :, :2] @ normalized)
        global_base = normalized[:, 2]
        global_graph = normalized[:, 3:].T.ravel()
        base_partials = normalized_partials[:, :, 2].T
        roots, gradients = graph_lines(global_base, s)
        nearest = np.argmin(np.linalg.norm(roots-global_graph, axis=1))
        assert np.linalg.norm(roots[nearest]-global_graph) < 1e-9*(1+np.linalg.norm(global_graph))
        sample_points, sample_dz = _edge_stars(base, graph, gradient, s, 1, inverse)
        global_points, global_dz = _edge_stars(global_base, roots[nearest], gradients[nearest], s, 1)
        point_errors.append(np.max(np.abs(sample_points-global_points)/(1+np.abs(global_points))))
        dz_errors.append(np.max(np.abs(sample_dz-global_dz @ base_partials)/(1+np.abs(sample_dz))))
        density_factor = abs(np.linalg.det(base_partials))**2
        global_mean = np.mean(_frame_densities(global_base, roots[nearest], gradients[nearest]))
        density_errors.append(abs(mean/(global_mean*density_factor)-1))

    result = {
        "mixture_draws": draws,
        "max_identity_density_error": float(max(identity_density_errors)),
        "max_frame_curve_error": float(max(point_errors)),
        "max_frame_derivative_error": float(max(dz_errors)),
        "max_frame_density_error": float(max(density_errors)),
        "mixture_single_frame_mass": float(np.mean(weights)),
        "mixture_single_frame_mass_standard_error": float(np.std(weights, ddof=1)/np.sqrt(draws)),
    }
    assert max(identity_density_errors) < 1e-9, result
    assert max(point_errors) < 1e-6, result
    assert max(dz_errors) < 1e-7, result
    assert max(density_errors) < 1e-8, result
    assert abs(result["mixture_single_frame_mass"]-1) < 4*result["mixture_single_frame_mass_standard_error"], result
    return result


if __name__ == "__main__":
    check()
