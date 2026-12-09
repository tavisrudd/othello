# Common Threads

The papers are grouped by area in the [README](README.md), but several objects and phenomena run
across the areas. This page follows them. It describes connections between the papers; it makes no
claim beyond what the individual papers prove.

## The six-point icosahedral carrier

Let the alternating group A₅ ≅ PSL₂(𝔽₅) act on the six points of P¹(𝔽₅), equivalently on its six
Sylow-5 subgroups or the six axes of the icosahedron. The five-dimensional module of vectors of
coordinate sum zero on these six points carries most of the objects below.

- **The order-six conference matrix.** The six points carry a symmetric conference matrix S with
  S² = 5I, and its golden idempotent (I + S/√5)/2 projects onto two three-dimensional eigenspaces.
  The six axes are six equiangular lines with Gram matrix I + S/√5.
  - *Reconstructing the Clebsch Code from Its Deep-Hole Syndrome Locus* recovers S, the polarity
    and A₅ from the deep-hole locus of the Clebsch code over 𝔽₁₁.
  - *The Clebsch Cubic: Hitchin's Icosahedral Double Cover and Conference-Matrix Rigidity* gives
    four operator realizations of the conference cubic.
  - *Balanced Cuts of Conference Matrices* shows that order six is the unique nontrivial order
    whose balanced cuts are spectrally rigid.
- **The A₅-invariant cubic pencil.** The invariant cubic forms on the sum-zero module form a
  pencil spanned by the Segre cubic and the triangle cubic of the conference two-graph.
  - *Chordal and Conference Cubics: Golden Frame Determinants of the Icosahedral Pencil* shows
    that its two chordal members are the frame determinants of the six axes in the two golden
    eigenspaces.
  - The cubic-threefold papers *Integral Divisor Products on the Nonstandard A₅-Invariant Cubic
    Pencil* and *The Discriminant Resolvent of the A₅-Cubic Pencil* study the smooth members as
    complex threefolds: intermediate Jacobians, gluing packets and CH₀-triviality.
  - The symmetric-fifth-power papers, from *Fano Surfaces of Cubic Threefolds and a Rank-Two
    Selmer Group for the Symmetric Fifth Power of an Elliptic Curve* to *Infinite-Dimensional
    Symmetric-Fifth Griffiths Groups for Almost All Elliptic Curves over Q*, build their Fano
    cycles on members of an A₅-invariant pencil written on the same six coordinates.
  - *Strength-Two Trades and Transversal Cubic Gates* restricts the logical cubic of its qudit
    codes to a chordal member.
- **Codes on the six points.** The Clebsch code [6,3,4]₁₁, the six-point syndrome example of
  *Exact Transversal Logical Groups of Quantum MDS–CSS Codes*, and the Clebsch hexagon used in
  *Frobenius-Equivariant Pair Extension and Robust Repair of Eight-Arcs* are codes and arcs on the
  same carrier.
- **Oscillators.** *Noise Chooses Six States* uses the order-six conference matrix for its
  six-oscillator landscape (twenty minima joined in a dodecahedral graph). Its ten-oscillator
  system is indexed by the ten splittings of six labels into two triples, with S₆ symmetry, and its
  six selected states correspond to the six labels.

## Conference matrices and two-graphs beyond order six

Symmetric conference matrices of order n have eigenvalues ±√(n−1). When n − 1 is not a square
(n = 6) the eigenspaces are golden and irrational; when it is a square (n = 10, 26) the eigenvalues
are integers and binary eigenvectors appear. The order-ten case gives the six binary ground states
of *Noise Chooses Six States*. Two-graphs, the switching classes of these matrices, connect the
conference papers with signed-network models: the order-six and order-ten Paley signings are the
zero-energy jammed states of the Marvel–Strogatz–Kleinberg social-balance model.

## Residual ambiguity as a Galois action

Many results reconstruct an object from partial data and then identify exactly what is lost. The
loss is repeatedly a Galois or Frobenius action:

- the choice between the two golden eigenspaces is a choice of √5;
- global negation of the conference matrix acts as Frobenius on a two-dimensional 𝔽₄-module;
- the residual marking in *Reconstructing PG(2,13), Its Conic, and Polarity from the Minimum Words
  of a Binary Conic Code* is governed by Frobenius on an 𝔽₈-commutant;
- the gluing packet of the A₅-cubic pencil splits into rational and golden sheets.

## Exceptional small fields

A few small fields recur: 𝔽₅ for the six-point action, 𝔽₇ and 𝔽₁₁ for the quadratic trades
B₃/F₇ and H₃/F₁₁, 𝔽₁₁ for the Clebsch code (the unique field order admitting a conic-filling
six-arc), and 𝔽₁₃ for the passant-line code. Over 𝔽₁₁ the twelve points of P¹(𝔽₁₁) are exactly
the points the pencil cuts on its singular quartic. The primes 5, 7 and 11 are exactly
those p > 3 for which PSL₂(p) acts transitively on p points, a theorem of Galois.

## Elliptic curves, binary forms and invariant theory

Elliptic curves enter through intermediate Jacobians of cubic threefolds and the root curves of
the symmetric-fifth-power papers. Classical invariants of binary forms (the catalecticant, Klein's
icosahedral forms, rational normal quartics) appear in the conic-matching and chordal-cubic
papers.

## Degeneracy broken by a finer effect

Several results pick out special configurations that lower-order data cannot distinguish. Weak
noise selects six states from a continuum of ground states because flat basins outweigh narrow
arcs. Balanced cut spectra fix order six among all conference orders. A higher-order or entropic
term does the selecting.

## Method

Across all areas the papers look for cheap witnesses: one local computation amplified by structure,
a single invariant that decides a question, or a certificate checked in place of a search
([Examples of Cheap Witnesses](README.md#examples-of-cheap-witnesses)). Each paper separates prose
proofs, cited inputs, Lean kernel checks, certificate-checked computations and trusted executions
([VERIFICATION.md](VERIFICATION.md)).
