# Two uses of restriction to a monodromy kernel

Of 2 selected proof passages, 2 are fragments. The labels refer to the
parent theorems in `sym5_fano_family.tex`. This inventory covers only the
selected arguments. It makes no coverage assessment of the remaining
manuscript.

| Parent theorem | Selected argument | What remains outside Lean |
| --- | --- | --- |
| 1.1, `thm:cofinite` | In “The two classes”, the restriction for a single nonzero residual combination gives every translation. | The content lemma, monodromy and simplicity inputs, passage to a connected cover and the specialization argument. |
| 1.2, `thm:division-degree` | A supplied nonzero residual combination cannot vanish on the kernel of the **full** elliptic Tate action. | The two-copy argument, closedness, integral lift and field-degree claim. |

The kernel itself may be noncommutative. The homomorphism
`Translations.kernelHom` uses additive notation on its source and maps
into the additive group of the coefficient module. By
`Translations.mem_kernelImage`, every element of the stable image is
attained by a kernel element. This matters for transitivity.

The two arguments share the scalar calculation in `Restriction`. We list
its declarations once under Theorem 1.2. Theorem 1.1 uses them through
`Translations`. A submodule of two copies can project onto each copy and
still be proper, as the diagonal illustrates. Passing from the one-copy
result to the joint image therefore needs an additional argument.

## Read a comparison

Run from the paper root with Python 3.11 or later.

```sh
python3 -B lean/verification/review_claim.py thm:cofinite --types
python3 -B lean/verification/review_claim.py thm:division-degree --types
```

The reader checks the sources before showing the paper and Lean conclusions,
assumptions and proof routes. It reports manuscript locations, the SHA-256
of the TeX file and each Lean declaration's location. Omit `--types` for
a shorter view. The optional types and axiom lists are recorded outputs.

The TeX source has no formal annotations. The checker uses the existing
labels and named detached proofs, with the paragraph boundaries recorded
in `check_formal_artifact.py`. The claim map records the logical inputs for
these passages. In `dependency-graph.dot`, the edge from `lem:content`
records the independence input to the first argument. The second edge
records the use of residual independence on the fibres retained in the
proof of Theorem 1.1. It does not assert that the first Lean fragment
proves this input. These two abstract arguments call for no separate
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
the corresponding output of `#print axioms` and `#check @`. The reference
types come from the reviewed solution. No independently authored Lean
target is compared here.

## Review changes

A row binds the parent theorem statement, the selected proof text and the
preceding context in that proof separately. This catches a change to the
definition of the kernel before the second passage. The digests ignore TeX
comments and normalize whitespace. The declaration digest
includes the source headers and variable context, definition bodies and
recorded Lean types. Review proof changes even when these digests are
unchanged. Only after rechecking the comparison, refresh the affected
label, regenerate the graph if its inputs changed and repeat both checks.

```sh
python3 -B lean/verification/refresh_claim_digests.py thm:cofinite
python3 -B lean/verification/dependency_graph.py lean/verification/dependency-graph.dot
```

Use `--all` in place of the label only when establishing a reviewed baseline.
