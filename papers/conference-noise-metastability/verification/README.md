# Evidence supplement

This directory is the paper-local reproducibility package for the finite and
symbolic claims used in `conference-noise-metastability`. The analytic proofs of
the ground-state classification, uniform quartic comparison, singular Laplace
asymptotics, two-sided capacity limit, and capacitary hitting-time identity
remain primary in the manuscript.

The publication-facing files use mathematical names only. Internal workflow
identifiers and host-specific paths are excluded and rejected by `verify.py`.

Run the compact standard-library gate from the paper directory:

```text
python3 verification/verify.py --check
```

Run both symbolic generators in `--check` mode and both independent stdlib
replays with:

```text
make verify-sources
```

Run the optional non-load-bearing numerical diagnostics (QMC estimate of $K$ and
1000-start local search) with:

```text
make verify-diagnostics
```

## Formal-annotation and Lean claim-map audit

Checked coverage snapshot: 10 claims; 9 absent; 1 fragmentary; 0 conditional; 0 complete; 6 reviewer terminals, of which 0 are machinery serving no current manuscript claim.

Check manuscript annotations, imported-source and evidence registries, the deterministic dependency graph (`verification/dependency-graph.dot`), and the Lean claim map with:

```text
python3 lean/verification/check_formal_artifact.py --source-only
```
