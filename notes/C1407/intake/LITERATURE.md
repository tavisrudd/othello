# Literature audit and comparison matrix

Dates are dates of public availability, not dates of private discovery. All primary entries below predate the manuscript's December 8, 2026 release. Recheck publisher metadata and versioned statements at integration time. The audit distinguishes direct theorem comparisons from leads located at abstract/metadata level. Links are to original papers, not secondary summaries.

## P0 — direct antecedents that must be discussed

### Moessner and Chalker (1998)

R. Moessner and J. T. Chalker, *Low-temperature properties of classical geometrically frustrated antiferromagnets*, Phys. Rev. B 58 (1998), 12049–12062. https://doi.org/10.1103/PhysRevB.58.12049 ; https://arxiv.org/abs/cond-mat/9807384 . Preprint July 29, 1998; journal November 1, 1998.

Read: Secs. III A, IV A, IV B, in particular (4.3). Already cited as `moessner`. Their harmonic counting of softening modes predicts the selection threshold and log divergence under exactly the dimension substitution D=1, S=0, M=d−1. Their planar tetrahedron example is a relevant marginal benchmark. Their criterion is not itself a rigorous singular-Laplace theorem with the manuscript's constants, nor the capacity/local-mixing theorem for overdamped dynamics.

Action: explicit equation-level attribution in introduction and immediately before the general theorem. See CLAIM_AUDIT. Keep existing reference key.

### Holmes-Cerfon, Gortler and Brenner (2013)

M. Holmes-Cerfon, S. J. Gortler and M. P. Brenner, *A geometrical approach to computing free-energy landscapes from short-ranged potentials*, PNAS 110 (2013), E5–E14. https://doi.org/10.1073/pnas.1211720110 ; https://arxiv.org/abs/1210.5451 . Public in 2012.

Read: section on transition rates for sticky Brownian motion, Eqs. (28)–(30). Lower-dimensional geometric strata carry equilibrium weights; weighted connecting paths give reciprocal integrated resistance, with parallel paths combined and rates normalized by occupation. This is a direct methodological antecedent, not just broad physical inspiration. Their parameters govern interaction range/strength and sticky constraints. Compare normalizations (diffusivity, metric measure, edge coordinate, equilibrium normalization). Their construction is not a direct proof of this fixed smooth conference potential's quartic mass and stationary Markov limit. Do not claim their network calculation is novel here.

### Hsu (2025, revised 2026)

W.-T. Hsu, *Metastability of diffusion processes in narrow tubes*, https://arxiv.org/abs/2511.21548v3 . First posted November 26, 2025, v3 November 17, 2026.

Read: Thm. 1.2, Sec. 6 and associated remark on other timescales. Reflecting Brownian motion in shrinking tubular domains around finite embedded graphs in R²/R³. Vertex-region volume domination produces slow switching even without an energy barrier. Tube cross-section / length governs conductance; vertex volume governs time. First-scale CTMC result assumes a uniquely smallest vertex scale, with larger vertices acting as absorbing at that scale. Other regimes deserve comparison before broad claims about equal-scale chains. The paper derives exponential holding laws, not merely stationary occupancy. Your problem has no externally prescribed domain radii: the geometry and scales emerge from one fixed smooth potential. It has simultaneous symmetric active vertices, explicit quartic Laplace mass constants and its own local equilibrium proof. These are differences, not a proof that every Hsu theorem is disjoint.

Companion: W.-T. Hsu, *Asymptotic analysis on narrow tubes: narrow escape problems and diffusion processes*, https://arxiv.org/abs/2508.15060v3 . First posted August 2025, v3 November 16, 2026. Compare the metric-graph diffusion and vertex/gluing regimes, especially large vertex regions. Both preprints precede this paper. Follow Hsu's reference to Imtiyas and Koralov, https://arxiv.org/abs/2411.04795 , Theorem 4.4 and Hsu's Remark 4.6: check semi-Markov limiting dynamics and hypotheses. The latter is an open follow-up lead, not an audited theorem comparison.

## P1 — important scope and methods comparisons

| Work | Why it matters | Assessment/action |
|---|---|---|
| Kallus & Holmes-Cerfon, *Free energy of singular sticky-sphere clusters*, PRE 95 022130 (2017), https://doi.org/10.1103/PhysRevE.95.022130 ; https://arxiv.org/abs/1605.08678 | Quartic fluctuations around singular configurations; failure of harmonic asymptotics | Direct equilibrium antecedent, particularly singular partition functions. Second-order rigid clusters differ from intersecting ground-state lines. Compare formulas before asserting novelty of quartic integrals. |
| Holmes-Cerfon, *Sticky-sphere clusters*, Annu. Rev. Condens. Matter Phys. (2017), https://doi.org/10.1146/annurev-conmatphys-031016-025357 ; https://arxiv.org/abs/1709.05138 | Survey of geometry, stratification and dynamics | Useful broader context and source of follow-up citations. |
| Post & Simmer, *Graph-like spaces approximated by discrete graphs and applications*, Math. Nachr. 294 (2021), 2237–2278, https://doi.org/10.1002/mana.201900108 | Quantitative approximation of weighted graph-like metric-measure spaces by discrete graphs, quasi-unitary equivalence | Potentially the most important remaining abstraction-level audit. Read Thm. 2.10 and verify all embedding, mass and local spectral assumptions against the rescaled Gibbs Dirichlet forms. If applicable, credit the general limit theorem and isolate the new verification of hypotheses; do not claim subsumption or non-subsumption without the comparison. |
| Exner & Post, *Convergence of spectra of graph-like thin manifolds*, J. Geom. Phys. 54 (2005), 77–115, https://doi.org/10.1016/j.geomphys.2004.08.003 ; https://arxiv.org/abs/math-ph/0312028 | Different regimes from relative edge and vertex volumes | Primarily spectral/metric-graph limits; not the same statement as a discrete chain. Trace back related graph-like collapse results. |
| Albeverio & Kusuoka, *Diffusion processes in thin tubes and their limits on graphs*, Ann. Probab. 40 (2012), 2131–2167, https://doi.org/10.1214/11-AOP667 ; https://arxiv.org/abs/1210.3440 | Confinement by large potential as well as reflection, graph diffusion | Important because confinement need not be hard. Distinguish parameter-dependent confinement from fixed potential and shrinking noise. |
| Freidlin & Wentzell, *Diffusion processes on graphs and the averaging principle*, Ann. Probab. 21 (1993), 2215–2245, https://www.jstor.org/stable/2244718 | Foundational averaging onto graphs | Different fast dynamics / averaging limit. Cite context rather than treating as identical theorem. |
| Freidlin & Wentzell, *Diffusion processes on an open book and the averaging principle* (2004), https://doi.org/10.1016/j.spa.2004.03.009 | Stratified geometric averaging | Follow-up for higher-dimensional ground-state strata. |
| Kuwae & Shioya, *Convergence of spectral structures: a functional analytic theory and its applications to spectral geometry*, Comm. Anal. Geom. 11 (2003), 599–673, https://doi.org/10.4310/cag.2003.v11.n4.a1 | Mosco/resolvent/semigroup convergence on varying Hilbert spaces | Attribute framework if used; verify hypotheses if invoking theorem rather than giving direct proof. |
| Landim, Marcondes & Seo, *A resolvent approach to metastability*, JEMS 27 (2025), 1563–1618, https://doi.org/10.4171/JEMS/1398 ; https://arxiv.org/abs/2102.00998 | Resolvent criteria for metastability | Direct methodological context for Sec. 8. Their Markov-chain criteria are not automatically diffusion theorems. |
| Berglund & Gentz, *The Eyring–Kramers law for potentials with nonquadratic saddles*, Markov Processes Relat. Fields 16 (2010), 549–598, https://arxiv.org/abs/0807.1681 | Degenerate critical points and capacity asymptotics | Isolated nonquadratic saddle barriers, not connected zero-energy network. |
| Assal, Bony & Michel, *Metastable diffusions with degenerate drifts*, Ann. Inst. Fourier 75 (2025), https://doi.org/10.5802/aif.3636 | Morse–Bott landscape metastability | Junctions are not Morse–Bott. Compare local assumptions and gap claims. |
| Delande, sharp spectral gap for degenerate Witten Laplacians, https://doi.org/10.1007/s00023-026-01673-4 ; https://arxiv.org/abs/2410.21899 | More recent degenerate drift and spectral methods | Lead requiring theorem-level check, especially possible global spectral analysis. |
| Mondal & Ray, entropic escape, PRE 82 032103 (2010), https://doi.org/10.1103/PhysRevE.82.032103 | Non-Arrhenius entropic escape | Phenomenological antecedent; not established to subsume theorem. |
| Carillo, Delande & Nectoux, *Entropic metastability for drifted reflected Brownian motion*, https://arxiv.org/abs/2610.26378 (October 19, 2026) | QSD and exit asymptotics in domains with mixed boundaries | Compare for future stronger convergence/exit laws; not the fixed smooth potential model. Check author spelling on title page. |

## P1 — equilibrium census and algebraic geometry

D. Mehta, N. S. Daleo, F. Dörfler and J. D. Hauenstein, algebraic-geometry study of Kuramoto equilibria, Chaos 25 053103 (2015), https://doi.org/10.1063/1.4919696 . Existing numerical algebraic geometry work on equilibrium counting. Compare scope of exact enumeration and signed nongeneric couplings.

T. Chen, E. Korchevskaia and J. Lindberg, *On the typical and atypical solutions to the Kuramoto equations*, https://doi.org/10.1137/24M1696718 ; https://arxiv.org/abs/2210.00784 . Special coupling values and positive-dimensional solution sets, generic adjacency-polytope bounds. Verify author initials and final journal metadata. Compare actual system and algebraic counts, not only graph names. No identical signed conference census was located in the targeted search.

Agent lead: standard conference matrices, Paley regular two-graphs and Petersen/dodecahedral combinatorics. Locate authoritative switching-class and construction references; verify that the actual matrices and phase quotients agree. Avoid claiming classical group or graph identifications as new results. Keep algebraic census counts separate: projective scheme length 252, interior algebraic count 192, physical count 132 are different objects in the manuscript; verify all multiplicity and quotient conventions.

## P2 — analysis tools and future connections

- B. Muckenhoupt, *Hardy's inequality with weights*, Studia Math. 44 (1972), 31–38, https://doi.org/10.4064/sm-44-1-31-38 . Cite the precise weighted Hardy inequality behind the one-dimensional Poincaré estimate.
- D. Bakry and M. Émery, *Diffusions hypercontractives*, LNM 1123 (1985), 177–206. Cite standard convexity/Poincaré tool where used, not as a new dependency of an already self-contained argument. For the bounded perturbation comparison cite Holley–Stroock if invoking that result or provide the elementary measure/energy comparison directly.
- S. Watanabe, *A widely applicable Bayesian information criterion*, JMLR 14 (2013), 867–897, https://jmlr.csail.mit.edu/papers/v14/watanabe13a.html . Singular Laplace exponents and logarithmic multiplicities are equilibrium precedents. For analytic potentials satisfying the current quartic assumptions, lambda=f/2+d/4, multiplicity 1 for d>2, and the corresponding logarithmic marginal case d=2, multiplicity 2. This is a useful connection, not a competing dynamical theorem. See FOLLOWUPS.

## Audit limits and search protocol for agent team

The three P0 comparisons are at the level of equations/theorems, whereas several P1/P2 items are leads identified from metadata, abstracts or selected portions. Do not say all cited works were read cover to cover. Search citations and references forward/backward from Hsu, Post–Simmer, Holmes-Cerfon, and Moessner–Chalker. Queries should include fixed smooth potential, degenerate minima, connected zero set, graph junction, polynomial time, singular Gibbs measure, vertex-dominated measure, Mosco convergence, entropic bottleneck, weighted graph-like spaces, and Kuramoto signed conference. Check preprints prior to December 8, 2026; if later work is discussed, identify it as subsequent. Record query, date, versions, relevant theorem and overlap. If a general theorem subsumes a result, revise attribution and proof strategy rather than merely adding a citation. Treat absence of hits as unresolved, not as a proof of novelty.
