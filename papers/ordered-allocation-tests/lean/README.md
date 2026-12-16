# Lean companion for ordered-allocation-tests

Selected claim lem:run · fragment · 17 declarations.

For every boundary load there is a strict gap at a prefix on the reference run. A rival may have a different path. The fixed witness inequalities also force every maximizing selection to use the full target load.

For 0 < m < s+r the boundary consists of loads l with |l| = m. An exact reading bounds every attainable term and attains equality at some load. The reference and deleted tables have finite correct runs of the same deterministic strategy from the same initial state. Their free readings agree. The abstraction permits any legal prefix as a query.

The strategy interface takes the query type, exact readings and correct termination as inputs. It abstracts from constructing job menus, legal appends and the maximizing selection. Exact load uses feasibility at the selection’s own load. For lem:axes one needs persistence of the earlier reward and the fact that the later unit option was available earlier or that options from distinct jobs fit together and the earlier option pays at least one. No precision or list construction bound is claimed.

The import-only entry point is TavisRudd.Papers.OrderedAllocationTests.PaperInterface.
Verification.AxiomAudit prints every public type and axiom list.
The package pins Lean v4.32.0-rc1 and Mathlib 571b8a8e54219b4d393f75f4b8653fac08197fcc.
The proofs use no project axioms or native decisions.

From the workspace root, replay a clean package with the guarded queue.

~~~sh
root=papers/ordered-allocation-tests/lean
ns=TavisRudd.Papers.OrderedAllocationTests
lean/scripts/lean-build-queue.py build --lean-root "$root" --cores 20-23 --profile single --threads 1 --cache-mode require "$ns.PaperInterface" "$ns.Verification.AxiomAudit"
# Set run to the printed run directory after the aggregate gate passes.
logs=("$run"/logs/"$ns.Verification.AxiomAudit.quiet"/*/*/stdout.log)
make -C "$root" formal formal-audit AXIOM_LOG="${logs[0]}"
~~~

Use the captured output of a fresh elaboration. Source checks alone cannot
establish kernel acceptance. See verification/README.md for the comparison.
