# Restriction to a monodromy kernel

Of 5 selected proof passages, 5 are fragments. The labels refer to the
parent theorems in `sym5_fano_family.tex`. This inventory covers only the
selected arguments. It makes no coverage assessment of the remaining
manuscript.

| Parent theorem and selector | Selected argument | What remains outside Lean |
| --- | --- | --- |
| 1.1, `thm:cofinite` | In “The two classes”, the restriction for a single nonzero residual combination gives every translation. | The content lemma, monodromy and simplicity inputs, passage to a connected cover and the specialization argument. |
| 1.2, `thm:division-degree` | Two specified residual matrices give irreducibility, a fixed line and residual −I. Lifting −I yields the central element needed for the argument on the **full** Tate kernel. The two power quotients give the sharp field degree. In the rational cohomology plane, precisely the proposed larger lattice becomes integral over one field of that degree. | Occurrence of the residual matrices, the product laws and nonvanishing input, specialization, residual independence and comparison with continuous cohomology. |
| 1.1, `thm:cofinite/saturation` | In rational group cohomology the plane meets the image of integral cohomology in exactly the integral span. | Torsion-freeness of integral cohomology, comparison with Galois cohomology and the local conditions. |
| 1.1, `thm:cofinite/inertia` | Each affine inertia map has order p and fixes zero or p of the p⁶ points. | The geometric action, comparison in each basis, ramification and genus estimates, and rational points. |
| `thm:central-proportion` | Select a multiplier and count successful rational parameters, excluding reverse collisions. | Sieve, sign law, specialization, transfer and parity. |

Three selectors refer to the same theorem. The `manuscript_label`
field records its TeX label. A separate `passage_key` distinguishes
the saturation and inertia arguments from the translation argument.

The kernel itself may be noncommutative. The homomorphism
`Translations.kernelHom` uses additive notation on its source and maps
into the additive group of the coefficient module. By
`Translations.mem_kernelImage`, every element of the stable image is
attained by a kernel element. This matters for transitivity.

The first two arguments share the scalar calculation in `Restriction`. We list
its declarations once under Theorem 1.2. Theorem 1.1 uses them through
`Translations`. For the integral step of Theorem 1.2, see `Lift.integral_image`.
This combines joint residual surjectivity and the integral lifting
argument on the same kernel. The conclusion still depends on supplying
the arithmetic objects and their comparison maps.

## Four affine actions

The inertia passage starts at “On the” introducing the affine points
and ends with the identity at ℓ = 7. Write p for ℓ. For each of the
four transvections in `lem:four-inertia` one can choose a basis e₁, e₂
with e₁ fixed and e₂ sent to e₁ + e₂. Indeed take e₂ outside the
fixed line and let e₁ be its displacement. The four bases may differ.
In `FourInertia.bounds` the fivefold product in each such basis
takes values in a common six-dimensional space V. Its compatibility
with that transvection and its nonzero value on five copies of e₁
are hypotheses for each of the four indices.

Write L for one linear part. By `QuinticInertia.linear` the successive
differences of the pure e₂ product fill V. The fifth is 5! times
the pure e₁ product and the sixth vanishes. Hence N = L − 1 has a
one-dimensional kernel and N⁶ = 0. For any translation b the
homogeneous difference sends (x,t) to (Nx + tb,0). Its seventh
power vanishes, so the augmented map raised to p is the identity.
Since L differs from the identity, `AffineInertia.order` gives
exact order p. If a fixed point exists, subtracting it identifies
the fixed set with the kernel of N. Thus `AffineInertia.fixed`
gives either zero or p fixed points. The genus inequality following
the passage uses additional geometric information.

## Residual action on quintics

For Theorem 1.2 use `QuinticDegree.of_quintic` and assume ℓ ≥ 7.
Supply Galois elements u and w. In the residual two-dimensional
action q̄, the matrix U = q̄(u) fixes e₁ and sends e₂ to e₁ + e₂.
The matrix q̄(w) sends e₁ to e₂ and e₂ to −e₁. Thus q̄(w²) = −I.
Supply a five-linear product map into the residual representation A, with
the action law below. Its value v at five copies of e₂ must be
nonzero. `QuinticDegree.dimension` counts T/ℓT and uses the supplied
additive equivalence to recover the dimension six of A.

Write D for the action of U on A minus the identity. By `ProductDifference.top`
the fifth difference of the product at five copies of e₂ + t e₁ is 120 times
the product at five copies of e₁. Thus D⁵v is nonzero, as w carries
it to 120v and ℓ ≥ 7. Also D⁶v = 0. For every subspace containing the
chain v, Dv, …, D⁵v, `FullChain.ranks` uses the growth of successive
kernel intersections to show that the subspace is all of A and
that the fixed space has dimension one. `ChainAction.simple`
identifies D⁵v as a generator of that line.
Every nonzero invariant subspace meets that line and therefore
contains v by the action of w. This proves irreducibility over 𝔽_ℓ
in `ChainAction.simple`. The span of the products contains every
difference along the orbit and hence the full chain. This gives the
spanning conclusion of `QuinticAction.criteria`.

The motivation is the binary quintic calculation in
`sym5_fano_family.tex` immediately after the proof of `lem:four-inertia`. Absolute simplicity in
that passage lies outside this comparison. The audited proof of
Theorem 1.2 uses irreducibility over the prime field together with
the fixed line. In `Joint.full_image_of_fixed_line`, an equivariant
map preserves this line. Its scalar there extends to all of A by
irreducibility. This is `Separation.scalar_of_fixed_line`.
The variant `Joint.full_image_of_independent` takes the scalar
endomorphism condition directly. The diagonal in
`Separation.diagonal_obstruction` illustrates why showing that each
projection is onto would leave a gap.

On the chosen kernel write f = t and h = s. The class of t is nonzero,
so the single-copy theorem gives surjectivity of f. The inclusion
ker f ⊆ ker h would give an equivariant
factorization and hence h = c f. The common restriction calculation then
gives c • [t] = [s], contrary to independence. Without the inclusion,
h(ker f) is the whole module by irreducibility. One can therefore change
the h-value while leaving the f-value fixed.

## Lifting minus the identity

The proof of Theorem 1.2 starts from an element acting by −I modulo ℓ.
`MinusPower.powers` shows that its ℓⁿ-th power acts by −I modulo ℓⁿ⁺¹.
The sets of elements acting by −I to successive depths are nested,
closed and nonempty.
Compactness supplies one element in their intersection. Separation
by all reductions makes its action exactly −I in `TateImage.lift`. This element has
central image in the full Tate action. The argument uses oddness
of ℓ to preserve the minus sign.

The intermediate theorem `TateLift.of_residual` uses a continuous
action q by invertible two-by-two matrices and this residual occurrence
of −I. The full kernel is ker q throughout. `FifthAction.Compatible`
expresses the action on a spanning family of five-linear products.
For D equal to q(g) or its reduction, applying D to all five inputs
gives the action of g on the product multiplied by det(D)². This
accounts for the inverse determinant square in the twist.

Supply the product law separately on T and the residual module.
The spanning hypothesis on the integral product remains external. At I
it gives trivial action on the full kernel. At −I the determinant is
one and five minus signs give negation. Centrality in q(G) follows
from the scalar matrix itself. This argument leaves the construction
of the two product maps and their arithmetic interpretation external.

## From residual to integral translations

For the integral step the source group G is compact, q is continuous and
its target is T₁. Thus ker q is closed and compact. It acts trivially on
both coefficient modules. On this kernel the two continuous integral
cocycles give a continuous additive homomorphism into T². Its image is
closed because T is Hausdorff.
Integer multiples of each image vector lie in this additive subgroup.
By continuity and density, every ℓ-adic integral multiple also lies in it.
Thus the image is a submodule.

Supply an additive equivalence from T/ℓT to M. Agreement with the
residual cocycles is only required on ker q. By `Lift.same_reduction_iff`
equal reductions mean precisely that the difference belongs to ℓT.
Using the same kernel element in both coordinates gives every vector
modulo ℓ in T². Finite generation of T over the ℓ-adic integers allows
Nakayama’s lemma to give all of T².

## Adapting the two lattice bases

In `ElementaryDivisors.adapted`, N corresponds to Λ and M to Λ′. Give
a basis of N with two elements, assume M is torsion-free over the
ℓ-adic integers and assume the quotient M/N is finite. Multiplication
by its order embeds M in N. This proves finite generation and equality
of ranks, so one can apply Smith normal form. Absorb the unit factors
into the basis of M to get bases y of N and w of M satisfying

    yᵢ = ℓ^{aᵢ} wᵢ,    |M/N| = ℓ^(a₁ + a₂).

Lean numbers the two coordinates 0 and 1. Either exponent can be zero.
The adapted basis y can differ from the one supplied at the start.
`AdaptedBasis.order` uses the same exponents for the two target
quotients of the rank-six lattice. Their product has order |M/N|⁶.

## Changing the cocycle basis

Start with `Transport.of_independent`. The original basis E of N
carries the supplied cocycles b,c. On ker q the comparison map must
send the reductions of b,c to the values of the two residual cocycles
representing independent classes. Extend b,c linearly to a family B
on N. For each fixed n, expanding n in the two basis vectors proves
continuity of B(n).

`BasisTransport.realizes` proves that for every linear map L from N to T,
one element g of C realizes **all** its values. Indeed joint attainment
gives g with the desired values on E. The two linear maps n ↦ B(n)(g)
and L therefore agree. Prescribing the values of L on the adapted basis
y gives joint attainment for B(y₁), B(y₂) on the same full kernel.
This argument needs no new residual independence hypothesis on y.

## From the integral image to the degree bound

Start with `Degree.degree_of_independent`. For a Galois extension Ω/ℚ
and a finite intermediate field K, the Lean argument takes H to be the subgroup
fixing K. The manuscript writes H for Gℚ/C, where C is the kernel of the
full elliptic Tate action. The extension K/ℚ need not be Galois.

`Denominators.IntegralOver` asks that the divided class in ordinary
rational group cohomology over H equal the image of an integral
representative. Their difference is a coboundary with a witness in V.
Each element of C fixes every such witness because a power of ℓ takes
it into the lattice. The power may be larger than the one used to divide
the class. It follows that on C ∩ H each integral cocycle has zero
reduction modulo its corresponding power of ℓ.

The two quotient maps take the integral image onto W. When C ∩ H maps
to zero, the order of W divides [C : C ∩ H]. Normality of C lets each
element of the join of C and H be written as a product ch. Thus the
cosets of H inside that join have representatives in C. The resulting
index divides [G : H]. This step uses neither normality of H nor
finite index of C. As a separate control,
`IndexExample.nonnormal_stabilizer` takes the stabilizer of a point in
the symmetric group on three letters. It is nonnormal. Both its index in
the symmetric group and its relative index in the alternating group are
three.

For a free lattice of rank d, `PowerQuotient.card_pair` gives the order
of W as (ℓ^(a₁ + a₂))^d. A zero exponent gives a trivial quotient in
that coordinate. The index of the fixing subgroup equals [K : ℚ] by
`IntermediateField.finrank_eq_fixingSubgroup_index`. With d = 6 this
gives both divisibility and a lower bound once the paper’s lattice
index s is identified with ℓ^(a₁ + a₂). The abstract basis calculation
provides this equality, and the linear family supplies the cocycles
on that same basis.

## Attaining the degree for the chosen pair

`Transport.of_joint` applies `Realization.exists_field` to the transported
pair B(y₁), B(y₂). The resulting field K works for all rational coefficient
pairs at once. Its degree divides that of every finite intermediate field
L admitting integral representatives for the divided pair. All fields lie
in the same ambient Galois extension. `Sharp.sharp_degree` gives the
degree statement separately for cocycles already in adapted coordinates.

The common zero stabilizer consists of g for which B(y₁)(g) and
B(y₂)(g) vanish modulo the respective powers of ℓ. By the cocycle law, two
elements x,y have the same residue pair exactly when x⁻¹y lies in
this subgroup. `Stabilizer.cosets` therefore gives a bijection of its
left cosets with W, using the simultaneous attainment already proved
on C. No normality of the stabilizer is needed.

In `Realization.exists_field`, simultaneous surjectivity on the ambient
group already suffices. A surjective continuous cocycle exhibits T as
a compact image. Multiplication by each power of ℓ is then a closed
embedding since T is free and Hausdorff. This makes the common zero
stabilizer closed and gives a continuous inverse on each power image.

The fixed field of the stabilizer has degree s⁶ in rank six. The predicate
`Realization.Divided` records both a continuous integral cocycle with the
pointwise division identity and equality in rational cohomology.

## Testing the exact lattice

In the transport argument, take α and β in the **adapted basis y of N**
before dividing the two directions. The criterion for
integrality is ‖α ℓ^{a₁}‖ ≤ 1 and ‖β ℓ^{a₂}‖ ≤ 1. The scaled
coefficients α ℓ^{a₁} and β ℓ^{a₂} are the coordinates in the divided basis w.
`Transport.coordinates_iff` identifies the bounds with existence of an
element of M with those two scaled coordinates in w. The separate
`ExactLattice.criterion` takes the joint image on C, the stabilizer and
the divided witnesses as inputs. It does not require Ω/ℚ to be Galois.

The manuscript rules out additional integral directions by applying
the degree bound to a larger lattice. Lean tests the two coordinates
directly. Choose an element of the full kernel C giving the integral
pair (ℓ^{a₁} x, 0) for an arbitrary x in T. It belongs to the common
stabilizer. The analogous choice (0, ℓ^{a₂} x) isolates the other
coordinate. Coboundaries vanish on these elements, so integrality
forces each scaled coefficient to preserve the lattice.

Here j must respect multiplication by ℓ-adic integers. If a multiplier
preserving the lattice had norm greater than one, its inverse would
have norm less than one. Applying the inverse to a lattice preimage of
the multiple of a basis vector forces one coordinate times that inverse
to equal one, which is impossible. This is `Multiplier.norm_le_one`.
Conversely, continuous addition and scalar multiplication on T let the
two scaled coefficients combine the divided representatives.
`Combination.Integral` allows equality of classes in ordinary rational
cohomology. `Witness.Pointwise` gives the stronger conclusion that the
combination itself is the image of a continuous integral cocycle.

## The lattice inside rational cohomology

Let X,Y be the rational classes of b,c, let P be their rational plane and
let Λ be their ℤ_ℓ-span. Start with an ℤ_ℓ-submodule M in H¹(G,V)
containing Λ and set N = Λ.submoduleOf M. The index s is the cardinality
of M/N. Finiteness of this quotient forces M into P, since s times any
element of M belongs to Λ.

`TateLift.of_residual` now applies `Overlattice.of_independent`. The latter
derives joint attainment on the kernel. `Overlattice.of_joint` then
uses the independence proved by `Saturation.of_joint` to construct a
basis of N over the ℓ-adic integers. `PlaneClasses.represents` identifies the class of
B(n) with n in H¹(G,V) for every n in N. This turns the coordinate
criterion into an assertion about membership in M itself.

`FieldRestriction.res` is the map on H¹ induced by subgroup inclusion.
At the subgroup fixing L, `FieldRestriction.IntegralAt` means that
the restricted class lies in the image of ordinary integral H¹.
`FieldRestriction.res_class` computes restriction on cocycles.

The fields in Lean are intermediate fields of the fixed Galois extension
Ω/ℚ. Taking Ω to be an algebraic closure of ℚ includes every number
field up to a choice of embedding.

Every finite intermediate field L over which each class in M becomes
integral has degree divisible by s⁶. There is a single field K of that
degree for which every class x in P satisfies the equivalence

    x restricts to an integral class over K  ↔  x ∈ M.

For every x in M, `FieldRestriction.ContinuousAt` also provides a continuous
integral cocycle representing the restriction of x over K. The equalities
of classes are in ordinary group cohomology.

The comparison reaches the final proof sentence. Identifying the input
cocycles with the normalized Abel–Jacobi classes remains external.

## Saturation on the original group

The third passage ends at “nonzero residual relation.” The next sentence
begins the local argument. The paper deduces torsion-freeness of integral
cohomology and clears a minimal denominator. Lean instead uses the full
joint image on a subgroup C acting trivially on T. This stronger input
lets us test both coefficients separately.

`GlobalClasses.onH1` is the additive map on ordinary group cohomology
induced by the coefficient inclusion. The proof works with its image
and needs no injectivity on cohomology. Rational coboundaries vanish on
C. Thus the values (x,0) and (0,x) test independence and force both
coefficients of an integral class to carry every lattice vector back
into the lattice. The norm bound of `Multiplier.norm_le_one` applies
to each coefficient. Conversely, coefficients of norm at most one
give a continuous integral combination of the two cocycles.

`Saturation.of_joint` proves the intersection equality for a finite
free lattice of any positive rank. In rank six, `Saturation.of_independent`
uses `Lift.integral_image` to supply that joint image from independent
residual classes with the representation and comparison hypotheses
above. These are conditional statements in ordinary group cohomology.
The continuous witnesses do not establish the Bloch–Kato local conditions.

## Read a comparison

Run from the paper root with Python 3.11 or later.

```sh
python3 -B lean/verification/review_claim.py thm:cofinite --types
python3 -B lean/verification/review_claim.py thm:division-degree --types
python3 -B lean/verification/review_claim.py thm:cofinite/saturation --types
python3 -B lean/verification/review_claim.py thm:cofinite/inertia --types
python3 -B lean/verification/review_claim.py thm:central-proportion --types
```

The reader checks the sources before showing the paper and Lean conclusions,
assumptions and proof routes. It reports manuscript locations, the SHA-256
of the TeX file and each Lean declaration's location. Omit `--types` for
a shorter view. The optional types and axiom lists are recorded outputs.

The TeX source has no formal annotations. The checker uses the existing
labels and named detached proofs, with the passage boundaries recorded
in `check_formal_artifact.py`. The claim map records the logical inputs for
these passages. In `dependency-graph.dot`, the edge from `lem:content`
records the independence input to the first argument. The edge from `lem:four-inertia`
records the geometric transvections. The edge to `thm:division-degree`
records the use of residual independence on the fibres retained in the
proof of Theorem 1.1. It does not assert that the first Lean fragment
proves this input. The graph has one node per theorem. The saturation
passage uses independence from earlier in the same proof and has no
additional labelled input. The three edges to `thm:central-proportion`
record the sign calculation (`prop:root-number`), cofinite specialization
(`thm:z-cofinite`) and Fricke identification (`prop:zline-fricke`).
These abstract arguments call for no separate
literature or computation registry entries. The external arithmetic and
geometric inputs are described in the rows.

## Check the correspondence

```sh
python3 -B lean/verification/check_formal_artifact.py --source-only
python3 -B lean/verification/test_formal_artifact.py
```

These commands do not run Lean. The tests modify text in memory and use
synthetic output to exercise the log parser. For the actual comparison,
follow `lean/README.md` and set `log` to the full standard output of the
successful audit target. Run from the paper root.

```sh
python3 -B lean/verification/check_formal_artifact.py --axiom-log "$log"
```

The checker compares each recorded axiom list and elaborated type with
the corresponding output of `#print axioms` and `#check @`. The option
`set_option pp.deepTerms true` before the type queries keeps both
conclusions of the degree theorem visible. The checker rejects omitted
terms marked by `⋯` and partial types ending in a semicolon in either
the log or the inventory. The reference
types come from the reviewed solution. No independently authored Lean
target is compared here.

## Review changes

A row binds the parent theorem statement, the selected proof text and the
preceding context in that proof separately. The degree passage starts with the
definition of the full Tate kernel.
Its preceding proof context is empty. The coverage remains a fragment
because the arithmetic inputs are conditional. The digests ignore TeX
comments and normalize whitespace. The declaration digest
includes the source headers and variable context, definition bodies and
recorded Lean types. Review proof changes even when these digests are
unchanged. Only after rechecking the comparison, refresh the affected
passage selector, regenerate the graph if its inputs changed and repeat both checks.

```sh
python3 -B lean/verification/refresh_claim_digests.py thm:cofinite/saturation
python3 -B lean/verification/dependency_graph.py lean/verification/dependency-graph.dot
```

Use `--all` in place of the selector only when establishing a reviewed baseline.

## Counting the two orientations

For `thm:central-proportion`, read from “A positive proportion” to
the end of the proof in `sym5_fano_family.tex`. The corresponding
Lean result is `CentralProportion.lower`. It gives a lower bound on
the number of distinct rational parameters on the open z-line.

1. Write r = p₁p₂ and r < p₃ < 2r. The progression guarantees
   coprimality with both multipliers. On squarefree inputs the
   Möbius factors for rt and p₃t have opposite signs. With the
   paired sign law this selects exactly one multiplier giving two
   positive signs, for either possible value of W(27).
2. `FrickeBox.bounds` places x/y in [1/2,4]. The paired law is
   used on that fraction once for both endpoints. It need not be
   applied to a second sample in a reversed box. Both reduced
   heights are at most 108rX.
3. Divide the forward parameter by 27 before recovering the
   coprime numerator and denominator. The prime p₃ divides the
   numerator exactly when it is the multiplier. Thus the forward
   parameter recovers (t,y).
4. `FrickeCount.fiber` and `FrickeCount.count` give the general
   bound of two under reversal, including ties and fixed points.
   Here `FrickeSample.apart` gives more. A forward numerator is
   divisible by its multiplier, which exceeds one. Every forward
   denominator is coprime to that multiplier. Equality with any
   reverse endpoint would equate these two integers.
5. `FrickeCount.separated` can therefore charge every input to a
   distinct exceptional or successful endpoint. Discard the pair
   if either endpoint is exceptional. On the remaining pairs a
   zero central product supplies at least one vanishing factor.
   Each endpoint has positive sign and a nonzero rational class,
   so parity gives an eligible success in either branch.

If the sample has at least cX² inputs, the proof gives at least
cX² − |B| successes for the fixed finite exceptional set B.
With X = H/(108r) it takes C = c/(2(108r)²) for all sufficiently
large real H. The counting proof uses the cofinite specialization
formulation of the exceptional set.

The choice of primes and modulus, the squarefree sieve, local sign
calculation, cofinite specialization and rational classes are
external inputs. The transfer hypothesis supplies the central
product after restriction and the Fricke comparison. The functional
equation supplies the parity implication. Lean uses predicates for
the eligible parameters, order at least two and existence of a nonzero
class. Take the eligibility predicate to mean membership in U′(ℚ)
outside B. Full residual image excludes CM there, so the parity
hypothesis applies throughout this domain. Each success then belongs
to U′(ℚ).
No fixed factor is selected across the sample. No exact order,
density limit or count for the double cover follows.
