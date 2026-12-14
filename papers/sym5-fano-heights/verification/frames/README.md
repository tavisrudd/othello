# Geometric comparisons for the Green frames

The derivations in this directory establish the filtered source, the
exceptional-line degree comparison at eleven, and the ordinary integral
diagonal frame for the two marked Fano cycles. The cycle and elliptic
quotient construction is supplied by §2 of
[Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric Fifth Power of an Elliptic Curve](https://github.com/tavisrudd/sym5-fano-selmer).
The [Green replay](../green/README.md) starts from the resulting source,
bounds and frame comparisons and verifies the interval and residue
calculations.

## The filtered source and its denominator

Let the two marked surfaces have proper pushforward $`Y_s+Y_{-s}`$ and let
$`\Pi`$ be the product of the odd projectors and the permutation projector on
the fifth power. In relative degree five inversion acts by $`-1`$, so
$`\frac12\Pi(1-[-1]_*)(Y_s+Y_{-s})=\Pi(Y_s+Y_{-s})`$. Thus the half trace
cancels the inversion factor two for the *full* two-marking source. The [filtered-cycle comparison](filtered-cycle.org) identifies the first
Leray class with the derivative of the normal function in this normalization.

For the all-prime calculation set $`r=(z+27)^{-1}`$ and use
$`y^2+xy+ry=x^3-5rx-r-7r^2`$. Its discriminant is
$`z^3/(z+27)^4`$. On the rational cover
$`z=t+64/t-11`$, $`h=t-64/t`$, one has $`h^2=(z-5)(z+27)`$.
At every Gauss prime of $`\mathbf Z_{(p)}[t]_{(p)}`$, the discriminant,
$`h`$, $`z`$ and $`dz/dt`$ are units. The invariant differential
$`\omega_g=dx/(2y+x+r)`$ and $`\eta_g=x\omega_g`$ form an integral de Rham
basis: with $`q=-x/y`$, the principal part of $`\eta_g`$ is $`q^{-2}dq`$
and its integral primitive $`-q^{-1}`$ has unit residue pairing with
$`\omega_g`$. In this frame the Higgs coefficient for $`d/dt`$ is
$`-z^{-1}dz/dt`$, a unit at every Gauss prime.

The filtered calculation requires the integral Chern class of the closure of
the full source, the integral Künneth component of relative degree five, and
the first Leray comparison with the normal function. On the symmetric fifth,
a representative in $`F^2`$ has components $`W_0,\ldots,W_3`$. Eliminating
$`W_3,W_2,W_1`$ by connection coboundaries has leading coefficients $`3b,4b,5b`$,
where $`b`$ is the unit Higgs coefficient. Thus elimination costs at most 60.
The other displayed factors are 2 for the degree-three Chern class, 3840 for
the signed permutation projector and 120 as additional slack, giving the
common denominator 55,296,000. The [denominator calculation](denominator.org) combines the filtered lift
with these integral frame bounds. The [branch traces](branch-trace.org) and
period enclosure then isolate the [forcing polynomial](../green/README.md).

## Exceptional-line degree and the ordered cup

At eleven let $`E_+`$ be the exceptional line for the marking $`u\equiv7`$ and
$`U=E_+\setminus\{0,5,-27,\infty\}`$. Pass to the sixth-root good cover at
$`-27`$, a common splitting cover for markings and probes, and a toroidal
refinement at the Tate fibres; normalize every trace by the cover degree.
The [weighted specialization](eleven-transport.org) and
[filtered comparison](filtered-cycle.org) identify the two source forms
as first Leray classes of the projected closures with their multiplicities. Let $`a,b`$ be their ordinary
classes on a smooth proper compactification, and $`a_c,b_c`$ the zero extensions
of their parabolic lifts. Two distinct geometric assertions are needed:

1. Generic translating parameters avoid boundary incidence for the **effective**
   source surfaces. On a $`k`$-cell the ambient orbit has dimension $`5-k`$ and
   each source cuts dimension at most $`2-k`$; hence
   $`2(2-k)<5-k`$. This permits ordinary degree to count open incidence.
2. On each removed fibre at least one signed projected closure restricts to
   zero. At potentially good fibres this follows from relative degree; at
   Tate fibres it requires the vanishing of the **weighted** tropical source
   and a component-to-whole-fibre restriction argument. Then the support
   projection formula gives $`\int a\smile b=\int a_c\smile b_c`$.

The [probe avoidance proof](toric-avoidance.org) gives the first assertion.
The [toric orthogonality proof](toric-orthogonality.org) gives the second
on the smooth proper normal-crossings compactification.
With $`Q(e,f)=1`$, the ordered parabolic cup is

```math
c_+=\sum_x\operatorname{Res}_x Q(F_{A,x},\alpha_B),
\qquad \nabla F_{A,x}=\alpha_A.
```

**Proved on the common compactification.** The [component tests](toric-orthogonality.org)
identify the compact cup with the horizontal closure pairing. Negation
on relative degree five and moving the second base one-form past the
first relative five-form give two minus signs. The abscissa cover has
32 sheets and the projector contributes its denominator once.

**Proved for the arithmetic probe.** Every geometric source-pair branch
on the smooth open has length one. The four puncture exclusions and
deck cancellation of the rational chart factors give total horizontal
degree $`6m`$ on the root cover. The [open certificates](../exceptional-open/README.md)
check the cubic pencil and the four-coordinate degrees.

**Proved for the compact cup.** Gluing the polarized completed models gives a smooth proper total space. Specializing the independent translations to a finite-field point on the constant-length open compares the translated closures with the generic arithmetic degree. The identity $`m=32\cdot3840\,c_+`$, modular recurrence and horizontal degree bound give $`m=17\,694\,720`$ and $`c_+=144`$.

**Proved for the primitive frame.** Its abscissa norm is exactly the square of the primitive horizontal quotient. The [identity-vertex argument](eleven-toroidal.org) gives zero target offset, so the order of its target scalar at eleven is $`1\,105\,920`$. The Haar potential is identified by curvature, boundary growth and the CM value. The [good-prime argument](target-content.org) bounds the scalar support by $`\{2,3,7,11\}`$. The transformed ternary cubics, the reciprocal chordal specialization at seven and the two strict dyadic discs give zero at the three remaining primes. The resulting correction is $`+144\log 11`$. [Ternary smoothness](../ternary-mixed/README.md) · [Seven-adic branch check](seven-secant.txt) · [Dyadic kernels and full-disc equations](../dyadic-mixed/README.md)
The [exceptional-line comparison](eleven-integral-comparison.org) gives
the arithmetic model and cover conventions.

## An ordinary integral AA frame

Over $`k=\mathbf Q(z)`$, put $`D=T_{AA}+[-1]^*T_{AA}`$, using the full-trace
convention. The signed addition divisor is homologically trivial, so its line
bundle belongs to $`\operatorname{Pic}^0`$ and inversion negates it. Hence $`D`$
is geometrically principal. The full trace descends; functions with divisor
$`D`$ differ by constants on the proper geometrically integral fibre, and
Hilbert 90 gives a function $`f_0\in k(E^5)^\times`$ with divisor $`D`$.

At smooth finite points its vertical order is an integer. At $`z=0`$ the target
has multiplicative reduction in the original coordinate. The [integral frame proof](integral-frame.org) shows that the weighted
specialization of the signed diagonal source vanishes on the full-period
subtori. Its tropical potential is then harmonic, hence constant on the compact
period torus. Its mean is the integral order along the neutral multiplicity-one
component, after an unramified splitting extension if needed.

At $`z=5`$ and $`z=-27`$, take good covers of degrees $`e=2`$ and $`e=6`$ with
uniformizer $`s`$. The specialized horizontal divisor vanishes at both points. If $`k`$
is the order of $`f_0`$ on the good fibre, the leading term of $`s^{-k}f_0`$ is a
nonzero constant. After adjoining the $`e`$-th roots of unity to the constants,
inertia sends $`s`$ to $`\zeta s`$, fixes the descended function and its residue
constant, and thus forces $`\zeta^{-k}=1`$. Consequently $`e\mid k`$ and the
original-coordinate order is integral. This applies before taking any root
or normalizing a tensor frame.

For every finite closed point $`v`$, let $`g_v`$ be its monic irreducible
polynomial and $`n_v`$ the integer order just obtained. The finite product
$`f_0\prod_v g_v^{-n_v}`$ has zero finite orders, with zero mean slope at
$`z=0`$. Divide by its rational nonzero residue at the chordal anchor to obtain
an ordinary function $`F_A`$ with residue one there. If an existing rational
tensor frame has the same divisor and finite normalization, clear its
denominator by a positive power $`d`$. Its ratio to $`F_A^d`$ is a base rational
function with zero finite orders, hence zero order at infinity; the chordal
value fixes the constant. No integrality of a Haar mean at infinity is needed.
The mass 82080 is in height units, while the function logarithm is $`-7680`$
times the height.

The good sixth-root specialization gives a rational constant $`c`$ at $`-27`$.
The reconstruction $`|c|=3^{537477120}`$ additionally requires the prime-support
bound $`\{2,3,5\}`$, the exponent bound $`|v_p(c)|<2^{184}`$, and the independent
cusp enclosure. The geometric support and exponent bounds are proved in the
[arithmetic comparison](diagonal-arithmetic.org) and [anchor bound](anchor-bound.org).
The finite-box lattice replay then isolates the exponent vector. The $`BB`$ frame is used in rational tensor
powers under the one-way degree-243 norm; an ordinary representative is only
asserted for $`AA`$. The target orders at 3 and 11 also use the respective
arithmetic fibre comparisons. See `../green/README.md` for their inputs and
certificates.

## Detailed derivation records

- [Filtered cycle-class lift](filtered-cycle.org),
  [integral denominator](denominator.org) and [branch traces](branch-trace.org).
- [Exceptional-line degree](eleven-integral-comparison.org),
  [weighted specialization](eleven-transport.org),
  [probe avoidance](toric-avoidance.org) and
  [boundary orthogonality](toric-orthogonality.org).
- [Integral frame](integral-frame.org), [anchors](diagonal-anchor.org),
  [arithmetic orders](diagonal-arithmetic.org), [exponent bound](anchor-bound.org),
  [target content](target-content.org), [characteristic-three comparison](three-supersingular.org),
  [two diagonal anchors](two-diagonal-anchor.org) and [dyadic gluing](dyadic-gluing.org).

## Public results used by the derivations

The geometric notes invoke the following general results. Their applicability
requires the hypotheses stated in the corresponding notes, particularly the
filtered-cycle, log-smoothness, and model hypotheses. These sources do not
establish the case-specific source identities or arithmetic orders above.

- M. Saito, *Direct image of logarithmic complexes and infinitesimal invariants
  of cycles*, [arXiv:math/0506020v4](https://arxiv.org/abs/math/0506020v4),
  Corollary 1 and §§2.1–2.5: filtered cycle classes and infinitesimal invariants.
- W. Gubler and K. Künnemann, *A tropical approach to non-archimedean
  Arakelov theory*, [arXiv:1406.7637v3](https://arxiv.org/abs/1406.7637v3),
  Proposition 8.4 and Theorem 10.5: tropicalization and model measures.
- D. Holmes, S. Molcho, G. Orecchia and T. Poiret, *Models of Jacobians of
  curves*, [arXiv:2007.10792v2](https://arxiv.org/abs/2007.10792v2),
  Theorem 6.11: the logarithmic Jacobian comparison.
- S. Molcho and J. Wise, *The logarithmic Picard group and its tropicalization*,
  [arXiv:1807.11364v5](https://arxiv.org/abs/1807.11364v5), Lemma 4.12.3 and
  Theorem 4.14.6: the logarithmic Picard and tropicalization comparison.
- C. D'Andrea, T. Krick and M. Sombra, *Heights of varieties in
  multiprojective spaces and arithmetic Nullstellensätze*,
  [published version](https://www.numdam.org/item/10.24033/asens.2196.pdf),
  Theorem 2.58, Propositions 2.53 and 2.64, and Lemma 2.32: the degree and
  height estimates used in the exponent bound.

## Finite calculations and their scope

From the paper directory, the command

```sh
uv run --no-project --with-requirements verification/green/requirements.txt python verification/green/replay.py --fast
```

checks the retained Green-bundle hashes and regenerates the finite arithmetic
outputs. It uses the retained complex balls instead of repeating complex
continuation. The full command without `--fast` also regenerates those balls.
The pinned Python dependencies, commands, input conventions and byte counts
are in `../green/README.md`, `../green/requirements.txt`, `../green/SHA256SUMS`
and `../green/FILE-SIZES`.

- `../green/certificates/rigid-cup.json` records the positive and negative
  sheets at precision 90, 114 terms, the positive-sheet residue 144 modulo
  $`11^{90}`$, and the AA normalization control 67500. The recurrence checks
  the specified source forms; the identification of those forms with the
  geometric cycles is a separate input.
- `../green/certificates/intersection-degree.txt` records the propagated
  coordinate-degree bound and the isolated integer $`17,694,720`$, yielding
  $`v_{11}(\lambda_{AB})=1,105,920`$ under the stated geometric comparison.
  The [geometric degree argument](eleven-integral-comparison.org)
  identifies the polynomial circuit with the incidence used for the bound.
- `../green/certificates/cusp-bound.txt` and `separation.txt` record the
  integer bound and finite lattice exclusion for the allowed $`\{2,3,5\}`$
  exponents. Their conclusion depends on prime support and on the supplied
  cusp enclosure. `diagonal.txt` records the latter; running without `--fast`
  recomputes it.
- `../green/certificates/period.txt`, `mixed.txt`, `diagonal.txt` and
  `target.txt` record the analytic continuation and target enclosures, given
  the projected polynomial and frame translations. Their inputs include the
  geometric branch derivatives $`75/64`$ and $`-45/64`$, the projector scale,
  or the frame identifications.

## Branch coefficient checks

[Branch-trace.org](branch-trace.org) joins the secant, product-limit and
cutoff arguments to compute the two absolute variations. At the
chordal point the period map is stationary to first order and the
cutoff error is second order. At the cusp the multiplicity-one
product components admit the same cutoff argument, using the
stationary period upstairs on the good cover.

From this directory run the checks with Bash, Python, GNU coreutils and uv.

```sh
sha256sum -c SHA256SUMS
bash replay.sh
```

The script pins SymPy 1.14.0 and compares five exact transcripts.
It checks the branch coefficient extraction, the chordal secant, the
quadratic-field and orbit calculations in the limits, the cusp Hessian,
and the projected joining-pair determinant. A sixth check using Python-FLINT
0.9.0 regenerates the Macaulay rank and maximal-minor certificate for
[target smoothness](target-content.org) outside the four bad primes.
The cutoff, multiplicities
and interpretation of the branch traces are geometric arguments.
