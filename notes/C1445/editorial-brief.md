# Editorial charter — A K3 period for the density of sample skewness at zero

**Approved scope for the first preprint** · `skewness-k3` · C1445 · Tavis Rudd · 11 December 2026

Research snapshot `237d4be1bee2fff23fdf61474b8a9ed8d66ac740` · Private brief before drafting

## The reader and the promise

Write for **arithmetic geometers who evaluate periods of algebraic varieties**, especially readers interested in K3 surfaces, complex multiplication and exact special values. They know why a singular K3 surface might lead to a Gamma product. Their question is how a real probability integral singles out one cycle and fixes the entire prefactor. Give them enough information to check every normalization, including the last power of two.

The natural home is a concise research article in arithmetic geometry or number theory with room for explicit periods. Confidence is high on community, moderate on format. The proposed 12–18 pages are a planning estimate. Retain the hard local arguments even if the article grows. No journal has been selected.

**The question that earns the first page.** How often do six independent normal observations give a sample with almost no skewness? If the window has half-width $h$, the first-order answer is $2hd+o(h)$. What is $d$ exactly?

**Principal theorem · central-density.** For six independent identically distributed nondegenerate normal observations let $m_j=\frac16\sum_i(X_i-\bar X)^j$, $G=m_3/m_2^{3/2}$ and $d=f_G(0)$ for the continuous density at zero. Put $\chi(a)=(\frac{-120}{a})$ in the Kronecker convention. The proposed headline is the single equality
\[
 d=\frac{1}{\sqrt{640}}\left(\prod_{a=1}^{119}\Gamma(a/120)^{\chi(a)}\right)^{1/4}.
\]
Use the positive fourth root. This is the unadjusted signed statistic. Zero is a critical value, so existence and continuity at zero belong in the proof. The result evaluates one ordinate. See `2026-12-11-c1439-skewness-bound.md`, opening display and §§1–3.

**What to remember.** A numerical interval can finish an exact evaluation when arithmetic has already made the remaining choices discrete. An integral period vector and an algebraic differential scale are two different normalization problems. Solving the first still leaves the second.

## Six inferences

1. Center and divide by length. The direction is uniform on $S^4$, and zero skewness cuts out the Segre cubic. Coarea and the quadratic parametrization turn $d$ into an integral of the reciprocal of a quartic on $S^3$.
2. Blow up the five real projective zeros. Jacobian and denominator vanish to the same order. The real cycle stays off the resolved K3 surface, and vanishing third homology of the ambient blowup makes it a tube. The residue is now an absolute period.
3. Transport the cycle from the double quadric to the five-node fiber. Five unit linking numbers change the projected square from $-1$ to $3/2$. In the imported lattice this fixes the dual coordinates $(\pm3,0)$.
4. Compare with two products of CM elliptic curves. Chowla–Selberg supplies the Gamma factors. Normalize both differentials and prove by Galois descent that the multiplier raised to the 24th power is rational.
5. Switch to the integral model in six coordinates. Compare differential generators at every odd prime, treating three and five explicitly. With $D$ denoting the displayed prediction, this leaves $R=(d/D)^{24}=2^k$ for some integer $k$.
6. Bound the original integral and the proposed value independently. The certified interval $0.951<R<1.068$ contains one power of two. Hence $k=0$.

## Reading order and placement

- **Title and abstract.** Use the working title above. Give the six-observation condition, the exact central value and the real-cycle and arithmetic mechanism. Mention the certified final bound. Avoid claims of historical precedence.
- **Opening.** Use the small-window question, define $G$, state the theorem, then ask why the coefficient is exactly $1/\sqrt{640}$. Give a statistician the local expansion $f_G(x)=d-5|x|/12+O(x^2)$ once it has been separately checked. The corner explains why this ordinate merits attention. Then turn to the integral.
- **First geometric example.** Work out the imaginary vanishing ball meeting the real three-plane once. One node explains the other four. Mark the change from the real integral to the complex pole surface explicitly. Assume the reader knows residues, intersection pairings and CM elliptic curves. Explain the coarea normalization, both lattices, the sign and degree conventions, and the two valuation inequalities where they enter.
- **Main proof.** Keep the exceptional cases at three and five and the proof of discreteness in the body. State both intervals and end with the one surviving value. Place the moment recurrence, cap comparison and outward rounding in an appendix. Put code, hashes, version and replay instructions together in the verification package.
- **Adjacent readers.** A mathematical statistician should be able to read the opening and the sphere calculation unaided. An exact-integral specialist needs the real period and weight conventions. For readers of `conference-noise-metastability` allow one final rate corollary after checking the precise mass and per-destination conventions. The rate supplies no premise of the density proof.
- **Cuts.** Leave out the general cubic Torelli work, optics, binary codes and the Paley family. No full skewness law, new stochastic convergence theorem, general K3 evaluation method or “century-old problem” claim. Keep proof history, reviews and scheduling on the card.
- **Voice and protected content.** Use short questions at genuine transitions and exact identities for the answers. Keep $d$, the quartic $Q$, the Gamma product $P$ and the ratio $R$ distinct. The private visual guide tests this order. No manuscript passages exist yet. Preserve the author’s mandatory blocks verbatim when a manuscript exists.

## Decisions and review

Tavis approved the focused period preprint on 11 December. Defer the optional switching corollary to revisions. The preparation notes below describe the pre-drafting baseline. See `2026-12-11-first-preprint.md` for the completed manuscript and reviews. The author may prefer a statistics-led note if a broader distribution result emerges. The current balance of technical work favors the period audience. See `editorial-evidence.md` for four calibration reads and the evidence inventory. The charter is separate from those comparisons.

No manuscript, abstract, README, rendered article or approved paper ledger exists. The earlier section checks and certificate replay concern the research notes. A fresh end-to-end review and an original-source priority audit remain open. After approval and a frozen draft, have independent cold mathematical and literary readers infer the question, audience, mechanism, result and limits before showing them this charter. Record mismatches privately, adjudicate them, and recheck the revised draft and evidence. Revisit the charter if the proof, claims or intended venue materially change.
