# Claim audit

Of 57 claims, 46 are absent, 10 are fragments, 0 are conditional deductions
and 1 is complete. Of 83 reviewer terminals, 7 are auxiliary results.

The labels in `claims.json` cover the numbered definitions, lemmas,
propositions, theorems and corollaries. Each row restates the mathematical
claim and distinguishes what follows in Lean from what is still assumed.
A fragment can be an exact calculation or a theorem about abstract linear
maps. For example, a nonzero minor proves independence once the values of
the two functionals have been identified. It cannot identify those values
with Abel–Jacobi evaluations. Absence means that the interface supplies
no result for that claim. A conditional deduction would cover the full
implication with specified inputs. Complete coverage requires all parts
of the stated result.

The macros in `formal-annotations.tex` produce no printed text. Each
label records its coverage and the Lean declarations assigned to it,
its internal prerequisites, external inputs and computational evidence.
The proof markers include the two deferred arguments. Five definitions
have no proof. The arguments for `thm:graph-functional`, `lem:smoothness`,
`lem:detector` and `prop:integral-reciprocity` use running text.
The convention for ψ lies outside this inventory.

The edges in `dependency-graph.dot` record mathematical dependencies
selected by hand. Cross-references can also give context or point
forward. Edges run from prerequisite to dependent claim. The checker tests
identifier resolution and agreement with the annotations. Mathematical
dependence and the direction of the inference require review.
The source register `imported-sources.json` records where the manuscript
uses an external result, the statement it needs and the conventions
it uses. The register describes the paper's use of these sources.
Independent comparison with the original literature remains separate.
The evidence register `evidence.json` gives the commands to check the
computational inputs against the existing supplement. Its checksum
manifest is relative to the paper root.

From the paper root, `make formal` checks the sources, the recorded
statement and declaration digests, the graph and the negative tests.
It does not run the computations or elaborate Lean. To regenerate the
graph after reviewing an edge, run

```sh
python3 -B lean/verification/dependency_graph.py lean/verification/dependency-graph.dot
```

After reviewing a changed statement together with its Lean counterparts,
pass that label to `lean/verification/refresh_claim_digests.py` with
Python 3. The source digest includes each statement title and normalized
text. For Lean it includes declaration headers, ambient variables,
local notation and definition bodies. Changes to proofs and intervening
prose require separate review. Textual agreement cannot establish
semantic equivalence or detect every change in elaboration. For the independent axiom comparison, follow the
build instructions in `lean/README.md`, then run
`make formal-audit AXIOM_LOG=AXIOM_AUDIT_STDOUT` from the paper root.
