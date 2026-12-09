# C1412 — triage of the fifth cold referee read (2026-12-09)

Report: `notes/C1412/cold-referee-report-5.md`. Recommendation: **accept after revision**. No
mathematical error; all constants reproduced independently. Literature record for this round:
`notes/C1412/literature-round5.md` (no source at full text; partial reads with cache keys and
sha256).

Commits: `75f40d8e0` (simulation figure and bundle), `0cbc75596` (manuscript, registries, README,
literature notes).

Validation: `make verify verify-formal manuscript illustrated` exit 0; Underfull 3 (main) and 4
(illustrated), unchanged; no other LaTeX warnings; formal checker PASS (24 claims: 18 absent,
5 fragment, 1 complete).

## Major comments

- **M1 (conditioned start): fixed.** New `cor:conditioned-start` after the remark following
  `thm:general-markov`: start from μ conditioned on Ã_i^δ, fdd converge to the chain started at i.
  Checked: (iii) with t₁ = 0 divided by μ(Ã_i^δ) → π_i > 0 (`lem:general-cyl`(ii)); the Markov
  property at time 0 identifies the conditioned law. Claim row (absent, no Lean), ledger row,
  digest, graph; (D), Scope, abstract, README lede and conclusion mention it.
- **M2 (only known instance): fixed.** Restricted to conference networks. Referee's torus example
  added as the paragraph "An elementary instance" after the proof of `thm:general`. All hypotheses
  are verified there: doubled cube graph, N = d = 3, f = 0, q = Σx_i²x_j², spherical Hessian 2I,
  normal Hessian 2 sin² s I, conductance 2, timescale ε^{-5/4}. The text now states that f = 0 is
  allowed and that hypothesis (a) gives opposite pairs and even degree (m8).
- **M3 (literature): fixed for the priority items.** Added Rezakhanlou–Seo (Poisson equation),
  Lee–Seo II (resolvent, Thm 3.5) and Landim–Lee–Seo (Thms 2.1–2.2) to Related work. The duplicated
  LMS and Hsu sentences are merged. Avelin–Julin–Viitasaari is cited for degenerate critical
  points. The real-log-canonical-threshold reading (7/2, multiplicity one, U real analytic) follows
  the Gamma paragraph, citing Lin, Thm 2.10. Multiplicity two and the Moessner–Chalker XY cluster
  (|sin θ|⁻¹, Sec. IV.A) are added to the d = 2 remark. Michel is now cited at Thms 2.8, 5.8 and
  7.1, with the DOI added. Deferred: AGZV vol. II and Watanabe 2009 (books not reachable);
  Bovier–den Hollander monograph; Helffer–Klein–Nier (secondary only); Bovier–Gayrard–Klein II
  (verified metadata, not yet placed).
- **M4 (simulation): fixed.**
  - The paragraph and figure moved after `thm:markov` (Kuwae–Shioya paragraph).
  - Cores are described as plateau sets, with τ₀ = 0.3243 and arc length 1.005. Each contains
    Ã_i^δ, and the difference has vanishing mass, so the chain limit applies.
  - Δu = 0.02 is stated, with the excursion effect on residence times.
  - c = (5v/K)∫w dτ ≈ 2.37 was derived and confirmed (my computation gives 2.3687 at
    K = 122.88). The observed outside fraction divided by ε^{1/2} is 2.21–2.29 across the six ε,
    and c ε^{1/2} = 0.042 against 0.040 observed at the smallest ε. The text gives the
    leading-order statement only: the referee's normalized form cε^{1/2}/(1+cε^{1/2}) is not
    justified at second order, because the core mass has O(ε^{1/2}) corrections too.
  - Figure: panel (b) now plots agreement minus the chain limit, with markers and line styles;
    panel (c) now plots outside fraction against cε^{1/2}. Residence times appear in text only
    (standard error 0.04), so the error-bar convention is consistent.
  - `figure.py` computes c and writes it to `summary.json`. SHA256SUMS and the manifest are
    refreshed.
- **M5 (repeated disclaimers): fixed.**
  - The path-space, holding-time, pointwise-start and rate disclaimers now appear once in Scope
    and once in the conclusion; they are removed from `thm:general-markov`, `thm:markov` and the
    remark after `thm:time`.
  - The higher-minima caveat likewise appears in Scope and open problem 2. It is removed after
    `eq:gapupper` (now one sentence) and after `thm:markov`, and the Post–Simmer sentence is
    shortened.
- **M6 (records): fixed.**
  - (a) The imported-sources Bovier pinpoint is Section 2, Eq. (2.27). Verified in the published
    PDF; that paper has no Theorem 1.x. Eq. (2.27) is also cited in the proof of `thm:time`. The
    Michel pinpoint is updated.
  - (b) README coverage is now listed by label, with no counts that can go stale; the checker
    snapshot is regenerated.
  - (c) `verification/README.md` no longer lists environments. It now states which annotations
    are filled: main text, census and `lem:general-cyl`; the other appendix lemmas carry
    `\coverage` only.
  - (d) The simulation bundle is now in the README table, in `verification/README.md`, in
    EVIDENCE.md and in the verification appendix.
  - The Rust toolchain version is **deferred**: the version that built the data is not recorded,
    and the target directory no longer exists.

## Minor comments

- m1 typo line 42: fixed.
- m2 `|∇f|` → `|∇ψ|` in `thm:poincare`: fixed (digest refreshed).
- m3 Bovier Eq. (2.27): fixed (proof of `thm:time`).
- m4 Michel Thms 2.8/5.8 with 7.1: fixed.
- m5 ungrammatical funnel sentence: fixed.
- m6 G/H coset sentence: rewritten (definitions, why modulo ±I, G preserves E and H negates it).
- m7 `thm:bridge`: "counted with multiplicity" added (digest refreshed). The following paragraph
  now says that |S|, |T| are arbitrary and that k = n/2 − 2 is a hypothesis verified at order ten.
- m8: the even-degree sentence is added. Keeping `\uses{thm:time}` on `thm:general` is
  **rejected**: it records a conceptual dependency (Step 5 reuses the Green identity of
  `thm:time`).
- m9 parenthesis after `eq:gapupper`: removed with M5.
- m10 arc-mass constant: fixed. The new display `eq:arcmass` gives the normalized subarc mass
  with its constant.
- m11 ornamental "exact": two section titles, the defect identity, "exact critical-point
  classification" and "exact saddle Hessian factorization" are trimmed. Technical uses (exact
  arithmetic, census) are kept.
- m12 notation overload: **deferred** (see below).
- m13 vertex terminology drift: **deferred**.
- m14 panel (b) legibility: fixed (markers, difference plot).
- m15 bibliography:
  - Abdalla et al. now has Adv. Math. 488, No. 110773 and its DOI, from the Crossref record.
  - The LMS volume year is **deferred**: Crossref gives no print year, and none is asserted from
    memory.
- m16 QMC / L-BFGS-B: expanded in the verification appendix and in `verification/README.md`.
- m17: the Lean terminal for `thm:graph` (`groundStateLocus_decomposition`) is named in the
  verification appendix.

## Style conformance items

- "Reviewer" was a process word. Every "reviewer terminals" is now "interface terminals": in
  `verification/README.md`, `lean/README.md`, the `formal-annotations.tex` comment, and the
  snapshot string of this paper's `check_formal_artifact.py` (a wording-only gate change).
  "Annotations have been authored" is replaced. Lean README text such as "reviewer-facing" is not
  pinned by the checker and was left alone.
- The checker filename is removed from the census proof, which now cites the order-six bundle of
  Appendix C.
- README:
  - The `|G| = |H| = 60` table cells are rewritten without pipes.
  - Hard-coded theorem, lemma and section numbers are removed, which also removes the
    "Theorem 7.1" ambiguity.
  - The "bridge" metaphor is now "identity".
- Ending: Open problems is now "Conclusion and open problems", opening with a conceptual
  restatement. "Computational verification" is now Appendix C (`app:verification`), after the
  proof appendices, as in `chordal-conference-reconstruction`.
- Paragraph at the null-line classification: split, the long parenthesis rewritten as sentences,
  and "Notice that" and "moreover" removed. The remaining "Notice that" instances were already
  gone.
- `thm:markov` is now described as strong resolvent convergence in the Kuwae–Shioya sense (report §3.3,
  remark b), with the one-line reason.
- Process-word grep on the paper, README, verification guides and sim README is clean; it covered
  reviewer, referee, red team, forecast, registered, "fixed before", draft and the banned phrase.

## Deferred list (C1412 remainder)

- Notation: overloads of u, τ, ℓ, f, κ, a, s, g (m12), plus the earlier list: y, α/β, h; δ₁ beside
  δ₀; δ₀ forward-defined; "horn" before its definition. Also vertex terminology (m13).
- A precise main-theorem statement in the introduction (friction 1; style-guide opening step 2).
- One general proof of the mass and capacity limits with order-ten data substituted (friction 2;
  the referee recommends it but does not require it). Also the circular pointers between `thm:cap`
  and the appendix lemmas.
- A results-and-mechanisms table of exponents (mass, capacity, time; order ten and general).
- Literature: AGZV vol. II and Watanabe 2009 (books, not reachable); the Bovier–den Hollander
  monograph; Helffer–Klein–Nier (secondary only); placing Bovier–Gayrard–Klein II; Fick–Jacobs.
  The LMS volume year is still to be confirmed from the publisher.
- Rust toolchain version for the simulation data (not recorded; requires a rebuild or a recorded
  `rustc --version`).
- An uncertainty estimate for the conditioned agreement in the simulation.
- A numbered statement for the order-six Arrhenius law (`eq:sixgap` is prose); a numbered
  statement for the d = 3 instance if wanted.
- Long parentheses at the order-six quartic-points bullet; README "\\{E = -15\\}" and
  "\\|P_- z\\|" to be checked on the rendered GitHub page before export.
- A fresh cold read before release, per the card gate. This round changed statements
  (`cor:conditioned-start` is new; `thm:bridge`, `thm:poincare`, `thm:general-markov` and
  `thm:markov` were edited).

## Round 6 (2026-12-09): triage of `notes/C1412/cold-referee-report-6.md`

Recommendation: **accept after moderate revision**; no error found in any theorem. This was a
narrow pre-release pass ahead of the v0.14.0 export: only the six items below were changed;
everything else is deferred. Commit: `715d6faad` (manuscript, abstracts, README, claim map,
ledger, summary abstract). Literature record: "Round 6" section of
`notes/C1412/literature-round5.md`.

Validation: `make verify verify-formal manuscript illustrated` exit 0; Underfull 3 (main) and
4 (illustrated), unchanged; no Overfull and no other LaTeX warnings; formal checker PASS after
re-examining and refreshing the `cor:conditioned-start` row; `verify.py --check` PASS (no
manifest refresh needed).

### Fixed

- **Minor 3 (Landim–Lee–Seo pinpoint)**: checked in the cached source; Thm 2.2 is the resolvent
  statement, Thm 2.1 the parabolic one. Body now cites Thm 2.2 (the only occurrence; no registry
  entry exists for this source).
- **Major 2, Wang–Zhu only**: one sentence after the Lin (RLCT) sentence, citing Thm 2.3 after
  reading it (singular nonisolated wells, single nondegenerate index-one saddle, RLCT and
  multiplicity fixing the powers of ε and log 1/ε). New bibitem `wangzhu`.
- **Major 1, mode of convergence and (a)**: Scope now contrasts the L²(μ_ε) resolvent route with
  Lee–Seo Thm 3.5 (any initial laws concentrated on a well, order process in path space) and
  Landim–Lee–Seo Thm 2.2 (uniform over starting points). The UI-density strengthening of
  `cor:conditioned-start` was verified and added: with W₁, w₁ of Step 8 (|W₁|,|w₁| ≤ B),
  ∫h|D| ≤ 2B sup∫_{h>M}h + M‖D‖_{L²(μ)}/μ(Ã_i)^{1/2}. Statement, proof paragraph, claim-map row
  (re-examined, digest refreshed) and ledger row updated.
- **Major 5, summary statements only**: abstract (main, illustrated, README lede, summary
  ABSTRACTS.md) and item (E) now state flat torus, distinct endpoints, whole line germs and a
  common soft dimension d > 2 (item (E) also positive normal Hessian). ABSTRACTS.md also picked up
  the conditioned-start clause it was missing. The summary README rows do not mention the general
  theorem and were left unchanged.
- **Major 6, partial**: core disjointness added (Σ m_α² = ‖Bᵀz‖²/100 = (60 − 4E)/100 ≤ 6/5 from
  `eq:simplex`, checked by hand); "plateau sets of fixed size" replaced by "fixed neighbourhoods of
  the binary states" (the vanishing-mass argument is what is used; (P1)–(P2) not verified);
  residence-time discussion cut to one clause (the excursion explanation remains in the
  simulation README).
- **Minor 11 (line 360 "hence zero spectral gap")**: replaced by a proof: the measure is finite
  (d > 2), its tail mass beyond R is ≍ R^{2−d} through the horns, and ψ = min{1,(|X|/R − 1)₊}
  has energy O(R^{−d}) against variance ≳ R^{2−d}.
- **Minor 19 (E(0,φ) ≥ E_s)**: proved on the circle ψ = 0: E(0,φ) = 2sin²φ + 4sinφ − 4cosφ − 1
  has critical points exactly where sinφ + cosφ = √2 − 1; since a − b = √2 − 1 the minimum is the
  saddle φ = −α, the maximum φ = π/2 + α has energy 2a² + 4a + 4b − 1 > 0.

### Deferred (C1412 remainder, added to the round-5 list)

- Major 1: (b) soft-topology statement or reason for stopping at fdd; one sentence on what a
  pointwise start needs (L^∞ or L¹→L² smoothing inside a valley on a short time scale).
- Major 2: Γ-convergence and Kramers–Smoluchowski literature (Peletier–Savaré–Veneroni;
  Arnrich–Mielke–Peletier–Savaré–Veneroni; Herrmann–Niethammer; Evans–Tabrizian; Seo–Tabrizian),
  dumbbell domains (Jimbo; Arrieta), a survey for the martingale/trace approach.
- Major 3: move the eight-step proof of `thm:general-markov` to Appendix A, state `thm:markov`
  first, fix one δ₀ with all requirements.
- Major 4: three-torus completeness (critical set, no off-graph minima), explicit constants
  m = Γ(1/4)³/2 and pair rate 8/Γ(1/4)³, slow-convergence warning at d = 3.
- Major 5: remark on which hypotheses of `thm:general` are structural.
- Major 6: replica standard errors and error bars in panels (b), (c); the normalization remark on
  the outside-fraction deficit; a `cor:conditioned-start` illustration from the same data.
- Major 7 / style "Terminology": notation collisions (u, κ, ℓ, τ, "core", s_α/s_i) and the
  synonyms for the six states.
- Major 8: display Michel's Υ for the dodecahedral landscape; respect his root-minimum convention
  in the type-II sentence.
- Minors 1, 2, 4–10, 12–18, 20–23 (unit convention in abstract, terminology, "switching" before
  definition, Betti sentence placement, harmonic-approximation wording, boxed displays, "arcs
  contributing 4", uncertified-K note, Gibbs-measure wording, `thm:general-markov` hypothesis
  restatement, stray space at the Step-5 remark, O(δ^d) wording, κ/ΔE coincidence note, λ₁
  multiplicity three, δ_ε = ε^{1/8} rationale, N^m collision, line-1190 split, mixed spelling,
  bibliography (LMS year, moessner/halmos DOIs, `strogatz` key), `fig:landscapes` placement).
- Style: Lean companion mention in the introduction; correspondence sentence for
  `groundStateLocus_decomposition` in Appendix C; resource and run-time statements for the
  order-26 search and the simulation; coverage tallies in `verification/README.md`; the
  borderline workflow-hygiene sentence there; optional results-and-mechanisms table; README
  inline math to Unicode.
