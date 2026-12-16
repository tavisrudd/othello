# Cubic-threefolds discovery track

**Lane:** `cubic-threefolds`

Append-only catchment for incidental observations and musings noticed during
planned `cubic-threefolds` work — not a task queue, work list, or alternate
handoff. See `notes/discovery-track-conventions.md` for the boundary and
entry format.

Split off from `notes/2026-07-14-clebsch-discovery-track.md` on 2026-08-15
when the C907/C908/C909/C910/C911/C914 research program moved into its own
lane; that file's existing entries stay there as historical record and are
not copied here.

### 2026-08-18 — Guéré's heart invariant may give a second proof that no surface represents the cubic atom

**Provenance:** C917 source verification of Guéré, *On the irrationality of
cubic fourfolds*, arXiv:2603.04518v1, read while adding related-work prose.
**Was I looking for this?:** no — the task was to position the epilogue in
prose, with the proofs explicitly out of scope.
**Observed / musing:** Guéré's blowup-invariant property (his heart invariant,
the analogue of Katzarkov--Kontsevich--Pantev--Yu's club property) forces a
surface carrier to satisfy `c_1(K) = 0`, `h^{2,0} != 0`, and `h^1 = 0`, which
in his cubic-fourfold case pins the carrier to a K3 surface. The epilogue's
Proposition 4.17 excludes surface representatives of the cubic atom by a
different route: even parity rank at least three for nef-canonical minimal
models, plus the classification of minimal surfaces and the projective-bundle
formula for `P^2` and ruled surfaces. The two exclusions constrain the same
kind of object through unrelated numerics.
**Why it may matter / strongest question:** does Guéré's heart constraint,
applied to the rank-two even part of the cubic atom, give an independent
proof of Proposition 4.17 — and if it does, does it also survive to the
second stabilization, where the ordinary atom criterion fails because the
cubic atom already has a threefold representative? A surface-carrier
constraint that does not depend on the dimension bound in the ordinary
non-rationality criterion would be worth more than a second proof.
**Evidence:** OPEN — no attempt made; his evaluation maps are related to but
not identified with the atom construction, and the epilogue deliberately uses
only the ordinary, non-enhanced package.
**Recheck against Guéré v2 before use.** The heart invariant is read here from
arXiv:2603.04518v1, and Benedetti--Fay--Guéré--Manivel--Perrin Remark 4.2
announces a revision of that paper affecting exactly the evaluation-map
formalism this lead would rely on. Re-read the current version and confirm the
surface-carrier constraint still reads as stated before building anything on
it.
**Status:** open lead

### 2026-08-18 — a forthcoming revision of Guéré's paper is announced inside the joint criterion note

**Provenance:** C917 source verification of
Benedetti--Fay--Guéré--Manivel--Perrin, arXiv:2607.26718v1, Remark 4.2.
**Was I looking for this?:** no — the remark was read only to confirm that
nothing in it needed importing into the epilogue.
**Observed / musing:** their Remark 4.2 records a subtlety about maximal
spectra for evaluation maps defined relative to a blowup-center embedding
versus the identity morphism, and points to a forthcoming revision of Guéré's
paper. The epilogue is unaffected, since Section 4 uses no evaluation
argument.
**Why it may matter / strongest question:** any future lane work that does use
evaluation maps — including the lead logged above — should wait for or check
that revision before relying on the v1 evaluation formalism.
**Evidence:** CHECKED — read in the cached full text of arXiv:2607.26718v1.
**Status:** open lead

### 2026-08-18 — the spectrum-transfer proof needs no idempotent decomposition

**Provenance:** formalizing `lem:spectrum-transfer` of the cubic-stabilization
epilogue in Lean (`Quantum/ModuleSpectrumTransfer.lean`, terminal
`eulerMultiplication_eigenvalues_module_eq_algebra`).
**Was I looking for this?:** no — the task was to reach the manuscript's
conclusion in Lean by whatever route, not to shorten its proof.
**Observed / musing:** the manuscript proves equality of the eigenvalue sets by
decomposing the even algebra into generalized eigenspaces, extracting orthogonal
idempotents, and using nilpotence of `E - λᵢ` on each block. None of that is
needed. An eigenvalue on the full module makes `E - λ` a non-unit of the even
algebra; a non-unit of a finite-dimensional commutative algebra is a zero
divisor, which is an eigenvector inside the algebra. Conversely an eigenvector
of the algebra maps to a nonzero module element along the injection `b ↦ b · 1`,
which exists because the module structure restricts to the algebra's own
multiplication. Two lines, and it uses only finite dimensionality and that
injection.
**Why it may matter / strongest question:** it would shorten the corresponding
paragraph of Section 4 and remove a place where a reader has to check that each
`εᵢ M` is nonzero. The same non-unit argument may replace other spectral
bookkeeping in the atomic route, wherever the point is only which scalars occur.
**Evidence:** LEAN — the replacement argument is kernel checked for an arbitrary
finite-dimensional commutative algebra and a module with an injective unit
action.
**Status:** open lead

### 2026-08-18 — Mathlib has no unipotence of the exponential of a nilpotent element

**Provenance:** formalizing the nef-canonical clause of
`prop:direct-specialized-lowdim` of the cubic-stabilization epilogue in Lean
(`Quantum/ParityCorrectedUnipotentMonodromy.lean`, terminal
`specializedLowDimensional_exp_nilpotentResidue_unipotent`).
**Was I looking for this?:** no — the search was for an existing lemma to cite,
and the absence is the observation.
**Observed / musing:** at the pinned Mathlib revision nothing connects
`IsNilpotent x` to `IsNilpotent (NormedSpace.exp x - 1)`, in the matrix files or
the general exponential file; neither carries the word nilpotent at all. The
proof is short and needs no analysis beyond the tsum: with `x ^ k = 0` the
series is the finite sum of its first `k` terms, that sum is `1 + x * s` with `s`
a polynomial in `x`, and a commuting product with a nilpotent factor is
nilpotent. The statement holds verbatim in any topological ℚ-algebra where the
series is defined, not only for matrices.
**Why it may matter / strongest question:** it is the standard bridge from a
nilpotent residue of a regular-singular connection to unipotent monodromy, so
any later formalization of Levelt--Turrittin in this repository will want it,
and it is a small upstream contribution if the general form is proved. The open
question is how far the hypothesis can be weakened: for a topologically
nilpotent element the difference need not be nilpotent, so the finite-support
argument is the whole content.
**Evidence:** LEAN — the matrix form is kernel checked; the general
topological-algebra form is not stated.
**Status:** open lead

### 2026-08-18 — every separated-variable cubic threefold has an Eckardt point

**Provenance:** C914, while looking for a projective invariant separating the
nonstandard `A_5`-pencil from the Yang--Yu--Zhu coprime-degree family.
**Was I looking for this?:** no — the target was the Yang--Yu--Zhu comparison;
the separated-variable statement fell out of the same criterion.
**Observed / musing:** a point `p` of a smooth cubic threefold is an Eckardt
point exactly when the Hessian at `p` has rank at most two. If the equation is
a sum of cubic forms in pairwise disjoint groups of at most three variables,
then some group has size at most two; a point supported on that group and lying
on the threefold exists because a binary cubic has a root, and at such a point
every other diagonal Hessian block vanishes. So every member of
Colliot-Thélène's separated-variable class carries an Eckardt point. There is a
companion group-theoretic form: an Eckardt point produces an involution acting
on the ambient module with eigenvalue multiplicities `(4,1)`, so a cubic whose
automorphism group has no such reflection — for instance one with automorphism
group exactly `A_5` acting through `W_5`, where involutions have multiplicities
`(3,2)` — has no Eckardt point.
**Why it may matter / strongest question:** it reproves the epilogue's
Proposition `prop:A5-nonseparated` in three lines, replacing the present
argument through Hartlieb's closedness and irreducibility statements, and it
gives a cheap invariant for locating any explicit family against the
separated-variable class. Open question: which cubic threefolds with an Eckardt
point are *not* separated-variable, i.e. how far the converse fails.
**Evidence:** PROOF for both statements; the pencil side is computational, see
`notes/2026-08-18-c914-a5-pencil-vs-voisin-and-yyz.md`.
**Status:** open lead — promotion into the manuscript is a paper edit, not
allocated here.

### 2026-08-18 — the Hirzebruch Euler degeneracy is a degeneracy of the spectral cover, not of the eigenvalue map

**Provenance:** C920, while building an independent second route to the
discriminant of the odd Euler quartic of a Hirzebruch surface for the evidence
bundle `hirzebruch-euler-spectrum`.
**Was I looking for this?:** no — the task was to decide whether the specialized
Euler spectrum is separable at the centre specializations, and any correct
computation of the discriminant would have served.
**Observed / musing:** for odd index the four points of the specialized spectrum
are parametrized by the roots of `t^4 + w t^3 - u w^2`, through `S = t^2 / w` and
eigenvalue `2 t^2 / w + 3 t`, and that parametrizing quartic has discriminant
`-u^2 w^6 (256 u + 27 w^2)`.  Its degeneracy factor is exactly the factor
appearing cubed in the discriminant `-u^2 w^2 (256 u + 27 w^2)^3` of the Euler
quartic.  So the Euler spectrum degenerates precisely when the spectral cover
does, and never because the two-to-one map `t -> 2 t^2 / w + 3 t` identifies two
distinct points of the cover — even though that map is generically two-to-one
and a collision of the second kind is what one would expect to have to exclude.
**Why it may matter / strongest question:** it suggests that for a toric surface
the collision locus of Euler multiplication can be read off the spectral cover
alone, without forming the characteristic polynomial of the rank-four operator.
If that holds in general it would replace a quartic discriminant by a
lower-degree resultant in any similar specialization argument.  Strongest
question: for which toric surfaces is the eigenvalue map injective on the
spectral cover, and does injectivity have a fan-level characterization?
**Evidence:** CHECKED — the discriminant of the parametrizing quartic was
computed symbolically; the Euler discriminant is in the tracked certificate
`papers/cubic-stabilization-m1/verification/hirzebruch-euler-spectrum.json`.
**Status:** open lead

## 2026-08-19 — the Eckardt reflection group as an invariant of a cubic hypersurface

**Provenance:** C923, while replacing the Gröbner elimination behind
`prop:A5-not-coprime` with a structural proof; report
`2026-08-19-c923-eckardt-locus-structural-proof.md`.
**Was I looking for this?:** no — the task was the Eckardt locus of one pencil,
and the hypothesis of irreducible symmetry was there to close that case, not to
be removed.
**Observed / musing:** the group generated by the reflections fixing the
defining form of a smooth cubic hypersurface is defined with no hypothesis at
all, is always a finite complex reflection group with a degree-three invariant,
and its reflections are exactly the Eckardt points.  Irreducibility of the
automorphism action was used only to force that group irreducible.  Without it
the group is a product of irreducible factors on orthogonal summands plus a
fixed space, so the Eckardt count of any smooth cubic threefold is a sum of
reflection counts of irreducible factors whose invariant rings jointly carry a
degree-three element in five variables.  That is a finite enumeration.
**Why it may matter / strongest question:** it would give the complete list of
possible Eckardt-point counts of a smooth cubic threefold, and reprove the known
bound of thirty with no symmetry hypothesis, from the same table of degrees that
identifies the extremal member.  The stratification of moduli by the isomorphism
type of the Eckardt reflection group is finer than the count and may be the
natural invariant.  Strongest question: which reflection groups with a
degree-three invariant in `n` variables actually occur as the Eckardt group of a
smooth cubic, and is the occurring set closed under the obvious degenerations?
**Evidence:** REASONED — the construction of the group and its properties are
proved in the manuscript for the irreducible case; the reducible enumeration is
sketched here and not carried out.
**Status:** open lead

## 2026-08-19 — a parity in the diagonal cubic hypersurfaces

**Provenance:** C923, the other-dimension check of the reflection-group
mechanism, recorded as `rem:eckardt-reflection-other-dimensions`.
**Was I looking for this?:** no — the check was run to test the mechanism
against the classical Eckardt counts of cubic surfaces, and the parity fell out.
**Observed / musing:** the diagonal cubic `{e_1 = e_3 = 0}` in `P^N`, the
invariant of the symmetric group on `N+2` letters, is singular exactly when `N`
is even, because a singular point forces coordinates `±t` in equal numbers.  So
the classification's second branch alternates between contributing a smooth
extremal cubic and contributing nothing: Clebsch for `N = 3`, the ten-nodal
Segre cubic for `N = 4`, smooth again for `N = 5`.
**Why it may matter / strongest question:** the odd-dimensional diagonal cubics
are then a uniform family of smooth cubic hypersurfaces with symmetric-group
symmetry and exactly `binom(N+2, 2)` Eckardt points, which for `N = 5` is a
cubic fourfold with twenty-one of them.  Strongest question: does the parity
have a Hodge-theoretic reading, or is it only the arithmetic of splitting `N+2`
into equal halves?
**Evidence:** CHECKED — the singularity criterion is proved in the manuscript
remark; the Eckardt counts follow from the reflection-group degrees.
**Status:** open lead

## 2026-08-20 — the commutant root is the one-factorization

**Provenance:** C910, while computing the order of the group of label
permutations centralizing the distinguished commutant element `W` of the
characteristic-two coefficient heart.
**Was I looking for this?:** no — the order was obtained from a twelve-element
conjugation orbit, and this combinatorial reading of the same number turned up
afterwards while checking the answer.
**Observed / musing:** the fifteen nonzero vectors of the four-dimensional
heart are exactly the fifteen pairs of the six labels, a pair going to the class
of its indicator vector.  Under that identification `W` acts freely, with five
orbits of size three, and each orbit is a triple of pairwise disjoint pairs
covering the six labels.  Those five triples are exactly the five perfect
matchings of the one-factorization already displayed for the alternating action.
So an `F4`-structure on the heart and a one-factorization of the six labels are
the same datum, centralizing `W` is preserving the factorization, and preserving
the unordered pair `{W, W+1}` is preserving it as well; the twelve conjugates of
`W` fall into six pairs, on which the symmetric group on six labels acts
transitively with point stabilizer of order one hundred twenty, which is the
outer automorphism of that group in its classical guise.
**Why it may matter / strongest question:** it gives a proof of the same orders
with no matrix computation at all, and it explains why the answer is the
alternating image and its normalizer rather than something accidental.
Strongest question: does the geometric side carry a one-factorization of the six
dihedral axes directly — a canonical way of pairing them off in five ways — in
which case the label identification that is still supplied might be constructed
from the axes rather than assumed.
**Evidence:** LEAN — the fifteen-vector identification, the five orbits, their
agreement with the displayed factorization table, and the resulting group
statement are formalized in
`GraphLattices/SixPointDuadFactorization.lean`, with reviewer terminal
`principalGluing_stableHalfPacket_labelOneFactorizationDictionary`.
Formalization corrected one clause above: preserving the one-factorization is
preserving the unordered pair `{W, W+1}`, of order one hundred twenty, while
centralizing `W` is its index-two even part, so the two are not the same
condition.
**Status:** graduated -> C910 /
`notes/2026-08-20-c910-duad-one-factorization-dictionary.md`; the geometric
question, whether the six dihedral axes carry a one-factorization directly,
stays open.

## 2026-08-20 — the factor-three boundary beyond the middle theta lattice

**Provenance:** C928, while separating the integral `IH^3` theorem from
Kraemer's rational decomposition of the blown-up theta divisor.
**Was I looking for this?:** no — the task only required the middle lattice,
and the issue appeared while checking whether the rational skyscraper
decomposition could be strengthened integrally.
**Observed / musing:** the link of the ordinary triple point is the circle
bundle of `O_X(-1)`.  Its Gysin sequence is unimodular in degree three but in
the algebraic degrees contains `h -> h^2 = 3 ell`; accordingly
`H^4(link,Z)` has a `Z/3` summand.  Thus the rational three-skyscraper
decomposition suppresses a genuine three-primary coefficient boundary outside
the middle degree.
**Why it may matter / strongest question:** a full computation of
`IH^*(Theta,Z)` and `H^*(Bl_0 Theta,Z)` as integral groups and pairings could
exhibit a small three-primary correction complementary to C928's mod-two
middle glue.  Strongest question: what is the integral decomposition complex
of the resolution, including extension data at the singular point, and does
the `Z/3` link class survive globally or die in the pair sequence?
**Evidence:** CHECKED in the local link Gysin sequence; global degrees other
than three were not computed.
**Status:** open lead

### 2026-08-23 — ambient quantum-Lefschetz excess may always sit at c_1-eigenvalue zero with multiplicity dim ker(i*)

**What was seen:** for MM 2-24, the z→0 spectral scheme of the two-parameter
quantum-Lefschetz operators at the canonical point is a multiplicity-three
point at the origin plus six distinct reduced points; the fat origin has
`-K`-eigenvalue `0` and its multiplicity equals `dim ker(i^*: H^*(F) →
H^*(X)) = 3`, while the six reduced points (`= chi(X)`) have distinct
nonzero eigenvalues.  (Certificate part 3b of
`notes/cubic-threefolds-tasks/c925-fable-mm224-projective-bundle-etale.py`.)
**Why it may matter / strongest question:** if ambient excess always
concentrates at eigenvalue zero for Fano hypersurfaces in products of
projective spaces, the reduced nonzero spectrum of the ambient presentation
would be an unconditional lower bound on the semisimple part of the
hypersurface's canonical-point spectrum — a cheap confluence probe that
needs no Frobenius-quotient identification.  Strongest question: is there a
structural reason (e.g. the Euler-vector grading of the twisted theory)
forcing the pairing-degenerate local factor to be graded-local at `0`?
**Evidence:** CHECKED exactly for MM 2-24 only.
**Status:** open lead

### 2026-12-01 — disposition of the factor-three boundary lead

**Graduated → C934.** The August 20 entry asked whether the order-three
link class survives globally and how the integral decomposition attaches
at the triple point. The theta-lattice paper answers both. An
infinite-order class constructed from the Fano surface restricts to the
link generator. The quotient of the degree-four cohomology of the smooth
locus by integral intersection cohomology is cyclic of order three.
The remaining perverse factor has central map multiplication by −3.
The all-degree additive table is still an open part of C934.
[Proof, §7](../papers/blown-up-theta-lattice/sections/07-integral-decomposition.tex) · [C934](C934/index.org)

### 2026-12-01 — a degree-twelve function on the level-94 endpoint curve

**Provenance.** C1308 was explaining the last two directions invisible
to six cusp coefficients on the level-4,418 curve. They are pullbacks of
one weight-two differential from level 94. The pole orders of functions
on that smaller curve were incidental. [Jet-kernel proof](C1308/report--mixed-hecke-orbit.org)

**Observation.** Let \(D=p+q\) on \(X_0(94)\), for the two transverse
cusps exchanged by \(w_2\). Over both the rationals and the field with
349 elements, the dimensions of \(H^0(K-5D)\) and \(H^0(K-6D)\) are
one and zero. Riemann–Roch in genus eleven gives
\(h^0(5D)=1\) and \(h^0(6D)=2\). A nonconstant function with poles
bounded by \(6D\) is unique up to scaling and an additive constant.
The involution preserves its pole divisor, so it has a pole of order six
at each cusp and degree twelve.

One may choose the function odd under \(w_2\). In the sequence from
\(5D\) to \(6D\), the two top polar coefficients are exchanged. The
one-dimensional cokernel is dual to the even differential in
\(H^0(K-5D)\); hence the new function modulo constants is odd. The
degree is minimal for this *balanced two-cusp pole bound*. An explicit
formula for the odd function would give a separate check on this
two-cusp geometry.

**Evidence.** Checked Fourier ranks in both characteristics and the
divisor argument above. **Status.** Open lead for the explicit formula.
[Coefficients and involution](C1308/fricke_seed_endpoint_jet_kernel.json)

### 2026-12-01 — disposition of the August 18 Guéré revision watch

Guéré posted version two on September 4. Its theorem identifies the
primitive Hodge structure of a rational smooth complex cubic fourfold
with the twisted middle cohomology of a projective K3 surface. This
closes the watch for the revision. The separate August 18 question
about a surface representative of the cubic-threefold atom still
requires a comparison of the evaluation maps in the revised formalism
with the ordinary atom. [Version record and theorem](https://arxiv.org/abs/2603.04518v2)

### 2026-12-05 — upstream SYMPOW can crash on a prime that equals its own Fermat base

**Provenance:** C1349 central-sum run; notes/C1349/central/README.md, section "Point-order factorisation repair" (commit a0f38a881).
**Was I looking for this?:** no — the run was evaluating the Sym^5 central sums at u = 3/2; the repair itself was task work.
**Observed / musing:** SYMPOW 2.023.7 uses 1,662,803 both as a Fermat-test base and, at primes 94,775,777 and 793,193,719, as the residual factor of a point-order multiple. The zero residue sends a prime to SQUFOF, which exhausts its multipliers and reads past the array. Deterministic Miller–Rabin (bases 2, 7, 61) below 2^32 repairs it; PARI confirms both factorisations.
**Why it may matter / strongest question:** any large SYMPOW run past ~10^8 can abort silently or misbehave; worth an upstream report, and other SYMPOW-based certificates in this repository could be checked for the same primes.
**Evidence:** CHECKED (two aborted shards reproduced; PARI control check_point_orders.gp)
**Status:** open lead

### 2026-12-05 — Buhler–Schoen–Top Table 9.3 likely misprints the reduction type at 7 for t = 6

**Provenance:** C1351 scoping, notes/C1351/report.org and its PARI scripts.
**Was I looking for this?:** no — the scoping asked how BST build their cycles and which case is cheapest for a Sym^3 height test.
**Observed / musing:** Table 9.3 marks multiplicative reduction at 7 for t = 6 as nonsplit; PARI's ellap gives split.
**Why it may matter / strongest question:** a sign or Euler-factor slip at 7 would change the local factor any reproduction of the t = 6 case uses; confirm against the published erratum list before citing the table.
**Evidence:** CHECKED (PARI, one computation; not independently replayed by the supervisor)
**Status:** open lead

### 2026-12-05 — programme-scale directions for the Sym^5 family theorem (Fable review)

**Provenance:** Fable's review of the family paper (papers/sym5-fano-family), relayed by Tavis on 2026-12-05.
**Was I looking for this?:** no — the reviews assessed the family theorem's standing; these are suggestions beyond it.
**Observed / musing:** (1) a systematic reciprocity argument over many level-raising primes as a rank-two upper bound; (2) the generic rank of the normal-function group of the Sym^5 variation over the parameter line (Mordell–Weil analogue); (3) p-adic heights and a p-adic L-function for Sym^5; (4) why the construction lands on degree 2d+1 = 5, and Brill–Noether loci in Prym varieties as candidate threefolds for the seventh power; (5) identifying the cycles with diagonal cycles in the arithmetic Gan–Gross–Prasad setting for Sym^2 x Sym^3; (6) other Fano threefolds with surfaces of lines or conics; (7) a structural reason the involution-exchanged pair gives rank two.
**Why it may matter / strongest question:** (1) would turn the inequality into the rank part of Bloch–Kato; (4)–(5) would free the method from the fifth power.
**Evidence:** OPEN (suggestions, unverified)
**Status:** open lead; cheap upgrades graduated -> C1358 (root numbers), C1359 (vanishing via reciprocity), C1360 (Griffiths)

### 2026-12-05 — further directions from Astra's reading of Shnidman–Sweeting

**Provenance:** Astra (chat), relayed by Tavis; Shnidman–Sweeting arXiv:2612.00332 and companion arXiv:2612.00336.
**Was I looking for this?:** no — the question was methods in that paper; two directions graduated (C1364, C1365).
**Observed / musing:** (1) simultaneous Sym^3 rank >= 1 and Sym^5 rank >= 2 over the genus-zero modular curve for Gamma(2) cap Gamma_0(3), the common cover of the Legendre family and X_0(3); (2) a bad-reduction (tropical) detector for Fano cycles via the integral monodromy cokernel, noting no 7-adic leverage at multiplicative primes with component number prime to 7; (3) the scalar -I acting on Sym^5 V(-2) by -1 kills 7-primary global torsion when -I is in the Galois image.
**Evidence:** OPEN
**Status:** open lead

### 2026-12-05 — Shnidman–Sweeting report L(Sym³E_u, 2) = 0 for every rational u they checked

**Provenance:** Shnidman–Sweeting arXiv:2612.00332v1, §1, paragraph after Corollary C (cached pdftotext key `arXiv:2612.00332`, text lines 53–56): "Empirically, L(Sym3(Eu), 2) appears to vanish for all values of u ∈ Q that we have checked", for (u+3)y² = x(x−1)(x−u).
**Was I looking for this?:** no — the C1357 adjacent-crown extraction asked only whether that paper or arXiv:2612.00336 gives Selmer rank two or Sym⁵ classes (`notes/C1357/adjacent-crown-extraction.md`).
**Observed / musing:** their prediction is vanishing for 100% of u, but the data show it for every u checked. Universal vanishing over Q suggests a forced global sign −1 for Sym³ on that family, the Sym³ analogue of our sign computation for Sym⁵.
**Gem signal:** a family-wide forced central vanishing would be an unconditional parity input and a natural Sym³ comparison for `prop:root-number`.
**Cheapest discriminator:** PARI/GP `lfunsympow` root number of Sym³ on a few dozen u = a/b; constant −1 versus mixed signs.
**Evidence:** OPEN (source's empirical remark, unchecked here)
**Status:** open lead

### 2026-12-06 — The A₅ detector forms miss D for p ≡ 3, 5 mod 7, even with rational markings

**Provenance:** C1377 conjugate-marking test, `notes/C1377/conjugate.md` (bundle `notes/C1377/conjugate/`, commit 8ed7b1472), incidental item 9.
**Was I looking for this?:** no — the task asked whether non-square markings give certificates.
**Observed / musing:** for p ≡ 3, 5 mod 7 the A₅-coset forms of sym5-griffiths-density Appendix B do not contain D, so the printed route cannot decide condition (4) for rational markings at primes such as 17, 47, 59; the odd-coset (PGL₂(F₅) \ A₅) forms of the conjugate route have rank 3 and contain D for p mod 7 in {2,3,4,5}. The conjugate route may therefore also decide rational-marking residues at those primes.
**Gem signal:** widens the set of primes where condition (4) is computable, which bears on second certificates and on sym5-fano-selmer's "no value at p ≡ 3, 5" remark.
**Cheapest discriminator:** run the conjugate-route evaluator on a rational-marking residue at 47 or 59 and compare with the A₅ route's undetermined status.
**Evidence:** computed (rank and span over F_7), not audited
**Status:** open lead

### 2026-12-06 — The 222 and 411 class sums look proportional with a constant depending only on p mod 7

**Provenance:** C1378 audit, `notes/C1378/audit.md` closing pass (bundle `notes/C1378/bundle/`, commit 62886ef2a).
**Was I looking for this?:** no — the audit targeted the F_{p²} transposition, the swap relation and the conjugate return lemma.
**Observed / musing:** in 40 of 40 cases the class sums of types 222 and 411 are proportional with a constant depending only on p mod 7, so N = u_p·(r4 − r6). Unexplained; if structural it would shorten the certificate computation to two sums.
**Gem signal:** a closed form for N would make condition (4) a cheap test and might explain the zeros (e.g. (47, 29)) as a vanishing of r4 − r6.
**Cheapest discriminator:** test proportionality at more primes and markings with the C1378 PARI enumerator, then look for a correspondence between the two conjugacy classes in PGL₂(F₅).
**Evidence:** computed, 40 cases
**Status:** open lead

### 2026-12-07 — Equivariance kills correspondence shadows on curves with large automorphism groups

**Provenance:** C1388 scouting, `notes/C1388/index.org` (Report 2026-12-07, gate (2)).
**Was I looking for this?:** no — the task asked whether a local certificate exists for the S4 family; the general pattern beyond that family was not sought.
**Observed / musing:** for a curve C with automorphism group G, any correspondence commuting with G contracts a G-invariant Abel–Jacobi class into H¹(C)^G; the graph of g∘Frob contracts it into H¹(C/Z_G(g)). This explains why the Ellenberg–Logan–Srinivasan Frobenius shadow is bounded on semidiagonal quartics (their Cor. 4.4) and predicts the same blindness wherever C/G has genus 0, with a fix by twisting by g whose centralizer quotient has positive genus.
**Why it may matter / strongest question:** a uniform recipe for good-reduction Ceresa certificates on curves with many automorphisms (Fermat quotients, Klein quartic, S4 and A5 curves)? Does it recover Bloch's Fermat-quartic argument as the case of a suitable twist?
**Evidence:** REASONED (short equivariance argument; not computed)
**Status:** open lead

### 2026-12-07 — Elkies §1 printed generators for 9.81.1.1 generate order 648 instead of 24

**Provenance:** C1392 verification (`papers/sym5-griffiths-level3/verification/row2.g`, `row2.txt`, commit `3f670682d`).
**Was I looking for this?:** no — the task verified row 2 against Elkies's modular curve `9.81.1.1`; a typo in Elkies's printed matrix generators was incidental.
**Observed / musing:** the printed generator pair `(S, T)` in Elkies §1 for the order-24 subgroup in `SL_2(Z/9)` generates a subgroup of order 648; transposing `T` yields the intended subgroup of order 24 with trivial intersection with the reduction kernel.
**Evidence:** computed (`row2.g` / `row2.txt`, GAP 4.15.1)
**Status:** logged observation (erratum candidate; does not affect our proof, which uses conjugacy/uniqueness)

### 2026-12-07 — Untwisted Legendre Kummer mod-4 constraint excludes -I and full Gamma(2)

**Provenance:** C1393 fresh Astra cold read (`notes/C1393/coldread-astra.md`, commit `96e10f2af`) and round-2 revision (`64eeb760e`).
**Was I looking for this?:** no — the Kummer lemma was proved to control 2-tower sign extensions, and Astra noticed it conflicts with the full-`\Gamma(2)` hypothesis printed in Shnidman–Sweeting's density-one remark.
**Observed / musing:** on the untwisted Legendre model with basis lifting `(P_0, P_1)`, every Galois matrix mod 4 has lower-right entry `1 (mod 4)`, excluding `-I` and full `\Gamma(2) = I + 2 M_2(Z_2)`. Any density-one criterion formulated via generic 2-adic image on this family must use the actual mod-4 subgroup rather than full `\Gamma(2)`.
**Evidence:** proved (Lemma `lem:kummer` in `notes/C1393/prelim/c1393-prelim.tex`)
**Status:** logged observation (potential note to Shnidman–Sweeting alongside Ellenberg–Logan–Srinivasan Cor 4.6)

### 2026-12-11 — Mod-8 parity dichotomy for Paley theta characteristics and regular two-graph siblings

**Provenance:** C1439 Door 4 probe (`notes/C1439/code/doors_1_to_4.py`, commit `54eacc00f`).
**Was I looking for this?:** no — expected all Paley prime powers $q \equiv 1 \pmod 4$ (including $q = 9$) to give odd theta triple points in $\mathcal{A}_q$; the mod-8 split and general two-graph mechanism were incidental.
**Observed / musing:** On $L_q = \operatorname{Aug}(\mathbb{Z}^{q+1})$ with Paley phase graph $D_q$, vertex degrees $(q-1)/2$ are always even, so complementing all bits changes the quadratic exponent by $|E(D_q)| = q(q-1)/4 \pmod 2$. Thus $q \equiv 5 \pmod 8$ gives an odd 2-torsion point with forced $\nabla\Theta_q \equiv 0$ (verified at $q=5, 13$), whereas $q \equiv 1 \pmod 8$ gives an even 2-torsion point (nonvanishing theta constant $108$ at $q=9$).
**Structural mechanism:** Any switching-invariant regular two-graph on $n \equiv 2 \pmod 4$ vertices whose isolated-vertex representative has all even vertex degrees and odd edge count, with a transitive automorphism group on the $n$ vertices, forces an odd 2-torsion triple point ($\nabla\Theta \equiv 0$) on a 1-parameter family in $\mathcal{A}_{n-1}$.
**Predicted siblings:** Non-Paley regular two-graphs on $n = 14, 26, 30, 38, \dots$ vertices (e.g. from Steiner systems / symplectic/unitary two-graphs) — predicted to yield non-Paley 1-parameter families inside $G_{\text{null}} \subset \mathcal{A}_{n-1}$ whenever $|E|$ is odd.
**Discriminator / falsifier:** Check whether the leading cubic shell is nonzero (and irreducible) for a non-Paley regular two-graph on $n=26$ or $n=30$; if $\Theta_3$ vanishes identically or factors, it degenerates into $\mathcal{R}_{n-1}$ or higher multiplicity.
**Evidence:** CHECKED (at $q=5, 9, 13$ in `notes/C1439/results/doors_1_to_4.json`); REASONED for non-Paley siblings.
**Status:** open lead

### 2026-12-11 — Row-sum-zero boundary phase space on $K_5$ is the exact $R_{10}$ covector space

**Provenance:** C1439 partial read of `arXiv:2507.15704v4` §9.3 (SHA-256 `0b22fe30...`) alongside `notes/C1439/code/doors_1_to_4.py`.
**Was I looking for this?:** no — was checking whether `arXiv:2507.15704v4` used explicit theta charts for cubic threefolds; noticed in passing that Prop. 9.3's vanishing-cycle relations $\sum_{j\ne i} \gamma_{ij} = 0$ on $K_5$ are literally the 5 row-sum-zero equations of C1439 Thm 6.1.
**Observed / musing:** The 5-dimensional boundary phase space $\{w \in \mathbb{C}^{10} : \sum_{j \ne i} w_{ij} = 0\}$ parametrizing 6-marked-node cubics $F_w$ is canonically the covector space of the regular matroid $R_{10}$, and the 10-nodal Segre cubic sits on the 4-zero weight vector `[-1,0,0,1,0,0,1,1,-1,-1]` (two signed triangles sharing a vertex).
**Why it may matter / strongest question:** Does the matroid stratification of the $R_{10}$ covector arrangement (by zero-support patterns of $w_{ij}$) match the exact nodal stratification (6, 7, 8, 9, 10 nodes) and Voronoi cone walls of $\overline{\mathcal{I}}_5 \subset \overline{\mathcal{A}}_5^{\text{Vor}}$?
**Evidence:** CHECKED (10-nodal Segre point and 4-zero rank-4 smoothing verified in `notes/C1439/results/doors_1_to_4.json`); OPEN for full stratification.
**Status:** graduated -> C1439 (`notes/C1439/code/r10_nodal_stratification.py`, exact 4-line theorem $D_y F_w(p_{ab}) = -8w_{ab}(y_a+y_b+y_5)$ and full 9-stratum classification `6, 7, 8, 8, 9, 10` + 3 reducible)

### 2026-12-11 — Quadratic 5-Hafnian tangent cone of $\overline{\mathcal{I}}_5$ along $\mathcal{D}_5$ vs. `arXiv:2307.05238v2` Theorem 5

**Provenance:** C1439 DOF 5 check (`notes/C1439/code/level10_hafnian_and_canonical.py`).
**Was I looking for this?:** no — was computing the 10-dim tangent cone of $\overline{\mathcal{I}}_5$ at $E_{\zeta_3}^5 \in \mathcal{D}_5$; noticed that the 5 principal $4\times 4$ Hafnians $\operatorname{Hf}(M^{(r)}) = 0$ are completely independent of $(\tau_1,\dots,\tau_5) \in \mathcal{D}_5$ and have full Jacobian rank 5 at $M_1$.
**Observed / musing:** The $O(\epsilon^2)$ odd-theta-gradient equations around ANY diagonal matrix $\tau_0 \in \mathcal{D}_5$ are $\operatorname{Hf}(M^{(r)}) = 0$ ($r=1,\dots,5$), cutting out a *quadratic* (hence singular along $\mathcal{D}_5$) 5-dim cone in $\mathbb{C}^{10}_{\text{off-diag}}$ whose generic cubic $F_{M_1}$ has five $A_2$ singularities. Meanwhile `arXiv:2307.05238v2` Theorem 5 states that any irreducible component of $G_{\text{null}}$ containing $\mathcal{D}_g$ is locally smooth along $\mathcal{D}_g$.
**Why it may matter / strongest question:** How do these reconcile? Hunch: in `2307.05238v2` Theorem 5, smoothness along $\mathcal{D}_5$ holds on the *reducible* component $\vartheta_{\text{null}}^{(4)} \times \mathcal{A}_1$ (where one row/col vanishes linearly), or for a *different* odd characteristic, whereas $\overline{\mathcal{I}}_5$ is singular along $\mathcal{D}_5$ with quadratic Hafnian tangent cone — check the exact proof of Theorem 5 in `arXiv:2307.05238v2` during the full-text literature audit!
**Evidence:** CHECKED (all 5 Hafnians = 0, Jacobian rank 5, five $A_2$ points verified in `notes/C1439/results/level10_hafnian_and_canonical.json`); RESOLVED against `arXiv:2307.05238v2` §5 lines 1552–1563 (`partial` read): their Theorem 5 uses the 3-odd-entry characteristic `m_0 = [11100/11100]` (hyperelliptic/smooth branch), which $\operatorname{Stab}(I_5)$ cannot map to our 5-odd-entry `[11111/11111]` (five-$A_2$-point quadratic Hafnian cone).
**Status:** graduated -> C1439 (`notes/C1439/2026-12-11-c1439-theta-reconstruction.md`)

### 2026-12-11 — Odd-weight regular matroid Voronoi cone theta charts in $\mathcal{A}_g$ beyond $g=5$ ($R_{10}$)

**Provenance:** C1439 DOF 1 solution (`notes/C1439/code/segre_r10_voronoi_chart.py`).
**Was I looking for this?:** no — was constructing the 10-variable theta chart for $R_{10}$ in $g=5$; noticed the general dimension-matching mechanism.
**Observed / musing:** In dimension $g$, $\dim \operatorname{Sym}^2(\mathbb{C}^g) = \binom{g+1}{2}$ and $\nabla\Theta = 0$ imposes $g$ equations, so a Voronoi cone spanned by $m = \binom{g}{2}$ linearly independent rank-1 matrices $v_k v_k^T$ leaves *exactly* $g$ complementary phase directions. Whenever all $v_k \in \{-1,0,1\}^g$ have odd weight mod 2, $v_k \cdot u \in \mathbb{Z}+\frac{1}{2}$ for $u \in (\mathbb{Z}+\frac{1}{2})^g$, so all $s_k$-exponents are nonnegative integers and the 6-line all-orders normal-crossings theorem applies verbatim!
**Structural mechanism:** Regular matroid $R$ of rank $g$ on $m = \binom{g}{2}$ elements with an all-odd-weight unimodular realization in $\{-1,0,1\}^g$ and an invertible $g\times g$ initial gradient Jacobian on the $g$ complementary entries of $\operatorname{Sym}^2$.
**Predicted siblings:** $g=4$ ($m=6$): $M(K_4)$ gives $\mathcal{A}_1 \times \mathcal{H}_3$; $g=5$ ($m=10$): $R_{10}$ gives $\overline{\mathcal{I}}_5$; $g=6$ ($m=15$): check whether a regular matroid of rank 6 on 15 elements (e.g. $R_{12}$ extensions or graphic/cographic 15-edge matroids) admits an odd-weight realization with invertible $6\times 6$ Jacobian, giving an explicit 15-dim component of $G_{\text{null}} \subset \mathcal{A}_6$!
**Discriminator / falsifier:** Enumerate rank-6 regular matroids on 15 elements (or $K_6$ / $K_{3,4}$ / $R_{12}+3$): check whether shell-0 has a binary phase matrix with vanishing gradient and nonzero $6\times 6$ Jacobian determinant.
**Evidence:** CHECKED for $g=5$ ($R_{10}$, $|\det J| = 2^{15}$); OPEN hunch for $g \ge 6$.
**Status:** open lead

### 2026-12-11 — The boundary of one skewness family occurs inside the preceding complex family

**Provenance.** C1445 order audit. Beauville, arXiv:1102.1255v1, p. 1 opening display and p. 2 lemma (full text, cache SHA-256 557d09118be20062669cb0d3ef1ec995198e75dbb064322161caab713331ae11), compared with `notes/C1445/2026-12-11-minimal-differential-order.md` §3 and `2026-12-11-full-distribution.md` §7.1 in that directory.
**Was I looking for this?** No. The question was whether special symmetric complete intersections already supply the rank and monodromy theorem.
**Observed.** The infinity section $p_1=p_2=p_3=0$ in $n+1$ coordinates admits the linear coordinates $(y_1+u,\dots,y_n+u,-nu)$ with $\sum y_i=0$. Then $p_2(y)=-n(n+1)u^2$ and $p_3(y)=n(n+1)(n+2)u^3$. Over $\mathbf C$ this is the compactified $n$-observation fibre at $t^2=-(n+2)^2/(n+1)$. This is outside the probability interval.
**Gem signal.** The $S_7$ sextic occurs at six, and the six-coordinate K3 of `skewness-k3` occurs at five at $t^2=-49/6$, corresponding to $9/(2t^2)=-27/49$ in the Shimura coordinate. Does the resulting change of model make the real-cycle comparison across sample sizes explicit?
**Cheapest discriminator.** Check the CM identification and the descent twist at the five-sample parameter, then compare the differential and integral cycle. The displayed substitution alone does not identify the real periods.
**Evidence.** REASONED by the two displayed power-sum expansions. The period comparison is OPEN.
**Status.** Open lead.

### 2026-12-12 — One Bessel loop could separate different multidegrees too

**Provenance.** C1449, `notes/C1449/2026-12-12-oscillatory-rank.md` §§3–4, proof revision 4be8a29e2.
**Was I looking for this?** No. The question concerned one fixed multidegree and the width of a scalar recurrence.
**Observed.** The polynomial lower bound on singular values of the fundamental matrix persists under finite direct sums of symmetric powers. Leading powers at infinity can now differ by half-integers. The same double-length frequencies isolate the individual Lie algebra actions.
**Gem signal.** Casimir operators for the individual factors should separate the multidegrees. This would turn the one-loop argument into a direct proof of algebraic independence of all regular Bessel functions and first derivatives at distinct positive scales over the rational function field. It would be a proof method, with no novelty claim for the independence statement.
**Cheapest discriminator.** Include the degree-zero summand and check the projection of a putative inhomogeneous polynomial identity to each joint Casimir eigenspace.
**Evidence.** REASONED extension, no external comparison.
**Status.** Open lead.

### 2026-12-13 — Restricted edge labels in simultaneous parity problems

**Provenance.** C1555, `notes/C1555/sign-vectors.org`, “Adjust the ratios at the individual vertices”, and `notes/C1555/finite-grid.org`, “A prescribed list of twists”, 7a7dd6920.
**Was I looking for this?** No. Both quadratic forms in the question split over the same field, independent of all the chosen twisting characters.
**Observed.** If other forms have different splitting fields meeting the twisting field, the labels available from a fresh split prime on an edge e may span only a subspace V_e of the bit vectors. The orthogonal obstruction to the proposed edge corrections consists of vertex covectors whose difference across each edge annihilates V_e.
**Gem signal.** Connectivity alone can then miss a local constraint on simultaneous sign patterns even when the total vector is zero.
**Cheapest discriminator.** Compare the orthogonal condition on the alternating eight-cycle with one independent quadratic character attached to each of two distinct splitting fields.
**Evidence.** REASONED by transposing the incidence map. Arithmetic realization in that setting remains open.
**Status.** Open lead.

### 2026-12-14 — When does a trace algebra supply crystalline lattices?

**Provenance.** C1554, checking the hypotheses of Breuil 1999, Proposition 6. See the introductory discussion on p. 461 of DOI 10.24033/bsmf.2357 and the local test in notes/C1554/uniform-traces.org at eab731c56.
**Was I looking for this?** No. I was verifying a limit criterion for the fixed rank-six tangent.
**Observed.** Breuil points out a difficulty extending his degree-two explicit pseudorepresentation argument to higher degrees. In our setting a common absolutely irreducible reduction makes a column of the matrix algebra over the joint trace image available as an actual lattice, including over finite quotients with nilpotents.
**Gem signal.** The distinction worth testing in other congruence problems is the full matrix algebra on reduction. Degree alone may conceal it.
**Cheapest discriminator.** Compare the column construction for irreducible and multiplicity-free reducible reductions in a single congruence of higher-rank systems. Check where the local stable-subquotient assertion ceases to follow.
**Evidence.** REASONED for the trace construction under absolute irreducibility. No assessment of the separate Hilbert modular forms application or later literature.
**Status.** Open lead.

### 2026-12-14 — Intersect before or after taking the braid image?

**Provenance.** C1573, checking the pure braid comparison in arXiv:1410.7416v3, appended erratum pp. 1–2.
**Was I looking for this?** No. The question concerned monodromy on overlapping sets of marks.
**Observed.** The authors identify the gap between intersections of images and images of intersections. Deleting two strands suggests testing a single meridian's normal closure at the next layer.
**Evidence.** Reasoned. **Status.** Graduated -> C1578, notes/C1578/2026-12-14-graph.org.

### 2026-12-15 — The exterior block at a collision can be identified by its pairing

**Provenance.** C1639, notes/C1639/five/report.org, “Recovering the unramified summand by cup product”, and notes/C1639/upper.org, “Collision at five”. Compare notes/C1416/intake/followup/FOLLOWUP.md §4 and notes/C1416/bundle/README.md, reconstruction at 5.
**Was I looking for this?** No. I was determining the symmetric fifth constant-field rank and primitive norm.
**Observed.** In the original symmetric seventh family the same purity transfer and specialization pairing should identify the seven-dimensional unramified summand with the limiting twist by t, including Frobenius. The other block has length seven and negative inertia eigenvalue. Its endpoint after finite extension has nonzero weight after normalization.
**Why it may matter.** This supplies a candidate for the arithmetic comparison left open in the earlier packet. Combined with that packet's limiting polynomial it bounds the actual finite-orbit subspace by one. It does not produce a cycle or change the earlier decision on a seed campaign.
**Evidence.** Reasoned from the odd-exponent proof. The private cold review focused on the fifth.
**Status.** Open lead.

### 2026-12-15 — Radical parity on a pair of quadratics with a projective involution

**Provenance.** C1705, notes/C1705/cycle.org, identity (1) and the split-coordinate disk at 19, and notes/C1705/all-conics.org, the two-step resultant test.
**Was I looking for this?** No. The target was a pair of symmetric fifth functional equation signs on the Fricke family.
**Observed.** For the unweighted prime-support parity of two quadratic forms exchanged by a projective involution, a four-step product can cancel every prime outside a finite determinant set exactly. The local switch uses the distinction between a prime occurring once and twice. Multiplicity parity would miss it.
**Why it may matter.** For other pairs related by a rational involution this predicts two positive lower sign densities without an average-value theorem. The first discriminator is whether the trace-zero closing condition admits a nondegenerate rational solution with a determinant prime splitting the quadratic form and with nonzero top-left entry in the split basis.
**Evidence.** Checked for the Fricke forms. Open outside that calculation.
**Status.** Open lead.
