# Claim audit

Of 62 claims, 49 are absent, 11 are fragments, 0 are conditional deductions
and 2 are complete. Of 133 reviewer terminals, 15 are auxiliary results.

Run `python3 -B lean/verification/review_claim.py lem:models --types`
from the paper root to read a statement comparison. The view derives
from the same data used by the gate. The statement revision is the
SHA-256 digest of the normalized statement, including its title.
The section digest also tracks changes to proofs under an unchanged
statement. It hashes the sorted section filenames, each followed by a
zero byte and the raw SHA-256 digest of that file. Locations point to
the statement and its proof marker where one is present. Use
`thm:selmer-basis --types` to compare the introduction with the proof in
section 5 and inspect the exact hypotheses of the Lean declarations.
The view uses the same graph to distinguish prerequisites cited in a
proof from dependencies in its statement. The status beside each label
refers to that manuscript claim. The list does not describe Lean imports
or imply that a complete proof requires every cited result.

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
The proof markers include the three deferred arguments. Five definitions
have no proof. The arguments for `thm:graph-functional`, `lem:smoothness`,
and `lem:detector` use running text.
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
Python 3. For Lean the digest covers declaration headers, ambient
variables, local notation, definition bodies and the recorded types
printed by Lean. Changes to proofs and intervening prose need separate
review. Keep the proof comparison in the claim map current even if
the signatures are unchanged.

For the type and axiom comparison, follow the build instructions in
`lean/README.md`, then run
`make formal-audit AXIOM_LOG=AXIOM_AUDIT_STDOUT` from the paper root.
The audit checks the exact types printed by `#check` with implicit
arguments exposed and layout normalized. It compares each kernel
axiom list separately. These reference types come from the reviewed
solution. A comparison against an independently authored mathematical
statement would require a separate target and adapter.

## Coefficient map after descent

The proof of `prop:integral-reciprocity` in `sections/06c-coordinate.tex`
uses the following auxiliary results. Their types and hashes appear
in `elaborated_types.json` and the machinery list of `claims.json`.

* Lines 6–13 use `TorsionQuotient.kernel_of_coordinates` and
  `separate`. Embed the additive lattice in scalar coordinates over a
  common field with diagonal Z action. This comparison is an input.
  The intersection vanishes on U/xU even if the quotient has torsion.
  The square-zero example `nilpotent_obstruction` shows the risk of
  dropping the kernel condition.
* Lines 19–24 use `TorsionQuotient.loss`. Supply the fixed annihilator
  and boundary estimate, taking a to mean the paper's a′. The input
  `descend` of `CoefficientMap.extend` is the implication on the powers
  of the local class furnished by the Hensel comparison at lines 15–18.
* Lines 26–34 use `CoefficientMap.annihilator` to pass from powers to
  the entire annihilator. `PrincipalExtension.quotient_baer` proves the
  ideal criterion by lifting to the principal ideal domain, and
  `prescribe` extends the map on the cyclic span. `CoefficientMap.extend`
  gives a linear functional sending the descended class to π^h₀ P.

Divisibility by π^a suffices to construct the functional. For example,
vπ(P) ≤ a and m > a + h₀ ensure a nonzero value. Uniformity in the place
and exponent, geometric realization, Galois equivariance and crystalline
descent remain separate. The full proposition retains its absent status.
