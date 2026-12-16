# Lean companion for edit-robust-summaries

Selected claim prop:states · complete · 18 declarations.

Equality after every permitted sequence of at most k writes, equality of the visible scores and equality of the capped threshold tables are equivalent. A function occurs as a visible part precisely when every positive cell is visible.

Edits are common named overwrites. Repeated writes count separately in a sequence. In a batch only the last value for each distinct cell matters. Scores may be restricted to 0 through S and legal_sequences enforces the same bound on writes. The argument permits k = 0, zero scores and ties.

The j-th largest padded score reaches t > 0 exactly when the capped count is at least j, for 1 ≤ j ≤ k+1. Lean uses this count representation directly. At t = 0 the count depends only on the cone size. The decoding of a padded list and the extraction of a maximum from positive thresholds are mathematical identifications in prose. Lean does not implement a sorting routine or prove the later counting and space bounds.

The import-only entry point is TavisRudd.Papers.EditRobustSummaries.PaperInterface.
Verification.AxiomAudit prints every public type and axiom list.
The package pins Lean v4.32.0-rc1 and Mathlib 571b8a8e54219b4d393f75f4b8653fac08197fcc.
The proofs use no project axioms or native decisions.

From the workspace root, replay a clean package with the guarded queue.

~~~sh
root=papers/edit-robust-summaries/lean
ns=TavisRudd.Papers.EditRobustSummaries
lean/scripts/lean-build-queue.py build --lean-root "$root" --cores 20-23 --profile single --threads 1 --cache-mode require "$ns.PaperInterface" "$ns.Verification.AxiomAudit"
# Set run to the printed run directory after the aggregate gate passes.
logs=("$run"/logs/"$ns.Verification.AxiomAudit.quiet"/*/*/stdout.log)
make -C "$root" formal formal-audit AXIOM_LOG="${logs[0]}"
~~~

Use the captured output of a fresh elaboration. Source checks alone cannot
establish kernel acceptance. See verification/README.md for the comparison.
