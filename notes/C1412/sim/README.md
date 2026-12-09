# Illustrative switching simulation (C1412)

**Why not Ergodis.** Ergodis (native and Evolve) is an exact structure-compiling solver for
optimization, logic, SAT and algebraic kernels; it has no stochastic differential equation or
Langevin integrator, so it cannot express this computation. Per the project's build rules, a
custom kernel was written under the card instead. It is not reusable enough to justify an
`ergodis-private` branch. The kernel follows the relevant parts of `~/src/ergodis-dev/PERFORMANCE.md`:
allocation-free hot loop, run constants fixed outside the loop, heavy runs under `choom -n 1000`
with at most 12 workers, and an out-of-tree target under `~/.cache/`.

**What it computes.** Ten phases with independent noise, dθ_i = Σ_k C_ik sin(θ_k − θ_i) dt +
√(2ε) dW_i, integrated with the Leimkuhler–Matthews scheme (h = 0.005; an h = 0.0025 check agrees).
Valley cores are defined by the overlaps m_α = |s_α·z|/10 > 0.95. Outputs are the stationary
two-time agreement curve (rescaled time u = ε^{3/2}t), core-to-core residence times and the
fraction of time outside the cores. Nothing is load-bearing for any theorem.

**Build and run.** `cargo build --release --target-dir ~/.cache/othello-c1412-sim-target`, then
`./run_pilot.sh` and `./run_production.sh` (seeded and deterministic). Data lives in `pilot/`
and `production/`, with `SHA256SUMS`.

The authoritative copy (simulator, data, figure script, SHA256SUMS) now lives in
`papers/conference-noise-metastability/verification/evidence/simulation/`; this directory keeps
the pilot runs only.
