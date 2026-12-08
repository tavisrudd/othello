# Noise Chooses Six States: Barrierless Metastability in a Conference Network

Tavis Rudd · December 2026

We prove that arbitrarily weak isotropic noise concentrates the invariant
measure of ten identical phase oscillators with signed conference couplings on
six binary configurations, even though the ground-state locus is a connected
graph of fifteen circles (thirty geodesic arcs) joining those six states. The
partition function is asymptotic to an explicit constant times $\varepsilon^{7/2}$,
governed by a uniform quartic normal form at the singular junctions. We prove a
two-sided Dirichlet-energy limit on the doubled complete graph $K_6$, obtaining
the exact full-arc conductance $g = \sqrt{30}\,\pi^4 / 96$ in unnormalized units
and a polynomial mean first-passage time of order $\varepsilon^{-3/2}$ for the
capacitary boundary starting law. Every result persists under an arbitrary
smooth energy perturbation of size $\varepsilon$, with explicit vertex weights
and edge resistances. A general local theorem identifies when a network of
quartically singular ground-state curves exhibits this entropic selection
($d > 2$ soft modes). By contrast, the six-oscillator conference network has
isolated Morse minima forming a dodecahedral saddle graph and an exponential
Arrhenius timescale. Both transverse relaxation along a ground-state arc and
its stochastic resistance are determined by optical cut eigenvalues. The full
trace-process Markov-chain limit for ten oscillators remains open.

## Repository layout

- `main.tex`, `main.pdf` — manuscript (Sections 1–8 and Appendix A, including the
  self-contained order-six critical-point census).
- `visual_proof/` — four-page visual companion (`noise_visual_proof.tex`,
  `noise_visual_proof.pdf`).
- `verification/` — paper-local reproducibility package (`verify.py`,
  `evidence_manifest.json`, `EVIDENCE.md`, and the two exact symbolic bundles
  `ten_mode_metastability` and `six_mode_dodecahedron` with independent
  standard-library rational replays, plus non-load-bearing `numerical_diagnostics.py`).
- `lean/` — paper-local Lean 4 companion (pinned to `leanprover/lean4:v4.36.0`).
- `flake.nix`, `flake.lock`, `pyproject.toml`, `uv.lock`, `Makefile` — pinned
  TeX and Python verification toolchains.

## Verification and build

From this directory:

```sh
python3 verification/verify.py --check
make verify-sources
make manuscript
```

Optional non-load-bearing numerical diagnostics (quasi-Monte Carlo estimate of
the vertex constant $K$ and 1000-start local optimization):

```sh
make verify-diagnostics
```

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## License

See `LICENSE`.
