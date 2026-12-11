# C1439 — Theta Reconstruction of the Six-Axis Cubic Pencil (Reproducibility Adaptation & Audit)

- **Date:** 2026-12-11
- **Lane:** `cubic-threefolds`
- **Source archive:** `~/Downloads/arithmetic_frames_theta_combined_packet.zip` (dated 10 Dec 2026, SHA-256 `636e663ac1693ecd14c622baa4a3d0b05890b1df288c8158ca9e90157999247a`; new addendum under `new_research/`). The nested predecessor archive `previous/arithmetic_frames_monodromy_combined_packet.zip` (6.8 MB) is not duplicated here and remains a separate candidate for ingestion if needed.

## Replay and Verification Commands

Run from the repository root (`/home/tavis/src/othello`):

```bash
# Non-destructive check (regenerates in tempdir, verifies byte-for-byte & SHA256SUMS):
uv run --with sympy==1.14.0 python3 notes/C1439/run_bundle.py --check

# Regenerate tracked results/ and SHA256SUMS:
uv run --with sympy==1.14.0 python3 notes/C1439/run_bundle.py --write
```

- **Environment / dependencies:** NixOS, `uv run` with Python 3.12+ and `sympy==1.14.0`. No floating-point arithmetic, no network access, no random seeds (100% deterministic canonical enumeration).
- **Adaptations from upstream packet:** Removed import-time side effects, enforced canonical sorted JSON (`sort_keys=True, indent=2`), added explicit `--out` per script and unified `run_bundle.py --check/--write` with tempdir verification and `SHA256SUMS` covering both code and certificates. Semantic outputs cross-checked 100% identical to the upstream packet's `results/*.json`.

## Certificates, Scope, and Trusted Boundary

| Artifact | What it certifies | What it does NOT certify / trusted boundary |
|---|---|---|
| `results/theta.json` | Exact agreement between direct norm-bounded enumeration and independent 3+3 moment convolution through $q^{80}$ (728,224 vectors across 81 shells, two distinct test-vector pairs); vanishing of all 81 gradient shells; exact cross-product $B(q)\prod(1-q^{2n})^6 + 9qA(q)\prod(1-q^{6n})^6 = 0$ through $q^{80}$ (first possible $v$-exponent $329 > 288$). | The all-orders identity $h(q) = -27(\eta(6\tau)/\eta(2\tau))^6$ relies on classical harmonic theta modularity on $K = 4L \oplus \langle 2\rangle$ (level 192, weight 6), Scheithauer Prop. 4.5, Ono's eta-quotient criterion, and the $\Gamma_0(192)$ weight-9 valence bound (288). Individual closed forms for $A(q), B(q)$ are not proved. |
| `results/phase_audit.json` | Exhaustive Gaussian-integer audit of all $2^{10} \times 496 = 507{,}904$ pairs $(D, a, b)$ of binary off-diagonal phase graphs and odd characteristics: exactly 12 survivors (the 12 labelled pentagons with $a=b=\mathbf{1}_5$), and vanishing of their next two shells (60 and 180 vectors). | Fixed diagonal phases ($1$), fixed valuation matrix $Q = I_5 + J_5$, and leading-gradient vanishing only; isolated exceptional zeros of non-pentagon gradient series are not classified. |
| `results/geometry.json` | Projective smoothness of $3c + s = 0$ ($h=1$) over $\overline{\mathbb{F}}_{11}$ via unit Groebner bases on all 5 affine charts (also records $p=7$ failure); rank 30 for the 6-node singularity conditions among 35 cubic monomials; rank 5 for the row-sum-zero $K_5$ edge-weight space and explicit 5-element cubic basis. | Certifies generic smoothness of the pencil (hence smooth on a punctured disc near $q=0$), not smoothness at every parameter. Complex IJ identification $A_{\Omega(\tau)} \cong J(X_{h(q)})$ relies on Casalaina-Martin–Friedman / Grushevsky–Hulek / Mumford tangent-cone reconstruction, not proved in code; arithmetic descent and quadratic twist remain separate. |
| `results/lift.json` | Exact finite-field recursion of the non-pentagon boundary phase lift (sum of two pentagons with weights $1, 2$) through $q^4$ over $\mathbb{F}_{11}$ and $\mathbb{F}_{17}$, including cube-root series, with all 6 gradient coordinates vanishing. | Finite-characteristic checks only; characteristic-zero formal/analytic lifting relies on the manuscript's IFT proof with rank-5 initial Jacobian. Does not classify global moduli branches or relate free weights to node-smoothing parameters. |
| `results/modular_parameter.json` | Independent check of $q^6 j(6\tau) = (T+27)(T+3)^3/T$ against $E_4(6\tau)^3/\Delta(6\tau)$ through $q^{36}$, and exact integral power-series inverse of $-h(q)/27$ through $q^{36}$. | Classical $X_0(3)$ formula (Maier Table 7); not claimed novel. Local parameter invertibility holds at primes $p \ne 3$ but does not determine arithmetic twists. |

## Manifest (`notes/C1439/SHA256SUMS`)

All code and certificate hashes are tracked in `notes/C1439/SHA256SUMS` and verified on every `run_bundle.py --check` run.

## Mystery Ledger (`ej` + `tt` closeout)

1. **Individual modular forms $A(q)$ and $B(q)$:** Theorem 3.1 proves the ratio $B(q)/A(q) = -9(\eta(6\tau)/\eta(2\tau))^6$ by killing a weight-9 cross-product, leaving the individual weight-6 forms $\mathcal{A}(z), \mathcal{B}(z)$ unidentified (and leaving open whether $A(q), B(q)$ have common zeros in the upper half-plane where the cubic tangent cone would degenerate). *Open — natural next step in `cubic-threefolds`.*
2. **Five free phase weights vs. independent node-smoothing parameters:** Theorem 6.2 lifts any 5-parameter row-sum-zero boundary phase perturbation to an odd theta triple point, but does not yet match those 5 free parameters to the 5 independent node-smoothing coordinates on the 6-nodal cubic boundary. *Open — potential bridge to multi-parameter degenerations (Engel–de Gaay Fortman–Schreieder).*
3. **Why $p=7$ fails smoothness for $h=1$:** `geometry.py` finds $3c + s = 0$ singular mod 7 (at least one chart ideal is non-unit) and smooth mod 11. Likely a benign discriminant factor of $X_1$ at 7 (compare $p=5$ ramification), not yet factored against the pencil discriminant. *Low-priority check if `theta` is promoted to a paper.*
4. **Literature boundary:** Needs a dedicated cold audit against Grushevsky–Hulek (`arXiv:1103.1857`, `1103.1858`), Grushevsky–Salvati Manni (`arXiv:2307.05238`), and van Geemen–Yamauchi (`arXiv:1506.05346`) before promoting to a standalone `papers/` manuscript.
