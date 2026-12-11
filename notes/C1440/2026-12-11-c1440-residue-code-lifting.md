# C1440 — Residue Codes, Ramified Projectors, and Galois Defect (Reproducibility Adaptation & Audit)

- **Date:** 2026-12-11
- **Lane:** `quantum-codes` (with cross-lane bridges to `cubic-threefolds` / `golden` via §6.2 $p=5$ Hankel collision, and `conference-networks` via §7.1 order-10 rectified simplex)
- **Source archive:** `~/Downloads/residue_code_lifting_research_packet.zip` (dated 10 Dec 2026, SHA-256 `5cdbaa1381c97e7b2943366b961a6d3f805d22ce3e9b6356664b55287723d9cd`).

## Replay and Verification Commands

Run from the repository root (`/home/tavis/src/othello`):

```bash
# Non-destructive check (regenerates in tempdir, verifies byte-for-byte & SHA256SUMS):
uv run --with sympy==1.14.0 --with numpy==2.5.4 --with networkx==3.7 python3 notes/C1440/run_bundle.py --check

# Regenerate tracked results/ and SHA256SUMS:
uv run --with sympy==1.14.0 --with numpy==2.5.4 --with networkx==3.7 python3 notes/C1440/run_bundle.py --write
```

- **Environment / dependencies:** NixOS, `uv run` with Python 3.12+, `sympy==1.14.0`, `numpy==2.5.4`, `networkx==3.7`. All rank, norm, residue, Smith, and determinant computations use exact integer/rational arithmetic (`int64` / SymPy `ZZ`/`Rational`); no floating-point tolerance tests.
- **Adaptations from upstream packet:**
  1. Removed all import-time side effects and `../results/` relative path coupling (`sublines.compute(paley_data)` takes the dict in memory).
  2. Converted all JSON keys to `str` and enforced canonical sorted JSON (`sort_keys=True, indent=2`).
  3. Replaced NetworkX `next(iso.isomorphisms_iter())` in `paley.py` with the canonical lexicographically smallest isomorphism `min(...)` over all graph isomorphisms, removing dependence on NetworkX traversal order.
  4. Added `run_bundle.py --check/--write` with tempdir regeneration and `SHA256SUMS` covering both code and certificates.
  5. Semantic outputs cross-checked 100% identical to the upstream packet (up to canonical key order, explicit `support_test_mode` metadata, and the canonicalized `rectified_simplex_permutation`).

## Certificates, Scope, Seeds, and Trusted Boundary

| Artifact | What it certifies | Seeds / exhaustive scope / limitations |
|---|---|---|
| `results/edge_codes.json` | Johnson edge-residue codes $E_p$ on $K_{p+2}$ for $p \in \{3, 5, 7, 11, 13\}$: dimension $p+1$, self-orthogonality, Schur square $\mathbf{1}^\perp$, CSS parameters $[[\binom{p+2}{2}, \frac{(p+1)(p-2)}{2}, 4]]_p$, explicit self-dual completions of length $p(p+1)$ (verified extended ternary Golay weight enumerator $\{0:1, 6:264, 9:440, 12:24\}$ at $p=3$). | Exhaustive weight enumerators via composition histogram for $p \le 7$ and word-by-word cross-check for $p \le 5$; all column triples checked independent for $p \le 7$; `weight_enumerator` is `null` for $p=11, 13$ (by design). Classical code parameters (Key–Moori–Rodrigues); not a distance-optimality claim. |
| `results/paley.json` | Paley conference matrices $C$ for $q \in \{5, 9, 13, 17, 25, 49, 81, 125\}$: exact $C \equiv V^T H V \pmod p$ factorization, $p$-rank $((p+1)/2)^f$, Schur square $\mathbf{1}^\perp$, Smith exponent histograms (cross-checked against SymPy integer SNF for $q \le 49$), embedded denominator flag equality for $P_\pm$ at square $q$, prime-order Hankel catalecticant reduction, exhaustive char-5 singular locus of $c \equiv \det(M_{i+j}) \pmod 5$ (all 3,124 nonzero vectors give exactly the 6 $\mathbb{F}_5$-points of the rational normal quartic), and exact order-10 bridge $(I-C_0/3)/2 = J/10 + P_{\text{rect}}$ with all 512 binary eigenlines per sign. | Uses seeded `np.random.default_rng(q)` for 20 moment-vector spot-checks at prime $q$ (supplemented by exhaustive $\binom{q+1}{s}$ minor identity checks for $q \le 13$ and the manuscript's algebraic proof). $p=5$ collision is a special-fibre model only; does not compute nearby cycles or IJ reduction. |
| `results/sublines.json` | For $q = p^2$ ($p \in \{3, 5, 7\}$): enumeration of all $p(p^2+1)$ $\mathbb{F}_p$-sublines of $\mathbb{P}^1(\mathbb{F}_{p^2})$ (every triple covered exactly once), unique signed $\{0, \pm 1\}$ eigenvector lifts $Cv_L = \pm p v_L$, exact tight-frame identity $\sum_{\epsilon_L=\epsilon} v_L v_L^T = p(p+1)P_\epsilon$, CSS parameters $[[p^2+1, (p-1)^2/2, p+1]]_p$, and full mod-$p$ rank $(q+1)/2$ of sparse lifts in each eigenspace. | Exhaustive over all 210 four-subsets at $p=3$; **seeded sample** (`np.random.default_rng(p)`, 2,000 random $(p+1)$-subsets) at $p=5, 7$ (infinite classification comes from the manuscript's cross-ratio proof, not the sample). Full $\mathbb{Z}_p$-lattice generation is verified only at $p=3, 5, 7$. |
| `results/flag_lift.json` | Constructive simultaneous rational centered rank-3 projector $P$ on $N=19$ coordinates realizing three independent prescribed denominator flags at $p=3$ (exponents $1,2,3$), $p=5$ ($1,1,2$), and $p=7$ ($2,3,3$), verified by both direct column elimination on $P$ and $R = I - J/N - P$ and SymPy integer SNF, plus exact frame-determinant valuation $-\sum a_i$. | Rational centered projector only (not constant-diagonal). Extra denominator primes outside $\{3, 5, 7\}$ are not controlled. |
| `results/local_tight_lifts.json` | Local $\mathbb{Q}_p$ constant-diagonal centered rank-4 lifts of split-quadric residue matrices ($N = (p-1)(p+1)^2 \in \{32, 144, 384\}$ for $p \in \{3, 5, 7\}$) modulo $p^6$, verifying the two-graph connectivity Jacobian criterion (full ranks 45, 157, 397) and independent matrix-level checks of $A^2 \equiv pA$, $A\mathbf{1} \equiv 0$, and all $N$ diagonal entries (including the omitted equation). | Local congruence certificates mod $p^6$ over $\mathbb{Z}_p$ only; neither global rational constant-diagonal lifts nor real positivity follow. |

## Manifest (`notes/C1440/SHA256SUMS`)

All code and certificate hashes are tracked in `notes/C1440/SHA256SUMS` and verified on every `run_bundle.py --check` run.

## Mystery Ledger (`ej` + `tt` closeout)

1. **Universal $\mathbb{Z}_p$-generation by sparse subline lifts:** At $p=3, 5, 7$, the signed subline eigenvectors $v_L$ span the full $(p^2+1)/2$-dimensional reduced primitive eigenspace $U_\pm$ mod $p$ (hence generate $M_\pm$ over $\mathbb{Z}_p$ by Nakayama's lemma). Whether this holds for all odd primes $p$ — and how it compares to the Nov 2026 Fourier bases of De Bruyn et al. (`arXiv:2611.25727`) and van Lint's 1979 GQR codes — is open. *Primary novelty/research gate before paper promotion.*
2. **Globalizing Theorem 3.2 (constant-diagonal lifts):** The two-graph connectivity Jacobian proof gives local $\mathbb{Q}_p$ equal-diagonal projectors cleanly, but no global rational/real lifting theorem is known. *Open — genuine architectural boundary.*
3. **Characteristic-5 Hankel collision vs. `icosahedral-cubic-pencil`:** At $p=5$, $c \equiv \det(M_{i+j}) \pmod 5$ merges both golden chordal branches with the conference cubic, separated at first ramified order by $2\sqrt{5}s$. Whether this local chart constrains nearby cycles or intermediate Jacobian reduction at $p=5$ is unproved. *Cross-lane bridge to `cubic-threefolds`.*
