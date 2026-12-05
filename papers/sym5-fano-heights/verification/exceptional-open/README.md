# Local intersection lengths over the smooth exceptional open at eleven

The proposition on local lengths in Comparison 2 uses two exact finite calculations. The first certifies the smoothness of all four marked cubic pencils on the stated open, including the parameter at infinity. The second gives the four-coordinate projection degree of every parametrized signed addition. Length one at every geometric incidence follows from these calculations and the moving-probe argument in the manuscript. The following proposition treats the omitted fibres and the degree of the arithmetic horizontal intersection. Comparing that degree to the compactified pairing requires the common model and its Tate strata.

Run the portable checks from the paper directory. The second command reconstructs the polynomial matrices and checks all maximal minors over the polynomial ring.

```sh
(cd verification/exceptional-open && sha256sum --strict -c SHA256SUMS)
uv run --no-project --with python-flint==0.9.0 python verification/exceptional-open/pencil-check.py
bash verification/exceptional-open/degrees.sh --check --portable
```

## Geometric smoothness

Use the coordinate order ∞, 0, 1, 2, 3, 4 and eliminate the last coordinate. Form the five partial derivatives of the cubic pencil of Section 2. Multiply each by the quartic monomials. The resulting map to sextics has 350 rows and 210 columns. In the coordinate $x=t-3$ each retained minor is $A+xB$ with $A$ invertible. A projective common zero forces all maximal minors to vanish. The generator selects rows with Python random seed 20261205. The certificate gives the zero-based row sets, the constant determinants, each determinant polynomial in ascending coefficient order, and their monic gcd. The verifier reconstructs $p_3,g_3$ from the triple orbit, compares the matrix at $t=5$ to the six-node matrix, and checks all 42 minors and the rank at infinity. The degree-90 gcd has support contained in the divisor of $t(t+6)(t^2-3t-9)(7t^2+3t+9)$.

The generator uses FLINT's characteristic polynomial of $A^{-1}B$. The checker uses a linear solve, then independently reduces the result to upper Hessenberg form and uses the determinant recurrence on leading principal blocks. Both use python-flint 0.9.0 for modular matrix arithmetic and polynomial gcds. To regenerate all row sets, minor coefficients, the gcd and the rank at infinity, run this command from the paper directory.

```sh
uv run --no-project --with python-flint==0.9.0 python verification/exceptional-open/pencil.py
```

## Projection degrees

For each omitted coordinate, permuting the four retained star roots gives the same Gram matrix $I+J$. The four retained signs $v$ give the second matrix $I+vv^{\mathsf T}$. The determinant of the mixed block is multilinear in the rows. Its middle coefficient sums the six ways to select two rows from each of the transported blocks. The integer checker evaluates these determinants by the Leibniz formula and compares with the rank-two determinant identity in the proposition. The 19,200 signed permutation and omission pairs give degrees 4,320, 7,776 and 8,928 with frequencies 2,400, 9,600 and 7,200. Their residues modulo eleven are 8, 10 and 7. The certificate records the integer contributions and their residues for each retained sign pattern.

## Native checks

Set `ERGODIS_SOURCE` and `ERGODIS_RLIB` following the native build instructions in the [verification guide](../README.md). With its matching Rust compiler, run from the paper directory:

```sh
nix develop "path:$ERGODIS_SOURCE/nix" -c bash verification/exceptional-open/pencil-native.sh
nix develop "path:$ERGODIS_SOURCE/nix" -c bash verification/exceptional-open/degrees.sh --check
```

The pencil driver verifies finite-field ranks independently at three finite parameters and at infinity. It records 210, 185, 210 and 204 at $t=3,1,\infty,5$, respectively. The degree driver uses 880 distinct Ergodis rank evaluations. Varying the bottom-right entry of each leading block gives a unique rank drop whose location determines its determinant modulo eleven from the preceding block. For either version of the degree driver, omitting `--check` writes the regenerated certificate to standard output. Native field ranks provide pointwise checks. Proving geometric smoothness over the whole algebraic closure requires the polynomial minors.

| File | Bytes |
|---|---:|
| `degrees-native.rs` | 595 |
| `degrees.json` | 7081 |
| `degrees.py` | 6128 |
| `degrees.sh` | 316 |
| `pencil-certificate.json` | 70782 |
| `pencil-check.py` | 3830 |
| `pencil-native.sh` | 624 |
| `pencil-native.txt` | 37 |
| `pencil.py` | 6366 |
