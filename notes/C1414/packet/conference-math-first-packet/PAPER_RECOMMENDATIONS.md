# Recommendations for the existing portfolio

Source baseline: [current abstracts](https://github.com/tavisrudd/math-papers-summary/blob/main/ABSTRACTS.md); [Chordal and Conference Cubics TeX](https://github.com/tavisrudd/chordal-conference-reconstruction/blob/main/chordal_conference_reconstruction.tex); [Balanced Cuts TeX](https://github.com/tavisrudd/conference-cut-spectra/blob/main/conference_cut_spectra.tex). The current Chordal source retrieved on 9 December has 1,638 lines and is dated November 2026. Its §9 is Conference saturation, with the following order-six residue section. Anchor edits by label and text, not line number; branches may have moved. For the other papers, treat the latest abstracts and the two earlier revision packets as entry points; fetch the actual current TeX and claim ledger before editing.

## 1. Chordal and Conference Cubics: Reconstruction and a Residual C₂-Torsor

Repository: `chordal-conference-reconstruction`. **P0; material partial overlap.**

- At the introduction paragraph ending with the root–weight normalization, acknowledge the standard six-dimensional crystallographic representation of A5 and its golden-conjugate constituents. Rauschning–Slodowy §2 gives a particularly close adjacency operator on the twelve order-five elements modulo antipodal inversion. Zappa–Dykeman–Twarock §3 gives the classical three lattice types, crediting Levitov–Rhyner.
- In `sec:conference-saturation`, do not call Chapman's skew-conference work the sole closest analogue. Distinguish the all-order real symmetric lattice statement from the established order-six crystallographic case. Add the 2025 density-wave paper Eqs. (2)–(3), with the direct/reciprocal convention. The exact certificate in this packet gives a signed-permutation equivalence of its Eq. (3) to the normalized Paley golden operator. No need to promote this coordinate check to a theorem of novelty.
- In `prop:extension-line`, keep the existing credit to Bleher §3.3. The manuscript already explicitly says its unique nonsplit middle module agrees with that block description. Do not claim a new classification of characteristic-two A5 modules. Check that the `Bleher2002` bibliography key resolves in the built manuscript (web search did not locate its literal unspaced `bibitem` form; that is not proof of a missing entry).
- In `thm:global-negation-frobenius`, explicitly distinguish the elementary identity phi_{−B}=1−phi_B and the known golden-conjugate representations from the particular identification of the reconstructed marking on the binary heart. The new calculation in `check_slodowy.py` shows that the two order-five conjugacy classes already yield opposite operators under the natural squaring transport. This is a near-direct classical antecedent to the sign exchange. Compare it before assigning priority to any unmarked sign/Frobenius assertion.
- Preserve the exact neutral-extension scope, common binary heart, rank-five/rank-six distinction, and residual chordal quotient. A classical lattice does not reconstruct the marked chordal and conference cubics. The two C₂ ambiguities are distinct. Avoid implying they are equivalent because both involve a conjugation.
- Update the priority ledger and abstract if either reads as an unqualified claim for the n=6 lattice, inflation or extension classification. Retain all-order minimal saturation and split/inert coefficient algebra as specific calculations; no direct antecedent located, not a firstness claim. Agent should search the real symmetric conference and generalized quadratic-module literature separately.

**Acceptance:** source compiles; bibliography resolved; no alteration to theorem hypotheses or normalization; mathematical and physical statements distinguished; source ledger explicitly records prior order-six arithmetic; no change to the original reconstruction proof required by this audit.

## 2. The Clebsch Cubic: Hitchin's Icosahedral Double Cover and Conference-Matrix Rigidity

Repository: `clebsch-passages`. **P1.**

Add a small paragraph near the six-axis operator discussion citing Rauschning–Slodowy and crystallographic literature. Their ordinary icosahedral representation is not Hitchin's marked incidence comparison. Keep the branch normalization z²=5J₀, specific twist, marked Petersen transport and characteristic scope intact. The current abstract explicitly notes that a marking is necessary and that finite-prime spreading is unresolved. Do not suggest a classical real icosahedron resolves arithmetic descent. The unsigned particle-count reconstruction in the new note is an application of the existing aligned-four-set theorem, not an independent proof of it. At n=6 the invariant is insufficient; at n≥7 the theorem applies to the labelled two-graph. Crosslink to the DPP paper before describing quantum inference as new.

## 3. Balanced Cuts of Conference Matrices: Squared-Spectrum Rigidity and Hermitian Holonomy

Repository: `conference-cut-spectra`. **P1.**

The current introduction already credits ETF triple products, homogeneous frame spectra, spectral monomorphy and Hermitian conference families and explicitly isolates squared complementary cross-block spectra. Preserve that boundary. Add an optional short free-fermion remark with Peschel (2003): for the projector P=(I+C/sqrt(q))/2, the cross-block singular spectrum is related to the *unordered absolute* subsystem polarization eigenvalues. In the balanced n=6 case the single-particle eigenvalue multiset is one of a complementary pair; the reduced many-body spectrum is identical. General DPP signed-moment tomography is prior work (Urschel et al., 2017). An unsigned measurement result can be developed separately, as in note 03. Do not equate the photonic transfer resource requirements with preparing this free-fermion state. Do not extend real signed identities to complex Hermitian matrices without a separate proof; triangle signs then become phases.

## 4. Noise Chooses Six States: Barrierless Switching of Ten Kuramoto Oscillators

Repository: `conference-noise-metastability`. **P1, after earlier revision packet.**

Add Schmidt–Luban (2002), Schmidt (2017), and Marinari–Parisi–Ritort (1994) as nearby frameworks: classical spin ground-state geometry and deterministic orthogonal interactions. The existing Moessner–Chalker/Hsu/sticky-sphere/resolvent positioning from the previous packet remains P0. Mention the signed odd sector of an idealized icosahedral exchange model as an outlook if useful, but not as experimental validation of this XY system. The physical twelve-spin example realizes the order-six object, not the ten-oscillator metastability example. For order 26, explicitly refer to the previously established switching/descendant orbital classification and the previous research packet. The present paper's arc-network theorem does not cover the higher-dimensional strata. Potential new paper: algebraically recognized spin-ground-state strata and dynamics, only after proving mass/capacity/local-mixing statements in the higher-order setting.

## 5. Integral Divisor Products on the Nonstandard A₅-Invariant Cubic Pencil; Discriminant Resolvent; six-axis arithmetic companions

Repositories: `cubic-stabilization-m1` (six-axis companion), `cubic-gluing-resolvent`. **P1 audit, no indicated theorem change.**

Compare the rational six-axis representation and its integral normalization with Rauschning–Slodowy and crystallographic literature; map each use of a D-type lattice, real multiplication, or modulo-two decomposition to the exact statement actually required. The rational representation, its outer conjugacy and lattice classification are prior; an intermediate Jacobian's principal polarization, gluing kernel, E[2]-torsor, norm-axis parameter and cubic-specific arithmetic are different data. The identified physical analogy does not settle any Chow, Hodge, stable rationality or Selmer result. Assign an arithmetic specialist to compare actual lattices and polarizations (not just isomorphic rational representations). Consider a bridge note only if the comparison gives a new mathematical consequence for the cubic pencil.

## 6. Clebsch Syndrome Rigidity, Quadratic Trade Rigidity and Cubic Orientation, Strength-Two Trades and Transversal Cubic Gates, Exact Transversal Logical Groups

**P2; optional crosslinks or independent research.** The shared object/Schur multiplication is meaningful, but finite-field code Schur powers are not automatically equivalent to a real quartic spin energy. Do not claim that physical quasicrystals implement the quantum resource or that a classical phase transition implies a transversal gate theorem. Useful new question: under which exact field changes do constraints on coordinatewise products survive? Test using integral models with saturated lattices and explicit primes. No priority conflict found here from the newly identified physical examples.

## 7. Other existing papers / portfolio introduction

The previous Strogatz packet already gives the recommendations for projective forgetful graphs, social balance, and compositional recovery. Keep those workstreams separate. No changes to arithmetic/Hodge papers lacking the six-axis representation are indicated. Add one restrained paragraph to the portfolio overview noting that the exact six-axis carrier also occurs in higher-dimensional crystallography, and that the conference interaction appears as a symmetry sector of an idealized magnetic cluster. Distinguish this established occurrence from proposed new applications. Do not suggest any endorsement by Strogatz, quasicrystal experimentalists or other researchers.

## Mathematics-first supplement (December 9)

- Noise manuscript: check for Raja–Ganesh (2024), DOI 10.1103/PhysRevB.109.144401; add a specific comparison if absent, following full-text review. They study geometry-dependent entropic sampling in smooth vs self-intersecting four-spin XY ground sets. Our n=10 rigorous singular mass/capacity and Markov results need separate attribution. No new claim about n=26 stochastic dynamics.
- Conference cut spectra: a cross-reference to the algebraic tangent formula and special determinantal sections is optional after the new paper is verified. Do not conflate sign-blind cut spectra with full component classification.
- New math paper: explicitly cite Kummer–Vinzant (bi-Chow/Hadamard fibers), Laurent–Poljak (elliptope faces), Li–Tam (extreme points), Farber–Schütz (planar polygon spaces), and the existing n=10 real classification and n=26 binary-state combinatorics. No reason to alter the central proofs of the existing reconstruction/coding/arithmetic manuscripts on the basis of this audit.
- See `MATH_FIRST_LITERATURE.md` and `MATH_FIRST_AGENT_TASKS.md` for exact scope and acceptance criteria.
