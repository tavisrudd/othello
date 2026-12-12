# Finite checks for the theta and rigidity calculations

Run `make verify` in the repository root. Equivalently, with CPython 3.14.3,
SymPy 1.14.0 and mpmath 1.3.0, use the following commands. The theta
runner imports the modules in `code/` relative to its own path. Leave
assertions enabled. No network inputs, random choices or external data
are needed once the dependencies are installed.

```sh
cd verification
sha256sum -c SHA256SUMS
sha256sum -c partitions.sha256
python3 run_bundle.py --check
python3 partitions.py --check
```

Both scripts also accept `--write` to recreate their results. The first
regenerates `SHA256SUMS`. After a deliberate change to the partition
calculation, refresh its separate manifest with
`sha256sum partitions.py partitions.json > partitions.sha256`.
The manifests record hashes of all scripts and canonical outputs.
`sizes.tsv` records the byte counts.

## Theta calculations

Each stem below names a Python module in `code/` and a JSON result in
`results/`. The runner recomputes all sixteen and compares the serialized
bytes and the hashes. It ends with `Theta --check PASSED` followed by
the comparison summary. Computations are trusted executions. In particular,
symbolic linear algebra and polynomial ideals rely on SymPy. Finite
series and numerical checks alone cannot identify an analytic function.

| Stems | What is tested |
|---|---|
| `theta`, `phase_audit` | Two enumerations through degree 80, by norm and by convolution. The phase search fixes the diagonal and the valuation matrix and checks all 1,024 binary edge phases against 496 odd characteristics. Only the twelve labelled pentagons survive the leading test. |
| `geometry`, `lift` | A smooth reduction at 11, the linear system through the frame and a finite formal lift through order four at 11 and 17. |
| `modular_parameter`, `level1_modular_global` | Modular coefficients, the formal inverse and the symplectic splitting matrix. The analytic modular argument is separate. |
| `level2_five_adic_descent`, `level3_toroidal_chart` | Truncated arithmetic modulo powers of five, an involution and a Hankel identity, and linear and quadratic chart data. These do not certify descent of an intermediate Jacobian over a local field. |
| `doors_1_to_4`, `r10_nodal_stratification` | Finite Paley and tangent calculations, the boundary lift and identities for the nodal strata. |
| `segre_r10_voronoi_chart`, `segre_marked_chart_theorem` | The ray matrices, gradient linearization, lattice bases and permutation lifts. |
| `level10_hafnian_and_canonical`, `level20_fricke_r10_duality` | Evaluation at a particular matrix, Hessian and Jacobian ranks, equivariant lift, duality and second-order coefficients. A Hessian rank alone does not classify a singularity. |
| `a5_fricke_overlap_theorems`, `portfolio_bridges_resolvent_theta_lattice` | Fixed lines, matrix transformations, face restrictions and actions modulo two. The mpmath relative errors at 30 decimal digits are diagnostics only. |

## Partitions

The ten rays occur in the order given by `partitions.json`. A set of
indices is stored as a binary mask with the least significant bit at
index zero. The program reconstructs an odd contradiction for the
nine-block family and verifies its coefficients before reduction. For
eight blocks it exhausts one triple or two disjoint pairs, a total of
120 + 630 partitions. It checks each integral witness against signed
circuits and hyperplane normals independently of the elimination that
produced it. In some cases it first rotates the labels. This is
recorded in the digest of the 750 triples of input, rotated input and
witness. Success prints `Verified nine-block contradiction and 750
integral eight-block extensions.` The extension to fewer blocks uses
coarsening in the text. The case check says nothing about other
obstructions or other parameter spaces.

## Typesetting

`make manuscript` compares the tracked PDF to a three-pass build in
a temporary directory using the pinned Nix environment. Use `make update`
to replace the PDF. The full command `make check` runs both verification
and the typesetting check.
