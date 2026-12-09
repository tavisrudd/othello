# C1422 transfer study: Clebsch-series novelties applied to the other contexts of the six-point carrier

Date: 2026-12-09. Lane `clebsch`. Exploratory ideation with quick tests; no paper edited; card state
unchanged. Scripts, outputs and hashes: notes/C1422/transfer/ (`t<k>_*.py`, `t<k>_*.out`,
`SHA256SUMS`; replay `sha256sum -c SHA256SUMS`). Every command:
`taskset -c 0-2,4-14,16-23 uv run --no-project --with sympy --with numpy [--with scipy] python -I t<k>_<name>.py > t<k>_<name>.out`
(T1 takes the arguments `9 25`; the scripts add their own directory to `sys.path` because `-I` drops it).
SymPy and NumPy were used as the task brief directs, not Ergodis; this is planning evidence, not
paper evidence. The literature priority reads are a separate deliverable (notes/C1422/gate1-priority.md)
and are not duplicated; every novelty verdict below is a judgement from the papers' own ledgers and
from memory of the literature, not a search record.

Vibe: good. Two transfers produced statements that were not in any paper or note and survived an
exact or numerical test (the branch locus of the equivariant Pfaffian map; the cubic-phase magic of
the pencil through its Hessian quintics, with the Segre member governed by a weight-four modular
form), and the mod-2 heart yields a clean criterion on complex multiplication that the Fermat and
Klein members pass. Deep-hole rigidity and the oscillator transfer gave nothing new: the first has
no analogue on the rational normal quartic, the second is already owned by C1403/C1404.

Notation: s = Σx³, c = triangle cubic of the Paley two-graph, member s + t·c, z = 9/t², T = 81t²;
h_± = 5s ± 3√5·c the chordal pair; W_± the golden eigenspaces of S.

## 1. Inventory of non-classical content

Sources: `clebsch-passages` literature-boundaries.md; the claim ledgers of
`conference-noise-metastability` and `cubic-gluing-resolvent`; the C1418 series review; the
abstracts. Items the ledgers or the review mark classical are listed in the last column and are
not used as transfer sources.

| Tag | Paper                               | Novel item                                                                                                  | Marked classical or known (left out)                                  |
|-----|-------------------------------------|-------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| R1  | `clebsch-rigidity`                  | deep-hole locus on a conic iff Clebsch hexagon (q = 11); chord-defect identity; concurrence spectrum        | hexagon, A₅ stabilizer (Dye), conference pair, B² = 5I, ℤ[√5]         |
| R2  | `clebsch-rigidity`                  | conic-filling window 2k − 3 ≤ q ≤ (k(k−1)+3)/3; q = 11 the only six-arc order (companion)                   | Segre's tangent method, Dye's equality theorem                        |
| F1  | `clebsch-factorization`             | all-q classification: only B₃/𝔽₇ and H₃/𝔽₁₁ carry a two-valued strength-two trade                           | index-q subgroups (Galois), the one-factorizations, Gorenstein duality |
| F2  | `clebsch-factorization`             | fixed line of q conic-product points with one split point (matching hypothesis sharp)                       |                                                                       |
| F3  | `clebsch-factorization`             | signed cubic μ₃; its identification λJ₃ − 3cI₂r is a C1418 review finding, not yet in the paper             | the catalecticant and J₃ themselves                                   |
| P1  | `clebsch-passages`                  | function field ℚ(P(H))(√(5J₀)) of Hitchin's cover                                                           | Hitchin's incidence construction                                      |
| P2  | `clebsch-passages`                  | commutator Pfaffian ∝ triangle cubic forces n = 6 and A² = λI (OPER-5)                                      | linear Pfaffian representations (Beauville, Tanturri)                 |
| P3  | `clebsch-passages`                  | aligned four-sets reconstruct every two-graph on ≥ 7 points, sharp (OPER-4); exchange-spectrum rigidity     | Greaves–Suda design, Johnson-scheme moments                           |
| P4  | `clebsch-passages`                  | exact restriction constant −784000/1247103 (HARM-2)                                                         | Joubert–Segre–Igusa chain (OPER-2), icosahedral harmonics             |
| V1  | `chordal-conference-reconstruction` | chordal members are 5s ± 3√5·c in every admissible characteristic; golden frame determinants                | the pencil over ℂ (Pinardin–Zhang), Aut(c) = S₅ (CTZ)                 |
| V2  | `chordal-conference-reconstruction` | residual torsor T_ch = T₅ ∧ T_conf; 𝔽₄ heart with negation = Frobenius; twelve points iff q = 11            | A₅ ≅ SL₂(4), D₆ lattice facts                                         |
| C1  | `clebsch-cubic-phase`               | trade-to-code dictionary: strength-two trade gives a code with transversal logical cubic                    | cubic-phase gates, Gauss-sum Pauli spectra                            |
| C2  | `clebsch-cubic-phase`               | Hessian-rank census; non-product magic of [[22,10,2]]₁₁; preparation advantage of [[14,6,2]]₇               |                                                                       |
| S1  | `conference-cut-spectra`            | order six is the one cut-rigid order; twenty balanced maximizers                                            | complementary conference-block spectra                                |
| S2  | `conference-cut-spectra`            | Hermitian order-six Pareto frontier by squared triangle holonomy; stability bounds                          |                                                                       |
| Q1  | `q13-passant-code`                  | [78,36,12]₂ with four minimum-word orbits; pair concurrences reconstruct PG(2,13); 𝔽₈ commutant             | PGL₂(q) ≅ SO₃(q) dictionary                                           |

## 2. Transfers: statements, tests, verdicts

Verdict scale: trivial / classical / likely known / plausibly new and non-trivial. V/C = value to
cost.

| #   | Source → target                                         | Test                         | Verdict                                              | V/C        |
|-----|---------------------------------------------------------|------------------------------|------------------------------------------------------|------------|
| X1  | V1, P2 → equivariant Pfaffians of the pencil            | T7 numerical, T8(c) exact    | plausibly new and non-trivial                        | high/low   |
| X2  | C1, C2 → every pencil member as a logical cubic         | T3, T6, T8(d) exact          | plausibly new; Segre count likely known              | medium–high/low |
| X3  | V2 → gluing sheets, hexacode, complex multiplication    | T2 exact + hand argument     | hexacode part likely known; CM criterion plausibly new, modest | medium/low |
| X4  | (count reading) → IJ(X_z) ~ E_z⁵ for every member       | T5 exact counts              | classical consequence; useful evidence for gate 4    | medium/nil |
| X5  | R1, R2 → deep holes of the twelve-point quartic code    | T4 exact                     | no analogue; residue likely known (Reed–Solomon)     | low        |
| X6  | P3, S1 → oscillator landscapes at other orders          | T1 replication               | already owned by C1403/C1404                         | nil here   |
| X7  | junction quartic vs Igusa quartic                       | T8(a) exact                  | classical pencil, different members; no identity     | low        |
| X8  | F1, F3 → Klein's twenty-two icosahedral pencils         | not run                      | forced by representation theory once set up; thematic | low/medium |
| X9  | S2, Q1, P1, P4, F2                                      | none                         | no transfer target found                             | —          |

### X1. Golden frame determinants and the Pfaffian map (cubic threefolds)

Statements.

1. (Exact, T8(c).) s + t·c = [(3√5 + 5t)·h₊ + (3√5 − 5t)·h₋]/(30√5). So every member is
   {det X₊(x) = μ·det X₋(x)} with μ = (5t − 3√5)/(5t + 3√5): a ratio of the two golden frame
   determinants. In μ the chordal members are 0 and ∞, Segre is −1, the conference cubic is +1, and
   t ↦ −t and √5 ↦ −√5 are both μ ↦ 1/μ; the Fermat and five-A₂ members lie on |μ| = 1. Since the
   sum-zero module is the traceless part of Sym²W_±, det X_± is the catalecticant of the two binary-
   quartic models Sym⁴U_±: the pencil is "J₊ = μ·J₋". Trivial algebra, useful coordinate.
2. (Numerical to 10⁻⁸, T7.) The degree-three map (α : β) ↦ Pf(αM₁ + βM₂) of Theorem A has exactly
   four critical values, all simple: t = ±3/√5 (the chordal pair) and t = ±i/√3 (the five-A₂ pair).
   For all (α : β) outside four points the three presentations of a member are distinct; over the
   Segre, conference, Fermat and z = 27 members the fibre has three separated points.
3. Consequence for gate 3 of the card: the Pfaffian triple is **not** the rational triple of the
   gluing packet. The root cover of `cubic-gluing-resolvent` pulled back to the t-line is cyclic and
   ramified with three-cycles exactly at the five-A₂ fibres (and its T-line form has transposition
   inertia at the cusps); the Pfaffian triple is simply branched (transpositions, group S₃) at the
   chordal and five-A₂ members and unramified at both cusps.
4. The discriminant double cover of the Pfaffian triple is w² = (5t² − 9)(3t² + 1), an elliptic
   curve with j = 71³/(2⁴·3³·5) (T8(b)); it is not a norm-axis value of the table in C1421 §3.2.

What it predicts or forces. (i) The branch locus of the equivariant Pfaffian map is exactly the set
of non-cuspidal singular members ("cubic boundary values that are not modular cusps" in
`cubic-gluing-resolvent`). (ii) A degree-three genus-zero cover simply branched at four given points
is one of finitely many, so the closed formula of Theorem A is pinned by this branch data plus one
discrete choice: gate 2's "explicit map" reduces to identifying which. (iii) The chordal members
must be the images of the two SL₂-equivariant presentations only if those are ramification points;
the test says each chordal member has one double and one simple presentation, so check which is
SL₂-equivariant. Non-triviality: plausibly new and non-trivial, conditional on Theorem A being
unpublished (gate 1). Cost: an exact rerun over ℚ(√5) or ℚ(ζ₅), already needed for gate 2.

### X2. Trades and cubic-phase magic on the pencil (quantum codes)

Statements, all exact.

1. (T6.) On the sum-zero module, the twelve points ±x_ω with signs ± form a signed trade whose
   moments of order 0, 1, 2 vanish and whose third moment is 2s. The twenty points ±(x_i + x_j + x_k),
   signed by the triangle sign of the two-graph (complementary triples are antipodal with opposite
   sign), form a trade with vanishing moments of order 0, 1, 2 and third moment 6c. In words: the
   Segre cubic is the cube-sum over the six nodes of the conference cubic, and the conference cubic
   is the signed cube-sum over the ten nodes of the Segre cubic.
2. (T6, with `thm:trade-code`, general clause, S = ⟨𝟙⟩.) For p ∈ {7, 11, 13} these give CSS codes
   [[12,5,2]]_p, [[20,5,2]]_p and, on the union, [[32,5,2]]_p (icosahedron vertices plus
   dodecahedron vertices), with X-side minimum weights 4, 8, 16. With weights (λ, μ) on (axes, nodes)
   the [[32,5,2]]_p code has transversal logical cubic 2λ·s + 6μ·c: **every member of the pencil over
   𝔽_p is a transversal logical cubic phase of one code**, with A₅ acting by permutations of the
   qudits. Expected for every prime p ≥ 7; tested at three.
3. (T3.) For the five-qudit state |f⟩ = p^{−5/2}Σ_x ω^{f(x)}|x⟩, the stabilizer 2-Rényi entropy is
   M₂ = 5 − log_p Σ_a p^{−rank Hess f(a)}: the magic is the point count of the rank strata of the
   Hessian quintic of the member.
4. (T3, T8(d).) det Hess(s) = 7776·σ₅ on σ₁ = 0: the Hessian of the Segre cubic is the Barth–Nieto
   quintic. For p ∈ {7, 11, 13, 17, 19, 23, 29, 31} its number of 𝔽_p-points is
   p³ + 15p² − 25p + 1 − a_p, with a_p the coefficient of η(τ)²η(2τ)²η(3τ)²η(6τ)² (weight four,
   level six); the strata of rank two and three are 15 points and 20(p − 2) points. Hence
   Σ(p) = (3p⁵ + 48p⁴ − 149p³ + 151p² − 52p − (p − 1)²a_p)/p⁵: **the magic of the Segre cubic-phase
   state is a function of p and a_p**.
5. (T3.) At p = 7 and 13 the Fermat member has the least magic in the pencil, M₂ = 5(1 − log_p(2 − 1/p)),
   the product value: it is the only member that is a product of single-qudit cubic states in some
   frame. At p = 13 the most magical members are t = ±3, the z = 27 member (complex multiplication
   by −12); at p = 11 they are t = ±5; the chordal members are mid-range.

What it predicts or allows. A single small code family whose logical gates sweep an A₅-symmetric
pencil containing a product point (Fermat), a modular point (Segre) and, where √−11 ∈ 𝔽_p, a
PSL₂(11)-symmetric point (Klein). The magic of a member is governed by a quintic threefold with A₅
symmetry; for the Segre member this is a rigid Calabi–Yau count, so the magic fluctuates with p like
a weight-four Hecke eigenvalue. Non-triviality: the point count of the Barth–Nieto quintic is very
likely in Hulek–Spandaw–van Geemen–van Straten (not checked here); the Gauss-sum formula is
standard; the node/axis trade identities are elementary consequences of two-graph regularity. The
combination (pencil as a gate family, magic = Hessian quintic, modular at Segre, product at Fermat)
was not found in `clebsch-cubic-phase` and is plausibly new and moderately non-trivial. Owner lane:
`quantum-codes`.

### X3. The 𝔽₄ heart, the hexacode and complex multiplication (gluing sheets, Sym⁵ arithmetic)

Statements.

1. (Exact, T2.) The golden eigenspace W_± of S is 2-integral in echelon form, and its reduction at
   the prime 2 of ℤ[φ] (residue field 𝔽₄) is a [6,3,4]₄ code with weight enumerator 1 + 45y⁴ + 18y⁶:
   the hexacode. W̄₋ is the Frobenius conjugate of W̄₊; each is Hermitian self-dual, lies in the
   sum-zero hyperplane and contains 𝟙; W̄₊ ∩ W̄₋ = 𝔽₄·𝟙; W̄_±/𝔽₄𝟙 are complementary halves of
   H ⊗ 𝔽₄. So the Clebsch code [6,3,4]₁₁ and the hexacode are the reductions at 11 and at 2 of one
   ℤ[φ]-lattice, and the two golden sheets of the gluing packet are (hexacode)/𝟙 and its conjugate.
   This settles M11 of the C1421 ledger: the hexacode is linked, exactly.
2. (Exact, T2, plus a hand argument.) Of the five A₅-stable halves of H ⊗ E[2], those stable under
   an order O acting on E[2] are: the two golden sheets when O/2 ≅ 𝔽₄ (2 inert, odd conductor); two
   rational sheets when O/2 ≅ 𝔽₂ × 𝔽₂; one rational sheet when O/2 ≅ 𝔽₂[ε].
3. (Hand argument, conditional.) `cubic-gluing-resolvent` states that the cubic geometry chooses a
   golden sheet. Let X be a smooth member whose norm axis E has End(E) = O, and let
   R = End(IJ(X))^{A₅}. Write L = Λ ⊗ T(E) + K̃ with K golden. For α ∈ O, αL ⊂ L iff α mod 2 ∈ 𝔽₄;
   for α = β/2 with β ∈ O ∖ 2O, α(2Λ^# ⊗ T) would put a five-dimensional subspace inside the
   four-dimensional K. Hence **R = O if O/2 ≅ 𝔽₄, and R = ℤ + 2O otherwise**. In particular scalar
   complex multiplication by a maximal order on IJ(X) forces discriminant ≡ 5 (mod 8).

What it predicts or forces. (i) A consistency check that could have failed and does not: the Fermat
member (−3 and −27) and Klein's member (−11) have discriminants ≡ 5 (mod 8), matching the classical
facts that their intermediate Jacobians are E⁵ with the maximal order acting. (ii) The z = 27 member
(discriminant −12, O/2 = 𝔽₂[ε]) is predicted to have R of index two in ℤ[√−3], discriminant −48: its
intermediate Jacobian is **not** E ⊗_O (an O-lattice) for the norm-axis order, unlike Fermat and
Klein. This is a concrete answer shape for gate 4's "identify the z = 27 member". (iii) No member
with norm axis of discriminant −4, −7, −8, −15, … carries the maximal order as scalars.
Non-triviality: clause 1 is likely known in substance (icosians and the hexacode; hyperoval of
PG(2,4)); clause 3 is plausibly new and modest. The premise "T(E) for the norm axis as normalized
in `six-axis-cubic-pencil`" needs a read of that paper's gluing statement before any claim.

### X4. Point counts and the norm axis (Sym⁵ arithmetic)

(Exact counts, T5.) For every smooth member over 𝔽_p, p ∈ {7, 11, 13, 17, 19, 23}, with j_root and
j_quot ∉ {0, 1728}: #X_t(𝔽_p) = 1 + p + p² + p³ − 5p·a with |a| = |a_p(E_z)|, for both the root and
the quotient curve; every comparison made agrees and none fails (the output prints the tallies).
This is the count shadow of IJ(X_z) ~ E_z⁵ with A₅ acting through its five-dimensional module, the
item listed as open in the C1421 addendum. Forced consequences: #X_t(𝔽_p) ≡ 1 + p + p² + p³ (mod 5p)
for every member, and the vector of member counts of the pencil over 𝔽_p is determined by the traces
of one elliptic family over X₀(3). Verdict: classical consequence of the six-axis structure, not a
result; it is cheap evidence for gate 4. The quadratic twist (the sign of a) was not identified:
χ(z − 5) fits at p = 13 but not at p = 7.

### X5. Deep-hole rigidity on the twelve-point quartic (reduction of the pencil at 11)

The direct analogue of U(A) for the chordal member at 11: the twelve points of the rational normal
quartic are the columns of a parity-check matrix of the [12,7,6]₁₁ doubly extended Reed–Solomon
code; the chordal cubic (Klein's cubic at 11) is the closure of the weight-two syndrome locus;
U = syndromes of no error of weight ≤ 3. (Exact, T4, q ∈ {7, 11, 13, 17, 19}.) U contains every
point of the chordal cubic not on a rational chord (tangent and imaginary-chord points), and a
further PGL₂(q)-invariant set off the cubic concentrated on a few values of I³/J² (at q = 11: orbits
of size 660, 330 and 66, the last being the squares (LM)² of split quadratics). U lies on no cubic,
its off-cubic part does not vanish in the tested range, and being PGL₂-invariant it cannot single
out any other member of the A₅ pencil. Verdict: no rigidity statement transfers. The residual
question (deep holes of redundancy-five projective Reed–Solomon codes) is likely known
(Zhang–Wan–Kaipa; not checked) and belongs to the `reed-solomon` lane. For Fano surfaces mod p the
only analogue found is a Chebotarev density statement for the six lines through a point; not tested,
judged trivial.

### X6. Other conference orders (dynamics)

(T1.) At order 26 (Paley on 𝔽₂₅) the test finds 130 binary states, pair cut sizes 6, 8, 10, 12,
mid-arc Hessian nullities above two for most pairs, and tori of ground states from pairwise disjoint
flip sets (a partition 6 + 6 + 6 + 8 at the first state): the ground locus is not a graph and
`thm:general` does not apply. This replicates what C1403 and C1404 already record (130 states,
stratified locus, the d > 2m rule, order 50); nothing new. The aligned four-set identity contributes
only the mean and variance of cut spectra, which the literature-boundaries ledger already credits as
corollaries. Verdict: owned elsewhere; no action in this lane.

### X7. Junction quartic and the Igusa quartic (dynamics)

(Exact, T8(a).) The S₅-invariant quartics on the sum-zero ℙ³ form the classical pencil p₄ = λ·p₂².
Its nodal members are λ = 13/20 (five nodes), 1/2 (ten), 1/4 (fifteen), 7/30 (ten). The junction
quartic 𝒬 = (13p₂² − 20p₄)/8 of `conference-noise-metastability` is the five-nodal member, its nodes
being the five arcs; the section x₆ = 0 of the Igusa quartic is the fifteen-nodal member λ = 1/4;
the Hessian of the Clebsch diagonal surface is λ = 1/2. Same pencil, three different members: no
identity, and no prediction. Verdict: classical placement, thematic. Worth one sentence in
THREADS.md at most.

### X8, X9. Not tested

- X8. The H₃/𝔽₁₁ trade lives on the two classes of eleven icosahedral subgroups of PSL₂(11), hence on
  the twenty-two A₅ pencils through Klein's cubic. Any identity of the form Σ_class s_i = λ·F is
  forced by uniqueness of the invariant cubic, and vanishing second moments by the absence of an
  invariant quadric. Needs the exact PSL₂(11) model (gate 5). Judged trivial once set up.
- X9. No target was found for the Hermitian holonomy frontier (link check 4 already says no link),
  the 𝔽₈ commutant (different mechanism, ζ₇), Hitchin's cover, the harmonic constant, or the fixed
  line of `clebsch-factorization`.

## 3. Top three

1. **X1, the branch locus of the equivariant Pfaffian map.** Mini-plan: redo the C1421 construction
   exactly (Ergodis first; ℚ(√5) or ℚ(ζ₅)), write the map in the μ-coordinate of X1.1, and prove
   that its Wronskian is a constant times (5t² − 9)(3t² + 1) pulled back. Decide which presentation
   over each chordal member is SL₂-equivariant, and whether the double points are the limits of
   presentations degenerating with the singularity. State the result as part of Theorem A and
   record the negative answer to gate 3 (the Pfaffian triple is not the gluing triple) with the
   branch data of both. Cost: within gate 2's planned exact computation. Test status: numerical,
   10⁻⁸; exact proof open.
2. **X3, the heart and complex multiplication.** Mini-plan: read the gluing-kernel statement of
   `six-axis-cubic-pencil` to fix the lattice T(E) and the sheet; write the two-line proof of
   R = O iff O/2 ≅ 𝔽₄; add it to gate 4 as the reason Fermat and Klein have discriminants
   ≡ 5 (mod 8) and as the description of the z = 27 member (index-two order). Add the hexacode
   identification as an attributed remark after a literature check (Conway–Sloane icosians). An
   independent test of the z = 27 prediction needs the 2-torsion of an intermediate Jacobian or a
   period lattice, which is not cheap; look for one before claiming. Test status: finite algebra
   exact; the endomorphism-ring statement is a hand argument conditional on the cited sheet theorem.
3. **X2, the pencil as a family of logical cubic gates.** Mini-plan (lane `quantum-codes`): prove
   the two trade identities and the [[32,5,2]]_p parameters for all p ≥ 7; prove the rank strata of
   the Barth–Nieto quintic and cite its point count; state M₂ for the Segre member in closed form
   and the Fermat product point; census the Hessian quintics of the other members and look for the
   motive behind their counts (ledger item T4). Decide between a section in a revision of
   `clebsch-cubic-phase` and a short note. Test status: exact at p ≤ 13 (codes, census) and at eight
   primes (modular count).

## 4. Mystery ledger

| #   | Feature                                                                                              | Status                                                                                                   |
|-----|------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|
| T1  | Why is the Pfaffian map branched exactly at the non-cuspidal singular members?                       | open; expected mechanism: two presentations merge when the member acquires non-nodal or curve singularities; exact proof is the X1 plan |
| T2  | The discriminant curve w² = (5t² − 9)(3t² + 1) has j = 71³/(2⁴·3³·5)                                 | unexplained; not a norm-axis value at any special member                                                 |
| T3  | Node reciprocity (s from the nodes of c, c from the nodes of s) and the Fricke exchange of s and c   | unexplained; the only geometric relation between the two cusps found so far (C1421 ledger M3); speculative |
| T4  | Hessian quintic counts of the other members (e.g. 466, 2256, 2956 for c at p = 7, 11, 13)             | open; no formula sought; which modular or CM forms occur at the Klein and z = 27 members is the natural question |
| T5  | The most magical member is z = 27 at p = 13 but t = ±5 at p = 11                                     | unexplained; two primes are not a pattern                                                                |
| T6  | Sign of a in #X_t = 1 + p + p² + p³ − 5p·a (which quadratic twist of E_z)                            | open; χ(z − 5) fails at p = 7; needs the model of the norm axis from `cubic-gluing-resolvent`            |
| T7  | z = 27 member: is End(IJ)^{A₅} really the order of discriminant −48?                                 | prediction, untested; conditional on the normalization of T(E)                                           |
| T8  | Off-cubic deep holes of the quartic code persist to q = 19 on few I³/J² classes                      | not pursued; `reed-solomon` lane if anyone wants it                                                      |
| T9  | M11 of C1421 (hexacode and the heart)                                                                | settled: T2                                                                                              |
| T10 | Gate 3 of the card (Pfaffian sheets vs rational gluing sheets)                                       | settled numerically: no (X1.3); exact confirmation rides on gate 2                                       |
| T11 | Hidden 3.A₆ symmetry of the hexacode acting on the golden halves                                     | noted, not examined; A₆ does not preserve the 𝔽₄-structure of H linearly                                 |

Closeout (ej + tt pass). Cheap upgrades done: the Pfaffian branch computation (T7) and the heart–CM
argument were not in the brief's list and came from asking what the two golden determinants and the
𝔽₄ structure force on the card's own gates. Everything recorded was looked for, so there is no
discovery-track entry. Foreign-lane notes for the coordinator: X2 belongs to `quantum-codes`; X6 is
owned by C1403/C1404 in `conference-networks`; X5's residue belongs to `reed-solomon`.

## 5. Next step

Fold X1 and X3 into gates 2–4 of this card (`go C1422 clebsch` continues); X2 needs a card in
`quantum-codes` if Tavis wants it (not allocated here).

## Addendum: coordinator ej/tt pass (2026-12-09)

1. **Discriminant curve identified (exact, `transfer/ejtt_discriminant_curve.*`).** The Galois closure of
   the degree-3 Pfaffian map (four simple branch values, monodromy S₃) has genus one; its quadratic
   subcover is y² = (5t² − 9)(3t² + 1), whose j-invariant is exactly 71³/2160. The quartic is Paper V's
   singular-member factor (5t² − 9)(3t² + 1) of t(3t² + 1)(5t² − 9). Moreover j_root(z) = 71³/2160 has
   the rational root z = −80/3 (and j_quot the Fricke image z = −2187/80): the discriminant curve has the
   j-invariant of the Sym⁵ root curve of the rational member z = −80/3 (t² = −27/80). Twist, and whether
   this is structural or a coincidence of one rational point, are open.
2. **Triviality risk, item 3.** If the [[32,5,2]]_p code implements every cubic form in its five logical
   variables transversally (as a triorthogonal-type code would), then "every pencil member is a
   transversal logical cubic" is a property of the code, not of the pencil. Check whether the code's
   transversal cubics are exactly the pencil (two-dimensional, A₅-forced) or all cubics.
3. **Known input, item 3.** The Hessian of the Segre cubic is the Barth–Nieto quintic, and its point
   count by a weight-four level-six newform is in Hulek–Spandaw–van Geemen–van Straten (2001). Cite;
   only the magic interpretation can be new.
4. **Item 2 needs a precise test.** "O/2O ≅ 𝔽₄" is "2 inert in O" (discriminant ≡ 5 mod 8). The z = 27
   prediction (only ℤ + 2O, discriminant −48, acts) is decidable from the integral Hodge structure of
   `six-axis-cubic-pencil` at that member; do it before stating the criterion.
5. **tt question for gate 2.** The cusps s (ten nodes) and c (six nodes) are the most singular members
   yet are not branch values, while the chordal and five-A₂ members are. A conceptual proof of Theorem A
   should explain this asymmetry, for example via collisions of the three A₅-invariant elliptic quintics
   (Beauville's correspondence) at those members.
