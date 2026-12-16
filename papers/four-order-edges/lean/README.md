# Lean companion for four-order-edges

Selected claim lem:clique · complete · 6 declarations.

The good balanced graph satisfies N ≤ 4Δ + 8.

The vertex type is finite and nonempty. Every set of distinct nonneighbors of any vertex has size at most Δ. Taking the entire set gives the usual degree bound. Ties are allowed, so four strict orders on an antichain specialize directly.

The count uses 4Δ directly and bypasses the intermediate bound |K|Δ. The reduction in lem:balance, deletion induction, construction and Betti application lie outside this comparison.

The import-only entry point is TavisRudd.Papers.FourOrderEdges.PaperInterface.
Verification.AxiomAudit prints every public type and axiom list.
The package pins Lean v4.32.0-rc1 and Mathlib 571b8a8e54219b4d393f75f4b8653fac08197fcc.
The proofs use no project axioms or native decisions.

From the workspace root, replay a clean package with the guarded queue.

~~~sh
root=papers/four-order-edges/lean
ns=TavisRudd.Papers.FourOrderEdges
lean/scripts/lean-build-queue.py build --lean-root "$root" --cores 20-23 --profile single --threads 1 --cache-mode require "$ns.PaperInterface" "$ns.Verification.AxiomAudit"
# Set run to the printed run directory after the aggregate gate passes.
logs=("$run"/logs/"$ns.Verification.AxiomAudit.quiet"/*/*/stdout.log)
make -C "$root" formal formal-audit AXIOM_LOG="${logs[0]}"
~~~

Use the captured output of a fresh elaboration. Source checks alone cannot
establish kernel acceptance. See verification/README.md for the comparison.
