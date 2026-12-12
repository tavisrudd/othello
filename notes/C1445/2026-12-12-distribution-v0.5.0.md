# C1445 · Seven observations and the factorization at six

Local release prepared late 11 December, report 12 December 2026. No external write. Tavis owns author review, push, release and DOI. All-versions DOI 10.5281/zenodo.25112671. The last verified public version was v0.4.0, DOI 10.5281/zenodo.25114681. See 2026-12-11-distribution-v0.4.0.md for the deposited archive check.

## Scope

- skewness-distribution §12.2 gives the cyclic steps of degrees 2, 4 and 15 of the degree-120 CM endomorphism. The third cusp singles out the middle step. This uses the already released periods and lattice theorem.
- §13 proves thinness with faithful projectivization for seven observations in signature $(1,4)$. It gives a presentation by retaining the words in a terminating reduction with twelve walls. An integral null vector in the strict region has trivial stabilizer here and infinite stabilizer in the ambient lattice group. This is independent of the missing shears at six.
- Tavis's handoff at ed9d71a predates §12. Its §2 conditions were already the exact congruence theorem of v0.4.0. The original verify_bad_prime_images.py and an independent replay and lifting check are in 2026-12-11-bad-primes/report.md with the scripts, inputs, hashes and certificate (f78b37e8d). There is no dependence on that computation in the manuscript.
- The separate slope K3 comparison in 2026-12-11-cm-factorization.md §§2–3 (a31c32f5f) stays private. The weighted algorithms and the handoff's extensions to learning, quantum dynamics and applications stay out of this release. Hold the algorithms for the joint Ergodis release. No C1446 material.

## Independent checks and review

Compared a 36-page A draft (SHA-256 `3b03fa2b6ae39eb2e7d08f28624f182748a31838249b0cd1b4717f3ca202a743`) against the published v0.4.0 B. Both fresh blind journal readers preferred A with minor revisions. The specialist checked the form, order-three substitution, conjugations, walls, all double violations, abstract faithfulness, sign lift and infinite index. The adjacent reader checked the CM factorization including the obstruction and endpoint rings, as well as the new presentation and thinness. Neither flagged a substantive defect. Earlier K3 inputs were not the focus. No external priority audit of the new material.

An additional independent technical check confirmed the generator, presentation and infinite-index arguments and flagged the coset terminology, as did the specialist. Changed to right coset for $\langle P\rangle r$. Added the reading path, displacement construction and a worked overlap. The specialist supplied the simpler witness $q=23a+17Pa-14P^2a$. Checked the norm and all twelve entries by hand using the three rows of pairings of $a,Pa,P^2a$ with $u,v,w,t$, respectively $(0,4,4,9),(4,9,15,9),(4,15,9,18)$. Distinct rotated rows exclude any nontrivial stabilizer. This replaces an existence proof using a perturbation and a rational parametrization.

## Release checks

Authority `947788a5a`, local standalone `ea4a3bf`, lightweight tag `v0.5.0`, local math-papers-summary `dcd2196`. Final 36-page PDF SHA-256 `c3f06d5f04abb1eed977039214babad0ddcd5ef2239744e82f37c96e912448a0`. Source `make update` and `make check` passed. Inspected the rendered additions. Verified verbatim unchanged disclosure against conference-noise-metastability and sym5-griffiths-density including README before synchronization. Protected author, citation and license unchanged. Portfolio, README and Zenodo abstract copies agree.

Scoped exporter plan and audit had 24 files and no findings. No verification SHA256SUMS. Synced the clean mirror, verified staged export and committed locally. Clean mirror `make check` reproduced the PDF, byte-identical to source. Reverified the 27-file export with digest `d8783fb926768d4b800b62412b0fa8143bee8b6160362902289b6a78d56d1374`, tagged and synchronized the two portfolio files after comparison with the previous authority.

## Mystery ledger · ej + tt

1. Settled in this release. The index 60 breaks at the exact order-four third-cusp class. Including the initial tube step gives degrees 2, 4, 15.
2. Settled in this release. Seven has no radical, yet the finite stabilizer at a strict null direction proves infinite index. The presentation itself follows from the word comparison.
3. Settled privately after the release freeze. See 2026-12-12-seven-surface-and-two.md for convex cocompactness, surface kernels and congruence results. None appears in the tagged PDF.
4. Open. At eight the quotient is symplectic of rank four. The seven-observation case uses hyperbolic geometry in signature $(1,4)$ and does not give a corresponding reduction there. No arithmeticity or thinness conclusion at eight.
5. Open. The index-ten normalized comparison for the two K3 period lattices needs a separate cold review. An algebraic correspondence realizing the comparison has not been constructed.
