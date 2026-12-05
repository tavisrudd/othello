# Marked Tate squares and two candidate decompositions

The unit Freudenthal triangulation misses a ten-node square. The signed
hyperplane arrangement cuts every marked square of the stated slope types
into faces, including its boundary. A chamber of that arrangement has
primitive tangent rays of lattice index two. The same cells still fail the
reduced regular Mumford condition once ramification makes their vertices
integral.

See [the signed-cube check](TYPE-B.md) for a separate decomposition in
which the six-node planes at period six are unions of faces of dimension
at most two.

## Grid obstruction

Work in real five-space with lattice Z⁵, using axes 0 through 4. The
unit Freudenthal triangulation splits each coordinate cube by ordering
the fractional parts. Take triple indicators `u = 1_012`, `v = 1_034`.
Write the square near an integer corner as `a u + b v` with `a,b > 0`,
absorbing the two column signs by selecting the corresponding corner.
Translate the corner to zero. The indicated pair occurs in the slope list
of Lemma `lem:marked-squares` in
`papers/sym5-fano-heights/sections/finite.tex`.

At `a = 1/3`, `b = 1/6`, the point `p = (1/2,1/3,1/3,1/6,1/6)`
lies in the relative interior of the three-dimensional grid face with
`1 > x0 > x1 = x2 > x3 = x4 > 0`. The span of the square satisfies
`x0 - x1 - x3 = 0`. Movement by `±e0/12` from `p` stays in the relative
interior of the same grid face with opposite values of this form. A union
of closed faces containing `p` contains its minimal face. Thus the square
and its affine plane each fail to be unions of faces. The same argument
works at any `0 < b < a` with `a + b < 1`.

## Signed arrangement contains the squares

Use all hyperplanes `r·x = m` with integer `m` and normal `r` of support
size one, two or three and entries in `{0,±1}`. The arrangement is invariant
under integral translations, coordinate permutations and simultaneous
coordinate sign changes. The following descriptions work after an integral
corner has been translated to zero and the column signs have been absorbed
into the corner. The bounds on each recovered parameter are the two integer
endpoints of its interval.

- For two axes `ei,ej`, the parameters are `xi,xj`, and every other
  coordinate is zero.
- For `ei,1`, with `1` the all-ones vector, choose `j ≠ i`. All coordinates
  other than `i` equal `xj`. The two parameters are `xi - xj` and `xj`.
- For distinct triple indicators `1_U,1_V`, choose `i` in `U \ V` and `j`
  in `V \ U`. The parameters are `xi,xj`. On the complement of `U ∪ V`,
  on `U \ V`, on `V \ U`, and on `U ∩ V`, each coordinate is respectively
  `0`, `xi`, `xj`, or `xi + xj`.

In each case the equations and parameter bounds are arrangement
hyperplanes and their closed half-spaces. Their intersection is therefore
a union of closed faces. The same observation includes any axial segment
with integral endpoints by fixing four coordinates. It applies to arbitrary
integral shifts and side lengths, and passes to a quotient by integral
period translations. Reversing an entire column is a reparametrization.
Independent coordinate sign patterns for the two columns can produce
mixed signs on their overlap and require different equations.

The coordinate hyperplanes bound all cells in unit cubes, so each coordinate
of a closed vertex star has range of width at most two. Scalar periods
greater than two give embedded closed vertex stars in the quotient. The
decomposition is also coherent. Let `h` be the linear interpolant of
the square function on the integers and sum `h(r·x)` over the 65 primitive
normals up to sign. Each summand has a positive slope jump at its walls.
The domains of linearity of the sum are precisely the cells, and
`h(t + j) - h(t) = 2jt + j²` for integer `j`, giving the affine change
of the function under each period translation.

## A genuine chamber with lattice index two

At `q = (1/2,1/2,1/2,1/2,1/2)` a normal has integral value exactly
when its support is even, since every nonzero entry is odd. Consequently
the active walls in tangent coordinates `d = x - q` are precisely
`di - dj = 0` and `di + dj = 0` for `i < j`. Every other wall misses a
small neighborhood of `q`. The chamber containing the direction
`(5,4,3,2,1)` has the five defining inequalities
`d0 ≥ d1 ≥ d2 ≥ d3 ≥ |d4|`. These imply all twenty signs of that chamber,
and each of the five bounds is one of its active wall inequalities. Its
primitive edge rays in order are

```
(1,0,0,0,0)
(1,1,0,0,0)
(1,1,1,0,0)
(1,1,1,1,-1)
(1,1,1,1,1)
```

Their pairings with the five successive inward facet normals form the
diagonal `(1,1,1,2,2)`. The ray determinant is two by subtracting
successive rows. Thus this is the tangent cone of a full-dimensional
arrangement cell at `q`, and its primitive rays generate an index-two
sublattice of Z⁵.

In the cone over a cell at height one, a regular cone with reduced
special fibre would have six basis generators, all of height one. All
vertices would be integral and the cell would be a simplex whose five
edge differences at any vertex form a basis of Z⁵. Already `q`
is half-integral. Uniform dilation under ramification preserves the five
tangent directions, so even when it makes the vertices integral the
primitive rays at the dilated `q` still have index two. Hence neither
the arrangement as given nor its dilations without subdivision produce
the required reduced regular cells.

## Evidence and replay

The arithmetic checks used native Ergodis first, Ergodis-Evolve second
and the independent exact checker third. The rank interface supplies
modular labels. Rational polyhedral inequalities, signed face-orbit
identifications and integer lattice indices require the extra exact
checker. The holdout runner evaluates its proposed rules on finite
labeled rows. Native ranks over the field with
eleven elements give rank two for the slope columns and rank three for
their grid carrier. The chamber facet and ray matrices each have rank four
modulo two and rank five modulo eleven. The Evolve control uses normal
activity labels from native ranks of the doubled values modulo two. It
learned `support_size == 2` on the 33 normalized sign/support rows whose
support contains axis zero, and passed all 32 held-out rows whose support
omits axis zero. This is a finite diagnostic. The parity argument proves
activity for all of the stated walls. The independent exact checker uses
rational arithmetic and determinant expansion, and verifies the equations
for all 10 axial pairs, 5 axial and diagonal pairs, and 45 triple pairs.
The face argument extends those template checks to arbitrary integral
positions and lengths.

From the Othello repository root, run the replay in the Ergodis native
Nix shell on x86-64 Linux.

```sh
nix develop "path:$HOME/src/ergodis/nix" -c bash notes/C1339/tate-fan/replay.sh
```

The working shell uses the Ergodis Nix flake from revision `c321951e`,
with nixpkgs locked at `9bb52223f4f6a0cc606fd0852d8784f896c137d5`.
It supplies Rust 1.95.0, commit
`59807616e1fa2540724bfbac14d7976d7e4a3860`, for `x86_64-unknown-linux-gnu`.
The replay verifies the compiler release, compiler commit and Ergodis
rlib SHA-256 before compiling. Use `ERGODIS_RLIB` to locate the pinned
rlib and `EVOLVE_RUNNER` to locate the private `hadamard` executable
for `evolve blind-holdout`. The defaults use the same cached artifacts
as `notes/C1339/exceptional-probe-control`. The independent checkers use
Python's standard library. The rlib SHA-256 is
`7621f6eade8a63206b18fd955977d549ccd8a754b183ac42c902ec38082ee066`.
The runner SHA-256 is
`0242c6dc70799ac70f67892cd0a850b1f174b54492a571881ac6a7e7bf05aae6`.
`SHA256SUMS` and `BYTES` pin the bundled implementation and outputs.
The two labeled input files are generated deterministically, with their
byte counts and SHA-256 hashes recorded in `evolve.json`. The independent
checker also runs on its own with `python3 notes/C1339/tate-fan/check.py`.

## Mystery ledger

The index two comes from the pair of primitive edge rays with opposite
last coordinates. Their difference is twice the last basis vector. This
explains why clearing the vertex denominator leaves a regularity problem.
The combinatorial result uses the stated marked slope types and integral
corners and lengths. The [two-trait calculation](../report--tate-strata.org) uses a further
regular chamber refinement for the individual marked orbit bounds and
calculates the lengths through the proper parametrizations.
