# Six-node singular locus over characteristic eleven

The degree-six Jacobian Macaulay matrix has 350 rows and 210 columns.
The rows are all products of the five partial derivatives of
`p_3 - 6 g_3` (after eliminating the sixth coordinate) by quartic
monomials. The orbit defining `g_3` is generated directly from
`PSL(2,F_5)`. The matrix has rank 204 over `F_11`; the certificate records row and
column indices of a 204-by-204 minor with determinant 5.

Six explicit rational projective points are zeros of all derivatives.
If there were seven distinct geometric zeros, their degree-six evaluation
functionals would be linearly independent: for each selected point,
multiply six linear forms, each vanishing at a different other point but
not at the selected point. Consequently the quotient of degree-six forms
by the Jacobian multiples would have dimension at least seven, whereas
the minor gives dimension at most six. Thus the six listed points exhaust
the geometric singular locus. This argument concerns distinct points;
ordinary-node Hessians are checked separately in the manuscript.

The checker reconstructs the cubic and matrix, checks the chosen minor
by a separate determinant elimination, and evaluates the five partials
at each named point. The generator and checker share the matrix builder;
Ergodis independently computes the rank of that matrix. The trusted
boundary includes the matrix construction and the mathematical link above.
No numerical computation or characteristic-zero reduction is used.

From this directory, run the Python-only certificate replay:

```sh
python3 eleven_singular.py generate | cmp - eleven_singular.json
python3 check_eleven_singular.py
sha256sum -c eleven_singular.sha256
```

The independent rank replay uses the public Ergodis library at source
revision `144e0ea541ff0f092865586a0f91de892c11a929`. Follow
[Native geometric replays](../README.md#native-geometric-replays) to
build that pinned revision in its Nix compiler shell and set
`ERGODIS_RLIB`; then, from this directory in that same shell, run:

```sh
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
rustc --edition=2024 -O -L "dependency=$(dirname "$ERGODIS_RLIB")" \
  --extern "ergodis=$ERGODIS_RLIB" eleven_rank.rs -o "$work/eleven_rank"
python3 eleven_singular.py matrix | "$work/eleven_rank"
```

The rank program prints `204`. It reads the same generated matrix as the
certificate checker, so it independently checks the matrix rank but not
the construction of the matrix.
