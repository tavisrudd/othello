# Lean companion for surviving-multiple-losses

Selected claim lem:projection · complete · 8 declarations.

For a spanning list, survival of every permitted loss is equivalent to surjectivity of each kernel projection onto the entire lost coefficient space.

The selected list is finite and spans the ambient vector space. Each permitted loss F consists of at most k distinct indices in the vulnerable set. Safe purchases are retained. The argument works over any field.

Coefficient spaces and block maps are given directly, so no matrix conversion algorithm is required. Empty and total loss and the single-block specialization are checked separately. The field-size estimate and optimization algorithm are outside this lemma.

The import-only entry point is TavisRudd.Papers.SurvivingMultipleLosses.PaperInterface.
Verification.AxiomAudit prints every public type and axiom list.
The package pins Lean v4.32.0-rc1 and Mathlib 571b8a8e54219b4d393f75f4b8653fac08197fcc.
The proofs use no project axioms or native decisions.

From the workspace root, replay a clean package with the guarded queue.

~~~sh
root=papers/surviving-multiple-losses/lean
ns=TavisRudd.Papers.SurvivingMultipleLosses
lean/scripts/lean-build-queue.py build --lean-root "$root" --cores 20-23 --profile single --threads 1 --cache-mode require "$ns.PaperInterface" "$ns.Verification.AxiomAudit"
# Set run to the printed run directory after the aggregate gate passes.
logs=("$run"/logs/"$ns.Verification.AxiomAudit.quiet"/*/*/stdout.log)
make -C "$root" formal formal-audit AXIOM_LOG="${logs[0]}"
~~~

Use the captured output of a fresh elaboration. Source checks alone cannot
establish kernel acceptance. See verification/README.md for the comparison.
