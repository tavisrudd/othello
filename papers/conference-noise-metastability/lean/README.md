# Lean companion to *Noise Chooses Six States: Barrierless Switching of Ten Kuramoto Oscillators*

This Mathlib-only Lean 4 package is the paper-local formal companion for the
finite algebraic and combinatorial identities of the order-ten and order-six
conference-matrix Kuramoto models.

Its reviewer-facing entry point is

```text
TavisRudd.Papers.ConferenceNoiseMetastability.PaperInterface
```

and its axiom audit is

```text
TavisRudd.Papers.ConferenceNoiseMetastability.Verification.AxiomAudit
```

## Toolchain

- Lean: `leanprover/lean4:v4.36.0` (pinned in `lean-toolchain`)
- Mathlib: `v4.36.0` commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (pinned in `lakefile.toml`)
- Nix shell: `flake.nix` + `flake.lock`

## Modules

- `TavisRudd.Papers.ConferenceNoiseMetastability.OrderTenMatrix` — definitions
  of the order-ten signed symmetric conference matrix `orderTenConference` and
  its six binary `+3` eigenstates `binaryEigenstate`, with kernel-checked
  proofs of `C^2 = 9 I_10`, `C V = 3 V`, `V^T V = 12 I_6 - 2 J_6`, and
  `V V^T = 6 I_10 + 2 C`.
- `TavisRudd.Papers.ConferenceNoiseMetastability.PaperInterface` — thin
  reviewer-facing aggregate of public paper terminals.
- `TavisRudd.Papers.ConferenceNoiseMetastability.Verification.AxiomAudit` —
  `#print axioms` audit of every public terminal.

## Scope and trust boundary

Checked coverage snapshot: 10 claims; 9 absent; 1 fragmentary; 0 conditional; 0 complete; 6 reviewer terminals, of which 0 are machinery serving no current manuscript claim.

All theorems in `OrderTenMatrix` are proved by Lean kernel reduction over
finite index sets (`Fin 10`, `Fin 6`), with no `sorry`, no custom axioms, and
no `native_decide`. The analytic Laplace asymptotics, two-sided Dirichlet-form
capacity limit, local Poincaré inequality, and finite-dimensional Markov-chain
convergence proofs live in the accompanying manuscript.

Check the static claim-map, annotation, docstring, and dependency-graph gate with:

```text
python3 lean/verification/check_formal_artifact.py --source-only
```
