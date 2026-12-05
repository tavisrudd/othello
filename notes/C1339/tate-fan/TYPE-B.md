# Period-six signed-cube check for the six-node planes

Every six-node plane in the signed-cube decomposition is a union of
faces of dimension at most two. An interior point on such a plane forces
its entire face to lie in a single affine lift. This uses scalar period
six, as specified for both punctures on the sixth-root marking cover.
The statement concerns the six-node tropical supports. The ten-node
supports and scheme-theoretic orbit intersections remain separate inputs.

## Simplices and lifts

Use cubes with even centers and half-width one in Z⁵. For every axis
ordering and sign vector, use the simplex whose successive vertices are
the center followed by the sums of the successive signed coordinate
vectors. Subtracting consecutive rows from the edge matrix gives a
signed permutation matrix. The determinant of every simplex is thus
±1. The subdivision on a cube boundary orders the absolute values of
the remaining coordinates relative to the center. Adjacent cubes have
the same centers in these remaining coordinates, so the subdivisions
agree on their shared faces. Translations by period six preserve the
cubes, and each coordinate of
a closed vertex star ranges over an interval of width at most four. Thus
the closed stars embed in the period torus.

Apply a simultaneous signed coordinate permutation to use the positive
ordered simplex at one of the 243 centers with entries in `{0,2,4}`.
The six-node plane family is invariant under this action. Its ten
coordinate planes each set three coordinates to zero modulo six. Each
of its forty diagonal planes allows one free axis and relates three of
the remaining coordinates to the fourth by independently chosen signs.
This gives three independent equations using the forms `xi` or
`xi ± xj`, with right sides divisible by six in an affine lift.

On the positive simplex write `x = c + z`, with
`1 ≥ z0 ≥ z1 ≥ z2 ≥ z3 ≥ z4 ≥ 0`. The values of `xi` and `xi - xj`
each stay in an interval of width one with integer endpoints. The sum
`xi + xj` ranges over an interval of width two beginning at the even
integer `ci + cj`. None of these intervals contains a multiple of six in
its interior. On any face a nonconstant form takes values strictly
between its extremes in the relative interior. Thus if a defining
congruence holds at a relative interior point, that form is constant on
the face with value divisible by six. The three resulting integer
offsets define a single affine lift of the plane containing all its
vertices. They are realized by period shifts of the three coordinates
being set, keeping the two remaining parameters fixed. The three
independent equations bound the dimension of the face by two.

## Distinct face orbits

The independent check tests all 63 nonempty faces at each center against
all 25 wall forms and all 50 planes. This gives 382,725 wall and 765,450
plane tests. The raw center and face enumeration can present the same
face several times. The table counts distinct face orbits in the torus
under signed coordinate permutations, including every orbit contained
in at least one plane in each column.

| Face dimension | All face orbits | Coordinate | Diagonal | Either |
| --- | ---: | ---: | ---: | ---: |
| 0 | 56 | 10 | 16 | 22 |
| 1 | 406 | 18 | 33 | 48 |
| 2 | 1134 | 9 | 18 | 27 |
| 3 | 1512 | 0 | 0 | 0 |
| 4 | 972 | 0 | 0 | 0 |
| 5 | 243 | 0 | 0 | 0 |

The orbit key uses the chain order up to reversal. In a positive-dimensional
face the chain endpoints are the unique pair of vertices maximizing the
sum of coordinate distances in the period torus. Distances from the first
endpoint strictly increase along the chain. In either orientation each
varying coordinate changes by one at a unique step. Apply its sign so
that it increases and record its starting residue and change step. For
each constant coordinate record its residue up to sign. Sort the five
records to account for permutations and take the smaller key of the two
chain orientations to account for reversal. Equal keys give an explicit
coordinate matching and sign map, so the key identifies precisely the
face orbit. The checker also confirms that different presentations of
the same orbit have the same plane memberships by family.

## Controls and replay

Native Ergodis first checked rank five modulo two and eleven for all
3840 oriented simplex edge matrices. In the holdout control the native
matrix rank labels test whether all vertex values of one wall form
vanish modulo two and modulo three. Ergodis-Evolve trained on 600 rows
from two centers, learned `value_span == 0` and `minimum_residue == 0`,
and passed all 600 labeled holdout rows from two other centers. For the
stated wall forms the span is at most two, so this conjunction exactly
characterizes the shared period offset. The exact checker runs after the
Evolve control and uses integer extrema and the separate face-orbit key.

Run the pinned shell replay from the Othello repository root.

```sh
nix develop ~/src/ergodis/nix -c bash notes/C1339/tate-fan/replay.sh
```

`type-b-native.txt`, `type-b-evolve.json` and `type-b-certificate.json`
give the outputs. The two labeled inputs are generated deterministically
and their SHA-256 hashes and byte counts are in `type-b-evolve.json`.
The common manifests `SHA256SUMS` and `BYTES` pin the scripts and outputs.
