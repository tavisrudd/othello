# Clebsch discovery track

**Date opened**: 2026-07-14
**Lane**: `clebsch` — see CLAUDE.md § Lane routing.
**Mode**: append-only observation log. This file catches incidental “hmm, interesting” facts,
surprises, failed intuitions, and questions encountered while executing the queued paper repairs.
It is not a task queue, proof ledger, or authority for manuscript claims. Promote an item to the
global queue/report only after scoping and verification; leave the original observation here with a
pointer rather than rewriting its history.
It follows the repository-wide [discovery-track conventions](discovery-track-conventions.md).

For every new observation, also record the strongest natural question it raises and classify it as
**answer in this paper**, **follow-on**, or **do not pursue yet**. This preserves reader-driven
questions without allowing the discovery log to expand manuscript scope by itself.

## 2026-07-14 — takeover and cheap-upgrade pass

- The two appearances of `252` conceal unrelated sets. The perturbation count is genuinely
  `6·42=252`; the conic-six-subset count is `C(12,6)=924`, while `252` there was only the number of
  concyclic representatives in a particular frame-normalized sweep. Promoted to C165 and the
  takeover audit.
- The local perturbation multiplicities are not arbitrary: the 252 moves form eight `A₅` orbits of
  sizes `30,60,30,30,30,12,30,30`, on which the fixed-conic symmetric differences are respectively
  `18,19,20,20,20,22,22,24`. Promoted to C171.
- Literal global “nearest other embedded six-arc” language fails for a symmetry reason before any
  search: a conic-preserving projectivity produces a distinct Clebsch arc with the same deep-hole
  conic. This suggested minimizing over all conics instead, producing the PGL-invariant `δ(A)` of
  C171.
- The finite residue in “Why q=11” is unexpectedly tiny. Frame-normalized sweeps at q=7,8,9,13
  contain only `70,195,441,4015` representatives and no full-conic uncovered locus. The diagnostic
  result suggests unconditional uniqueness is a seconds-scale computation, not a new research
  program. Promoted to C170.
- The q=13 on-conic six-set behavior is counterintuitive: every six-subset has at least one
  accidental concurrent perfect matching, although q=11 has 264 with none. Thus existence of a
  concurrency-free finite hexagon is nonmonotone at small q. Promoted as the separate C175 question.
- The q=11 identity `t(H)+|U(H)|=82` is not intrinsically an 82: the same double count gives
  `t(H)+|U(H)|=q²-14q+115` for every six-subset of a nonsingular conic. The Mathieu theorem is the
  exceptional q=11 extremal classification inside a family-level identity. Promoted to C174.
- Correcting “deep holes are a conic” may reveal a stronger code-level symmetry statement rather
  than merely weakening the title: scalars move along each of the twelve syndrome rays, `A₅` moves
  between the rays, and code translations move inside a coset. If the exact monomial-group audit
  confirms the expected action, all 159720 received-word deep holes form one natural orbit.
  Promoted to C172.
- The automorphism audit overturned the manuscript's most natural-looking group identification.
  For the displayed normalization the pure coordinate-permutation group is trivial, while the
  projective/support group is the exotic `A₅` and the full monomial group has order 600 with scalar
  kernel of order ten. This is not merely a terminology correction: it makes the actual coding
  symmetry richer (`C10 x A5`) while showing that the outside exotic-`S5` coset used in the old
  chirality proof consists of non-automorphisms. Promoted to C163/C164/C172.
- The first checker replay exposed a second-order terminology failure: `U(A)` is always the
  extension/weight-three syndrome locus, but it is the projective deep-hole syndrome locus only
  when nonempty and hence when the covering radius is three. For the complete q=9 six-arc and the
  complete ten-arc foil, `U(A)=∅` while deep holes still exist at distance two. The old manuscript
  and checker verdicts “no deep holes” were therefore false. Corrected under C163.
- The projective 1/2/3 secant dictionary is itself plane-specific. In higher redundancy the coset
  weight is the least number of parity-check columns spanning the syndrome direction, and an MDS
  extension must avoid hyperplanes spanned by `r-1` columns, not merely secants. The `[6,3]`
  self-dimension coincidence had hidden both distinctions. Corrected under C163.
- “Concyclic arc” and “arc whose extension locus lies on a conic” are independent properties in the
  same proof: 252 normalized representatives have their six vertices on conics, while only six
  Clebsch-class representatives have `U(A)` on a conic. A checker variable named `concyclic`
  silently collapsed them. Renamed and its output contract corrected under C163.
- The Petersen graph on the ten complementary support pairs is not defined by “some representatives
  intersect in two” (that gives `K10`). It appears only after consistently choosing the member from
  one of the two `A5` triple orbits; the other global choice gives the same graph. This makes the
  Petersen structure compatible with, but unable to orient, the unbased chirality torsor.
- The exact normalizer checker identifies the exotic `S5` through its faithful action on the five
  Klein-four subgroups of `A5`. This produces a canonical abstract five-set before Dye's five
  self-polar triangles enter. If each triangle has the corresponding `V4` stabilizer, C173's desired
  map is no longer a blind search: triangles should match the five `V4`s, and complementary support
  pairs should match their two-subsets.
- The five self-polar triangles likely do not partition the ten support-pair objects; C124 already
  rules out an invariant five-pair block system. The more natural relationship is that the ten
  complementary support pairs are the two-subsets of the five triangles, explaining the Petersen
  action. Promoted to C173 for an explicit equivariance test.

### Related questions opened by this pass

- **Answer in this paper:** Is q=11 unique without assuming `A₅`? C170 is designed to close this,
  since the counting lemma reduces it to four tiny residual sweeps.
- **Answer in this paper:** What is the nearest non-Clebsch class to *some* conic, rather than to a
  fixed coordinate conic? C171's PGL-invariant `δ` is the correct formulation.
- **Answer in this paper:** Once the conic is correctly identified as a projective syndrome locus,
  what structure remains on the actual 159720 received words? C172 tests the expected single-orbit
  answer.
- **Answer in this paper:** Which symmetry group belongs to the fixed matrix, to the monomial code,
  and to the six projective column rays? C163 now has an exact tracked answer; C172 should expose the
  resulting syndrome- and received-word-orbit structure without reverting to “permutation group”.
- **Answer in this paper:** Is the chirality a genuinely oriented binary invariant or only an
  unordered two-class decomposition? The group audit points to the latter unless C164/C173 finds a
  geometric orientation independent of the displayed coordinates.
- **Answer in this paper:** Can the paper use one locus notation uniformly when the covering radius
  changes? Yes: reserve `U(A)` for extension/weight-three directions, define
  `D_proj(C)` by the actual covering radius, and identify them only under `U(A)≠∅`.
- **Follow-on:** For the complete q=9 and q=11 ten-arc foils, what geometry do the actual
  distance-two deep-hole directions carry? This is a legitimate comparison question, but it is not
  needed for the Clebsch rigidity spine.
- **Answer in this paper:** What is the dimension-independent form of the arc--coset dictionary?
  State it once as minimum spanning number plus avoidance of `(r-1)`-column hyperplanes, then
  specialize to secants only at redundancy three. C163 now does this.
- **Answer in this paper:** Does the Petersen graph orient the two chirality classes? No: simultaneous
  complementation preserves its adjacency, so the graph descends to complementary pairs but cannot
  choose `O+` over `O-`. Any orientation would need the extra geometry sought by C173.
- **Answer in this paper if explicit, otherwise follow-on:** Are Dye's five triangles the geometric
  realization of the five `V4` subgroups used by the normalizer checker? C173 can test stabilizers
  directly; a positive answer would explain the Petersen ten-set without manufacturing a new
  orientation.
- **Answer in this paper if explicit, otherwise delete:** Do Dye's five triangles geometrically
  explain the Petersen/chirality ten-set? C173 must distinguish an explicit geometric bijection from
  a merely abstract isomorphism of `A₅`-sets.
- **Follow-on:** For which prime powers does a conic admit a six-set with no accidental concurrent
  perfect matching? C175 begins with the nonmonotone q=11/q=13 surprise.
- **Follow-on:** Can the global conic-distance `δ` be bounded or classified uniformly in q once the
  q=11 spectrum is known? Do not put this family question in the present paper without a mechanism.
- **Do not pursue yet:** Is there a higher-dimensional named-variety deep-hole locus? The natural
  dual-variety candidate is already refuted and no replacement construction is visible.

## 2026-07-14 — unconditional small-field closure

- The elementary bound plus an exact nine-field sweep proves more than the old icosahedral
  rationality argument: `U(A)=C(F_q)` for a nonsingular conic forces `q=11` with no automorphism
  hypothesis. The old q=9 subgroup-conjugacy gap disappears rather than needing repair. Promoted
  and closed under C166/C170.
- The smallest fields are more rigid than the original narrative suggested. There are no
  frame-normalized six-arcs at q=2 or q=3; the unique normalized q=4 arc and all three normalized
  q=5 arcs are complete, with `U=empty`. The first nonempty extension loci in this census occur at
  q=7, but have only two points.
- The six q=11 conic matches are six frame-normalized representatives, not six projective classes.
  The q=11 rigidity census collapses all six into the single Clebsch orbit. This is a useful warning
  against reading normalization multiplicity as classification multiplicity.
- An adversarial audit found a test-coverage surprise: the characteristic-two nonsingularity
  routine was mathematically correct but unreachable from the original census because no q=4 or
  q=8 uncovered locus had size `q+1`. Explicit standard-conic, line-pair, and double-line sanity
  cases now exercise the branch at q=2,4,8.

### Related questions opened by the unconditional theorem

- **Answer in this paper:** Is the q=11 conclusion conditional on icosahedral symmetry? No; state
  the unconditional theorem and disclose the finite census. This is now landed under C170.
- **Answer in this paper:** Are the six q=11 matches six new configurations? No; say explicitly
  that they are normalized representatives in one PGL orbit.
- **Follow-on:** Is there a conceptual, classification-free reason that the small-field residue
  singles out q=11, perhaps through an identity constraining the secant overlap multiplicities?
  The current proof is exact and fast but computational after the elementary bound.
- **Follow-on:** Can the complete small-q extension-locus spectra be classified geometrically, in
  particular the two-point q=7 and four-point q=8 loci? They are reader-visible byproducts, not
  needed for the Clebsch spine.

## 2026-07-14 — coding-level orbit structure

- Translating projective rigidity back to codes is exact and costs no new census: projective
  equivalence of parity-check rays is monomial equivalence of the codes. Thus the Clebsch code is
  unique up to monomial equivalence among `[6,3,4]_11` codes with covering radius three and a
  conic projective deep-hole syndrome locus. Promoted and closed under C172.
- The `1200+1200` chirality split is not the orbit decomposition under `MAut(C)`. The 2400 leaders
  form four free orbits of 600, with two orbits in each chirality. Over one syndrome, its order-five
  stabilizer has four leader orbits of five, again two per chirality. The manuscript must continue
  to call chirality an invariant bipartition, not “the two orbits.”
- Code translations change representatives inside a fixed syndrome coset and are therefore the
  missing symmetry at the received-word level. Together with `MAut(C)` they make all 159720 deep
  holes one orbit under a group of order 798600; a word stabilizer is cyclic of order five.

### Related questions opened by the orbit computation

- **Answer in this paper:** Is projective uniqueness also uniqueness of the code? Yes, up to
  monomial equivalence; C172 now states the short parity-check-column proof.
- **Answer in this paper:** Are the 120 deep-hole cosets or the 159720 received deep holes split by
  chirality? No. The cosets are one monomial orbit and the received words one affine-isometry orbit;
  chirality belongs to the minimum-weight leader/support structure.
- **Answer in this paper:** Are the two chirality classes themselves monomial orbits? No. Each is
  the union of two regular 600-orbits; the exact checker now guards the distinction.
- **Follow-on:** Can the cyclic order-five stabilizer of an individual deep hole be identified
  canonically with one of the six five-fold-axis subgroups in the Clebsch geometry? The order and
  abstract type are automatic; a coordinate-free identification may illuminate the code/icosahedron
  bridge but is not needed for this paper.

## 2026-07-14 — computation-source hardening

- The second `252` now has its own fail-closed certificate. Exactly 252 frame-normalized six-arcs
  have their vertices on a conic, with extension-locus histogram
  `{18:30,19:60,20:90,22:72}`. This has no set-theoretic relation to the 252 one-point neighbors in
  C165, whose histogram includes 24 and uses a fixed-conic discrepancy instead of `|U|`.
- “Tracked file exists” was too weak a reproducibility gate: five legacy scripts printed the right
  values without asserting them, and four had replayed working-tree changes absent from the index.
  All named scripts are now fail-closed and their exact current sources are Git-indexed.

### Related questions opened by the source audit

- **Answer in this paper:** Are the two occurrences of 252 the same orbit or construction? No. Keep
  the normalized-concyclic census and local replacement graph explicitly separate; their exact
  histograms now make accidental conflation mechanically visible.
- **Answer in this paper:** Which formal artifact certifies the base q=11 coding facts? Name the
  tracked root `lean/RelativeConicArcs/Q11Coding.lean`, not only a vague companion development.
- **Do not pursue yet:** Can every decorative classical-invariant claim be turned into a checker?
  C167 should first delete claims that do not support the paper's spine; C128 certifies only the
  reduced syzygy material that survives that cut.

## 2026-07-14 — global nearest-conic geometry

- Minimizing over all 160930 nonsingular conics produces a genuine projective invariant. On the 15
  PGL classes its exact histogram is `{0:1,12:2,13:1,14:3,15:1,16:4,17:2,18:1}`. The Clebsch
  class is the unique zero, so the sharp non-Clebsch gap is 12. Promoted and closed under C171.
- The two classes at global distance 12 reach it by different mechanisms. C01 has `|U|=20` and a
  unique nearest conic meeting `U` in ten points; C11 has `|U|=16` and nine nearest conics, each
  meeting `U` in eight points. “The nearest competitor” is therefore not a single geometric type.
- Nearest-conic multiplicity varies sharply even at similar `|U|`: from one for C01/C15 to sixty
  for C04. This multiplicity is a new class invariant exposed for free by the exhaustive search.
- The local 252-neighbor histogram resolves into eight `A5` orbits. Two use replacement points on
  the conic: the size-60 orbit uses secant deleted--replacement lines, whereas the size-12 orbit is
  polar/tangent. The other six are size-30 off-conic orbits, and every deleted--replacement line
  contains exactly one other base vertex. The checker freezes these incidence fingerprints.
- Global `delta` and local fixed-conic `d_C` answer different questions. The sharp global
  non-Clebsch bound is 12; the local neighbor bound remains 18. Neither number implies the other.

### Related questions opened by the global census

- **Answer in this paper:** Is there a true projectively invariant replacement for the false global
  nearest-embedded-arc gloss? Yes: nearest-conic discrepancy, with unique zero and sharp gap 12.
- **Answer in this paper:** Why does the local histogram have its particular multiplicities? The
  eight `A5` move orbits recover it exactly; the manuscript now states the orbit sizes.
- **Follow-on:** Can the two distance-12 classes C01 and C11 be characterized synthetically from
  their unique-versus-nine nearest conics, rather than by canonical coordinates?
- **Follow-on:** Does nearest-conic multiplicity encode a known cubic-surface or arc invariant, or
  does it refine the classical 15-class table genuinely? The values `1..60` suggest more structure
  than the distance spectrum alone.
- **Answer in this paper if concise, otherwise follow-on:** Do the secant/tangent/polar fingerprints
  give conceptual names to all eight local move orbits? Two conic-replacement orbits already have
  clean descriptions; the six off-conic rows may need a second invariant to avoid coordinate labels.

## 2026-07-14 — Klein provenance and the single-spine edit

- The old Klein computation was not merely unstaged; its executable source existed only at a
  session scratchpad path. The C125 note preserved a transcript while saying the script was
  reproduced. This is a useful stronger failure mode for C168: a detailed prose transcript is not a
  reproducible artifact.
- The reduced syzygy is correct, but proving it exposed a sharp trust boundary. It certifies the
  three coefficient reductions and polynomial identity, not the reduced icosahedral group,
  conjugator, diagonal pairing, or pole correspondence that surrounded it in the manuscript.
- The robust Lean proof is more informative than a final coefficient comparison: it first proves
  the exact integer syzygy, maps coefficients through `Z → ZMod 11`, and then proves equality with
  the displayed canonical reductions. This guards both the classical coefficient transcription
  used by the paper and the modular arithmetic.
- A small formalization surprise: `reduce_mod_char` did not reduce numerals at the inherited
  `Polynomial (ZMod 11)` characteristic in this toolchain. Mapping the integer identity and proving
  the scalar reductions explicitly avoided relying on tactic pattern matching and made the proof's
  trust boundary clearer.
- The standalone Klein and Further remarks sections were removable without touching any theorem or
  proof. Their own opening admitted they were unused. Removing them cut roughly 180 manuscript
  lines and three bibliography entries while preserving the q=19 same-construction foil, which is
  the comparison that actually tests the headline mechanism.
- The Mathieu paragraph's conclusion was negative (“unrelated to its blocks”), and the ten-arc
  paragraph inferred “generic” behavior from one orbit. Both were scope liabilities, not supporting
  evidence. The dual-code and Schreier facts remain valid tracked byproducts but belong in a data
  note or companion paper rather than this rigidity argument.

### Related questions opened by the provenance and scope pass

- **Do not add to this paper:** Can the C125 group/conjugator/diagonal computation be reconstructed as
  a tracked checker? Yes, probably cheaply, but the resulting claim is historical ancestry rather
  than support for rigidity. Restore it only in a follow-on devoted to the Klein reduction.
- **Follow-on:** Do the reduced face and edge forms have projective stabilizer exactly `A₅` over
  `F₁₁`, even though the reduced vertex divisor has the full `PGL₂(11)` symmetry? A positive exact
  answer would isolate which invariant first remembers the icosahedral subgroup.
- **Follow-on:** Can one classify the good primes at which a Platonic vertex form fills all of
  `PG(1,p)` and determine when the accompanying higher invariants retain the original group? This is
  the conceptual family question the deleted multi-prime paragraph was gesturing at but did not
  answer.
- **Follow-on:** Is there a concise homogeneous Lean formulation of the degree-60 binary identity?
  It would close a minor formal trust boundary, but it would not improve the main paper's theorem.
- **Answer in this paper only after the gem result stabilizes:** Can the q=11 extension-count
  spectrum be summarized by `t(H)+|U(H)|=82` without importing the separate Mathieu
  characterization? C167 should add exactly that seam once C155/C174 owns a citable proof.
- **Follow-on/data note:** Isoduality, the Schreier icosahedron, and the complete ten-arc orbit are
  three correct views of the same symmetry. Is there a short “Clebsch code atlas” that presents
  them as computed structure without asking them to carry a rigidity paper?

## 2026-07-14 — the gem seam is a general six-arc identity

- The queued conic formula `t(H)+|U(H)|=q²-14q+115` does not use a conic at all. It holds for every
  six-arc in every finite projective plane. The proof is just the first two classical secant-index
  moments plus the fact that an off-arc point lies on at most three chords. This is a genuine free
  upgrade and simultaneously a novelty demotion: the identity is stronger, cleaner, and more
  classical than expected.
- The exact correction term is the accidental triple-concurrence count `c(H)`:
  `t=60+c` and `|U|=q²-14q+55-c`. At q=11 the two quantities sum to 82, so the four on-conic
  extension values `{18,19,20,22}` are simply the reverse of `t={64,63,62,60}`.
- The gap at `t=61` is not a general combinatorial prohibition. At q=13, exactly 2184 of the 3003
  conic six-subsets have `(t,|U|)=(61,41)`. The missing 61 at q=11 therefore really comes from the
  four `PGL₂(11)` stabilizer types, not from the index equations.
- Two small-field boundary rows are unexpectedly uniform: the unique q=5 subset has `(70,0)`, and
  all 28 q=7 subsets have `(64,2)`. They are good controls for any conceptual orbit explanation.
- Manifest replay found that a tracked C147 proof script printed “HOLDS/FAILS” but never asserted
  the result, so exit zero did not certify its headline. Its arbitrary orbit representative also
  sometimes printed `t=None` because a tuple key depended on label order. Both scripts are now
  fail-closed on the full spectrum and use order-independent keys. “Tracked” and “replayed” remain
  insufficient unless the expected result is asserted.

### Related questions opened by the six-arc identity

- **Answer in this paper:** Can the on-conic `|U|` spectrum be explained without importing a second
  Mathieu spine? Yes. State only `t+|U|=82`, cite the separate note, and say explicitly that the
  design characterization is not used. C167 now does exactly this.
- **Follow-on:** For every `k≤7`, off-arc secant multiplicity is at most three, so the same truncated
  inclusion--exclusion gives a closed formula. Is there a useful uniform `k`-arc statement, or is
  `k=6` the sole value where an extremal row meets a named design?
- **Follow-on:** For `k≥8`, can higher secant-index moments organize the full inclusion--exclusion
  correction? This may give a principled language for the q=23 octad failure without suggesting a
  nonexistent Mathieu tower.
- **Follow-on:** Why are the q=7 conic six-subsets all in one concurrence/extension row, while q=13
  immediately realizes four rows including defect one? A `PGL₂(q)` orbit analysis at these two
  controls may isolate what is special about q=11's `0,2,3,4` defect spectrum.
- **Reader question worth answering in C155:** Which part is genuinely new once the orbit table and
  secant equations are classical? The answer must be the bridge from concurrent matchings to
  fixed-point-free stabilizing involutions, and from that bridge to the Mathieu design—not the raw
  identity or orbit sizes.

## 2026-07-14 — the five triangles really do explain Petersen

- The feared five-versus-ten mismatch has a canonical resolution. The five self-polar triangles
  are the five perfect matchings in the unique `A5`-invariant synthematic total. An unordered pair
  of matchings is an alternating six-cycle, and its two colour classes are one complementary pair
  of three-supports. Thus ten objects arise as `C(5,2)`, not as a nonexistent five-pair partition.
- The Petersen adjacency is exactly disjointness of triangle pairs, so the graph is visibly
  `KG(5,2)`. Pairs sharing a triangle give its six-regular complement. This supplies the conceptual
  statement that the earlier exhaustive orbit certificate was missing.
- The coordinate identification is not merely abstract: the invariant total is unique, and exact
  polarity arithmetic verifies that all five matching-triangles for the displayed columns are
  self-polar for `XZ=Y²`.
- The full normalizer `S5` acts on the five triangles and on all ten pairs. Its odd coset still
  exchanges the two chirality classes, so the five-object explanation sharpens the geometry without
  manufacturing a preferred sign.

### Related questions opened by the triangle-pair model

- **Answered in this paper:** Do the five classical triangles index a natural code object? Yes:
  their two-subsets index the complementary weight-three support pairs and explain Petersen.
- **Follow-on:** Is choosing one chirality class equivalent to a coherent orientation of all ten
  alternating cycles, and can the obstruction to extending that choice from `A5` to the normalizer
  be expressed as a concrete sign cocycle rather than only an orbit swap?
- **Follow-on:** Do the ten triangle pairs coincide geometrically with Dye's ten Brianchon points,
  giving a direct triangle-pair → support-pair → Brianchon-point dictionary? The shared cardinality
  and `A5` action make this plausible, but the present certificate does not identify the incidence
  map.
- **Follow-on:** Does the five-triangle action organize the four size-five leader orbits inside a
  fixed deep-hole coset, or are those `C5` orbits dependent on the chosen syndrome in a way the
  synthematic total cannot see?
- **Reader question worth one sentence:** Why is the total canonical? Among the six synthematic
  totals on the coordinates, exactly one is stabilized by the exotic `A5`; its stabilizer is the
  full `S5` normalizer.

## 2026-07-14 — exterior-set ancestry changes the novelty boundary, not the theorem

- The closest classical object is 35 years earlier than the draft acknowledged. Edge's 1956
  `q=11` Clebsch hexagon already has the six external vertices, fifteen external joins, order-60
  stabilizer, five synthematic triangles, and two systems of eleven hexagons. Dye remains the
  general-field synthetic source, not the finite configuration's first source.
- The vocabulary distinction is mathematically clarifying: a complete exterior set constrains the
  joins to avoid the conic, while the deep-hole statement says those same joins cover every point
  outside the arc and conic. The latter is stronger and is exactly the part not found in the
  accessible classical sources.
- There is a prior coding connection, but to LDPC stopping sets for sets without tangents. It does
  not anticipate the MDS syndrome/deep-hole interpretation. Saying this directly is stronger than
  implying no coding literature exists.
- Edge's two systems of eleven hexagons are genuinely exchanged by the non-PSL operations, but they
  are not the paper's two support-chirality orbits. The shared two-class motif is worth citing only
  with that object-level distinction explicit.

### Related questions opened by the exterior-set rebase

- **Submission gate:** Do either of the two BSW originals state that the fifteen joins miss exactly
  the rational conic, or an equivalent complement/coverage formula? C153 must answer this from the
  originals; the current priority claim is deliberately conditional.
- **Answer in this paper:** What is new beyond the classical exterior set? The all-six-arc rigidity
  characterization, global/local quantitative gaps, chirality/code-orbit structure, and
  unconditional isolation of `q=11` remain even if the single-hexagon covering identity collides.
- **Follow-on:** Is there an internal-point analogue of a no-three-collinear exterior set whose
  joins avoid a conic? The literature sweep found only much weaker all-internal sets without
  tangents; the exact arc analogue appears untreated.
- **Follow-on:** Can Edge's two systems of eleven hexagons be seen directly in the 15-class
  nearest-conic census or in the monomial-code equivalence classes, without conflating them with
  chirality?
- **Reader question worth answering after C153:** Does the BSW complete-exterior-set conjecture
  interact with the stronger covering property, or is `q=11` the only known point where an
  exterior-set extremum also saturates every off-conic point?

## 2026-07-15 — the strongest remaining route from A− to A/A+

- C174 turns the q=11 rigidity condition into a classical Brianchon-extremality question. For any
  six-arc in `PG(2,11)`, write `c` for the number of accidental concurrent perfect matchings, or
  equivalently off-arc Brianchon points. The general identity gives

  ```text
  |U(A)| = 22 - c.
  ```

  Dye's accessible self-recap says a hexagon has at most ten Brianchon points and that equality
  characterizes the Clebsch hexagon up to projectivity. If the primary theorem has exactly that
  scope in characteristic 11, then `c≤10` gives `|U(A)|≥12`; containment of `U(A)` in a nonsingular
  conic gives the reverse bound `|U(A)|≤12`; hence `c=10`, and Dye's equality case identifies the
  Clebsch class. This would replace the main nonsingular-conic census proof by three conceptual
  lines.
- Two honest gaps remain in that route. The primary Dye theorem must be read and its hypotheses
  checked, and the manuscript's stronger allowance of a degenerate containing conic needs a
  structural line-pair exclusion. The current computation proves the degenerate exclusion, but an
  A/A+ upgrade requires a short lemma rather than silently retaining that half of the census.
- The same identity suggests a conceptual all-field isolation. If the full uncovered locus is a
  nonsingular conic of size `q+1`, then

  ```text
  c = q² - 15q + 54 = (q-6)(q-9).
  ```

  Combining this with a field-uniform Brianchon bound collapses the possible orders to a handful of
  small fields. Structural exclusions at `q=4,5,9` could then replace C170's nine-field census and
  make “why 11” a theorem of geometry rather than enumeration. Characteristic two and the exact
  range of Dye's theorem must be handled explicitly.
- C153 is potentially constructive, not merely defensive. If BSW's characterization of complete
  exterior sets identifies the q=11 equality object, it may supply an independent structural bridge
  from “all joins avoid the conic” to the Edge/Clebsch orbit. Even a priority collision could
  therefore improve the proof while narrowing the novelty claim.
- The next-best moderate upgrade is to characterize the two sharp `δ=12` classes and the eight
  local move orbits synthetically. The exact gap is already strong; names or incidence criteria for
  its minimizers would turn a table into geometry without changing the paper's spine.
- The cheapest conceptual upgrade is the missing ten-object dictionary: test whether the ten
  unordered pairs of self-polar triangles map naturally to the ten Brianchon points, and then to
  the ten support-pair/Petersen vertices. A positive map would unify C173's code chirality with the
  classical hexagon rather than merely matching their `A5`-sets.
- C175 and the uniform `k≤7` moment formula are attractive family questions, but they strengthen the
  gem/hexad program or a follow-on. Pulling them into the Clebsch paper without a concise theorem
  would recreate the multi-spine problem C167 removed.

### Grade threshold

- **A is realistically reachable** by closing the source gates, replacing the nonsingular rigidity
  census with the Brianchon equality proof, proving the degenerate line-pair exclusion, and giving
  at least one synthetic explanation of the sharp gap or Brianchon/Petersen correspondence.
- **A+ requires a qualitative theorem, not more census rows:** either a classification-free proof
  of both rigidity and all-field q=11 isolation, or a genuinely uniform family theorem in which the
  Clebsch code is the exceptional equality case. Extra exact tables, another foil, or restored Klein
  material will not plausibly supply that jump.

### Questions to answer next

- Does Dye 1991 prove `c≤10` for every relevant field and classify `c=10`, or does the accessible
  recap suppress characteristic or nondegeneracy hypotheses?
- Can `U(A)⊂L₁∪L₂` be ruled out from secant-index equations and line intersections alone?
- Can the small candidate fields forced by `c=(q-6)(q-9)` be excluded without a frame census?
- Does BSW's original characterization provide the missing exterior-set classification at q=11?
- Is the sharp nearest-conic gap `δ=12` controlled by a Brianchon defect such as `10-c`, together
  with one additional incidence invariant?
- Are Dye's ten Brianchon points canonically the ten two-subsets of the five self-polar triangles,
  and does that map agree with C173's ten complementary support pairs?

## 2026-07-15 — Pascal twins and generalized-hexagon reguli

- The missing ten-object dictionary is exact, not merely an `A5`-set cardinality match. For two
  self-polar triangles in the invariant synthematic total, their union is an alternating Hamiltonian
  six-cycle. The cycle's bipartition is C173's complementary support pair, while its antipodal
  perfect matching gives three Clebsch chords concurrent at one Brianchon point. The ten triangle
  pairs give all ten non-total matchings and ten distinct Brianchon points. Promoted to C176; the
  checker must still freeze concurrence, the `10×3+15×1` cross-intersection multiplicities, and
  geometric equivariance before the manuscript uses it.
- Halbeisen--Hungerbühler's 2024 Pascal-twin class `e1` is the 60-element `S6`-set of undirected
  Hamiltonian cycles, with stabilizer `D12`. On the Clebsch `A5` it splits `10+20+30`; the size-ten
  orbit is exactly the cycles formed by pairs of the five self-polar triangles. This is a useful
  modern home for the cycle construction, not a collision with the paper's exterior-arc, coding,
  or uncovered-locus results. The computed degeneration signatures of all three orbits remain
  follow-on evidence unless separately certified in a tracked checker.
- De Wispelaere's generalized hexagons are not six-point plane hexagons and do not collide with the
  Clebsch paper. The surprise is instead at q=11: every point regulus is a 12-point conic, so it
  locally carries the two Mathieu hexad systems. The `B2` blocks of her `2-(1332,12,5)` design come
  from point reguli; if the 264 local hexads are independent of the three regulus representatives
  of a repeated block, they glue to a simple `2-(1332,6,240)` design. A `PSU3(11)`-equivariant
  choice of one system would give `2-(1332,6,120)`. Promoted to the gem-mining follow-on C177.
- Wu's 2013 paper is a genuine fixed-conic internal-point neighbour, but not a code-level collision.
  Her blocks are the length-`q+1` orbits of an internal-point stabilizer in `PSL2(q)`; each is a
  conic consisting entirely of internal points, and every passant line meets it in zero or two
  points. At q=11 this gives 12-point conics among the 55 internal points and a binary incidence
  code of length 55 and dimension 31, not the `[6,3,4]_11` MDS code. Dye is cited only for
  transitivity of `PSL2(q)` on the four internal/external point/line classes. The cheap unresolved
  test is whether one of these structured internal conics contains a six-set whose fifteen joins
  are all passant. Promoted to C178.
- Madison--Wu 2012 exposes a related-work omission in the Clebsch manuscript. It proves that the
  binary nullspace of the passant-line versus internal-point incidence matrix has length
  `q(q-1)/2` and dimension `(q-1)^2/4`, hence `[55,25]` at q=11, and describes it as a
  `PSL2(q)`-module generated geometrically by internal-neighbour relations. Wu's 2013 twelve-conic
  block rows lie inside that LDPC code, while the nullspace of the conic-versus-internal incidence
  matrix is `[55,31]` at q=11. This does not touch the `[6,3,4]_11` MDS/deep-hole result, but it is a
  more direct fixed-conic coding lineage than the manuscript's current stopping-set sentence admits.
  Promoted to the bounded literature rebase C179.

### Related questions opened by these sources

- **Answer in this paper:** Does the triangle-pair map simultaneously recover the Brianchon point,
  complementary support pair, and Petersen vertex? C176 is the exact certificate-and-prose task.
- **Answer in this paper only with careful attribution:** Is the non-total-matching description of
  the ten Brianchon points already explicit in Dye or Edge? Treat it as classical-compatible until
  the primary texts settle wording; the code-support compatibility remains the new contribution.
- **Follow-on:** What geometric invariant explains the `10+20+30` degeneration of the Pascal-twin
  `e1` orbit under the Clebsch `A5`, and do the other three Pascal-twin classes carry named
  Clebsch/cubic-surface structures?
- **Follow-on:** Do the local Mathieu systems on `D_Hex(11)` glue without orientation, and does
  `PSU3(11)` preserve or exchange their two-system torsor? C177 owns the representative-independence
  and group-action checks.
- **Follow-on:** What is the clique spectrum of the passant-join graph induced on Wu's internal
  conics, beginning at q=11? A six-clique would be a structured all-internal exterior-set analogue;
  nonexistence would quantify exactly why Wu's `0/2` line-intersection condition is weaker. C178
  owns the first cell.
- **Answer in this paper:** What prior coding theory already uses the same internal/external conic
  partition? C179 should name the binary LDPC/incidence codes and state the object-level difference
  before preserving the narrower MDS covering/deep-hole novelty claim.
- **Do not add to this paper:** De Wispelaere's two-weight codes and generalized-hexagon chromatic,
  spread, and ovoid conjectures are genuine but use different geometries and do not strengthen the
  Clebsch rigidity spine.

## 2026-07-15 — dictionary and Wu-cell closure

- C176 is exact and landed. The ten antipodal matchings are precisely the ten perfect matchings
  outside the invariant synthematic total. Their chord intersections are exactly ten points of
  multiplicity three and fifteen points of multiplicity one; the triangle-pair, Brianchon-point,
  complementary-support, and Petersen labellings commute in all `600` geometric `A5` cases. This
  is now a proposition in the Clebsch manuscript, with Edge credited for the classical
  concurrences and the code-support compatibility presented as the new dictionary.
- C178 closes the first Wu cell negatively but nontrivially. There are exactly 110 distinct
  length-12 internal orbit conics over `F_11`, split into two `PSL2(11)`-orbits of 55. Their
  passant-join graphs are 12-vertex 6-regular dihedral Cayley graphs with clique numbers 4 and 3.
  Thus even the strongest structured `0/2`-intersection family in this source contains no
  all-passant six-set.
- **Follow-on question:** identify those two Cayley graphs synthetically and prove `omega=4,3`
  without enumeration. This is a cleaner explanatory target than extending the raw `q=11` census.
- C179 closes the reader-facing literature omission. The fixed-conic binary incidence codes and
  orbit-conic codes now appear in the manuscript with their exact `[55,25]_2` and `[55,31]_2`
  specializations, making the object-level boundary around the `[6,3,4]_11` MDS result explicit.

## 2026-07-15 — recovered Klein/Clebsch open-problem scout

The synchronized `asg` record recovered the completed
`/root/klein_clebsch_open_local` sub-agent report. Its important distinction is between genuine
published open problems and questions newly posed by this project.

- **Strongest published object-specific problem:** the BSW complete-exterior-set conjecture. For
  `q ≡ 3 (mod 4)`, the conjectural exceptional non-collinear exterior sets of size `(q+1)/2`
  occur only at `q=7,11`; the `q=11` object is the Clebsch hexagon. This is the natural surrounding
  open problem, but the present paper does not solve it. C153 still owns the primary-source gate.
- **Published but less specific:** the minimum sets-without-tangents problem, and the classical
  Segre/Thas complete-arc extension problems. They are useful context, not claims that the paper
  closes.
- **Best current-paper question:** replace the nonsingular part of the rigidity census by Dye's
  Brianchon extremality `c ≤ 10`, equality only for Clebsch, combined with
  `|U(A)|=22-c`; separately prove that `U(A)` cannot lie in a degenerate conic. This remains the
  best route from a strong A-minus paper to a conceptual A paper.
- **Cleanest A-plus lever:** derive `c=(q-6)(q-9)` from a conic-filling locus and combine a uniform
  Brianchon bound with geometric small-field exclusions, replacing the nine-field census by a
  classification-free explanation of `q=11`.
- **Klein follow-on:** modulo 11 the vertex form reduces to `x^11-x` and acquires full
  `PGL2(11)` symmetry. Compute the projective stabilizers of the reduced face and edge forms: do
  they first recover exactly `A5`? More generally, classify primes where a Platonic vertex divisor
  fills `PG(1,p)` while higher invariants retain the original group. This is a project-generated
  question, not a known published open problem, and does not belong back in the current paper.
- **Clebsch-cubic / `E6` follow-on:** only after the now-landed Brianchon--support dictionary, test
  whether the ten code-support/Brianchon objects extend to Eckardt points or detect the 27 lines
  and a `W(E6)/S5` quotient. The direct 27-point cap template is already dead, so the credible route
  is incidence detection rather than another arc construction.
- The scout's proposed Brianchon--Petersen question is no longer open: C176 has answered it exactly.
  Its internal-point analogue has also advanced: C178 rules out Wu's two structured `q=11`
  orbit-conic families, but not arbitrary all-internal six-arcs.

### First progress on the classification-free small fields

- The `q=4` and `q=5` candidates in `c=(q-6)(q-9)` require no census. A six-arc at `q=4` is a
  hyperoval; its 15 secants cover all 15 off-arc points exactly three times. A six-arc at `q=5` is
  the full conic, whose secants cover every off-conic point. In both cases `U` is empty, not a
  conic.
- The real residue is `q=9`. A hypothetical conic-filling six-arc would have `c=0` and would be six
  internal points relative to the uncovered conic, every pair joined by an external line. At each
  vertex those five joins exhaust the five external lines through the internal point. Explaining
  why this equality configuration cannot exist is now the entire small-field problem in C181.

### Conceptual degenerate-conic exclusion found

- For any six-arc in `PG(2,q)` over odd characteristic, every line contains at most `q-5`
  uncovered points, hence at most six when `q=11`. A
  line through an arc vertex reduces to `chi'(K5)=5`. For a line disjoint from the arc, five
  covered chord-intersection points would be a 1-factorization of `K6`; after sending the line to
  infinity, three triangular-prism factor classes force the incompatible parallelism equations
  `a(b-1)=-1` and `a(b-1)=1`.
- Hence a line pair contains at most 12 uncovered points. At `q=11`, Dye's `c<=10` and
  `|U|=22-c` force equality and `c=10`; Dye then gives the Clebsch class, whose nonsingular
  12-point uncovered conic cannot lie in a line pair. This removes the mathematical obstacle in
  C180 without enumeration. Only the exact field/descent hypotheses on Dye 1991 p.275 remain to
  be sourced before the proof enters the manuscript.

### The q=9 residue is an exact-distance Sylvester problem

- Relative to the hypothetical uncovered conic in `PG(2,9)`, the six arc vertices must be
  internal and every chord must be passant. The internal-point conjugacy graph under conic
  polarity is the 36-vertex Sylvester graph; passant joins are its exact-distance-two relation.
  Thus the forbidden arc would be a six-clique in the exact square.
- Abiad--Jabal Ameli--Reijnders (2025), Table 1, gives the published exact value
  `eq_2(Sylvester)=5`. This is exactly the missing numerical obstruction, not merely a spectral
  upper bound of six. C181 now gives the finite-geometry identification, cites the uniqueness of
  the displayed intersection array, and ships a from-scratch exact checker; the manuscript uses
  this conceptual proof and retains the nine-field census only as verification.
- **Interesting equality question:** classify the maximum five-sets at pairwise distance two in
  the Sylvester graph. The five internal points on a passant line supply one class; if every
  maximum set is of this form, the q=9 obstruction has a sharper geometric stability statement
  suitable for a follow-on.
- **Quantifier issue resolved more cheaply:** Dye's sharp `c<=10` is unnecessary for field
  isolation. Each concurrence belongs to one of only 15 perfect matchings, hence universally
  `c<=15`; then `c=(q-6)(q-9)` rules out every `q>=12`, including all characteristic-two fields
  above `q=4`. Thus C181 is independent of C180 and the Sylvester identification really is the one
  remaining bridge; that bridge has now landed.

### Dye/BSW source-access forensics

- No prior `asg` session or current web route directly reached Dye 1991 p.275 or the five-page BSW
  1992 body. The earlier claims all resolve to proxy sources, not a forgotten local copy.
- Dye's own 1997 self-recap and signed zbMATH review form a very strong chain for `F_11`: at most
  ten Brianchon points, equality unique up to `PGL3(K)`, existence when `char(K)!=2` and `5` is a
  square. This makes C180 highly likely to land unchanged, but the exact page remains a real
  primary-source gate.
- The detailed review of BSW 1992 says nonlinear complete exterior sets occur at
  `q=7,11,19,23,27,31`; the sharper “only 7 and 11” claim is correct only after adding the
  noncollinear/arc qualifier. Van de Voorde's open restatement supplies that distinction.
- Neither the BSW abstract, detailed review, nor Van de Voorde's close restatement mentions the
  stronger conclusion that the joins cover every point off the conic. This is meaningful negative
  evidence (roughly 0.8--0.85 confidence), not enough to close C153 without the original body.
- BSW 1991 is instead the tangent-free-set lower-bound paper. Its correct bibliography is Giessen
  volume 201 (1991), 39--44; an older Blokhuis list's 210/1990 entry is erroneous.
- Best access actions: ILL for Dye 1991 pp.270--286 and BSW 1992 pp.143--147; institutional
  OUP/Wiley and Springer access; then author-copy requests to Newcastle Mathematics for Dye and to
  Aart Blokhuis (`a.blokhuis@tue.nl`) for BSW. There is no relevant “Bichara--Scherk” source here;
  that name was a conflation with other finite-geometry threads.

### Updated grade forecast and the A/A+ frontier

- C181 materially raises the paper: “why 11” is now explained by a universal defect identity and a
  named graph obstruction, with the census demoted to verification. Relative to the takeover
  baseline, the conceptual-depth component moves from `A-` toward `A`.
- If C180 lands after direct verification of Dye p.275, the main rigidity theorem also becomes an
  equality argument rather than a 1548-representative classification. With C153 and C131/C161
  clean, the predicted overall grade is **A, about 9.2/10**, with a plausible **A+** from a reviewer
  who values the Clebsch--Brianchon--Petersen--coding synthesis. This is stronger than the earlier
  A-minus forecast because both formerly computational headline theorems would then have
  conceptual spines.
- The best remaining A-to-A+ upgrade is therefore C180 itself. The next best is a synthetic
  classification of the maximum five-sets in the exact square of the Sylvester graph, showing they
  are precisely the internal points on passants; that would sharpen q=9 from nonexistence to an
  equality/stability statement, but is not needed in this paper.
- C153 and C131/C161 are not glamour upgrades; they are ceiling protection. A BSW covering
  collision lowers the likely result to `A-`, even if every proof is correct, while clean originals
  make `A/A+` defensible. No further decorative Klein, cubic-surface, or generalized-hexagon spine
  should be added to chase the grade.

### Lean coverage audit after the conceptual upgrades

- The existing Lean development certifies the base Q11 witness, `[6,3,4]_11`, covering radius
  three, all twelve conic deep-hole directions, the twenty leaders over a fixed direction,
  extension spectra, the chord one-factorization, and the residual icosahedral graph. It does not
  yet certify C174, C176, C180, or C181; the current q=9 Lean examples concern a different witness.
- The best cheap strict-kernel upgrades are the generic chord-defect spine and the finite C176
  Brianchon/Petersen ledger. The q=9 Sylvester obstruction is also practical because a kernel-checked
  `GF9` already exists, but the clique upper bound should use a reflected branch-and-bound
  certificate rather than naive powerset reduction.
- Full C180 formalization divides sharply. The new line-pair implication can be formalized with Dye's
  statements as explicit hypotheses, or Q11 rigidity can be certified by a generated 1548-class
  census. A strict conceptual proof including Dye's equality classification is a major new
  formal-geometry project, not a cheap paper closeout. C183 records the staged route and trust gate.
- **Incidental correction:** formalization exposed that the generic C180 line lemma yields
  `|U(A) cap ell| <= q-5`, not a field-independent bound of six. It is six at `q=11`, so the paper's
  intended application is unchanged; the report and this log now state the correct quantifier.

### Formalization frontier: Dye versus finite-field closure

- Searches of the pinned mathlib tree and the public Rocq `projective-geometry` archive found no
  Brianchon, Clebsch, conic, Pascal, or Dye development. The Rocq archive supplies incidence-plane,
  duality, Desargues, and matroid foundations only; it does not contain a hidden equality
  classification that can be imported. Web searches of Lean, Rocq/Coq, Isabelle/AFP, Mizar, and
  Agda likewise found general projective-geometry work but no discoverable formalization of Dye's
  ten-point theorem.
- There are therefore two genuinely different projects. The paper can reach strict finite-field
  closure over `F_11` by reflecting the normalized 1548-class census, while a formalization of
  Dye's general equality classification would require the primary proof plus substantial conic,
  projective-normalization, and group-action infrastructure. The first is a practical certificate;
  the second would be a publishable formal-geometry project in its own right.
- For this paper the honest high-EV boundary is an explicit imported Dye axiom, with every new
  finite and combinatorial bridge below it kernel-checked and every manuscript-facing theorem
  audited by `#print axioms`. This makes the sole classical trust seam visible instead of allowing
  it to diffuse through coordinate computations.
- **Certificate-design surprise:** the first q=9 no-`K_6` formalization compared all 1320 triangle
  pairs and was OOM-killed despite being mathematically tiny. A bounded-memory reformulation fixes
  one triangle and searches only its five-or-six common neighbours for a second triangle. This is
  more than an engineering patch: it exposes the actual local obstruction behind the clique bound
  and should yield a clearer semantic proof than the global all-pairs table once validated.
- **Follow-on question:** can the same local common-neighbour analysis classify every maximum
  five-clique, proving directly that the extremal sets are exactly the five internal points on a
  passant? If so, the strict certificate and the proposed Sylvester stability theorem share one
  proof object rather than two unrelated computations.

### Low-degree curve loci across all fifteen classes

- The proposed claim that Clebsch is the only class whose uncovered set is the full rational locus
  of an irreducible curve is **false**. The exact evaluation-rank audit nevertheless finds a sharper
  and more interesting low-degree distinction: every non-Clebsch class has injective cubic
  evaluation (rank ten), while the Clebsch class alone has a quadratic kernel of dimension one.
  Thus Clebsch is uniquely contained in any plane curve of degree at most three.
- Two unexpected companion loci appear. Class C02 (`|U|=18`, stabilizer order six) is exactly the
  `F_11`-rational point set of its unique vanishing quartic. Class C04 (`|U|=19`, stabilizer order
  three) is exactly the rational point set of a vanishing quintic selected from its
  three-dimensional kernel. Exhaustive tests against all 133 rational lines and all 177156
  rational quadrics find no divisor; for degrees four and five this proves `F_11`-irreducibility.
  Their many rational points then rule out a nontrivial Galois-conjugate geometric factorization,
  so both are absolutely irreducible.
- Exact degree-at-most-five enumeration finds only the Clebsch conic, C02 quartic, and C04 quintic
  as full rational loci. C12 first vanishes in degree six (kernel dimension six); among all 177156
  projective sextics in that kernel, exactly sixteen have rational zero set equal to its 22-point
  uncovered locus. Singular factors the first witness as irreducible over `F_11`. An
  `F_11`-irreducible but geometrically reducible sextic would be a Galois orbit of two cubics, three
  conics, or six lines, forcing every rational point into pairwise intersections of size at most
  nine, four, or one; 22 points rule out all three. Thus C12 is a fourth absolutely irreducible
  exact minimal locus. C184 now tracks both the 133-point equality checker and a deterministic
  Singular 4.4.1 factorization replay for its normalized witness.
- **Potential paper upgrade:** the verified low-degree uncovered-locus hierarchy is more valuable
  than the originally proposed conic-to-arbitrary-curve uniqueness, because it is true and reveals
  previously invisible companion geometry. C184 supplies the tracked checker, full fifteen-class
  rank table, normalized equations, exhaustive quartic/quintic factor tests, and absolute-
  irreducibility argument; only manuscript disposition remains.
- **New questions:** why do exact minimal loci occur in the degree pattern `2,4,5,6` for classes
  C15, C02, C04, and C12, with no cubic? Do the quartic, quintic, and sextic have recognizable
  automorphism groups or classical names, and do the arc stabilizers give their full rational
  automorphism groups? Are C12's sixteen exact sextics one structured orbit or pencil? These are
  plausible follow-on results even if manuscript scope admits only the uniquely-degree-at-most-three
  Clebsch statement.
- **Companion-curve geometry:** the tracked Jacobian replay shows that C02 is a smooth genus-three
  plane quartic and the displayed C12 witness is a smooth genus-ten plane sextic. C04 has one
  geometric singularity, rational at `(10:3:1)`; its local tangent cone is
  `X^2+4XY+5Y^2`, whose nonsquare discriminant makes it an ordinary nonsplit node, so its
  normalization has genus five. This turns the accidental-looking degree ladder into three concrete
  moduli questions: identify the genus-three quartic, the nodal genus-five normalization, and the
  orbit of smooth genus-ten sextics under the corresponding arc stabilizers.

### Candidate decoding and orbit upgrades awaiting attached replay

- A PDF-only independent computation proposes a complete syndrome-distance oracle: after computing
  `s=Hv^T`, distance three is exactly the nonzero conic equation
  `s_1*s_3-s_2^2=0`; distance one is membership in an arc direction; all remaining nonzero
  syndromes have distance two. At a deep hole every one of the twenty coordinate triples is a
  valid nonzero weight-three support, since every three columns are independent and a zero
  coefficient would contradict distance three. This looks like the cheapest substantial coding
  upgrade, but its attached 1330-syndrome checker has not yet been received or replayed.
- The proposed nearest-codeword multiplicity distribution is
  `{1:960, 2:150, 3:100, 20:120}`. The ten triple-ambiguity directions should be precisely the ten
  Brianchon points: three competing secants through an off-arc point necessarily have disjoint
  supports and hence form a perfect matching. If the ten matchings are exactly the complement of
  Edge's synthematic total, the bounded-distance decoder reconstructs the five self-polar triangles
  from its ambiguity table alone. This is conceptually stronger than presenting the triangles as
  decorative geometry.
- The claimed chirality interpretation needs weaker wording. A fixed deep-hole direction has
  stabilizer `C5`, with four size-five orbits on its twenty leaders; therefore five, not ten, is the
  minimum size of an equivariant set-valued decoder. Each chirality half is a natural union of two
  such orbits and gives an equivariant `20 -> 10` halving, but it is not the coarsest or smallest
  equivariant selection. Whether one of the four five-orbits is canonically selectable under the
  full monomial action must be checked carefully.
- An orbit-theoretic proof of the uncovered conic is plausible but requires more than `c>=10`.
  The ten classical Brianchon points must be shown to form the invariant 10-orbit contained in the
  full triple-point set. With `c<=15`, no second off-arc orbit can then be added, forcing `c=10`;
  `|U|=12` and uniqueness of the off-arc 12-orbit identify the conic. The claimed plane-orbit
  decomposition `[6,10,12,15,30,30,30]` and the order-five fixed-point count must be derived or
  independently certified before this can replace Proposition 3.1's finite check.
- For seven-arcs the same two moment counts give
  `|U|=q^2-20q+120-n_3`, because the 105 disjoint chord pairs contribute
  `n_2+3n_3=105`. A conic-filling locus would require
  `n_3=q^2-21q+119`, and `n_3<=105` leaves only prime powers `q<=19`. Unlike the six-arc case this
  is a bounded finite classification program, not an immediate uniqueness theorem. It is a
  potentially strong follow-on, but should not expand the present paper until its candidate cases
  are sized.

### Correction and small-k family from the exact second moment

- The provisional seven-arc bound above used only `n_3<=105`; the exact second moment is
  `n_2+3n_3=105`, so the correct bound is `n_3<=35`. After imposing conic size,
  `n_1=3(q^2-14q+42)` as well. These two nonnegativity constraints eliminate every field except
  `q=11,13`, with forced spectra `(27,78,9)` and `(87,60,15)`. C187's live report now carries the
  corrected result.
- The same calculus produces a genuine smaller sibling. For four-arcs,
  `|U|=(q-2)(q-3)`, so conic size forces `q=5`; the standard quadrilateral's uncovered six-set is
  the nonsingular invariant conic
  `X^2+Y^2+Z^2+XY+XZ+YZ=0`. Every four-arc is projectively equivalent to the frame. This should be
  literature-checked against the classical `PG(2,5)`/six-points/outer-`S6` circle before any
  novelty language.
- Five-arcs are uniformly impossible: `n_2=15` and
  `|U|=q^2-9q+21`, while conic size would require the rootless integer equation
  `q^2-10q+20=0`. If the `q=11,13` seven-arc searches are closed, the paper can state a complete
  `k<=7` classification rather than presenting Clebsch as an isolated six-point miracle.

### Decoding replay landed and chirality meaning sharpened

- C185's hardened paper-package checker independently replays all 1330 nonzero syndromes and the
  full 600-element monomial action. The complete ambiguity enumerator
  `1^960 2^150 3^100 20^120`, the Brianchon triple-ambiguity locus, all twenty deep-hole supports,
  and four global equivariant size-five decoders now pass fail-closed assertions. This supersedes
  the provisional attached-script status above.
- The exact meaning of chirality is now clear. Five is the minimum list size for an arbitrary
  full-monomial-equivariant set-valued decoder, and four such size-five decoders exist. If a rule is
  required to be **support-determined**, independent of the syndrome coefficients/direction, its
  selected support family must be invariant under the projective `A5`; the only proper nonempty
  choices are the two ten-element support orbits `O+` and `O-`. Thus chirality is the unordered
  two-choice (`Z/2`-torsor) of nontrivial support-local halvings, not the equivariant minimum.

### Companion-curve geometry

- Exact Singular Jacobian-ideal checks add geometric structure to C184's companion loci. The C02
  quartic is smooth of genus three, and the displayed C12 sextic is smooth of genus ten. The C04
  quintic has exactly one geometric singular point, rational at `(10:3:1)`; its quadratic tangent
  cone has nonsquare discriminant seven, so it is an ordinary nonsplit node and the normalization
  has genus five. These facts belong in the discovery/follow-on layer until their concise relevance
  to the current paper is clear.

### Seven-arc Step 2 claim awaiting local artifact

- A second independent run reports zero conic-filling seven-arcs at both surviving fields. Its
  claimed exhaustive counts are `30696/3=10232` distinct frame-normalized seven-arcs at `q=11` and
  `161880/3=53960` at `q=13`: each frame-containing seven-arc is generated three times by deleting
  one of its three nonframe points. The run also reports the q=13 six-arc histogram
  `{36:85,38:210,39:480,40:1080,41:1800,42:360}` as a preflight cross-check.
- This would complete the classification for `4<=k<=7`: only the projective frame in `PG(2,5)`
  and the Clebsch six-arc in `PG(2,11)` have conic-filling uncovered loci. The correct classical
  name is a projective frame (equivalently the four vertices of a complete quadrangle), not a
  “complete quadrilateral.”
- The reported `q2_step2.py` and `flags.py` are not yet present in `../notes`, so the zero result,
  counts, and support-local partition experiment remain **provisional** until the exact artifacts
  appear, are hardened into the paper package, and replay locally. No large search has been
  launched from this lane on the strength of prose alone.

### Beyond seven points

- At `k=8`, chord concurrency can reach four and the first two moments leave two parameters
  (`n_3,n_4`); the claimed residual range `q<=22` is a finite but materially larger classification
  program, not a free corollary. It is a natural follow-on only after the `k<=7` theorem closes.
- A proposed large-arc endgame invokes a Segre theorem forcing sufficiently large odd-order arcs
  onto a conic. Once `A` lies on a conic `C'`, its uncovered locus cannot equal a full conic:
  equality with a distinct conic conflicts with the at-most-four intersection bound, while equality
  with `C'` conflicts with `U(A) cap A = empty`. The exact threshold
  `k > q - sqrt(q)/4 + 25/16`, field hypotheses, and primary source have not been verified and are
  a literature gate, not yet a manuscript claim.
- The honest open territory is therefore a middle-range program between the small fixed-`k`
  moment classifications and the large-arc conic-forcing regime. This is a better closing question
  than suggesting the Clebsch phenomenon simply stops at q=11.

## 2026-07-15 — C187 finite settlement and downstream consumers

- The provisional seven-arc result above is now settled by the tracked, fail-closed
  `check_small_k_conic_filling.py`. It reproduces the complete q=11 and q=13 six-arc histograms,
  constructs `30696/3=10232` and `161880/3=53960` distinct frame-normalized seven-arcs respectively,
  verifies every generated set is an arc with multiplicity three, and finds zero quadratic
  containment hits among the `140` and `1680` cases with `|U|=q+1`. Together with the exact chord
  moments, conic-filling uncovered loci for `4<=k<=7` occur only for `(k,q)=(4,5)` and `(6,11)`.
- The q=5 survivor is the projective frame (the four vertices of a complete quadrangle), whose six
  continuations are exactly a nonsingular conic. Its truth is settled; its classical priority and
  safest attribution remain open.
- Two cross-lane consequences are deliberately consumers, not new Clebsch ownership. C188
  (`relconic`) will use the q=5 frame to prove and formalize `rho_C(5)=L2(5)=4`, while citing C187
  for the bounded classification. C189 (`cap`, carrying the Nofil deliverable) will certify the
  six-point continuation graph as `K6` minus a perfect matching, hence octahedral, and derive the
  antipodal-copycat P-position beside the existing q=11 icosahedral example.
- This bounded classification does not advance or reformulate the odd-q `(ON)` conjecture. It
  proves only that, for `4<=k<=7`, equality `U(A)=C(F_q)` has the two classified solutions. It does
  not exclude proper-subset containment `U(A)⊂C(F_q)` or another localization; `(ON)` needs only
  one P-valued on-conic child and remains logically weaker.
- C190 has completed the gem-mining ownership seam: C159 imports C184's q=11 degree/rank atlas,
  and C160 retains only the q=5 priority search. Neither C155 nor the BSW exterior-set conjecture
  changes status.

## 2026-07-15 — the line bound has a plane-axiom/coordinate fault line

- Formalizing C180 isolates a reusable statement stronger than the immediate `PG(2,11)`
  application: in any finite projective plane, every six-arc satisfies the full `q-5`
  uncovered-points-per-line bound provided only that the five-covered-point equality case is
  impossible on disjoint lines. All counting, chord, tangent, and case-split work is purely
  incidence-theoretic. Desarguesian coordinates and odd characteristic enter solely in excluding
  that equality case via the triangular prism.
- **Question — follow-on:** which non-Desarguesian odd-order planes, if any, admit the exceptional
  five-direction one-factorization configuration? This should not widen the current paper, but the
  formal boundary makes the question precise and reusable.
- The finite equality object is exceptionally small: `K6` has 15 perfect matchings but only six
  labelled one-factorization totals, all one relabelling orbit. This makes the triangular-prism
  extraction a transparent six-witness kernel certificate rather than a large search. **Disposition
  — answer in this paper:** use the normal form in the conceptual proof; keep the labelled count in
  the verification note unless it improves exposition.
- The affine obstruction itself is field-generic and sharper than the q=11 application: a common
  point at infinity converts projective concurrence directly into a zero direction determinant,
  and the prism then forces `2=0`. **Question — follow-on:** in characteristic two, classify the
  realizable five-direction equality configurations rather than treating failure of the odd proof
  as merely exceptional.
- The normalized contradiction needs no division and hence no hidden nonzero-coordinate side
  conditions beyond distinctness: the two third-direction determinants differ by `2*x*y`, with
  `x,y != 0` forced by injectivity. This is the cleanest manuscript proof form and makes the exact
  characteristic-two failure visible.

## 2026-07-15 — the five-direction seam closes internally

- The five covered points do more than merely index five `pairsThrough` fibers: chord intersection
  defines a canonical proper five-edge-colouring of the labelled `K6`. Properness has a short
  projective proof—two adjacent chords with the same colour share both an arc vertex and their
  direction point, hence are the same line and therefore the same arc pair.
- A semantic endpoint count shows that any proper five-colouring of `K6` is automatically a
  one-factorization. This removes the need to assume the equality fibers partition the chords as a
  separate geometric lemma; it is forced by properness and the five colours.
- The finite certificate can expose three *named* colour classes and all nine prism-edge equations,
  rather than only membership in an image of a relabelled total. That stronger interface makes the
  geometry transport direct and is likely the most readable proof architecture for the paper.
- The complete odd-characteristic equality exclusion is now Lean-certified without a Dye axiom.
  Dye remains relevant only for the separate `c≤10`/equality-classification step in the conceptual
  rigidity theorem and for historical attribution.
- **Follow-on:** the proof boundary suggests studying proper chord-direction colourings for larger
  even arcs. For six vertices, five colours force the unique one-factorization orbit; for `2m`
  vertices, equality cases should be controlled by one-factorizations of `K_{2m}` together with
  which factor subfamilies admit projective direction realizations.

## 2026-07-15 — Dye primary theorem recovered

- Dye's original pp.270--276 removes the remaining classification ambiguity. His “hexagon” is
  exactly a six-arc, a Brianchon point is a nonvertex triple-edge concurrence, and equality at ten
  defines a Clebsch hexagon. In characteristic different from two he proves the sharp ten-point
  bound by the complementary-quadrangle diagonal-point argument.
- The equality result is stronger and cleaner than the proxy summaries suggested: Theorem 1(ii)
  states directly that `PGL_3(K)` is transitive on the Clebsch hexagons when they occur, and its
  coordinate proof stays over `K`. There is no algebraic-closure descent issue at `F_11`.
- The upper bound needs only `char(K) != 2`; the “5 is a square” condition is forced by equality
  and characterizes existence. At `F_11`, `4^2=5`, so both the bound and classification apply.
- **Manuscript discipline:** do not conflate Dye's basic Clebsch hexagon with his later, stronger
  “Clebsch hexagon of a conic,” defined using five self-polar triangles. C180 uses only the basic
  equality classification.

## 2026-07-15 — BSW 1992 primary text closes the exterior-set priority gate

- Blokhuis--Seress--Wilbrink define a complete exterior set of a nonsingular conic in
  `PG(2,q)` to be exactly `(q+1)/2` exterior points such that every pair-join is a passant. Thus
  their condition says that every chord of the point set misses the conic: in the uncovered-locus
  notation, `C(F_q) subset U(A)`.
- Their final remarks explicitly report all computer-found examples for `q=7,11,19,23,27,31`.
  At `q=11` there are, up to isomorphism, two complete exterior configurations: one six-arc and
  one Pasch configuration. They credit the `q=7` four-arc and `q=11` six-arc to Korchmaros and the
  isomorphism classification to Andries Brouwer.
- The paper does **not** state that the fifteen joins of the `q=11` six-arc cover every point off
  the conic. “Complete” is part of their fixed-cardinality exterior-set definition, not a chord-cover
  maximality assertion. Consequently BSW owns the six-arc relative to the conic and the inclusion
  `C subset U(A)`, but not the reverse inclusion or equality `U(A)=C` used for the deep-hole theorem.
- Together with Dye's q=11 non-secant-edge statement, the priority ledger is now unconditional:
  the classical sources supply `C subset U(A)`; the companion computation supplies the genuinely
  additional off-conic coverage `U(A) subset C`.
- BSW conjecture that for `q>31` no nonlinear complete exterior sets exist and report Brouwer's
  nonexistence search through `q=131`. This is adjacent to, but does not settle, either the fixed
  six-arc conic-filling problem or the odd-q Nofil conjecture: their set size is `(q+1)/2`, so it is
  six specifically at `q=11`.

## 2026-07-15 — older referee questions after the rigidity upgrades

- The formerly central request for a non-enumerative conic-rigidity proof is closed at theorem
  level: C180 replaces the conic-containment census implication by the odd-characteristic line
  bound, chord defect, and Dye's equality classification; C186 independently derives the `A5`
  point-orbit geometry. A still more intrinsic construction of `A5` directly from the quadratic
  locus would be elegant, but is no longer a correctness or submission gate.
- Literal low-degree containment among all fifteen q=11 six-arc classes is closed by C184: Clebsch
  is uniquely contained in a curve of degree at most three. C185 also recovers the
  Brianchon/Petersen matching dictionary from decoder ambiguity, so this geometry is observable
  from the code rather than merely imported from the displayed coordinates.
- Three distinct high-value questions remain and are queued. C206 asks for a conceptual source of
  the sharp discrepancy gap and a general stability theorem. C207 asks for an intrinsic chirality
  torsor and the algebraic meaning of the non-lifting `S5` normalizer coset. C208 asks for the
  all-field `A5` orbit decomposition of `U(A)`, beginning with the q=19 split `20+120`.
- Broader searches for non-GRS MDS codes with low-degree deep-hole varieties and a universal
  coherent-configuration theory remain cross-paper agenda questions, not additional Clebsch
  manuscript promises.

## 2026-07-16 — C211 incidental surprises

- The apparently suspect characteristic-five specialization is not a bad arrangement reduction:
  all `15` mirrors and the `6_5,10_3,15_2` lattice survive even though the modular reflection
  representation is no longer semisimple. The actual H3 bad prime is two, where the signs coalesce.
  **Question — follow-on:** for noncrystallographic arrangements, which modular reductions retain
  the lattice after the reflection representation itself degenerates?
- The spurious algebraic root `q=4` in the H3 conic-size equation is not an unexplained second
  geometry; it lands exactly at that bad characteristic-two reduction. **Disposition — answer in
  this paper:** state the reduction boundary next to the factorization so the extra root explains
  rather than distracts.
- The novelty search unexpectedly found that Jurrius--Pellikaan already built the general
  derived-arrangement machinery for coset-leader and list-weight enumerators, including planar MDS
  secant arrangements. **Question — follow-on:** C212 must now seek a reconstruction or
  classification theorem beyond their enumerator formalism; a general arrangement--decoder
  dictionary alone would duplicate prior art.
- Edge's icosahedral construction and Calvo's mirror configuration make the H3 provenance of the
  Clebsch joins classical in substance even though the exact phrase “Clebsch hexagon = H3” was not
  found. **Disposition — answer in this paper:** present H3 as a recognition/application, not a new
  geometric discovery.

## 2026-07-16 — C222 incidental surprises

- The feared certificate expansion does not occur. The existing Brianchon module already
  kernel-checks the `10_3,15_2` chord-intersection ledger; the new `H3` layer needs only a small
  coordinate/projectivity leaf plus a light downstream decoder corollary. **Disposition:** keep the
  formalization split at that semantic boundary and generate no certificate tree.
- The characteristic boundary is unusually cheap to make explicit in the kernel: `F_2` has no
  solution of `tau^2=tau+1`, while the complete characteristic-five projective spectrum reduces in
  a 31-point transparent check. **Disposition:** retain both as named theorems rather than leaving
  the modular caveat solely in prose.

## 2026-07-23 — Paper-I proof-promotion screen

- **Promotion rule.**  Prefer `computation -> mechanism -> theorem`: a
  headline proof should explain why the phenomenon is forced and should
  expose a reusable structure.  A finite proof may still certify a
  load-bearing frozen orbit, rank, or normalizer claim needed by a headline,
  but it remains second-tier supporting evidence.  Do not demote a supported
  headline merely because a finite endpoint is needed; first seek and prove
  the mechanism that organizes that endpoint.
- Three computation-facing statements earn promotion because they replace trust dependencies in
  the central close with short complete arguments: the A3/B3/H3 split--inert frame calculation
  (squares and quadratic factorization), the conditional mod-40 law (quadratic reciprocity plus
  CRT), and the determinant-sign no-section/one-bit lemma
  (`G/ker(chi) ~= C2`).  Exact computation remains only as independent replay.
- The cubic-first and C412 Tate rows do not become additional theorems.  Their existing statements
  are strengthened by proof: one displayed cubic coordinate is nonzero; equal dimensions plus
  `N*pi=0` prove the Tate image/kernel equality; and
  `B=s(1,4,6)`, `B^2=11B` proves the divided-transfer obstruction.
- **Banked, not promoted — conceptual rigidity census replacement.**  A proof avoiding the
  frame-normalized numerical clauses would require a new classification or stability theorem.
  Reopen only if it removes the remaining global/perturbation enumeration without importing a
  theorem at least as strong as the result.
- **Banked, not promoted — Witt/secant/Mathieu exhaustion.**  QR difference-set identities explain
  part of the table, but a proof of all 66 secants, the two `M11` parents, and the forced-outer
  `M12` normalizer boundary would either reproduce a substantial finite-group classification or
  cite it wholesale.  Keep the exact certificate unless a short representation-free derivation
  of the literal frozen action is found.
- **Banked, not promoted — theta and fixed-party quantum erasure.**  The current statements are
  deliberately finite passage tests.  Promote only if a uniform invariant-theoretic theorem
  explains the equal signatures/transport for the whole golden family; a reformatted table or
  another exhaustive search does not earn manuscript space.
- **Banked, not promoted — a general information-lattice functor.**  The H3
  `22 -> 6 -> 2 -> 1` instance is proved, but mixed-Hecke coordinates need not separate double
  cosets and may acquire further modular kernels.  No general theorem is claimed until hypotheses
  controlling both failures are identified.

### 2026-07-29 — Paper III live-map root drift

**Provenance:** C696 manuscript-surface lookup.
**Was I looking for this?:** no — C696 was comparing Daniel Litt's work with
the Paper III v2 research surface.
**Observed / musing:** the live Clebsch handoff names
`papers/clebsch-covers/` as the Paper III root, but the C680 closure brief and
tracked manuscript use `papers/clebsch-passages/`.
**Why it may matter / strongest question:** a later release or review session
could route to a nonexistent root; normalize the live map when an owning
administrative edit is selected.
**Evidence:** CHECKED against the C680 closure brief and bounded tracked-file
lookup.
**Status:** open lead.

### 2026-07-29 — one six-axis determinant character behind C691 and C697

**Provenance:** C697 `ej` comparison with the already completed C691
two-graph theorem.
**Was I looking for this?:** no — C697 classified the Cartan carrier's
arithmetic and Hodge conjugations, while C691 separately identified the
Paper I support cubic with the golden continuation two-graph.
**Observed / musing:** the two orientation characters are the same character
of the common six-axis normalizer.  In C691, the outer
\(S_5/A_5\) coset negates both the two-graph cubic and its conference
operator.  In C697, the determinant of the six-axis permutation module
is trivial on \(A_5\simeq\operatorname{PSL}_2(5)\) and nontrivial on the
outer coset in
\(\operatorname{PGL}_2(5)\simeq S_5\); for example
\(x\mapsto2x\) acts on \(\mathbf P^1(\mathbf F_5)\) by one four-cycle and
has determinant \(-1\).  Thus C691's cubic orientation torsor is a
candidate source of the determinant-row twist needed to descend C697's
Cartan cubic from \(\mathbf Q(\sqrt5)\) to \(\mathbf Q\).
**Why it may matter / strongest question:** does the two-graph orientation
line canonically tensor one Cartan row so that the mixed and Pfaffian
summands acquire the same full-normalizer character?  A positive answer
would give an intrinsic rational descent of the abstract \(27\) without
claiming a Hodge realization; a negative answer should identify the
missing linearization rather than another sign coincidence.
**Evidence:** REASONED from C691's proved \(S_5/A_5\) character and C697's
checked six-point determinant signs; no cross-paper tensor map has been
constructed.
**Status:** open lead.

### 2026-07-29 — characteristic two collapses all three six-axis sign lifts

**Provenance:** second-order `ej` pass after comparing C691's two-graph
orientation with C697's Cartan determinant character.
**Was I looking for this?:** no — the completed tasks separately classified
the Paper I two-graph and the Paper III graded Cartan carrier.
**Observed / musing:** modulo \(2\), three distinctions disappear at once:
C691's coefficients \(c_{ijk}=\pm1\) merge; C697's determinant character
\(\det(U)\in\{\pm1\}\) becomes trivial, so raw odd six-axis permutations no
longer distinguish the mixed and Pfaffian summands; and the signed Weyl lift
\(x_i\mapsto y_i,\ y_i\mapsto-x_i\) becomes the unsigned order-two row
exchange.  Thus the same orientation line predicts the symmetry jump to
\(S_6\), the loss of the rational-descent twist, and the collapse of the
linear-versus-label row involution at the same prime.
**Structural mechanism:** every refinement is carried by the unique
nontrivial \(S_5/A_5\) sign character of the six-axis normalizer, which is
annihilated in characteristic two.
**Predicted siblings:** any integral bridge from the C691 orientation torsor
to the C697 Cartan row twist should have a conductor-two or non-étale special
fibre; an integral Cartan linearization should acquire extra six-axis
symmetry mod \(2\); primes \(11\) and \(23\) should not follow from this
mechanism, since they are unramified lattice/conductor defects rather than
orientation-character collapse.
**Discriminator / falsifier:** construct the proposed integral row-twist map
and compute its mod-\(2\) fibre.  A reduced fibre retaining the oriented
\(A_5\) distinction, or a forced defect at \(11\) or \(23\) from the same
determinant character, would falsify the prediction.
**Evidence:** REASONED from the displayed C691 and C697 formulas; the first
three mod-\(2\) collapses are immediate identities, but no integral
cross-paper map or fibre has been constructed.
**Status:** open structural-sibling lead; keep outside C693's Paper I v2
integration unless separately promoted.

### 2026-07-29 — \(2,3,5\) obstruct three different inputs to the Cartan bridge

**Provenance:** third-order `ej` pass comparing C697 with C682's proved
minimal base \(\mathbf Z[1/30]\).
**Was I looking for this?:** no — C682 determined the integral base of the
operator/polar/incidence package, while C697 worked over characteristic zero
and classified the graded Cartan carrier.
**Observed / musing:** the three structural bad primes attach naturally to
three logically separate inputs of the operator-to-Cartan construction:
\[
2=\text{six-axis orientation/sign lift},\qquad
3=\text{apolar row duality},\qquad
5=\text{six-axis geometry and cyclotomic ramification}.
\]
At \(2\), the unique normalizer sign character vanishes.  At \(3\), C682's
primitive apolar form has rank \(4\), and the orthogonal of
\((XY)^2\operatorname{Sym}^2\) has dimension \(5\), so the polar companion
is no longer a line.  At \(5\), the five roots of \(b^5=1\) coalesce
scheme-theoretically and the golden orientation field ramifies; independently,
the required Mukai--Umemura geometry has no characteristic-five model.
**Why it may matter / strongest question:** this suggests a conceptual
minimal-base theorem for the *comparison morphism*: orientation, polarity,
and axis étaleness force exactly \(\mathbf Z[1/30]\).  It must not be phrased
as bad reduction of \(E_6\) itself; split Chevalley \(E_6\) and its abstract
minuscule carrier are integral objects.  The bad primes diagnose failure of
the operator realization of that carrier.
**Structural mechanism:** the Cartan dictionary needs (i) a signed lift of
the two rows, (ii) a perfect polarity producing the second row, and (iii) a
six-point axis module on which exterior powers have the expected ranks.
**Predicted siblings:** any integral construction of the actual
operator-to-Cartan tensor should fail for a visibly different reason at each
of \(2,3,5\), while remaining structurally sound at \(7,11,23\) after the
known lattice corrections.
**Discriminator / falsifier:** construct the comparison tensor over
\(\mathbf Z\) and test whether one of its three inputs extends across its
assigned prime without rank, étaleness, or character loss.  A forced
comparison failure at \(11\) or \(23\) would also refute the exact triad.
**Evidence:** REASONED synthesis of C682's exact integral theorem, C691's
mod-\(2\) two-graph degeneration, and C697's checked orientation character;
no integral operator-to-Cartan morphism currently exists.
**Status:** open structural-sibling lead; not a manuscript claim.

### 2026-07-29 — the mod-\(2\) bridge must match dual-number extension classes

**Provenance:** fourth-order `ej` pass on the common C691/C697 orientation
character.
**Was I looking for this?:** no — the preceding leads only compared the
quadratic character and its three bad-prime mechanisms.
**Observed / musing:** the characteristic-two collision retains a finer
nilpotent invariant.  C691 proves that its golden conference operator has
\[
N_B=B-I,\qquad N_B^2=0,\qquad \operatorname{rank}N_B=1
\]
modulo \(2\).  C697's signed row lift
\[
w=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad w^2=-I,
\]
reduces to the swap matrix, so
\[
N_w=w-I,\qquad N_w^2=0,\qquad \operatorname{rank}N_w=1.
\]
Thus both are nontrivial modules over
\(\mathbf F_2[\epsilon]/(\epsilon^2)\), not merely trivial reductions of
the same sign character.

On the full Cartan carrier, \(N_w\) has six size-two Jordan blocks on the
\(12\)-dimensional row summand and fixes \(\bigwedge^2U\).  Hence
\[
\operatorname{rank}N_w=6,\qquad
\dim\ker N_w=21,\qquad
\dim(\ker N_w/\operatorname{im}N_w)=15.
\]
The characteristic-zero grading \(6|15|6\) therefore degenerates to a
square-zero complex whose homology is exactly the middle \(15\).
**Why it may matter / strongest question:** a genuine integral
C691-to-C697 orientation map should be linear over the dual-number
orientation algebra and compare the nilpotent extension classes
\(N_B\) and \(N_w\).  This is strictly stronger than matching the
\(S_5/A_5\) character and gives a cheap falsifier for the proposed rational
Cartan descent.
**Structural mechanism:** a quadratic involution with eigenvalues
\(\pm1\) specializes at \(2\) to one repeated eigenvalue plus a
square-zero extension direction; the extension class remembers information
lost by semisimplification.
**Discriminator / falsifier:** construct the proposed row-twist map modulo
\(2\) and test dual-number linearity.  If it kills either nilpotent direction
or yields a semisimple trivial action, the shared-character bridge does not
lift integrally.
**Evidence:** CHECKED algebraically from \(B^2=5I\), C691's certified
rank-one statement, and the displayed \(2\times2\) Weyl matrix; no
cross-paper comparison map is asserted.
**Status:** open structural-sibling lead; not allocated.

### 2026-08-02 — punctured pencil-conic codewords beyond \(q=13\)

**Provenance:** C817 subitem 3's split-torus normal form for the three
q=13 dihedral minimum-word families.
**Was I looking for this?:** no — the task was to replace the four q=13
representative labels by intrinsic homogeneous constructions, not to prove an
all-field passant-code lemma.
**Observed / musing:** for any odd prime power \(q\equiv1\pmod4\), normalize a
chord to \(\{0,\infty\}\) and choose \(r\) with
\(\chi(r)=-1\), \(\chi(r-1)=1\).  The \(q-1\) internal points


\[
 S_r=\{(x:1:r^{-1}x^{-1}):x\in\mathbf F_q^\times\}
\]

are the rational points of \(y^2=r xz\) minus the chord endpoints and have
even intersection with every passant.  Indeed a double intersection with
\(AX+BY+CZ=0\) would force
\(B^2-4AC=B^2(1-r)\), a square because \(-1\) and \(r-1\) are squares.
Thus \(S_r\) is a binary passant-incidence codeword of weight \(q-1\).
**Why it may matter / strongest question:** this supplies a uniform toric
codeword family without implying minimum distance or importing C756.  Is the
family already standard as a conic-pencil construction, and for which fields
does it control the first non-row weight?
**Structural mechanism:** a split-torus open orbit on a second conic through
the chord endpoints, plus the discriminant parity obstruction to tangent
intersection by a passant.
**Discriminator / falsifier:** check the quadratic-character hypotheses and
the double-root calculation in the first extension fields with
\(q\equiv1\pmod4\); a known conic-pencil codeword theorem would retire the
novelty lead without affecting C817.
**Evidence:** REASONED uniformly; CHECKED exhaustively only at q=13 by
`notes/2026-08-02-c817-toric-octahedral-geometry.py`.
**Status:** open lead; not allocated and not part of the C817 theorem.

## 2026-08-02 — the fixed line carries one evaluation space, not a family

**Observation:** relative to the moving base point, the Paper II fixed-line
evaluation spaces are not merely a family satisfying the same Radical--Hadamard
hypotheses; on the noncoalescent locus they are literally one submodule.  The
top space and the constant function are parameter-independent, and the radial
level has sheet values \(0\) and \(c-2t\), so for \(c-2s\ne0\ne c-2t\) the two
radial levels differ by the nonzero scalar \((c-2t)/(c-2s)\) and span the same
line.
**Why it may matter / strongest question:** the manuscript's fixed-line
rigidity theorem currently reads as "each noncoalescent parameter separately
satisfies the four hypotheses, hence has the sheet-sign trade."  The stronger
reading is that the entire quadratic-trade datum is constant along the line, so
nothing in the trade data distinguishes the matching orbit from the \(q-2\)
others — only the Chow condition does.  Does that constancy have an
intrinsic statement not phrased through a chosen base point?
**Structural mechanism:** the radial character is trivial on the index-two
subgroup and negated by the outer coset, so translation along the radial
direction rescales one generator and fixes the rest.
**Discriminator / falsifier:** the constancy is exactly as strong as the
presentation of the geometric evaluation spaces as top space plus constant
function plus radial level.  If some geometric space acquires a further
parameter-dependent generator, constancy fails while the per-parameter
conclusion survives.
**Evidence:** PROVED in Lean for the presented spaces
(`RelativeConicArcs.ClebschFixedLineRadialTranslation.RadialEvaluationFamily.evaluationSpace_eq_reference`);
the identification of the geometric spaces with that presentation is REASONED
in the manuscript, not formalized.
**Status:** open lead; not allocated, and no manuscript change made.

### 2026-08-04 — Paper III's manuscript build is not byte-reproducible, unlike Paper I's

**Provenance:** synchronizing `papers/clebsch-passages` to its standalone mirror, then
comparing the two release surfaces file by file as the export conventions require.

**Was I looking for this?:** no — the question was whether the mirror's tracked tree agreed
with the authority's after a sync that had been blocked by four mirror-only files.

**Observed:** the authority and mirror PDFs differed in three bytes, entirely from an
embedded `CreationDate`. Paper III's build pins no `SOURCE_DATE_EPOCH`, so two builds of
identical sources differ. Its release verifier consequently rebuilds the tracked PDF in
place and passes, rather than comparing a fresh build against the tracked bytes. Paper I's
`check_manuscript_build.py` does pin the epoch and does require exact equality, which is
what lets its gate detect a tracked PDF that was never rebuilt after a source edit.

**Why it may matter / strongest question:** two consequences, one already observed. First,
the authority and a mirror can never agree on PDF bytes once the mirror replays its own
gate, so release-surface agreement has to be asserted with the PDF excluded or with the
exported copy restored, which is what was done here. Second, and more serious, a Paper III
manuscript edit whose PDF is never rebuilt cannot be caught by its own release gate — the
gate rebuilds instead of refusing. That is the exact failure Paper I's pinned epoch exists
to prevent. The question is whether Paper III should adopt Paper I's checker rather than
its own weaker manuscript-build step.

**Evidence:** CHECKED — byte comparison of both trees over all 56 release-surface files, and
`pdfinfo` on each PDF; the only non-rewrite difference was the timestamp.

**Status:** partly closed 2026-08-04 — the epoch pin and byte-equality gate are applied to
`clebsch-passages`, `clebsch-factorization` and `q13-passant-code`, each verified by a
negative test. Paper I already had it. The toolchain half is still open: those three and
`ame_lu`, `beyond4_prs`, `golden-quantum-statistics`, `golden-operator` and
`mds_css_transversal_groups` resolve TeX from the mutable flake registry, so a nixpkgs
move still shifts the bytes. Only `clebsch-passages` has a flake to pin it to.

## 2026-08-04 — the two golden roots may give one projective class over any field

**Observation:** at order eleven the golden hexagon of the root \(\varphi=4\) and
the golden hexagon of the root \(\varphi=8\) both map onto the same displayed
six-arc witness, so the two roots do not separate projective classes there.  The
normal form itself is field-generic: over any field containing a golden root, a
six-arc with ten triple-concurrence points is the hexagon
\((1:0:0),(\varphi:1:1),(0:1:0),(1:\varphi:1),(0:0:1),(1:1:2-\varphi)\).  The two
roots of \(x^2=x+1\) are \(\varphi\) and \(1-\varphi\), and the order-eleven
computation exhibits an explicit projectivity between their hexagons.

**Why it may matter / strongest question:** if that projectivity is the image of a
frame relabelling valid over every field, then the classification "such a six-arc
is projectively unique" holds over an arbitrary field with a golden root, and no
finite order-specific step is needed for any future field.  The order-eleven
identification with the displayed witness would then factor as a general
uniqueness theorem followed by one exhibited representative.  The strongest
question is which relabelling of the hexagonal listing realizes
\(\varphi \mapsto 1-\varphi\) on the normal form.

**Evidence:** CHECKED at order eleven only — both explicit matrices are recorded
and their six scalar identities are kernel-checked in
`lean/RelativeConicArcs/Q11GoldenHexagonWitness.lean`.  Nothing is checked for a
general field.

**Status:** open; not required by any allocated task.

### 2026-08-05 — the fold's parent theorem is combinatorial, so a non-quadratic tower may exist

**Provenance:** C873 triangulation of Brouwer and Shult (1990), reported in
`2026-08-05-c873-brouwer-shult-triangulation.md`, via the zbMATH review
(reviewer Hao Li) held at `review only`.

**Was I looking for this?:** no — the audit question was the scope of the
hypothesis in the Taylor-extension proposition, in order to decide whether our
code-level fold said anything the graph-level statement did not.

**Observed / musing:** the theorem the fold specialises is not about quadratic
forms at all. It works with arbitrary finite graphs and a coclique-parity
condition, and its main statement is a biconditional: a graph is non-empty,
reduced and satisfies that condition if and only if it is the Taylor double of a
smaller graph with a point adjoined. Quadrics, field, type and rank enter only
when the theorem is applied to a family. So the whole exceptional ladder is one
application of a combinatorial characterisation, and the orthogonal geometry is
scenery rather than mechanism.

**Why it may matter / strongest question:** the natural generalisation is
combinatorial, not geometric. Any family satisfying the odd-coclique condition
folds. A family that satisfies it and is **not** of quadratic-form type would
give a tower outside the two-weight setting, which is where a genuinely new
statement would live — as opposed to our tower, which is a known family related
by a known operation. The strongest question: does such a family exist with
codes attached, and does the affine-function construction have an analogue there?

**Structural mechanism:** the coclique-parity condition alone; the antipodal
double cover it forces is what our fold inverts.

**Discriminator / falsifier:** exhibit one family satisfying the condition whose
members are not nonsingular-point graphs of quadratic forms over a finite field.
If every such family turns out to be of quadratic-form type, or if the known
examples are already catalogued alongside the orthogonal ones, the lead is dead
and the baseline already captures it.

**Evidence:** OPEN — rests on a `review only` characterisation of the parent
theorem; the 1990 paper was not obtained, and no search for such a family has
been run.

**Status:** retired -> mirage, closed same day by C874. The code-level fold is a formal property of *any* matched Taylor double: every row has fibre-difference all-ones, so the fibre-constant subcode is codimension one and folds onto the base graph's code. Certified in `2026-08-05-c874-taylor-code-descent.py` against the quadric links at ranks six and eight, the Paley two-graphs on 10, 14 and 26 points, the pentagon, and random graphs. The coclique-parity condition therefore selects nothing — every graph's double folds — so a non-quadratic family buys no new phenomenon, and the folded codes there are ordinary graph codes of catalogued families. The lead was wrong in its premise that the condition was restrictive.

## 2026-08-05 — the fifteen pairs of outer cubics are the fifteen perfect matchings

**Found while:** formalizing the two Segre equations of the six outer cubics for
Paper III's gap class B row OPER-2. Not sought.

**Observation:** for the fixed order-six integral conference matrix, write the
six outer cubics as the signed translates of its oriented triangle cubic under
the reorderings fixing the labels `0`, `1`, `2`. Every one of the fifteen
pairwise sums is exactly twice a perfect-matching product,

    Z_a + Z_b = ±2 (x_i - x_j)(x_k - x_l)(x_m - x_n),

and the fifteen matchings so produced are all distinct, so the fifteen pairs of
outer cubics are in bijection with the fifteen perfect matchings of six labels.
The eight sums involving the identity reordering or lying inside the odd
translates carry `-2`; the other seven carry `+2`.

**Why it may matter:** the still-open half of OPER-2 is the outer
matching-frame identification, and this exhibits the matching cubics — already
formalized in `RelativeConicArcs.GoldenMatchingCubics` for the five noncrossing
matchings — directly inside the outer family rather than beside it. A
formalization would need all fifteen matching products rather than the five
noncrossing ones.

**Prior art caution:** this is almost certainly classical. The Segre cubic
threefold carries fifteen nodes and fifteen planes indexed by the same
combinatorics, and the relation between its coordinates and the matchings of
six points is standard in that literature. Treat this as a rediscovery until a
literature check says otherwise; no novelty is claimed.

**Evidence:** exact integer polynomial expansion in
`notes/2026-08-05-c815-outer-pair-matchings.py`, output
`notes/2026-08-05-c815-outer-pair-matchings.txt`, hashes in the adjacent
`.sha256`. Replay with
`uv run --with sympy python3 notes/2026-08-05-c815-outer-pair-matchings.py`.
The same script re-derives both Segre equations, which are independently
kernel-checked in `RelativeConicArcs.ClebschOuterSegreRelations`.

**Status:** open lead, unpromoted. No C-ID allocated.

## 2026-08-05 — bad primes of the integral weighted Jacobian (C815)

**Observation:** at the golden conference representative every entry of the
Jacobian of the twenty equations `h_S = 4 tau_S` is even. The primitive
Jacobian, half of it, has entries in `{0, +-1, +-2}` and invariant factors
`1^4, 2^6, 4, 20^3`, so its cokernel torsion involves only the primes two and
five. Its rank is fourteen in every characteristic other than two and five,
drops to eleven in characteristic five — exactly the tangent rank of the
generalized conference locus `A^2 = lambda I` in characteristic zero — and to
four in characteristic two.

**Why it may matter:** two and five are the program's golden bad primes, and the
list pointedly excludes three, matching C711's placement of prime three outside
the middle-exterior quaternion layer and inside the icosahedral integral
splitting. The coincidence of the characteristic-five rank with the
characteristic-zero conference tangent rank suggests the cubic equality stops
cutting the four-dimensional tight-frame constituent exactly where the golden
square degenerates, which would be a statement about the integral model rather
than about the real locus C809 proves.

**Not what was sought:** C815 owns the real rank statement only, which is now
proved structurally in `notes/2026-08-05-c815-rank-14-weighted-jacobian.md`.
The arithmetic above is incidental to it and nothing in the theorem depends on
it.

**Evidence:** the invariant factors and the ranks modulo two, three, five,
seven, eleven and thirteen are recorded in the committed certificate
`notes/2026-08-05-c815-rank-14-weighted-jacobian.json`, regenerated by the
adjacent `.py` with `--check`.

**Status:** open lead, unpromoted. No C-ID allocated.

## 2026-08-06 — the exchange spectrum lies in the unit interval, and the block eigenvalues are bounded by the square root of the order

**Observation.** The cut identity already proved as
`RelativeConicArcs.BalancedExchangeSpectrum.cutBlock_eq` is an equality of
matrices, not only of characteristic polynomials: `1 - q⁻¹ • (A * A)` *is*
`q⁻¹ • (B * Bᵀ)` for `B` the cross block.  Over the reals with `0 < q` the right
side is positive semidefinite, so every eigenvalue of `1 - q⁻¹ • (A * A)` lies in
`[0, 1]` — the upper bound because `A * A` is positive semidefinite as well.
Combined with the eigenvalue reading proved in
`RelativeConicArcs.BalancedExchangeEigenvalues.charpoly_one_sub_smul_mul_self_eq_prod`
this says every eigenvalue `α` of a principal block on a balanced half satisfies
`α² ≤ q`, and the exchange spectrum of every balanced cut lies in the unit
interval.

**Why it is worth recording.** The unit-interval bound is the expected shape for
an operator that compresses a spectral projection, so it is a free consistency
check on the whole spectral half, and the block bound `α² ≤ q` is an
interlacing-type statement about conference matrices that the manuscript does
not use.

**Route if promoted.** Positive semidefiniteness of `B * Bᵀ` is
`Matrix.posSemidef_self_mul_conjTranspose` over the reals; the nonnegativity of
the eigenvalues of a positive semidefinite matrix and the identification of the
roots of the characteristic polynomial with the eigenvalue multiset are both in
mathlib.  Alternatively the quadratic form applied to an eigenvector of the
block avoids multisets entirely.

**Not what was sought:** the row's obligation is the spectral formula and the
moments, both now proved.  This bound is incidental to them and nothing proved
depends on it.

**Status:** open lead, unpromoted. No C-ID allocated.

---

## 2026-08-07 — the aligned query family sits within a factor of six of the information-theoretic minimum

**Observation.** The selected query family of an aligned anchor has
`3n^2 - 23n + 45` members and is now proved to determine a two-graph up to
global complement, in
`RelativeConicArcs.AlignedQueryFaithfulness.exists_complementBit_of_selectedQueryFamily_eq`.
A counting bound goes the other way. Two-graphs on `n` labelled points number
`2^(C(n,2) - n + 1)`, each test returns one bit determined by the two-graph, and
determination up to complement allows fibres of size two, so any family with
that property has at least `C(n,2) - n = n(n-3)/2` members. The selected family
is therefore within a factor tending to six of that minimum.

**Why it is worth recording.** The manuscript presents the quadratic count as
the size of the decoder it builds, with no statement that a quadratic count is
forced. The counting bound makes the quadratic order optimal and leaves only the
constant open, which is a sharper thing to say than "uses `O(n^2)` selected
determinants".

**Route if promoted.** The prose argument needs only the count of two-graphs on
`n` points, which is the count of switching classes of graphs. In Lean it needs
that count as a cardinality statement, which the project does not have; the
inequality itself is then an injection into a function space.

**Adjacent measured negative.** The obvious way to shrink the constant fails.
Dropping the `4(n-4)` tests that meet the anchor in three points and keeping only
the `6·C(n-4,2)` two-anchor-point tests collapses the 4,096 normalized
seven-point configurations to 2,329 distinct signatures, with 1,767 collisions;
the smallest collide two cuts differing in a single coordinate. Script and
output: `notes/2026-08-07-c815-pair-signature-only.py`.

**Not what was sought:** the row's obligation was sufficiency of the family as
counted, which is proved. Optimality of the constant is incidental to it.

**Status:** graduated -> C880, `notes/clebsch-tasks/c880-aligned-query-complexity.md`.

---

## 2026-08-07 — is seven the exact point threshold for aligned-design faithfulness?

**Observation.** Faithfulness is proved for at least seven points and the
manuscript states it there, but nothing exhibits two six-point two-graphs with
the same aligned family that are not complements of one another. The order-six
conference matrix has no aligned four-set at all, which is
`RelativeConicArcs.BalancedExchangeRigidity`'s order-six reading, so a witness
would be a second six-point two-graph with empty aligned family outside its
complement pair.

**Why it is worth recording.** If a witness exists the hypothesis is sharp and
the paper can say so; if none exists the theorem holds on six points and the
hypothesis is an artifact of the proof route. Either answer is a strictly better
sentence than the current one.

**Route if promoted.** Two-graphs on six labelled points are the `2^10`
switching classes of graphs on six vertices; computing the aligned family of
each and grouping by it is immediate, and a positive answer would then need a
Lean witness rather than a Lean search.

**Not what was sought:** the obligation was faithfulness at the manuscript's
quantifier range, which is proved.

**Status:** graduated -> C880, `notes/clebsch-tasks/c880-aligned-query-complexity.md`.

---

## 2026-08-07 — the middle-degree Hodge sign is what turns a matching bijection into a two-graph

**Observation.** A one-factorization of the complete graph on six labels induces,
for each triple, a bijection from the triple to its complement: the three
matchings meeting the triple in an edge each also meet the complement in an
edge, and the leftover cross edges pair the two triples. The sign of that
bijection, read in the increasing orders of both triples, is *not* a two-graph:
measured on all six one-factorizations, it violates the four-point identity. It
becomes one exactly after multiplying by `(-1)^{σ(S)-3}` for `σ(S)` the sum of
the labels of the triple — the same sign that the middle-degree Hodge star
carries in `RelativeConicArcs.ClebschMiddleExterior.hodgeSign`, proved there to
be minus one to the inversion count of the listing of a triple before its
increasing complement. With that factor every one-factorization gives a
two-graph, and the six give exactly the six coloured-triangle coordinates.

**Why it is worth recording.** The orientation convention of the middle exterior
power and the sign convention of the coloured-triangle construction are treated
in the manuscript as two separate normalizations. This says they are one: the
Hodge sign is not a convention chosen to make the exterior formula come out, it
is the obstruction cocycle that makes the matching construction a two-graph at
all. That suggests a shorter route to the four-shadow agreement than the
matching-expansion computation currently used.

**Route if promoted.** State the complementary triangle colouring for an
arbitrary one-factorization, prove the four-point identity for it directly from
the Hodge sign's parity identity `hodgeSign_mul_complement`, and see whether the
middle-exterior diagonal identity `(K_T)_{SS} = 4 ε_T(S)` then falls out of the
matching structure rather than out of the twenty-term expansion.

**Not what was sought:** the obligation was the outer matching-frame
identification for the six labelled factorizations, which is proved in
`RelativeConicArcs.ClebschOuterMatchingFrame`.

**Status:** open, unpromoted.

## 2026-08-07 — the moment functional's characterization is Stein's identity for the Gaussian

**Provenance.** Formalizing the moment functional of the harmonic realization
route in `RelativeConicArcs.SphericalMomentFunctional`.

**Was I looking for this?** No. The obligation was to prove that the
integration-by-parts recursion together with `N(1) = 1` determines the
functional, because that uniqueness is what makes orthogonal invariance free.
The framing below is a side observation about what the uniqueness statement is.

**Observed.** `eq_gaussianMoment_of_recursion` says that a linear functional with
`L(1) = 1` and `L(xᵢ p) = L(∂ᵢ p)` is the Gaussian moment functional. Read
measure-theoretically that is exactly Stein's characterization of the standard
Gaussian: the Gaussian is the unique probability measure with
`∫ xᵢ f = ∫ ∂ᵢ f`, and the operator whose kernel it characterizes is the
Ornstein--Uhlenbeck generator. The Lean development proves the polynomial shadow
of that characterization by induction on degree, with no measure theory.

**Why it is worth recording.** The declared trust boundary of the harmonic route
is that the defined functional is the normalized surface integral. This suggests
the boundary has a second, possibly cheaper crossing: identify the functional
with the Gaussian expectation through Stein's characterization on polynomials,
then pass to the sphere by polar decomposition. Mathlib carries the Gaussian
moments; whether it carries enough of the characterization to make that route
shorter than the direct monomial computation is unchecked.

**Evidence:** REASONED for the framing; LEAN for the polynomial statement.

**Status:** open, unpromoted. The surface-integral identification remains the
declared boundary and is unstarted either way.

## 2026-08-07 — the thirteen in the zonal Gram identity is the degree read twice

**Provenance.** Proving `gaussianMoment_zonalHarmonic_mul` and its normalized
form in `RelativeConicArcs.ZonalHarmonicDegreeSix`.

**Was I looking for this?** No. The obligation was the degree-six identity
`M(Z_u Z_v) = P₆(u·v)/13` that the manuscript's Gram step needs. The general
degree pattern below fell out of the shape of the proof.

**Observed.** Nothing in the landed proof is special to degree six. For a zonal
form of degree `d` normalized by `P_d(1) = 1`, the same two apolar clauses give
`N(Z_u Z_v) = (2d-1)‼ · P_d(u·v)`, and dividing by `(2d+1)‼` leaves
`M(Z_u Z_v) = P_d(u·v)/(2d+1)`. At `d = 6` these are `11‼ = 10395` and
`13 = 2·6+1`. The manuscript reads the thirteen as `dim H₆`; the proof produces
it as `2d+1`, and the two readings agree because the degree-`d` spherical
harmonics on the two-sphere have dimension `2d+1`.

**Why it may matter.** Two things. First, the manuscript's `1053 = 13·81` factor
is then a statement about the degree alone, not about the icosahedral
configuration, which is worth saying once in the prose. Second, the harmonic
restriction generalization queued as C813 asks for exact restriction scalars at
other degrees; the landed modules are degree-generic except for the explicit
degree-six coefficient table, so that task can reuse them rather than rebuild
them.

**Evidence:** LEAN at degree six; REASONED for general `d`, unchecked in Lean.

**Status:** open, unpromoted. Generalizing the modules to arbitrary degree is not
needed by any current row.

## 2026-08-11 — the near-conference two-graphs at sizes where no conference matrix exists

**Where.** C880 item 5, while proving that conference two-graphs are the exact
minimisers of the aligned-four-set count
(`notes/2026-08-11-c880-item5-conference-promise.md`, Theorem 4).

**What.** The spectral bound `|A| >= n(n-1)(n-2)(n-6)/96` is attained only when
`S^2 = (n-1)I`, so only for `n = 2 mod 4`. At the other sizes the minimum sits
strictly above it and is attained by a large, structured family: 3024 two-graphs
with `|A| = 5` at `n = 7` against a bound of 2.19, and 4200 with `|A| = 10` at
`n = 8` against a bound of 7. These are the two-graphs whose Seidel spectrum is
as close to two-valued as the congruence permits — minimisers of `tr(S^4)`
subject to `tr(S^2) = n(n-1)` over Seidel matrices.

**Why it may matter.** Minimising `tr(S^4)` at a fixed `tr(S^2)` is the discrete
version of asking for the flattest possible Seidel spectrum, which is the same
extremal problem that governs equiangular line systems at non-conference sizes.
If those minimisers turn out to be the descendants or extensions of the
conference two-graphs at the neighbouring admissible sizes, the aligned-count
functional gives a new and very cheap invariant for separating them.

**Evidence:** COMPUTED exhaustively at `n <= 8`
(`notes/2026-08-11-c880-item5-structure-check.py`); the extremal
characterization itself is PROVED.

**Status:** open, unpromoted. Not needed by C880, whose question is answered by
the `n = 2 mod 4` case. Would need its own row to pursue.

## 2026-08-11 (C908 pass 7): the incidence-cup cokernel is the escape group

**Observation.** On the Fano surface of a smooth cubic threefold,
`C_s ∪ (−) : H^1(F,Z) → H^3(F,Z)` has cokernel `(Z/2)^10`: Clemens–Griffiths
(13.2) exhibit the cup matrix as `2E` with `E` the unimodular polarization
(extraction locus: `notes/2026-08-11-c908-fano-schubert-restriction-extraction.md`
§A5). This is the same abstract group as the C908 escape quotient
`Q_15 = coker(L_5 : ∧^5Λ → ∧^7Λ) = (Z/2)^10` measuring
`H^5(M,Z)/(b^*H^5(J,Z)+tors)`.

**Why it may matter.** If the two `(Z/2)^10`s are canonically identified
under `a_*`/Poincaré duality, the escape group acquires a divisor-theoretic
description internal to `F` (failure of the half-polarization `C_s` to
generate hard-Lefschetz integrally), which could convert the
channel-population question into a statement about the incidence divisor
alone.

**Evidence:** both cokernels COMPUTED/certified separately; the comparison
map is not yet written down.

**Status:** open, unpromoted. Incidental find of the pass-7 literature
extraction; not needed by the pass-7 no-go.

## 2026-08-14 (C913): additivity cannot rescue the eigenvalue count at m >= 2

**Observation.** The m=1 lane proposes that if blowup-centre contributions to
the framed multiplicity `nu_6` add rather than cancel, then stable
irrationality follows for m >= 2 and Yang--Yu--Zhu Question 1.4 is answered.
Additivity gives the opposite conclusion. Take a common resolution
`X x P^m <- W -> P^{m+3}`. With every centre contribution nonnegative,
`nu_6(W) = nu_6(X x P^m) + sum(up-centres)` and
`nu_6(W) = 0 + sum(down-centres)`, so the down-centres must carry at least
`2(m+1)` primitive-sixth eigenvalues. That is satisfiable, not contradictory.

**Why it matters.** For m >= 1 one has `P^4 subset P^{m+3}`, so a cubic
threefold `X` is itself an admissible three-dimensional centre inside
projective space. On the epilogue's own blowup formula a centre with
`nu_6 != 0` contributes, so `nu_6(Bl_X P^5) != nu_6(P^5) = 0` with both
varieties rational: the count is demonstrably not a birational invariant in
dimension >= 5. Nonnegative additivity makes this worse rather than better,
because it removes the only way the centre terms could have cancelled.

**Consequence.** The missing ingredient at m >= 2 is not additivity but a
marking that annihilates centre-carried packets while keeping the packet
carried by a point of the common open. That is exactly the Gamma point row of
the C913 manuscript: classes supported on an exceptional locus are
Euler-orthogonal to the skyscraper of a common-open point, which is why
detection replaced counting.

**Evidence:** REASONED from the epilogue's own centre-vanishing statement
(`papers/cubic-stabilization-m1/sections/04-one-step.tex`, centres of
dimension at most two have `nu_6 = 0`) plus the codimension bound; the exact
multiplicity contributed by a cubic-threefold centre is not computed here.

**Status:** open, unpromoted. Incidental; raised by the m=1 lane, corrected
here. No new identifier: any successor work belongs to the existing
higher-stabilization quantum task.

## 2026-08-14 (C913): Bl_0(Theta) as a candidate replacement endpoint

**Observation.** The C913 criterion is endpoint-agnostic: Section 9 closes with
the remark that any variety whose Gamma point row is nonzero on a
formal-monodromy primary packet supplies another application of
`thm:birational-point-primary`. Bayer--Beentjes--Feyzbakhsh--Hein--Martinelli--
Rezaee--Schmidt (arXiv:2011.12240, Geometry & Topology 2024, Thm 7.1) realize
`M = Bl_0(Theta)` for a cubic threefold as a moduli space of stable sheaves in
the Kuznetsov component. That makes `M` a named candidate endpoint rather than
a hypothetical one.

**What would be needed.** A small quantum connection for `M` with an identified
formal-monodromy packet, and a point-row coefficient on it -- the exact analogue
of `lem:cubic-central-charge` plus the Barnes step. Nothing of the kind is
available for `M`, and the moduli description alone gives no quantum
connection. This is a long-range lead, not a queued task.

**Why the rest of the C908 asset does not feed C913.** Recorded so it is not
re-litigated: the C913 invariant is read entirely off the small *even* quantum
connection and the Gamma framing on topological K-theory, while the C908 asset
(integral `H^3(M,Z)`, the saturation of `Theta ^ ^3 Lambda` inside `^5 Lambda`,
the rank-ten escape group, the `(Z/2)^10` shadows of `H^3(X,Z) (x) F_2`) is
odd-degree lattice data on an auxiliary variety. For a cubic threefold `H^3`
contributes nothing to the small even quantum connection, so there is no channel
into the transport machinery, the endpoint contrast, or the threshold
hypotheses. C913 also advertises independence from decomposition-of-the-diagonal
and integral Hodge obstructions, which importing that asset would blur. Its
natural consumer is the cycle-theoretic companion, which already argues by
integral lattice saturation on the intermediate Jacobian.

**Evidence:** REASONED from the C913 manuscript and the relayed C908 summary;
the BBFHMRS locator is taken from that summary and is NOT independently verified
here, and no quantum-cohomology computation for `M` was attempted.

**Status:** open, unpromoted. Incidental; surfaced when the C908 lane asked
whether its asset helps C913. No identifier allocated.

## 2026-08-18 (C918): a resolving DOI badge can still point at a pre-retitle record

Verifying that a Zenodo badge returns HTTP 200 does not establish that it names
the paper the badge sits next to. Paper V's badge DOI `10.5281/zenodo.21895531`
resolves, but the record it resolves to is titled *The Golden Companion
Correspondence* and archives a zip whose filenames are the retired
`golden_companion_*` ones. The cause is ordinary and will recur across the
series: the GitHub release that triggered the deposit was tagged 2026-08-10, and
the retitle commits landed 2026-08-11, so Zenodo froze the pre-retitle metadata.
Paper IV's deposit shows the same lag in milder form — its record title
("Minimum-word reconstruction of PG(2,13) from a binary conic code") is a
descriptive earlier phrasing rather than the published title.

**Evidence:** MEASURED. `https://zenodo.org/api/records/21895531` returns
`title` = "The Golden Companion Correspondence", `version` = v0.1.0, `conceptdoi`
= `10.5281/zenodo.21895530`, single file
`tavisrudd/chordal-conference-reconstruction-v0.1.0.zip`; the GitHub releases API
for the same repository reports exactly one release, `v0.1.0`, created
2026-08-10T13:23:13Z; the retitle commits are `e5d7ab8` and `a8ee939`, both dated
2026-08-11 in `~/src/math-papers/chordal-conference-reconstruction`.

**Status:** open, unpromoted. Incidental; surfaced while confirming the DOI
supplied for the Paper V badge. Suggests a cheap standing check at release time —
compare the Zenodo record title against the manuscript title for every deposited
paper — but no identifier is allocated and no sweep was run.

## 2026-08-19 — Paper III's public-vocabulary gate scans every allowlisted `.tex`, not just prose files

**Context:** noticed while replaying `papers/clebsch-passages/verification/verify_release.py`
after inserting the C919 programme coda.

**Observation:** `check_public_vocabulary` compiles a `Paper\s+III` pattern
(case-insensitive) and applies it to every allowlisted file with a `.md`, `.tex`,
`.json`, `.py`, or `.sha256` suffix, plus `Makefile`. The manuscript therefore
cannot contain the literal string "Paper III" in any spacing that a regular
space matches. The new coda passes only because its cross-references are written
`Paper~V` and `Paper~IV` with ties, and because the map boxes carry bare Roman
numerals. A future edit that writes "Paper III" in ordinary prose would fail the
release gate rather than a prose review, and the failure message would name the
manuscript rather than the vocabulary rule.

**Evidence:** MEASURED. The gate is at `verification/verify_release.py:54-77`;
the run on 2026-08-19 reported `FAIL [superseded paper name in README.md]` after
`PASS [release allowlist: 60 files]`, so the allowlist check saw the new
`sections/09-programme-coda.tex`.

**Status:** open, unpromoted. Raises the question of whether the tie-versus-space
distinction is the intended enforcement boundary, since it makes a typographic
choice load-bearing for a release gate. No identifier allocated.

## 2026-08-19 — Paper IV's evidence verifier stops on a Lean path that is not in the repository

**Context:** noticed while running `papers/q13-passant-code/verification/verify_evidence.py`
to confirm C919's manuscript edit had not disturbed Paper IV's gates.

**Observation:** the verifier raises `FileNotFoundError` for
`lean/RelativeConicArcs/PassantCodeQ13/StructuralUpgrade.lean`, so it never
reaches any evidence check. The failure is independent of the manuscript and
predates C919; it means Paper IV currently has no runnable local evidence gate,
which is worth knowing before C834 or C857 report on that surface.

**Evidence:** MEASURED. Direct run on 2026-08-19 from
`papers/q13-passant-code`, traceback ending in `os.stat` on that path.

**Status:** open, unpromoted. Belongs to C834/C857 if promoted; logged here only
because it was found off to the side of a presentation refactor.

## 2026-08-20 — the recognition theorem's conclusion is an equal-norm tight frame, and its ambient set is four-dimensional

**Context:** noticed while running C816 work item 1, the priority audit of
`thm:triangle-pfaffian-recognition`, when deciding which frame literature the
audit had to cover. The audit was looking for predecessors, not for a reading of
the theorem's conclusion.

**Observation:** for real symmetric hollow `A`, the condition `A^2 = lambda I` is
equivalent to `A/sqrt(lambda) = 2P - I` where `P` is an orthogonal projection of
rank `n/2` with every diagonal entry `1/2` — equivalently, the rows of any
factorization of `P` form an equal-norm tight frame of `n` vectors in
`R^(n/2)`. At order six the solution set therefore has dimension at least four:
`dim Gr(3,6) = 9` minus the at most five independent constant-diagonal
equations, the trace being automatic. It is nonempty at the conference point,
where all entries are nonzero, an open condition, so weighted non-conference
solutions of `A^2 = lambda I` with no vanishing entry exist in abundance. This
is much larger than the proportionality locus, which Theorem D pins to the
scaling line at either oriented golden representative.

**Evidence:** REASONED, from `P = (A/sqrt(lambda) + I)/2` and a dimension count;
the frame reading is standard, but no source consulted in the audit states it
for this equation. A floating-point construction of a hollow involution of order
six with off-diagonal moduli spread over two orders of magnitude was run as a
sanity check and is not retained as evidence.

**Status:** open, unpromoted. The audit report
`notes/2026-08-20-c816-recognition-theorem-literature-audit.md` carries the
manuscript-facing consequence as a recommendation to C816's owner: the boundary
sentence after the theorem should name the weighted solutions of the
*proportionality*, not of `A^2 = lambda I`. Whether the frame vocabulary itself
enters the manuscript is C816 work item 4's decision. No identifier allocated.

## 2026-08-20 — `ring` needs `CharZero` to rationalize a numeral inverse, so denominators, not instances, are what pin an elimination certificate to characteristic zero

**Provenance:** C929, while relaxing `[CharZero K]` on the Golden cubic node
classification. Expected the instance to be inherited boilerplate on the
`linear_combination` identities; it was not.

**Observation:** Mathlib's `ring` normalizer turns a numeral inverse such as
`(1 / 60 : K)` into a rational coefficient only when it can find a `CharZero`
instance — `Ring.RatCoeff.inv` takes `czα : Option Q(CharZero $α)`. Without one it
treats the inverse as an atom and `linear_combination` fails. So a certificate
with rational coefficients silently carries a characteristic-zero requirement that
has nothing to do with its mathematics. The repair is to clear the certificate by
its common denominator, prove `(N : K) * target = 0` with integer coefficients,
and divide once at the end, which isolates the characteristic input to the single
step where it belongs.

**Why it may matter:** any other generated certificate family in this repository
that carries `[CharZero K]` may be characteristic-free for the same reason, and
the same denominator-clearing trick would free it. The elimination generator now
asserts each clearing factor is `2^a 3^b 5^c` and fails otherwise, which is a
pattern worth copying.

**Evidence:** VERIFIED — the reworked generator's output builds green through the
guarded queue with no `sorry` and no compiled-evaluation axiom, and the resulting
theorem instantiates at `ZMod 11`.

**Status:** open as a lead for other certificate families; no identifier
allocated. See `notes/2026-08-20-c929-node-classification-characteristic-generalization.md`.

## 2026-08-20 — the conference triangle cubic is a trace form, and its singular locus is a diagonal condition on `B D B D B`

**Provenance:** C926 (Paper V mod-11 node-count certificate), while looking for a
structural alternative to the Gröbner completeness computation. Not found in time,
and the task shipped the computation instead.

**Observation:** for a hollow symmetric conference matrix `B` of order six and
`D_x = diag(x_0,...,x_5)`, the triangle cubic is a trace form,

    c(x) = (1/6) tr((B D_x)^3),

because the vanishing diagonal of `B` kills every degenerate index pattern in the
expansion of the trace. Differentiating gives

    d c / d x_m = (1/2) (B D_x B D_x B)_{mm}.

Restricted to the augmentation hyperplane `sum x = 0`, the singular locus of
`{c = 0}` is therefore the projective locus where the diagonal of `B D_x B D_x B`
is a constant vector — a five-condition system with `B^2 = 5I` available as an
extra relation, rather than five unrelated quadrics.

**Why it may matter:** the mod-11 exactness certified in C926 is currently
machine-delegated at exactly one step, the dimension-and-degree computation. The
trace form is the obvious handle for replacing that step by a structural argument,
uniformly in the characteristic and independent of the order-six case, since
`B^2 = 5I` and hollowness are the only inputs used above. It would also give the
characteristic-zero node count of the rigidity paper a second, self-contained
proof.

**Evidence:** REASONED and spot-checked. Both identities were derived by hand and
then confirmed over the integers at random points for the pentagon-normalized `B`
of `conference_node_completeness.py`; that spot check was a throwaway run and is
not retained in the committed bundle.

**Status:** open, unpromoted, no identifier allocated. Nothing in Paper V depends
on it; the committed certificate stands on its own.

## 2026-09-07 — the extension-field trace cubic is the most magic cubic phase state on its qudits, and the Clebsch states sit just below it

**Provenance:** C1099 Test 1 (stabilizer Rényi magic of the Clebsch phase states), while
building the comparison rows; the trace cubic was not among the resources the card asked
to compare.

**Observation:** for `F(u) = Tr_{F_{p^k}/F_p}(u^3)`, the Hessian bilinear form at `v` is
`(x, y) ↦ 6 Tr(v x y)`, nondegenerate for every `v ≠ 0`, so every nonzero Hessian has rank
`k` and `Σ_P |<P>|^4 = 2 - p^{-k}`: its `M_2` is within `10^{-5}` of the pure-state maximum
`log((p^k+1)/2)`. Among diagonal cubic phase states it is the maximum, since `M_2` is a
function of the Hessian-rank distribution alone (C1099 report, section 1). The Clebsch
states reach `92.2 %` and `98.2 %` of the bound at p = 7 and 11.

**Why it matters:** the rank-census Waring bound only forces `r ≥ 2p - 3` cubes for the
trace cubic, so a balanced signed `2p`-term decomposition, hence a `[[2p, p-1, 2]]_p` code
whose transversal signed cubic is the maximally magic gate, is not excluded.

**Evidence:** REASONED and computed (`test1_magic.py`, exact rationals).

**Status:** open, unpromoted; recorded as ledger item 1 of the C1099 report. Literature
check the same day (`notes/2026-09-07-c1099-lit-check-magic-of-phase-states.md`): the
state is Alltop's MUB fiducial (Klappenecker–Rötteler 2004 over `F_{p^n}`), and its exact
`M_2 = log(D^2/(2D-1))` is the conjectured multi-qudit maximum of Knipfer et al.
(arXiv:2607.07197); the stabilizer-entropy reading and the realizability question are ours.

## 2026-09-07 — `PGL_2(p)`-orbit pairs of conic matchings with equal signed moments through order three

**Provenance:** C1099 Test 3(a) orbit-pair search (`c1099 orbits 11`, `c1099 orbits 13`),
while looking for pairs with equal moments through order two only.

**Observation:** at p = 11 (orbit size 660) and p = 13 (orbit size 1092) many pairs of
`PGL_2(p)`-orbits of perfect matchings have `μ_1 = 0` and equal nonzero `μ_2` and `μ_3`
(82 and 8434 flagged pairs). By the memo's section 9.3 mechanism such a signed
configuration admits a transversal degree-four phase provided the signed `μ_4` is nonzero,
which was not checked. The codes would be long (`2 · 660`, `2 · 1092` positions) with affine
rank 15–16 and 22, so few logical qudits per physical qudit.

**Evidence:** COMPUTED for orders 1–3 (`out/orbits11.txt`, `out/orbits13.txt`); order 4
unverified.

**Status:** open, unpromoted, no identifier allocated.

### 2026-12-09 — Fricke duality on X₀(3) and the ten- versus six-oscillator contrast

**Provenance:** C1422, answering "what arithmetic tools can the icosahedral-cubic-pencil paper import
into the Clebsch contexts"; Hauptmodul z of `papers/icosahedral-cubic-pencil` (prop:hauptmodul) and
the C1421 check that the rows of B in `conference-noise-metastability` are the ten nodes of the Segre
cubic (notes/C1421/checks/check_wider_clusters.py, part ii).
**Was I looking for this?:** no — the question was which arithmetic tools transfer; the oscillator
paper was not under examination.
**Observed / musing:** the Fricke involution z ↦ 729/z exchanges the two cusps of X₀(3): the Segre
cubic (ten nodes, cusp width 1) and the six-nodal conference cubic (six nodes, width 3). The
oscillator paper finds barrierless, polynomially slow switching for ten conference-coupled
oscillators and Arrhenius switching for six. Is the dynamical contrast a shadow of the cusp
asymmetry (nodes of the two degenerate members, exchanged by Fricke)?
**Why it may matter / strongest question:** a duality would explain why exactly 10 and 6 appear and
predict a "Fricke partner" for any other conference-coupled system attached to a pencil member.
Cheapest discriminator: whether the six-oscillator energy landscape's critical set is the six nodes of
the conference cubic in the same way the ten-oscillator ground states are the Segre nodes.
**Evidence:** OPEN
**Status:** open lead

### 2026-12-09 — Bring's curve on the Segre member, and its elliptic factor at z = −2 on X₀(3)

**Provenance:** C1422, Tavis's question whether "Bring's curve: old and new" is of interest;
exact check notes/C1422/bring/bring_jfactor.gp (PARI 2.17.3).
**Was I looking for this?:** no — C1422 was closed out at export; this came from an outside reference.
**Observed / musing:** Bring's curve Σx = Σx² = Σx³ = 0 ⊂ ℙ⁴ is the Clebsch diagonal surface (the
section x₆ = 0 of the Segre cubic, our member t = 0) cut by the invariant quadric. Its Jacobian is
isogenous to E⁴ with j(E) = −25/2; on our X₀(3), j(R_z) = −25/2 at the rational point z = −2 and
j(E_z) = −25/2 at its Fricke partner z = −729/2. So the member z = −2 (t² = −9/2) has
J(X) ~ E⁵ over ℚ̄ with Bring's E. Partly forced: E has rational 3-torsion, hence a rational point of
X₀(3). Bring's S₅ is the point stabilizer in S₆; the pencil's S₅ = PGL₂(𝔽₅) is transitive; the outer
automorphism of S₆ exchanges them, and the Segre cubic (Aut = S₆) carries both.
**Why it may matter / strongest question:** is there a geometric correspondence between Bring's
curve and the member z = −2 (for instance through the Segre cubic and the outer automorphism of S₆)
that explains the shared elliptic factor, beyond the forced X₀(3) point?
**Evidence:** CHECKED (j-locations exact); correspondence OPEN. Literature: notes/C1422/bring-curve-lit.md (pending).
**Status:** open lead
**Update 2026-12-09:** literature read done (notes/C1422/bring-curve-lit.md, Braden–Disney-Hogg
arXiv:2208.13692v1, full text): the paper stops at the Clebsch surface (no Segre cubic, S₆, transitive
S₅ or cubic threefolds). Its 3-isogeny E_{5τ₀} → E_{15τ₀} (j = −25/2 → −25·241³/8) is our Fricke pair
z = −2 ↔ −729/2. It records two isomorphisms between quotients of Bring's curve unexplained by S₅
(transposition vs 4-cycle quotient, both j = −25/2; pp. 25, 30, 35): a candidate for S₆ / Segre
geometry. Status: open lead.
**Status update 2026-12-09:** graduated -> C1435.

**Update 2026-12-09 to the entry "Fricke duality on X₀(3) and the ten- versus six-oscillator contrast":**
the series' own placement text (supplied by Tavis) fixes the boundary: both oscillator systems of
`conference-noise-metastability` are indexed by the six-point carrier — six oscillators coupled by an
order-six conference matrix (S up to switching and relabelling), ten oscillators indexed by the ten
3+3 splittings (the ten Segre nodes), the six noise-selected states corresponding to the six points;
the ten-oscillator symmetry is S₆, not A₅, and "the identification concerns the index set only, not
the dynamics". So the Fricke observation is at most an index-level coincidence (the two cusps of
X₀(3), Segre z = ∞ and conference z = 0, index the ten- and six-oscillator systems); the dynamical
contrast is not explained by it, and Fricke is not a symmetry of either system. Status: open lead,
downgraded to index-level only; retire unless a dynamical mechanism is proposed.

**2026-12-11 — which member does `Sym²U ⊕ Sym²U'` present? (C1436, incidental)**
Provenance: `papers/icosahedral-cubic-pencil/lean/.../SurvivingBlockPresentations.lean`, family 3; slice data from
`verification/generate_block_presentation_certificates.py` (`Block(2, 7)`). The certified `Hom(H, Sym²U ⊗ Sym²U')`
basis tensor has `k = 2` slice supported at the single entry `(1, 1)`, so the 3×3 block `A(x)` has rank one at the
quartic `x = e₂` (`u²v²` direction), which is therefore a singular point of `det A`. The manuscript's remark
`rem:singular-members` says only that this member is "the Segre or the conference cubic" (fixed by `t ↦ −t`).
Evaluating `s`, `c` at the six-point coordinates of `e₂` (or comparing `det A` with `s`, `c` directly) should decide
which, a one-line sharpening of the remark. Status: open lead.

### 2026-12-16 — A minimal dual support may replace cubic isotropy

**Provenance:** C1770, 0ed886c75, 2026-12-16-equality.org, Rigidity,
and the pinned P Lemma 3.3 and Theorem 3.4 equality chain in its audit.
**Was I looking for this?** No. The check was confined to cubic equality.
**Musing:** For degree t>3, try a minimal support B in the dual of
H^(t−1) at equality. The word is a weighted radical word, so the same
kernel argument should give dim H_B=h. The restricted power has a
one-dimensional dual with full support by minimality, hence should be
indecomposable. P Lemma 3.3 would give |B|≥(t−1)h−(t−2)+1 and thus
an MDS radical. Test the product classification on H and H^(t−2).
**Evidence:** REASONED, no higher-degree audit. **Status:** open lead.

### 2026-12-16 — Clifford product splitting from all pure shifts

**Provenance:** Comparing C1770 (0ed886c75) with clebsch-cubic-phase
at ae5b31239, sections/01-trades.tex (normal-forms) and
sections/02-spectrum.tex (pauli-spectrum, product-exclusion).
**Was I looking for this?** No. The question was how the papers connect.
**Observed:** For homogeneous cubic phase states over a prime field p≥5,
a Clifford product cut seems equivalent to a linear direct sum of the
cubic with the same block sizes. Pull back the two Pauli label spaces
to complementary symplectic spaces A,B of dimensions 2a,2b. Expectations
factor in modulus across these spaces. Every pure shift has nonzero
expectation by the rank formula, hence so do its two projections and
every recombination of projections from different shifts. The direct
sum of the two projected shift spaces thus contains no nonzero pure Z
label (uniform amplitudes). It contains the entire pure shift space,
so equals it by dimension. The two parts are isotropic of dimensions
at most a,b, hence exactly a,b. For shifts u,v on opposite parts the
rank formula now gives rk H(u+v)=rk H(u)+rk H(v). Their images meet
trivially, so H(u)v=H(v)u=0. Polarization gives the split. The converse
is a linear change of basis, hence Clifford.

For F_7=4sI+3J the s-axis vector e satisfies ker H(e)=span(e) by
nondegeneracy of I. In a split the kernel decomposes by blocks, so e
lies in one block, forcing the other into that same kernel, impossible.
This addresses the inconclusive six-qudit entropy test. It also lifts
C1770's prime-field logical algebra splitting criterion to Clifford
product cuts of the phase state, without claiming gate extraction.
**Evidence:** REASONED, no independent literature audit. **Status:** open lead.

### 2026-12-16 — Promotion receipts

Minimal dual support (2615b117e) graduated -> C1776.
Clifford cuts from pure shifts (29394634d) graduated -> C1775.
Placement and connections are recorded in C1777.
