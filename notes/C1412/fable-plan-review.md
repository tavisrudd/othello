# Review of framing-plan.md (conference-noise-metastability, v0.12.0)

Read: framing-plan.md, dynamicist-read.md, main.tex, README.md, style-guide.md, body.tex
Sections 1–9 and the verification section (Appendices A–B only skimmed by heading). All
derivations below are by hand from the paper's own formulas; nothing was simulated.

Verdict: the plan is sound in direction. Four items need correction before drafting (findings
1–4), the simulation needs a different primary observable and integrator (5–6), and two
sub-items conflict with the style guide or with a theorem's stated boundary (7–8).

## A. Findings, most important first

1. **The r = 2/5 statement is true but representative-dependent; do not make it a proposition
   or say r "cannot see the switching" without the gauge caveat.**
   Derivation. With Section 2's C (apex positive), r_i = −1 on row i, +1 elsewhere, so
   1·r_i = 1 + 9 − 2·3 = 4 and 1·(−c_j) = −4. On the circle z = s_α cos τ + i s_β sin τ,
   Σz = ±4 cos τ ± 4i sin τ, so |Σz| = 4 for every τ (both arcs), and r = 2/5 on all of M. Correct.
   Problem. Conference matrices are used up to switching (Sections 3–4 switch freely). Under
   the gauge θ_j → θ_j + π for σ_j = −1, r becomes |σ·z|/10. Switching s_1 to the all-ones
   vector gives r = 1 at s_1, r = |s_1·s_β|/10 = 1/5 at the other five (B^T B = 12I − 2J), and
   r² = cos²τ + sin²τ/25 along an arc out of s_1. So in that gauge r does see the switching.
   The blindness is a property of the Section 2 representative, for which the pure-permutation
   automorphisms (rows, columns, transpose; transpose plus global π sends r_i to −c_i) act
   transitively on the six states and preserve Σz. That symmetry gives the stronger and exact
   statement: the stationary law of r conditioned on a valley is the same for all six valleys.
   Also r is constant only on M; at noise ε it fluctuates by O(ε^{1/2}) (first-order variation
   of |Σz| at a binary state vanishes).
   Recommendation. One remark, not a proposition (style guide: hierarchy; a gauge-dependent
   two-line fact should not sit at theorem weight). State the gauge-invariant order parameters
   alongside: the six Mattis overlaps m_α = |s_α^* z|/10, with m_α = 1 at s_α, 1/5 at the other
   five, m_α² = cos²τ + sin²τ/25 on an arc from α, and Σ_α m_α² = z^*BB^T z/100 = 12/10 on M.
   These are the observables that do see the hops and are the natural simulation index.

2. **"Entropic barrier ≈ ½ ε ln(1/ε)" is right as a mass ratio, wrong as a barrier height, and
   the plan's wording invites the wrong reading.**
   Derivation. Junction mass Kε^{7/2}; arc mass per unit length ε⁴ w(s). Ratio = Kε^{−1/2}/w(s)
   (a length), so ε ln(ratio) = ½ ε ln(1/ε) + O(ε). Mean exit time = mass/capacity =
   Kε^{7/2}/(10gε⁵) = (1/ε)·ε^{−1/2}·K/(10g): ε^{−1} is diffusion with diffusivity ε along an
   O(1) length, ε^{−1/2} is the occupancy ratio. The attribution of the extra ε^{−1/2} is correct.
   Three corrections.
   (a) The one-dimensional potential of mean force F(s) = −ε ln ρ(s) along an arc has
   ρ(s) ≈ ε⁴ w(s) ∝ ε⁴ s^{−3} down to the core scale s ~ ε^{1/4}, where ρ ~ ε^{13/4}. Its depth
   is therefore ¾ ε ln(1/ε), not ½; the missing ¼ is the core width ε^{1/4}
   (ε^{13/4}·ε^{1/4} = ε^{7/2}). A reader who histograms a simulation will measure ¾. State
   the ½ as "log of (junction mass)/(arc mass per unit length)", and give the general values:
   depth (d−1)/4, mass ratio (d−2)/4, which vanishes at the marginal d = 2 and reproduces
   timescale ε^{−1}·ε^{−(d−2)/4} = ε^{−(d+2)/4}.
   (b) It is not a barrier: F is a logarithmic funnel F ≈ 3ε ln s rising monotonically from
   the core to a broad plateau, and the resistance ∫ds/w is spread over the whole arc
   (sin³2τ), not concentrated at a saddle. Kramers-type "barrier top" intuition does not
   apply. Say "entropic trap" or "free-energy difference".
   (c) ΔF → 0 in energy units as ε → 0; only ΔF/ε diverges, logarithmically. "No energy
   barrier" in the abstract is accurate and worth the two extra words.
   Fick–Jacobs: the analogy is to soft-walled channels of width √ε; no Zwanzig D(s) correction
   enters at leading order. One sentence; Hsu and Holmes-Cerfon already carry this point.

3. **Heat capacity 7/2 is correct, but convergence in law of U/ε does not give it; add the
   two-line moment argument, and fix the mode-counting gloss.**
   Derivation. For fixed s ∈ (0,1), E[e^{sU/ε}] = Z_{ε/(1−s),V}/Z_{ε,V} → (1−s)^{−7/2} by
   eq:Z, so exponential moments are bounded, U/ε is uniformly integrable with all powers, and
   ⟨U⟩/ε → 7/2, Var(U)/ε² → 7/2. Since V does not depend on ε, ∂⟨U⟩/∂ε = Var(U)/ε² exactly,
   so the configurational heat capacity tends to 7/2 (k_B = 1, T = ε). Without this step the
   claim outruns thm:mass as stated. Comparison values: 8/2 = 4 by harmonic counting on an
   arc, 9/2 at a Morse minimum of the nine-dimensional quotient.
   Gloss. "Four quartic soft modes give 4 × 1/4" is loose: q is not a sum of four independent
   quartics and vanishes on lines. The correct reason is homogeneity (virial): q(X) under
   e^{−q}dX is Gamma(d/4,1), as Step 2 of thm:general already says. Write f/2 + d/4.

4. **The conversion ε = DN/K, time unit N/K, is correct; three presentation hazards.**
   Convention assumed: dθ_i = [ω_i + (K_c/N) Σ_j C_ij sin(θ_j − θ_i)] dt + √(2D) dW_i,
   independent W_i, i.e. ⟨ξ_i(t)ξ_j(t′)⟩ = 2D δ_ij δ(t−t′), ω_i = 0. With J = K_c/N this is
   dθ = −J∇E dt + √(2D) dW. Put t′ = Jt: dθ = −∇E dt′ + √(2D/J) dW′, matching the paper's
   √(2ε) with ε = D/J = DN/K_c and paper time = (K_c/N)·physical time. For σ dW conventions
   (⟨ξξ⟩ = σ²δ), ε = σ²N/(2K_c); give both.
   (a) Symbol clash: K is the paper's vertex-mass constant (K ≈ 122.9) and κ is taken twice.
   Use J for the per-pair coupling, mention K_c/N once in words.
   (b) The paper's process lives on T^n/S^1. Say in one clause that the standard n-oscillator
   Langevin equation projects onto it exactly: E is rotation-invariant, the mean phase is an
   independent Brownian motion of variance 2εt/n, and θ − mean has generator εΔ − ∇U·∇ on 1^⊥
   (this needs V rotation-invariant).
   (c) Some network papers normalize by degree (here 9), not N; say which.
   Physical prediction to state: residence time ≈ 2.21 (N/K_c)(DN/K_c)^{−3/2}.

5. **Simulation: the primary observable must be the proved one (panel (c)), and residence
   times need a hysteretic definition, or the figure contradicts the theorem's own caveat.**
   thm:markov states "No path-space or holding-time convergence is claimed"; Open problem 1 is
   exactly that. A headline panel of mean residence times against K/(10g) presents as
   confirmed something the paper declines to assert. Promote the two-time agreement
   probability 1/6 + (5/6)e^{−12gt/K} from optional to primary, and caption the residence-time
   panel as a numerical observation consistent with the chain, outside the theorems. Design in
   Section C.

6. **Euler–Maruyama at an affordable step biases the prefactor by about the target accuracy.**
   For a transverse mode of stiffness λ, EM's stationary variance is ε/(λ(1 − λ dt/2)). An arc
   has three more stiff transverse modes than a junction (λ⁺ ∈ [4,6] in each pair), so w is
   inflated by about Π(1 + λ dt/4): about 7% at dt = 0.02, i.e. residence times 7% short.
   Use the Leimkuhler–Matthews scheme, x_{k+1} = x_k − dt ∇U(x_k) + √(2ε dt)(ξ_k + ξ_{k+1})/2
   (exact configurational variance for quadratic modes, same cost), or EM at dt ≤ 0.005.
   The problem is not stiff in the usual sense: λ_max = 6 for every ε, so dt is ε-independent
   and the cost is only the ε^{−3/2} horizon.

7. **Item 5(f) conflicts with the style guide.** "For a formal result, name the formal theorem
   and toolchain; report axioms, admitted declarations…" The paper's axiom report is one
   sentence already. Keep it; do not move it to the README. Shortening the bundle inventory
   in that section is fine.

8. **Item 5(e) must not remove the boundary from thm:markov or from eq:gapupper.** A single
   Scope paragraph after the main results is good and matches "state priority boundaries
   once". But the sentence inside thm:markov is statement wording (claim-map review), and the
   one-sidedness sentence qualifies a specific display. Delete repeats in running prose only
   (thm:general-markov versus thm:markov duplicates, the tail of Section 6).

9. **Item 4(d) contains a factual slip.** The network is global: C is a signed complete graph.
   The accurate reason is that Watanabe–Strogatz needs every oscillator driven by one common
   field, whereas here the fields H_j = Σ_k C_jk z_k differ (C has full rank, and the signs are
   not of product form σ_jσ_k, which would gauge away), and Ott–Antonsen is an N → ∞
   continuum ansatz. Likewise Hong–Strogatz conformists/contrarians have per-oscillator
   signs K_i, a non-symmetric and hence non-gradient coupling: cite it as a contrast, with
   Daido's symmetric random couplings and van Hemmen–Wreszinski as the true neighbours.

10. **Item 4(c): the existing sentence about V is already correct; add, do not narrow.**
    A coupling error εδC gives V = −½ z^*δC z, a smooth function. Write "coupling biases of
    order ε" and add that frequencies ω ∈ 1^⊥ are a non-gradient drift (ω·θ is not periodic),
    so the process is non-reversible at any size. Open problem 3 says a frequency spread
    "lifts the degeneracy of the arcs"; that is accurate for coupling errors but not for
    frequencies, which tilt rather than lift. Fix that wording in the same pass.

11. **Item 5(c): two names are not enough.** thm:general has vertices that are not binary
    states. A workable set is three: "binary state" (the six points at n = 10), "junction"
    (a vertex with its quartic local geometry, general theory), "valley" (neighbourhood;
    "valley index" is already in thm:general-markov). Drop "vertex" where "junction" serves.

## B. Answers to the five questions

1. Worse for the primary audience? Yes in four places: an r proposition at theorem weight
   (finding 1); "entropic barrier" replacing a precise mass ratio (2); a residence-time
   figure beside a theorem that disclaims holding times (5); removing in-statement
   boundaries or the axiom report (7, 8). The reordered opening is fine if eq:model,
   eq:generator and results (A)–(F) stay on pages 1–2; the style guide's default opening
   already asks for object and question first.
2. Entropic framing: ½ and the ε^{−1/2} attribution are correct as a mass ratio; as a
   barrier it is misnamed and the pointwise depth is ¾ (finding 2).
3. Conversion: correct under the stated SDE convention (finding 4).
4. Simulation: Section C.
5. Missing: Section D.

## C. Simulation design for item 1

Scales in paper units (K ≈ 122.88, g ≈ 5.5576, L ≈ 4.867, core radius ≈ 1.7 ε^{1/4}).
Predicted mean holding time 2.211 ε^{−3/2}: 781, 2210, 6250, 17700, 50000, 141000 at
ε = 0.02, 0.01, 0.005, 0.0025, 0.00125, 0.000625. Time in transit is not small: arc mass
outside radius-1 neighbourhoods is about 1.8 ε^{1/2} of the total (from ∫w ds ≈ 45 per arc),
i.e. 18% at ε = 0.01, 9% at 0.0025, 4.5% at 0.000625. Leading corrections are O(ε^{1/2}).

1. ε grid: 0.02, 0.01, 0.005, 0.0025, 0.00125, 0.000625 (add 0.0003 if cheap). The plan's
   range stops where the asymptotics begin. With a correction 1 + bε^{1/2}, |b| ~ 2, the local
   log–log slope at ε = 0.01 is off by about 0.08; a raw slope fit over 0.02–0.0025 will not
   return −1.50. Fit T ε^{3/2} = a + b ε^{1/2} and report a against the prediction; show
   T ε^{3/2} against ε^{1/2} as the diagnostic panel rather than only a log–log line.
2. Integrator: Leimkuhler–Matthews, dt = 0.02, on raw phases θ ∈ R^10 (no wrapping; all
   observables through z). Repeat the two middle ε at dt = 0.01 and report the shift.
   Projecting the noise onto 1^⊥ is optional; observables are rotation-invariant.
3. Valley index: quotient distance d_α(θ) = min over common phase and the s_α ↔ −s_α branch of
   the wrapped deviation norm (near s_α, the standard deviation of θ_j − arg s_αj times √10).
   ι = α if d_α ≤ δ, else 0. This is the ambient-ball plateau set of Section 5. Use δ = 0.8
   and δ = 0.5 (δ_1 < L/4 ≈ 1.22; need 1.7 ε^{1/4} < δ, so δ = 0.5 only for ε ≤ 0.005).
   Cheaper equivalent for plotting: argmax_α m_α with threshold m_α ≥ 1 − 0.48(δ/v)², v² = 48/5.
4. Hops: hysteretic (core-to-core). A hop i → j is recorded when the path first enters
   {ι = j}, j ≠ i, after last being in {ι = i}. Never use a nearest-state index with a
   midpoint boundary: mid-arc recrossings make the mean residence time depend on the
   sampling interval. Estimate the exit rate as (hops)/(total time), which is free of
   end-of-run censoring; confidence interval by bootstrap over replicas.
5. Sample size: holding times are near-exponential, so n hops give relative error 1/√n.
   ±10% at 95% needs 400 hops; take ≥ 2000 per ε (±4.5%). At the smallest ε one holding
   time is 1.41×10⁵ time units = 7×10⁶ steps at dt = 0.02, so 2000 hops cost about 1.4×10¹⁰
   replica-steps of a 10×10 mat-vec: minutes compiled, under an hour batched in numpy
   (for example 100 replicas × 20 holding times). Keep ≥ 20 holding times per replica.
6. Start and burn-in: start each replica at a uniformly chosen binary state (exactly
   stationary across valleys by symmetry), discard one predicted holding time (local mixing
   time is O(δ²/ε), shorter by ε^{1/2}), and discard the first hop.
7. Comparisons.
   (i) Primary, theorem-matching: P(ι(0) = ι(t)), conditioned on ι(0) ≠ 0, against
   1/6 + (5/6)exp(−12g ε^{3/2} t/K), rate constant 12g/K = 0.543; this involves the full g
   and is δ-independent in the limit.
   (ii) Exit rate against 10g_δ/K with the truncated conductance of eq:conductances, not
   10g/K: g_δ^{-1} = g^{-1} − 2∫_0^δ ds/w ≈ g^{-1}(1 − 0.065 δ⁴), a 6.5% effect at δ = 1 and
   2.7% at δ = 0.8. Comparing a core-to-core time with K/(10g) at fixed δ builds in that bias.
   (iii) Destination frequencies against 1/5 each; arc used (two per pair) against 1/2.
   (iv) Free by-products that test thm:mass directly: histogram of U/ε against Gamma(7/2,1)
   (mean and variance 7/2, the heat-capacity statement), and time outside valleys against
   the predicted c(δ) ε^{1/2}.
8. Time-series panel: ε ≤ 0.0025, plotted against ε^{3/2}t, showing index 0 (in transit) as
   its own level, with r(t) underneath staying near 2/5. At ε = 0.02 the signal is not a
   clean telegraph process and should not be the illustration.
9. Pitfalls: EM bias (finding 6); recrossing; fitting a bare slope; comparing with g instead
   of g_δ; random initial phases (possible higher-energy minima are Open problem 2: start on
   M and log max U); cross-platform floating-point drift (pin the environment, use a
   counter-based generator with per-replica streams, hash the reduced data not raw paths);
   the six-oscillator contrast only makes sense for ΔE/ε between about 5 and 12
   (ε ≈ 0.0026–0.006, holding time 1/(3κ)·e^{ΔE/ε} from 5×10³ to 2×10⁶), which barely overlaps
   the ten-oscillator grid, so make it a separate optional panel in 1/ε, or drop it.
10. Process rules that bind: Ergodis-first (record the reason if numpy or Rust is used),
    the reproducibility bundle convention, a README Verification-table row under
    "non-load-bearing diagnostics", and a `make verify-diagnostics` target.

## D. Cut, change, add

Cut or shrink.
1. r as a proposition → a remark with the gauge caveat and the Mattis overlaps (finding 1).
2. Item 5(f) (finding 7). The six-oscillator simulation panel unless cheap (C.9).
3. Literature list: cite at most what the model actually neighbours (Daido; van
   Hemmen–Wreszinski; one spurious-minima source for Open problem 2). The style guide warns
   against describing neighbouring work at length to say it differs.

Change.
4. "Entropic barrier" → "entropic trap / free-energy difference", with ½ and ¾ both stated
   (finding 2). Abstract: "with no energy barrier to cross"; mirror in the README lede.
5. Heat capacity with its moment argument and the virial wording (finding 3).
6. Dictionary paragraph with J, both noise conventions, the projection clause (finding 4).

Add (absent from the plan, present in the advisory read or needed by the style guide).
7. Hop anatomy, the best physical gloss available: along an arc the disagreement set of
   s_α and s_β (four oscillators, or equivalently the other six) rotates rigidly by π relative
   to the rest, phases e^{±iτ}; the two arcs of a pair are the two senses of rotation. This is
   what the Figure 1 inset should show, and it explains "doubled".
8. Langevin form first, then the generator (advisory item 13); "overdamped XY model with ±J
   couplings" once; "Mattis gauge" for switching.
9. One-clause glosses at first use for capacity, local Poincaré inequality, horns (advisory
   item 10; style guide "Layered exposition").
10. An explicit decision on the two advisory items the plan drops silently: abstract length
    (style guide: nothing cut may be lost, README lede must track) and the optical title and
    vocabulary of Section 3.
11. A stated validity range from the simulation ("the six-state picture is quantitative
    below ε ≈ …"), which is what the dynamics reader most wants and the theorems cannot give.
12. Bookkeeping: any new remark or proposition needs its \coverage annotation and claim-map
    row; the illustrated edition and visual companion must stay consistent with a changed
    Figure 1; mandatory blocks untouched (the plan already says so).

Overclaim watch-list: "cannot see the switching" (gauge, and only on M); "barrier";
"heat capacity" without moment convergence; "four quartic modes"; "non-global network";
residence-time agreement read as a holding-time theorem; a −3/2 slope claimed from ε ≥ 0.0025.
