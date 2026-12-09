# Agent implementation and research plan

## Immediate editorial tasks (do not wait for new theorems)

1. **Literature agent:** verify MSK09, GKZ20, MMS09 and TCD26 metadata and exact relevant passages; record stable links/page/section, check current citation keys and branches. Reconfirm current noise manuscript's introduction (already updated on degenerate metastability). Assign exact known R3/R4 labels only after matching catalogue graphs. Check the reference list for already-added material.
2. **Noise manuscript agent:** add MSK09 and the short distinction between signed-edge and fixed-coupling phase dynamics. Consider optional order-26 outlook with GKZ20 credit. No changes to theorem scope or main proof. Run manuscript build/tests, verify citations, inspect rendering. Do not add unproved dynamics.
3. **Conference manuscript agent:** apply only justified paragraphs from `patches/paragraphs.md` to Clebsch passages/chordal/cut papers. Check the all-order defect identity against existing claims/cited equations; use as a contextual corollary if already implicit. Keep balanced/unbalanced and oriented/unoriented distinctions. Do not change unrelated algebraic/quantum papers merely to add links.
4. **Projective and recovery agents:** add WS context and appropriate matroid reliability references if absent. Verify PGL vs PSL, bounded vs unrestricted. Use explicit hypotheses; avoid rewriting established results.
5. **Portfolio agent:** add a concise shared-object link after the manuscripts are updated. Verify abstracts and links; no novelty inflation or suggestion of external endorsement.

## Research track A — inverse equilibrium (first submission candidate)

- A1: independently verify invariant-law and Gibbs positivity proofs, all-temperature sign inference, the orbit MLE argument, and phase-gauge conventions. Reproduce exact grid checks.
- A2: targeted priority search in inverse statistical mechanics and signed-transitive graphs. List known examples outside Paley. If the theorem is already known, treat as corollary and pivot to robust inference or finite-sample comparisons.
- A3: evaluate correlation estimators and constrained MLE using ideal iid and controlled correlated trajectories. Establish explicit sample/precision conditions, compare inverse XY baselines, distinguish orbit membership cost from sign inference. Check sensitivity to heterogeneous fields/couplings and phase offsets. Do not promise rapid mixing.
- Gate: a short note if theorem plus useful concrete example is distinguishable; full paper if robustness or inference performance adds value. A symmetry observation alone may be too elementary. Do not conflate recovery of a labelled sign matrix with estimating arbitrary edge strengths or latent gauge.

## Research track B — order-26 landscapes (highest mathematical upside)

- B1: verify finite-field construction, whole eigenspace decomposition and rank theorem independently. Reproduce all orbit data, match known GKZ20 relations and bibliography; preserve negative results.
- B2: exact algebraic stratification: solve ridge equations in active-direction subsets; classify all low-dimensional branches near representative points. Use polynomial equalities, rank and group invariance; treat real phase constraints correctly. Explore Gröbner/elimination or exact certified witnesses where feasible. Never infer actual dimension from nullity alone.
- B3: singular Laplace geometry: verify quartic expression and fast elimination, determine full soft zero set, multiplicities and higher-order residuals. Compare local masses to extended regular families; use relevant resolution/polygon-space literature. Quantify integrability of the resulting weights.
- B4: identify capacity routes, including shortcuts via higher-dimensional strata. Establish appropriate Poincaré or averaging estimates and time-scale hypotheses. Only after these succeed formulate a graph diffusion/chain convergence theorem.
- B5: extend to s=7 using explicit constructions and orbit-based search rather than exhaustive 2^49 binary enumeration. Consider s odd prime powers with general finite-field implementation; current code handles prime s only.
- Gate: first paper can be purely geometric if exact new stratification is established; dynamics is a separate paper or substantial later section. A connected degree-30 skeleton is not sufficient for Markov convergence.

## Research track C — continuous structural balance

- C1: independently derive complementary resolvent compression; verify zero multiplicity, normalized case and local transversality. Reproduce exact integer tests.
- C2: check exact spectrum against Cisneros-Velarde et al. and citing papers; check frame-manifold and Grassmannian Hessians. If known, record a useful corollary and don't create standalone priority claim.
- C3: explore small perturbations of continuous cubic energy restricted to neutral manifold. Distinguish saddle slow drift from stable-attractor reduction and account for unstable transverse directions.
- Gate: short note only if exact spectral and geometric contribution distinguishable or new perturbation theorem established. MSK jammed equivalence and Riccati special solution are established.

## Research track D — lower priority, broad relevance

- D1: oriented real forgetful graph: characterize deck involution intrinsically, prove graph automorphism classification or counterexample. Define experimentally accessible intervention; distinguish from ordinary WS invariants. Audit oriented moduli literature.
- D2: build a cheap projective generator recognizer for learned dynamics; known cross-ratio identities are the baseline. Assess held-out domain, parameter family, invariance and actual execution cost before any compiled-kernel claim.
- D3: reliability: exploit existing bounded-repair theorem in Ergodis; benchmark exact probability and sensitivity under correlated failures against BDD/ZDD/reliability DP. Include counterexamples to unqualified span or independence reductions.

## Acceptance criteria

Each agent must report changed files, exact source citations, theorem status, independent checks, negative cases, and remaining gaps. No submission-ready novelty statement without targeted audit. No benchmark claim without measured comparison. Avoid simultaneous editing of related manuscript sections by different agents without coordination. None of these tasks requires accepting the speculative conclusions of the others.
