# C1412 handoff (2026-12-09, 12:25)

**State.** `conference-noise-metastability` is released as v0.13.0 (mirror tag; the push is Tavis's).
Everything is committed in the monorepo. Export history is in `notes/C1412/export-log.md`; triage
records are in `triage-report-{3,4}.md`; the framing plan and both reviews are in
`framing-plan.md`, `astra-plan-review.md` and `fable-plan-review.md`.

**Running.** Production simulation via `notes/C1412/sim/run_production.sh` (log at
`~/.cache/othello-c1412-production.log`). Five of six ε are done in `notes/C1412/sim/production/`.
`eps-0.0003125.json` (started 11:33) is expected to finish around 13:00–13:15. If the process
died (file empty and no `noise-six-sim` process), rerun just that ε:
`choom -n 1000 -- env RAYON_NUM_THREADS=12 ~/.cache/othello-c1412-sim-target/release/noise-six-sim --eps 0.0003125 --h 0.005 --replicas 12 --u-len 600 --u-burn 5 --seed 20261210 > notes/C1412/sim/production/eps-0.0003125.json`
(rebuild first if the binary is missing: see `sim/README.md`).

**Pilot result (passes).** Rescaled residence 2.63 → 2.34 from ε = 0.02 to 6.25×10⁻⁴ (raw times
grow ~180×), extrapolating to ~2.1–2.3 against the predicted K/(10g) = 2.211. Outside-core time
scales as ε^{1/2}. The 7/12 agreement crossing levels at ~1.42 versus the predicted K ln2/(12g) =
1.277: slow convergence, plausibly O(ε^{1/4}); state it as an observation.

**Next (in order).**
1. Summarize production (same script as the pilot summary: residence ± SE, crossing,
   conditioned agreement at u = 1, outside fraction); add `production/SHA256SUMS`; commit.
2. Figure (illustrative, non-load-bearing): (a) a valley-index trace at one ε (the simulator
   needs a small option to dump a trace segment); (b) agreement curves at 3–4 ε versus
   1/6 + (5/6)e^{−12gu/K}; (c) ε^{3/2}·residence versus ε with 2.211 and an ε^{1/2} or ε^{1/4}
   extrapolation. Caption: illustrative; residence times lie outside the theorems (no
   holding-time claim); the crossing converges slowly.
3. Move the simulator, scripts and data into
   `papers/conference-noise-metastability/verification/evidence/simulation/` as an evidence bundle
   (replay command, SHA-256, the reason for a custom kernel from `sim/README.md`, marked
   `load_bearing: false` like `numerical_diagnostics.py`). Register it in
   `verification/evidence.json` if the convention requires (read
   `notes/research-reproducibility-conventions.md` first), and refresh the evidence manifest with
   `python3 verification/verify.py`.
4. Add the figure and one paragraph to the paper (natural place: after `thm:markov` / the
   autocorrelation remark, or Section 6 near the ε^{−3/2} heuristic). Build with
   `nix develop . --command make verify verify-formal manuscript illustrated`; require no LaTeX
   warnings.
5. Fresh cold referee read (Fable, with the `papers/style-guide.md` conformance section; exclude
   the AI disclosure and Acknowledgments wording). It also covers the v0.13.0 framing changes,
   which were released without a cold read.
6. Triage, then export v0.14.0 (gates: disclosure diff against
   `sym5-griffiths-density`, process-word grep, exporter audit, manifest files tracked, sync,
   mirror `make check`, byte-identical PDFs, exporter `verify`, tag; update the summary mirror if
   the abstract changed).

**Still deferred on C1412** (from `triage-report-4.md`): symbol overloads τ, a, y, κ, α/β, h;
a numbered statement for the order-six Arrhenius law; RLCT / diffusion-resolvent literature;
tables. **Tavis decisions:** Acknowledgments stay as written.

Resume with: `go C1412 conference-networks finish simulation figure, bundle, cold read, export v0.14.0`
