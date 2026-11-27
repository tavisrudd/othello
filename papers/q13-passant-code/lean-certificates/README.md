# Lean certificates for the passant code over F13

This Lake package checks the finite leaves used by the human structural proof of minimum-word
reconstruction of the standard conic plane `XZ-Y^2=0` over `ZMod 13`.  Its
computations record discovery and handle only bulk that has not admitted useful conceptual
compression; they are not the narrative proof.  The package depends on the reusable semantic
definitions in `TavisRuddFiniteGeom.Papers.Q13PassantCode`.

The weight-ten certificate fixes the internal point `(1,0,2)`.  Seven isolated-profile shards
partition by the passant fibre containing three further support points.  Seven cycle-profile shards
partition the unordered pairs of secant-join neighbors by the first endpoint's coordinate index
modulo seven.  `PassantCodeQ13.WeightTen.Aggregate` verifies that these partitions cover both parity
profiles and that their syndrome sets are disjoint.

`PassantCodeQ13.Rank` checks binary row rank 42 for the displayed incidence matrix.
`PassantCodeQ13.SemanticTransports` supplies checked recovery and expansion maps for a
42-column basis and proves that this executable rank is `Module.finrank` of the semantic incidence
map. Rank-nullity therefore gives code dimension 36 in the aggregate gate. The tracked generator
`generate_rank_transport.py` reproduces `PassantCodeQ13.RankTransportData` byte for byte.
The shared `TavisRuddFiniteGeom.Papers.Q13PassantCode.WeightEight` module derives saturation of the seven
base pencils from code membership, identifies the 42 semantic passant-join neighbors with the
three cyclic vertex orbits, checks that tangent holonomy is exactly the displayed adjacency, and
proves the five-clique bound.  Its terminal theorem excludes a normalized weight-eight word once
the classical arc/tangent lemma supplies pairwise passant joins and tangent holonomy one.
The structural version retains that transport but replaces its finite clique leaf by a generic
theta-inequality theorem and a separately hashed rank-28 PSD certificate.  Likewise, the global
weight-ten moment is kernel checked algebraically, while the four line-stabilizer and thirty-three
point-stabilizer leaves are named exact certificates; the older syndrome shards remain an
independent regression check.
The shared `TavisRuddFiniteGeom.Papers.Q13PassantCode.WeightTen` module then treats an arbitrary supported
point of an arbitrary weight-ten word: its seven passant fibres are odd, the complementary joins
are secants, and the support partition forces the isolated `(3,1^6;0)` or cycle `(1^7;2)` profile.
`PassantCodeQ13.AssociationAlgebra` encodes the four binary elliptic relation matrices used by the
orbit-spanning argument as lists of row bit masks, and
`PassantCodeQ13.AssociationAlgebraIdentities` establishes their ranks and squaring identities by
transporting them to the displayed row masks.
`PassantCodeQ13.AssociationTransport` proves once that Boolean parity multiplication is ordinary
matrix multiplication over `ZMod 2`; four one-product relation shards and four orbit shards then feed the concrete
squares and Gram/kernel identities to the computation-free abstract association-kernel spine.
The minimum-word modules expand
one symmetric-stabilizer and three dihedral-stabilizer representatives into four disjoint
91-element kernel orbits, each of binary span rank 36.  At a fixed point, the order-28 point
stabilizer acts transitively on each 14-support slice.  The reconstruction leaf checks pair-color
recovery of passant joins.  Seven first-index residue leaves check every four-subset of the local
extension pool of each of the 4,186 canonically ordered admissible three-point seeds; the largest
non-row pool has ten points.  A symbolic
coverage argument then proves that the intrinsic seven-clique test recovers exactly the 78
geometric rows; the independent replay instead enumerates all 1716 passant seven-cliques.
The theorem-facing gate is now stronger and smaller: concurrence-eight neighborhoods recover the
polarity rows directly, unary degree is constant 56, and the fused concurrence-six color is split
by a pair-derived common-color-seven count.  It also checks the three toric support parities, the
hidden cubic on the `A9` image, and the four-anchor symmetry theorem.  The join and meet axioms of
the normalized 183-point plane are proved rather than checked, from the cross product of two
coordinate triples and the normalization dictionary, in `PassantCodeQ13.PlaneJoin`.

Some terminal theorems still use native evaluation, and the axiom audit reports the
declaration-local native-decision axioms the pinned Lean toolchain emits for them.  No hash is used as a
substitute for checking the incidence semantics or profile coverage.

Replacement of the remaining fixed-point native terminal has begun with a transparent balanced
exact-syndrome classifier.  `MinimumWords.ExhaustionFiveOne` kernel-checks distinguished-fibre shard
zero on both complete meet-in-the-middle half-domains; the generated tree is acceleration data only,
and Lean does not trust its ordering or coverage.  The other six five-one shards and the remaining
three profiles are not yet claimed by this partial packet.

The package does not transport the fixed-point exhaustion to equality of the four projective orbits
with the complete weight-twelve layer, or classify all coordinate automorphisms.  These are
explicit semantic boundaries, not computational claims.

From this package root, the public replay command is:

```sh
nix develop --command lake build PassantCodeQ13.Gates.Main PassantCodeQ13.Gates.AxiomAudit
```
