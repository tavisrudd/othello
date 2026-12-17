# Restricting a cocycle to a monodromy kernel

Start with `Translations.full_image_of_neg_one` in
`TavisRudd/Papers/Sym5FanoFamily/PaperFacing/Translations.lean`.
Suppose a group acts irreducibly on a vector space over an odd prime
field. Fix a homomorphism q through which the action factors. If an
element z acts by −1 and q(z) commutes with the image of q, every
representative of a nonzero first cohomology class takes **every**
vector as a value on ker q.

For two independent classes, `Joint.full_image_of_independent` in
`TavisRudd/Papers/Sym5FanoFamily/PaperFacing/Joint.lean` gives a single
element of ker q realizing both prescribed values in order. It assumes
that every linear endomorphism commuting with the group acts by a
scalar. The variant `Joint.full_image_of_fixed_line` derives this
condition from an element whose entire fixed space is one line.

For the integral image, see `Lift.integral_image` in
`TavisRudd/Papers/Sym5FanoFamily/PaperFacing/Lift.lean`. Under the
residual and topological hypotheses below, for every pair x,y in T
there is one n in ker q with b(n) = x and c(n) = y.

For the field degree and exact integrality locus, start with
`Overlattice.of_independent` in `PaperFacing/Overlattice.lean`. It
takes a finite-index extension of the original integral span inside
global rational H¹. The conclusion refers to that submodule itself.

For the intermediate calculation with an abstract inclusion N ⊆ M, see
`Transport.of_independent` in `PaperFacing/Transport.lean`. It takes
the initial integral basis and two continuous cocycles with independent
residual classes. It produces adapted bases, the index formula, and
one number field of degree |M/N|⁶ realizing exactly M in the resulting
coordinates. Its degree divides that of every finite intermediate
field where the divided pair is integral.

Of 5 selected proof passages, 5 are fragments. The companion concerns
the algebraic steps in `thm:cofinite` and `thm:division-degree` and the
counting argument in `thm:central-proportion`. For the last theorem,
the progression prevents reverse collisions. Once the sieve and
arithmetic hypotheses are supplied, the proof gives a quadratic
lower bound on the z-line. See `verification/README.md` for the
exact boundaries of all five fragments.

## Fixed points of affine inertia

For each of the four multiplicative fibres, choose coordinates in which
the transvection fixes e₁ and sends e₂ to e₁ + e₂. Supply the action
on fivefold products in these coordinates separately for each fibre.
Each multilinear map must take five copies of e₁ to a nonzero vector.
For a prime p ≥ 7, `FourInertia.bounds` in `PaperFacing/FourInertia.lean`
gives exact order p on p⁶ points and either zero or p fixed points for
each affine lift. The geometric identifications and the passage from
ramification to genus remain outside this result.

## Saturation in global cohomology

Start with `Saturation.of_independent` in `PaperFacing/Saturation.lean`.
Write X and Y for the global rational cohomology classes of the two
included integral cocycles. Under the full-kernel hypotheses below,
Lean proves that X and Y are independent over ℚₚ and that

    span over ℚₚ of X,Y  ∩  image of H¹(G,T) in H¹(G,V)
        = span over ℤₚ of X,Y.

`GlobalClasses.onH1` constructs the additive map on ordinary H¹. The
intersection uses its actual range. An integral combination in the plane
has a continuous integral representative. The proof does not require
the map on cohomology to be injective.

The paper clears denominators using residual independence. Lean uses
the stronger joint image on the full kernel. On that kernel every
rational coboundary vanishes. Evaluating on the pairs (x,0) and (0,x)
detects each coefficient separately. For an integral class, each
coefficient preserves the lattice, hence lies in ℤₚ. Conversely, these
two integral scalars combine the original continuous cocycles.

This argument leaves the paper’s separate torsion-freeness assertion,
the arithmetic construction of the classes, the finite exceptional set
and the local Selmer conditions outside Lean. The reader selector
`thm:cofinite/saturation` distinguishes this passage from the earlier
restriction argument under the same theorem label.

## Realizing a submodule of global cohomology

Let Λ be the ℤₚ-span of X,Y and P their ℚₚ-span. Suppose M is a
ℤₚ-submodule of H¹(G,V) containing Λ with finite index s = |M/Λ|.
The quotient order sends M into Λ, so M lies in P. The formal
statement uses `Λ.submoduleOf M` to form the quotient inside M.

One finite intermediate field K of the ambient Galois extension Ω/ℚ
has degree s⁶ and satisfies, simultaneously for every x in P,

    restriction of x to K lies in the integral image  ↔  x belongs to M.

Each member of M has a continuous integral representative after
restriction. If all members of M become integral over a finite
intermediate field L, then s⁶ divides [L : ℚ].

`PlaneClasses.represents` identifies the rational class represented
by each member of the cocycle family with the original element of Λ.
The adapted basis of M stays independent over the fraction field.
Thus `Plane.mem_iff` converts its rational coordinates into actual
membership. `FieldRestriction.res` uses Mathlib’s map on group
cohomology for the inclusion of the fixing subgroup, which can be
nonnormal. For the lower bound it suffices to apply integrality on M
to the two adapted generators. For exactness, the adapted basis of Λ
spans the entire rational plane.

This is an assertion in ordinary H¹. The arithmetic origin of the
classes, passage to continuous Galois cohomology and local Selmer
conditions remain external.

## Where the kernel matters

In the geometric argument (“The two classes” in the proof of
`thm:cofinite`), q records elliptic monodromy. The kernel
acts trivially on the symmetric power. The theorem gives the entire
translation group for a single nonzero residual combination. It takes
irreducibility for the acting group, nonvanishing and the scalar lift
as inputs. To apply simplicity for the monodromy image one must identify
that image. Constructing
the covers and deducing geometric connectedness are separate steps.

In the division argument q records the action on the **full** Tate
module, even when the coefficients of the cocycle have been reduced.
The kernel of the residual action of the absolute Galois group can
strictly contain the full Tate-module kernel. Detecting a class only
on that larger kernel would not suffice.
The entry point `TateLift.of_residual` in `PaperFacing/TateLift.lean`
starts with a continuous rank-two Tate action whose reduction contains
−I. For p > 2, `MinusPower.powers` proves that raising a lift to pⁿ
gives −I modulo pⁿ⁺¹. The closed sets of elements satisfying these
congruences are nested and nonempty. Compactness and separation give
one element acting by −I integrally (`TateImage.lift`). Its image
commutes with the whole Tate image.

The integral and residual comparison maps take five vectors to
a product. Their images must span. The required action law
`FifthAction.Compatible` multiplies the action on each product by
the square of the determinant to clear the inverse-square twist.
On −I the determinant is one and the five signs multiply to −1.
On the full kernel both coefficient actions are trivial. Lean
derives these statements and applies `Overlattice.of_independent`.
For this entry point the comparisons, residual image, irreducibility, a
one-dimensional fixed space and independence of the two residual
classes remain arithmetic inputs, alongside the lattice and
cocycle data in the theorem.

For p ≥ 7, `QuinticDegree.of_quintic` in `PaperFacing/QuinticDegree.lean`
derives irreducibility over the prime field, the fixed line, residual
−I and spanning on the residual side. Supply two elements whose
residual matrices in the same basis are U and w. Here U fixes e₁
and sends e₂ to e₁ + e₂, while w sends e₁ to e₂ and e₂ to −e₁.
Also supply a nonzero product v of five copies of e₂. The additive
comparison with the quotient modulo p gives dimension six by
cardinality. The action laws, integral spanning, independent classes
and lattice and cocycle data remain inputs.

The cohomology groups in Lean use ordinary group cohomology. The integral
theorem requires continuity of the representatives explicitly.
For the lower bound, `Degree.degree_of_independent` in
`PaperFacing/Degree.lean` concludes that s⁶ divides [K : ℚ] and is
at most [K : ℚ]. Here K is a finite intermediate field of a Galois
extension of ℚ. The two divided restrictions must admit integral
representatives in rational group cohomology. Forgetting continuity
suffices for this implication. The arithmetic classes, the choice of
basis and index identity s = p^(a+d) are inputs to this theorem. The converse for
the chosen pair is proved in `Sharp.sharp_degree` below.

A rational coboundary can have a witness with larger denominator
than either power in the problem. The equivariant lattice spans
the rational space after inverting p. Thus an element fixing the
whole lattice fixes the witness too. On the intersection with the
field subgroup, both cocycles therefore vanish modulo their respective
powers. The surjective translation map gives a quotient of cardinality
(p^(a+d))^6, including when either exponent is zero.

The subgroup fixing K need not be normal. The full linear kernel C
is normal, so the left cosets of its intersection with the field
subgroup correspond to cosets of the field subgroup in their product.
The index in that product divides the degree. See
`GroupTheory/IndexExample.lean` for a point stabilizer in S₃.

## Attaining the degree

`Sharp.sharp_degree` in `PaperFacing/Sharp.lean` constructs a finite
intermediate field K of degree s⁶. Both divided restrictions have
continuous integral representatives there. Its degree divides that
of every finite intermediate field of Ω over which both classes are
integral. The precise integrality criterion below uses the same
stabilizer.

For a cocycle b the difference b(y) − b(x) equals ρ(x)b(x⁻¹y).
Thus b has the same residue at x and y precisely when x⁻¹y fixes
zero under the reduced affine action. For two cocycles this identifies
the left cosets of the simultaneous stabilizer with the product of
division targets. Surjectivity on the ambient group suffices here.

The continuous image of the compact Galois group under b is the
whole lattice. Multiplication by p^a therefore embeds the lattice
as a closed subspace. This gives both closedness of the stabilizer
and continuity of the divided cocycle. Infinite Galois theory now
recovers the stabilizer as the fixing subgroup of its fixed field.
The positive index yields finite dimensionality.

## Which combinations become integral?

Use `ExactLattice.exact_of_independent` in
`PaperFacing/ExactLattice.lean`. Write α, β in the **undivided**
basis of the two directions supplied to this result. The integral
classes over the constructed field are exactly those with

    ‖α p^a‖ ≤ 1     and     ‖β p^d‖ ≤ 1.

The manuscript rules out an extra direction by comparing indices.
The Lean proof checks these coordinates directly. For any x in T,
joint attainment on the full kernel gives an element with values
(p^a x, 0) and another with values (0, p^d x). Both fix the field.
Every rational coboundary vanishes on them. Integrality therefore
forces each scaled coefficient to preserve the lattice. A multiplier
of norm greater than one would make a basis vector a multiple of an
element of the maximal ideal.

Conversely the two scaled coefficients are p-adic integers. Combine
the continuous divided cocycles using these coefficients. This gives
pointwise equality with the rational combination before passing to
cohomology. This argument requires continuity of addition on T and
compatibility of the lattice inclusion with all p-adic integer scalars.
Identifying the arithmetic classes for the chosen basis remains an input.

## Recovering the basis and index

`AdaptedBasis.order` in `PaperFacing/AdaptedBasis.lean` starts with a
torsion-free module M over the p-adic integers and a rank-two
submodule N with finite quotient. In the application M is the
prescribed larger lattice and N is the original one. Multiplication
by the quotient order embeds M into N and proves finite generation
and equality of ranks. Smith normal form supplies bases y of N and
z of M with yᵢ = p^(aᵢ) zᵢ after absorbing the units into z.

The same diagonal entries give s = |M/N| = p^(a₀+a₁), including unit
entries. For a free rank-six lattice the two division targets therefore
have product order s⁶. This supplies the numerical identity used above.
The next step uses these same bases for the cocycles.

## Changing the cocycles

Write E for the initial basis of N. Extend the two original cocycles
linearly to a family B on N. For any linear map L from N to T, choose
a single g in the full kernel realizing L(E₀) and L(E₁). Evaluation
at g is linear and agrees with L on E, so B(n)(g) = L(n) for all n.
Now prescribe L on the adapted basis y. This proves joint attainment
for B(y₀), B(y₁). Each is a continuous integral linear combination of
the original cocycles. See `BasisTransport.realizes` and
`BasisTransport.joint` in `Cohomology/BasisTransport.lean`.

In `Transport.Realizes`, α and β are coefficients on **y**. The
predicate `Transport.Coordinates` asks for an element of M with
coordinates (α p^a₀, β p^a₁) on the larger basis z, called w in Lean.
The same field works for every α and β. The arithmetic identification
of the initial pair with E in the paper’s rational plane remains an
input to this comparison.

## Independence and the basis

The combined theorem uses residual independence only on E. An
invertible change of integral lattice basis stays invertible after
reduction, so it preserves residual independence. Forgetting continuity
also preserves independence in degree one. If a combination of
continuous cocycles is an ordinary coboundary, its witness is a vector
v and the map g ↦ g·v − v is continuous for a continuous action.
Thus the same witness already gives a continuous coboundary.
These comparisons are outside the Lean proof.

## Proof and conventions

Write t(gh) = ρ(g)t(h) + t(g). If t vanishes on ker q, it agrees on
the two products zg and gz because their images agree. When ρ(z)
acts by a scalar a, this gives

    (a − 1)t(g) = ρ(g)t(z) − t(z).

For a − 1 a unit, the witness for the inhomogeneous coboundary is
(a − 1)⁻¹t(z), hence −t(z)/2 at a = −1. This calculation works over
a commutative ring. It needs no central lift upstairs. When the kernel
acts trivially, every coboundary vanishes there and
`Restriction.class_eq_iff_agree` detects equality of classes.

With trivial kernel action, `Translations.kernelHom` is the restriction
of t to ker q as a homomorphism to the additive group.
Conjugating n in the kernel by g sends t(n) to ρ(g)t(n). Its image
is therefore a stable additive subgroup. Over the prime field this
subgroup is a subspace. Irreducibility forces it to be the whole
space as soon as it contains one nonzero vector. Over an extension
of the field with p elements, additivity alone would only give a
prime-field subspace.

## Why the two translations occur together

The diagonal projects onto both factors but misses every pair of
unequal values. This obstruction is checked in
`Separation.diagonal_obstruction`. The proof therefore tracks a single
kernel element throughout. For two cocycles s and t, conjugation sends
their values to the two transformed values simultaneously.

First project onto t. Its image is full by the one-class theorem.
Now consider the values of s on those kernel elements where t is zero.
These form a stable subspace. If it is the whole space, we can correct
the value of s while leaving t fixed. If it is zero, s factors through
t by a linear map. Simultaneous stability implies that this map
commutes with the action. Hence s equals a scalar multiple of t on the
kernel, and `Restriction.class_eq_iff_agree` contradicts independence
in first cohomology.

The paper uses absolute simplicity and Schur's lemma.
The formal argument needs a one-dimensional fixed space and
irreducibility over the prime field. A commuting map preserves this line and acts there by a
scalar. Its eigenspace for that scalar is stable and nonzero, hence the
entire space. The new entry point obtains this line as follows.

Write N = ρ(U) − 1. On the product of five copies of t e₁ + e₂,
N acts by forward difference. Multilinearity expands the product
into terms indexed by subsets of the five inputs. Only the full
subset survives five differences. Thus N⁵v is 5! times the pure
product on e₁ and N⁶v vanishes. Applying w to N⁵v gives 5! v,
which is nonzero. Also w² = −I. In dimension six the six strict
inclusions among the successive kernels force ker N to be a line.
Every nonzero stable subspace meets that line. Applying w then
recovers v and the whole chain. The chain lies in the span of
the products, so residual spanning follows too.

## Lifting the same pair

Let T be a finitely generated module over the p-adic integers with a
Hausdorff topology and continuous scalar multiplication. The map q
is continuous from a compact group into a group with closed points.
Its kernel acts trivially on both T and the residual representation.
Supply an additive identification of T/pT with the residual module.
Under it the two integral cocycles b,c must reduce to s,t on ker q.
The lemma `Lift.same_reduction_iff` identifies equality of reductions
with divisibility of the difference by p.

The kernel is closed and hence compact. The pair (b,c) restricts to
a continuous homomorphism on that kernel, so its image S is closed
in T × T. Integer multiples of each point of S lie in S. Density
of the integers and continuity of scalar multiplication give the same
for all p-adic scalars. Thus S is a submodule. For any pair in T × T
the residual argument gives one kernel element matching both
coordinates modulo p. Consequently S + p(T × T) = T × T. Nakayama's
lemma gives S = T × T.

## Verification

The common namespace is `TavisRudd.Papers.Sym5FanoFamily`. The public
entry point is `PaperInterface`, and the separate module
`Verification.AxiomAudit` requests the type and axiom dependencies of
each of the 175 declarations. The diagonal example uses no axioms.
The permitted axioms are `propext`, `Classical.choice` and `Quot.sound`.
See `verification/expected_axioms.txt` for the exact list per declaration. See `verification/README.md` for the
paper comparison. Use Python 3.11 or later from the paper directory.

```bash
python3 -B lean/verification/check_formal_artifact.py --source-only
python3 -B lean/verification/review_claim.py thm:cofinite --types
python3 -B lean/verification/review_claim.py thm:cofinite/saturation --types
python3 -B lean/verification/review_claim.py thm:cofinite/inertia --types
python3 -B lean/verification/review_claim.py thm:central-proportion --types
python3 -B lean/verification/review_claim.py thm:division-degree --types
python3 -B lean/verification/test_formal_artifact.py
```

The package pins Lean `v4.32.0-rc1` and Mathlib
`571b8a8e54219b4d393f75f4b8653fac08197fcc`. For a clean replay
with the development repository's guard and Nix environment, start
at the repository root on a host with the indicated cores available.

```bash
paper=papers/sym5-fano-family
ns=TavisRudd.Papers.Sym5FanoFamily
lean/scripts/lean-build-queue.py build --lean-root "$paper/lean" \
  --cores 20-23 --profile single --threads 1 --foreground 3600 \
  --error-lines 8 --cache-mode require \
  "$ns.PaperInterface" "$ns.Verification.AxiomAudit"
```

Require successful completion including the aggregate trace check.
Set `run` to the absolute run directory reported by the queue. The
checker needs the complete standard output of a fresh elaboration
of the audit module against the built interface.

```bash
logs=("$run"/logs/"$ns.Verification.AxiomAudit.quiet"/*/*/stdout.log)
test "${#logs[@]}" -eq 1 && test -f "${logs[0]}" &&
  (cd "$paper" && python3 -B lean/verification/check_formal_artifact.py \
    --axiom-log "${logs[0]}")
```

The stored types are snapshots of this solution. A match detects drift
and does not establish agreement with an independently authored target.

The same source checks, tests and log comparison are available as
Make targets. From the paper directory with an absolute audit log
path, run

```bash
make -C lean formal
make -C lean formal-audit AXIOM_LOG="$AXIOM_LOG"
```

These targets use Nix by default. Set `PYTHON=python3` when using a
local interpreter. Neither target runs Lean.
