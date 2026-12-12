# Editorial brief — Noise Chooses Six States

**Paper** `conference-noise-metastability` · **Owner** Tavis Rudd · **Date** 2026-12-12

**Status** Proposed charter. It carries forward the documented reader and scope decisions.

**Baseline** `1c3448de5` (v0.17.1 authority), `papers/conference-noise-metastability/main.tex`, `body.tex` and tracked `main.pdf`. Evidence locators below are relative to the paper directory unless they begin with `notes/`.

## Mathematical identity

- **Object and question.** Ten identical oscillators with symmetric signed unit couplings have a connected set of minimum-energy states. Which configurations does weak noise select, and what governs motion among them when every connecting arc stays at minimum energy?
- **Principal result.** `body.tex`, `sec:intro`, `thm:main` (1)–(3), at zero perturbation. The quotient ground-state set is a doubled $K_6$, the Gibbs law tends to the uniform law on its six vertices, and the valley index at times scaled by $\varepsilon^{-3/2}$ converges in finite-dimensional distributions to the six-state chain with off-diagonal rate $2g/m_\star$. The proof points to `thm:graph`, `thm:mass` and `thm:markov`.
- **Decisive idea and bottleneck.** The junction stores Gibbs mass of order $\varepsilon^{7/2}$ and a regular arc has conductance of order $\varepsilon^5$. Their ratio predicts the timescale. The finite-dimensional limit also requires fast local equilibration and identification of the voltage at the mouth of each horn with the valley mean. The untruncated rescaled quartic measure has zero spectral gap. Expand the fixed-radius Poincaré estimate and the resistance comparison across radii that removes the mouth error (`thm:poincare`, `lem:horn`, `app:poincare`).
- **What should stick.** Six equal-energy configurations become preferred states because the neighborhoods at the junctions hold more equilibrium mass, and narrow tubes control how quickly probability moves between them.
- **Proof spine.** (1) The conference eigenspace and rectangle argument give thirty straight arcs. (2) The arc Hessian and the fast-variable minimum give eight quadratic directions on open arcs and a five-fast/four-soft split at a vertex. (3) The quartic integral gives vertex weights and the one-dimensional resistance integral gives arc conductances. (4) Fixed-radius local mixing flattens the resolvent within each valley, and the horn estimate matches arc ends to those values. (5) The resulting finite network resolvent yields the finite-time joint laws, with parallel conductances added.
- **Supporting results.** `sec:times`, `thm:time` gives a separate mean hitting-time law from the capacitary boundary distribution on a ball. At fixed radius it uses truncated conductances and takes $\varepsilon\downarrow0$ before $\delta\downarrow0$. `sec:general`, `thm:general` (1)–(4) isolates the mechanism, including the $\varepsilon^{-(d+2)/4}$ scale and fixed reversible energy perturbations $\varepsilon V$. `sec:six`, `prop:six-arrhenius` and `app:six`, `thm:six-census` provide an independent order-six comparison. The switching simulation illustrates the order-ten theorem.
- **Quantifier and evidence boundary.** In `thm:main` and `thm:markov`, take any fixed sufficiently small valley radius $\delta>0$ before $\varepsilon\downarrow0$. Starts are stationary or Gibbs conditioned on one sheared cylinder. The general theorem also allows starts supported in that cylinder with uniformly integrable densities relative to its Gibbs law. The general zero set is a finite graph of embedded geodesic arcs on a compact flat torus, joining distinct vertices in whole line germs, with positive open-arc normal Hessian, common $d>2$, a positive fast block if present, and a reduced quartic with precisely those zero lines and positive spherical Hessian transverse to them. Read convergence as a statement at finitely many times. The text proves the diffusion asymptotics. The supplement checks `thm:graph` under its phase conventions and selected algebraic/finite-chain fragments, including those attached to `thm:markov`. The simulation and numerical estimate of $m_\star$ serve as illustrations. See `claim-ledger.md`, `app:verification` and `lean/README.md`.
- **Open cases.** `sec:open` identifies excursion tightness for a path limit, short-time smoothing for point starts, and exclusion of higher-energy minima for arbitrary starts and a matching spectral lower bound. The fixed-size or nonreversible perturbation crossover, marginal $d=2$ dynamics and variable $d$ lie outside the proved graph limit.

## Intended readers

- **Primary reader and venue.** Steven Strogatz and mathematicians who prove Kuramoto landscape and synchronization results, as specified in `notes/C1412/paper-brief.md`. Their question is what signed wiring and zero restoring rates do to collective phase dynamics. A rigorous nonlinear-dynamics or mathematical-physics venue is a plausible class. Confidence is high in the reader and provisional in venue fit, pending a target and a length check.
- **Background and conventions.** Assume phases, rotating frames, gradient flow, the Hessian and the Kuramoto order parameter. Begin with the grid and its apex. Set $C^2=9I$, remove the common phase, state unnormalized pair coupling and noise amplitude $\sqrt{2\varepsilon}$, and keep $K$ for coupling, $m_\star$ for the mass prefactor, $T_B$ for the hitting time and $\tau$ for arc position. Use the six overlaps $|s_j^\top z|/10$ to identify states. Retain `tab:neighbourhoods` so a reader can match the ball, valley cylinder and simulation overlap set to the result that uses it.
- **Adjacent readers and distractions.** For metastability probabilists, bridge arc conductance to the Dirichlet form and valley observations to the resolvent; keep proof details and method citations in `app:poincare`. For physicists, give a one-clause connection to fluctuation selection and immediately return to how the system moves. Keep the order-six census, method survey and reproducibility details off the introductory route.
- **Calibration.** These passages calibrate exposition. The prior source reads are recorded in `notes/C1412/strogatz-voice.md`; the 2021 abstract and theorem were also checked against the cached text for this brief.
  - Townsend, Stillman and Strogatz (2020), *Dense networks that do not synchronize and sparse ones that do*, p. 1 and §III.A. Name which restoring rates vanish and explain why linearization leaves a question. [Paper](https://arxiv.org/abs/1906.10627v4)
  - Kassabov, Strogatz and Townsend (2021), *Sufficiently dense Kuramoto networks are globally synchronizing*, abstract, §III and Theorem 5. Put the coupling convention beside the model, translate one spectral quantity into a phase picture, and give the exact theorem with its hypotheses. [Paper](https://arxiv.org/abs/2105.11406v1)
  - Kassabov, Strogatz and Townsend (2022), *A global synchronization theorem for oscillators on a random graph*, §II and Theorem 11. Give the proof transition before its estimates and state what the controlling quantities buy. [Paper](https://arxiv.org/abs/2203.03152v1)
- **Calibration still open.** The three examples are from one closely related author group. A target venue and its treatment of long analytical appendices remain unverified. Confirm those only if the author selects a venue.

## Placement and voice

- **Title, abstract and opening.** Keep the six selected states and the barrierless polynomial time as the headline. Start with the signed grid, follow one row-to-row half-turn in `fig:model`, then state `thm:main` and give the $5+4$ versus $8$ direction count. The half-turn is the minimal example a synchronization reader needs. The $d=3$ doubled cube belongs with the general theorem (`prop:three-torus`).
- **Proof and supporting material.** Keep the order-ten sequence from `sec:geometry` through `sec:poincare`. Place the elementary resistor minimization before `thm:cap`, then expand the failure of the untruncated gap and what the fixed-radius estimate supplies. Keep the simulation by the switching theorem, the general criterion in its adopted single theorem, the order-six comparison late, and the full estimates and audit in the appendices and verification package.
- **Protected passages.** Preserve the author’s exact AI disclosure in `body.tex` and `README.md`, the author line, citation and license blocks, and the approved acknowledgment in `body.tex` and `README.md`. Preserve the approved README grid opening and the theorem’s two starting laws. See `notes/C1412/paper-brief.md` and `notes/C1412/exposition-review-triage.md`.
- **Voice and candidate cuts.** Lead with an observable phase motion, use “restoring rate” and “resistor” with a first-use gloss, specify scales and starts, and give an inference per paragraph. Borrow the calibration papers’ pacing and precision while keeping Tavis’s phrasing. If the opening still stalls, test shortening the capacitary-start aside to a pointer to `thm:time`. Keep its precise starting law and limit order beside that theorem. Keep the numerical diagnostics and dependency map with verification.

## Gate

- **Prior reading and disposition.** `notes/C1412/front-matter-read.md` was a brief-informed reader check. It recovered the graph, selection and finite-time switching, and flagged missing exponent bookkeeping and mixed neighborhood terms. The current key-idea paragraph and `tab:neighbourhoods` address that feedback. The targeted R1–R28 disposition is in `notes/C1412/exposition-review-triage.md`. A cold inference for v0.17.1 remains open per `notes/C1412/export-log.md`, v0.17.1.
- **Decisions and claim ledger.** Tavis approved the primary reader, the order-ten spine and the targeted scope. The export log records the $m_\star$, overlap and $T_B$ changes. Reconciled the headline against `thm:main`, `thm:markov` and `thm:general` (3)–(4). The exact remaining editorial risk is reading the capacitary mean or a simulation residence time as a theorem about the valley-index paths. Keep the distinct starts, neighborhood definitions, and fixed-radius versus sequential limits visible at those locators.
- **Approval and next review.** This charter and venue class await author approval. A future review of the revised assembled manuscript should test whether its opening communicates the same theorem and start restrictions unaided. The existing paper-specific review instructions stay in the owning record.

### Checklist disposition

- [x] Alias, owner, pinned source, baseline PDF and evidence.
- [x] Primary reader, venue class, conventions and adjacent-reader bridge.
- [x] Exact result, mechanism, hypotheses, open cases and evidence.
- [x] Three calibration passages and remaining venue question.
- [x] Placement, cuts and protected material.
- [ ] Approval of this charter and venue choice.
- [x] Revision and prior review scope identified.
- [ ] Fresh cold read at the pinned revision.
- [ ] Calibrated comparison after approval.
- [ ] Full rendered revision and word-budget comparison. This review was scoped to the brief.
- [ ] Final disposition of the reader risks after that comparison.
- [ ] Owning-card and release disposition. Brief-only scope.
- [ ] Export and mirror checks for a future release. Brief-only scope.
