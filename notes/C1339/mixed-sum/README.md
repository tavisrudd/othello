# Mixed Fano divisor and degree-six difference control

Enter the pinned shell with `nix develop ~/src/ergodis/nix` before running the commands below. Its Rust compiler matches the cached Ergodis library. A rustup compiler with the same version number can reject that library with E0514.

The [report](../report--mixed-fano-sum-divisor.org) gives an equation over the marking field, the proof that the mixed map is birational, and the prime components on the sheared chart. The equation is in determinant form. The two input arithmetic circuits and the fully specified operations on them are sufficient to define it without an oracle for the generic fibre.

| Object | What the replay checks |
|---|---|
| [Smooth pair](tangent.md) | Native Ergodis ranks at 23, an integral determinant-one minor, and the exterior expansion of the degrees 4,320 and 38,880 |
| [Monodromy control](control.md) | All 27 lines and 72 roots, invariant block sizes and the six representatives of each root |
| [Source chart](line-algebra.md) | The degree-five Macaulay ranks of both marked cubic-surface sections and their 16-point line algebras |
| [Raw bases](base.md) | The five edge values for each marking, transfer to the common elliptic curve, and the mixed translation |
| [Polynomial circuits](chart.md) | Regeneration of every arithmetic gate in the mixed sum and difference, chart divisors, and the lifts of the fifth elliptic point |
| [Actual pair at 23](witness.md) | All thirteen mixed equations, all 68 boundary factors and the fifth point (18,15) |
| [Determinant checks](deformation.md) | Why escaping roots must be removed before specializing source weights, including the effect of retaining one by mistake |
| [Equation specification](equation.json) | Bounds recomputed from both circuits, polynomial normal-form reference implementation on a second exact control, branch-sign derivative, and the boundary degree inequality |

From the Othello root run the following. The native kernels run first. The host needs Rust 1.95.0 and the native Ergodis debug libraries identified by the sub-bundles. The symbolic rational identities use SymPy 1.14.0 through the offline uv cache. They require a function field, polynomial differentiation, or symbolic determinants in indeterminates. The modular native checks address finite matrix ranks. Plain Python also decodes the circuits and independently checks the finite witness.

```sh
bash notes/C1339/mixed-sum/replay.sh
```

The full determinant of the mixed equation has 18,120,139,108,167,168,000,000,000 rows in this presentation. The replay regenerates the input and extraction recipe and independently checks the mechanism on small systems. The generic identities and multiplicities follow from the proof in characteristic zero. A directly evaluable list of expanded coefficients and a full-size elimination replay are unavailable. No long elimination was run.

The [hash manifest](SHA256SUMS) pins the proofs, programs, outputs and imported manuscript sections used by the bundle. [File sizes](bytes.tsv) are in bytes. The monodromy theorem, Fano tangent theorem, minimal surface class and normalization of the edge maps are imported geometric results.
