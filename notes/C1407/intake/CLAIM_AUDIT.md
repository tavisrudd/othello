# Claim and priority audit

## Disposition

The manuscript does not explicitly announce that it is the first discovery of order-by-disorder or barrierless entropic metastability. Its central contribution is the exact derivation of a particular effective dynamical network, together with a theorem for a specified class of quartic junctions. Nevertheless, the current related-work discussion understates direct antecedents of some of its general mechanisms. The risk is chiefly **implicit priority through omission**, not an identified false theorem or copied result.

| Assertion / location | Priority or scope risk | Required revision |
|---|---|---|
| Introduction: entropic selection on a continuum of minimizers | Medium: recognized in order-by-disorder; existing Moessner reference is appropriate but underused | Explain the precise overlap of the harmonic divergence criterion with the junction dimension threshold. |
| General junction section (`thm:general`): d>2, marginal d=2 | High: criterion is predicted by Moessner–Chalker Eq. (4.3) | Cite and instantiate their notation. Claim rigorous leading mass and capacity asymptotics, not discovery of the dimensional criterion. |
| Resistance integral / electrical network | High: explicit reciprocal-weight line integrals and mass-normalized rates already occur in sticky Brownian motion | Cite Holmes-Cerfon, Gortler & Brenner, Eqs. (28)–(30), compare model and limit; avoid priority language about the construction itself. |
| Barrier-free slow switching, polynomial timescale | High if generalized beyond the stated example: related entropic trapping predates this paper | Cite Hsu 2025/2026 and distinguish hard prescribed geometry from smooth potential-induced geometry. Claim the exponent and coefficients for the stated class. |
| Abstract / general theorem description | Medium: locally nondegenerate quartic junction is too easily read as arbitrary quartic singularity | Explicitly require a finite network with geodesic line germs, stated quadratic fast directions, quartic soft normal form, nondegenerate transverse Hessian on the regular strata and junction hypotheses, common d>2 where required. |
| Effective network described as exact | Medium: may conflate algebraically exact weights with finite-noise dynamics | Say exact formulas for leading-order limiting conductances and rates. The finite-noise diffusion is not an exact six-state chain. |
| Section 8: local Poincaré inequality, resolvent/Markov theorem | Medium: standard tools and a broader graph-like-space literature | Attribute the Hardy/Muckenhoupt and varying-Hilbert-space/resolvent tools; compare theorem hypotheses. Keep the stationary finite-dimensional scope. |
| Order-six algebraic census | Medium: broad algebraic Kuramoto solving is well established | Cite Mehta et al. and Chen et al.; audit prior counts for this specific signed coupling and distinguish algebraic vs physical counts. |
| Paley/conference algebra and graph descriptions | Low to medium: classical combinatorial objects | Verify references for the specific two-graph / switching equivalences. State what is derived here rather than what is classical. |
| Six-state, order-ten model, exact coefficients and capacity limits | No direct conflicting result located | Retain theorem statements subject to independent proof verification. No firstness claim. |
| Smooth perturbations, stationary Markov limit | No direct conflicting result located | Retain precise perturbation scale and hypotheses. Do not imply nonstationary or path convergence. |
| Global spectral gap | Already appropriately separated | Preserve open status of lower bound; do not conflate local equilibration or trace convergence with the full gap. |

## A. Concrete dimensional-priority issue

Moessner–Chalker (1998), Sec. IV B, Eq. (4.3), studies the contribution near a selected stratum of dimension S within a ground manifold of dimension D, when M transverse harmonic modes acquire quadratic softness. Their harmonic counting yields an integral of the form

    integral v^(D-S-M-1) dv.

For the present one-dimensional regular ground-state arcs meeting at isolated vertices, D=1, S=0, and M=d-1 (d soft dimensions at the junction, of which one is the direction of the regular arc). Hence the exponent is 1-d. This predicts a finite integral for d<2, a logarithmic divergence for d=2, and a power divergence for d>2. In particular **d=2 is also a selection regime**; d>2 is the regime of power-law dominance in the theorem. The existing manuscript references Moessner–Chalker for order-by-disorder and the four-spin example, but does not make this precise correspondence explicit.

This is a strong antecedent of the criterion, not a proof of the current theorem: the harmonic approximation is singular at the vertex, and the rigorous quartic analysis identifies the cutoff, leading mass constants, effective capacities and dynamical timescale.

Source: https://arxiv.org/abs/cond-mat/9807384 (verify title/version against the existing `moessner` entry), Phys. Rev. B 58, 12049 (1998), DOI 10.1103/PhysRevB.58.12049. Compare IV A and IV B and the planar tetrahedron discussion in III A. Do not claim the harmonic expression alone establishes the full quartic theorem.

## B. Explicit resistance priority issue

Holmes-Cerfon, Gortler & Brenner (2013), section on transition rates for sticky Brownian motion, Eqs. (28)–(30), obtain transition-rate formulas through weighted one-dimensional connecting strata and equilibrium occupancies. The reciprocal-weight integral and addition of parallel conductances are direct precedents of the network recipe used here. Their limit concerns short-range interacting particles, with sticky geometric strata, not the low-temperature limit of this fixed oscillator potential. They do not supply the conference-specific algebra, the junction-mass calculation, or the manuscript's local Poincaré/resolvent result. Compare precise normalizations before making a coefficient-level claim.

## C. Entropic metastability precedent

Hsu's November 2025 preprint (v3 November 2026) is earlier than the current December 2026 release. It derives entropic metastability from the relative vertex and tube volumes in shrinking reflecting domains, including exponential holding laws and network transition rates at appropriate scales. In Theorem 1.2, the first-scale regime has a uniquely smallest vertex radius and larger vertices are absorbing at that scale. This is not the symmetric all-vertices-communicate theorem of the present paper. But do not overgeneralize this distinction to all of Hsu's analysis or to other related works: check the other scaling regimes and the semi-Markov literature.

## D. Safe contribution statement

Use a contribution statement along these lines:

> For the specified signed conference coupling, we determine the singular ground-state network algebraically and derive its low-noise effective dynamics from the smooth potential. The derivation identifies the leading vertex masses, arc conductances and polynomial timescale, proves the requisite local equilibration and capacity asymptotics, and establishes the stated stationary finite-dimensional limit. The accompanying quartic-junction result makes the mass and conductance calculation applicable under explicit local and global geometric hypotheses.

This does not assert novelty of order-by-disorder, a dimensional divergence criterion, the resistance law, diffusion-to-graph reduction or entropic metastability in general. It also does not imply that all the analysis is formalized in Lean.

## E. Unresolved novelty questions (required before stronger novelty language)

1. Is the general quartic-junction theorem an application of an existing weighted graph-like-space / singular diffusion theorem once the local mass and capacity asymptotics are supplied? Compare Post–Simmer assumptions, then search for soft-confinement vertex-dominated limits and singular Dirichlet-form results.
2. Does an earlier smooth *fixed* potential example prove the same polynomial metastable reduction on a connected zero-energy set with quartic crossings? Search specifically for nonisolated wells, degenerate minima, entropic trapping, singular diffusion and low-temperature graph limits; general entropic-barrier papers alone do not settle this.
3. Does a prior exact study cover these conference coupling matrices up to switching, global phase and relabeling? Compare the exact signed matrices and definitions of equilibria, not just the words “Kuramoto complete graph.”
4. Determine whether the explicit junction integral or the uniform local Poincaré estimate is already available in the singular framework literature. If it is, state the derivation/application rather than an independent priority claim.

No identified reference establishes the entire present theorem, but absence from this targeted search is not proof of priority. The above are honest open audit items.
