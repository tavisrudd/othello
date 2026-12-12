# C1445 · Skewness-window targeted release-readiness comparison

12 December 2026 · Private · one focused local-evidence pass. **External full texts read in this pass: 0.** No external primary source was reread; the prior partial primary reading below is evidence reported by an internal note, not a reading performed here. The three requested disposition/input notes, the revised window and peaks proof sources, and the relevant sections of the incoming comparison report were compared. This is neither a cold read nor a literature audit, and makes no priority or release decision. Locators below refer to the present local files, not necessarily the frozen packet excerpts.

**Assessment.** The revised sources now *write the estimates* requested in the peaks disposition for signed growing shifts, the one-sided transforms and their uniformity; the former wording gap is substantially repaired, conditional on the stated uniform two-term expansion and its supporting estimates. The independent-sum route supplies the same total asymptotic at the level claimed in the comparison, subject to the recorded source check and localization; it does not supply the graph's relative rare-event estimate. This pass checks the chain and written bounds, not every technical lemma independently. A manuscript assembled from these notes still needs its own fresh cold referee read and the other checks in the existing disposition.

## Source and depth record

* External source: Borovkov–Mogul’skii, *Integro-local and integral theorems for sums of random variables with semiexponential distributions*, DOI `10.1007/s11202-006-0110-x`. **Depth for this pass: secondary only.** The internal `2026-12-12-bm-input.md` records a **partial** prior reading of the published Russian original, pp. 1218–1219, 1221–1225 and transition on p. 1226, with page images checked on pp. 1221 and 1225. It records MathNet access at `https://m.mathnet.ru/links/bb8432ad58ba58782785e340877cf7a9/smj930.pdf`, PDF SHA-256 `10f59f61ac161d471738d855a0ceed99ac8e8753ffe4c283b5a50e0661ec84fa`, and a cache miss under the translation DOI. The present pass relies specifically on that note's items 1–4, including Theorem 2.2 and (2.11), and does not independently verify its primary reading or the translation.
* Internal evidence: `2026-12-12-skewness-window-comparison.md`, `2026-12-12-bm-input.md`, `2026-12-12-skewness-peaks-disposition.md`; proof sources `2026-12-12-flajolet-packet-triage.md` §2 and `2026-12-12-skewness-window-review.md` § “Conditional normal limits for the statistic”; and `~/Downloads/C-comparison-report.md` lines 58–102 and 305–338, SHA-256 `6825fa33285cbc04e00b2c186f58cdbb967943a16c35b4f61d125243e6104ed2`. These are internal research/review materials, not additional external full-text reads. References to external works elsewhere in them are not adopted as independently checked claims here.

## Signed shifts and transforms

Let $c=m/\sqrt n$, $t=t_+(c)$, $\Phi_n(m)=mF_c(t)$ and $A(c)=e^{-1+15c^2((1-t)^2-1)}/\sqrt{2t-1}$. The window proof, lines 92–96, explicitly states, uniformly over integer $m$ in a fixed sufficiently small neighborhood of $c_*$,
\[
 Q_{n,m}=(1+o(1))e^{6c^2}\{1+nA(c)e^{\Phi_n(m)}\}.
\]
The $o(1)$ is **relative to the total**. For bounded phase $h_n\to h$, and every fixed $B$, all integer shifts $|k|\le B\sqrt m$ eventually remain in that fixed neighborhood and have $m+k\ge0$. Thus the same uniform total estimate applies at both endpoints and throughout the shift range; it need not be differentiated. The peaks proof, lines 25–48, gives the positive double-factorial product and negative reciprocal product, cancellation of the reciprocal by the original tilt, and the common log expansion
\[
 \frac{k^2}{2m}+O_B\!\left(\frac{|k|\log n}{m}+\frac{(1+|k|)^3}{m^2}\right)=\frac{k^2}{2m}+o(1).
\]
It separately differentiates the explicit smooth phase: $\Phi_n'=-\log(1-t)$, $m\Phi_n''=2t/(2t-1)$ and $\Phi_n'''=O(m^{-2})$, with smooth prefactor ratios tending to one. Consequently both signs have the stated uniform quadratic expansion; no derivative of the unknown asymptotic remainder is used.

For fixed $a<d<b$ and finite limiting phase, the side probabilities stay positive. The peaks proof, lines 50–64, takes $\ell=\lfloor u\sqrt m\rfloor$: the large term vanishes for $k=-\ell$ and dominates for $k=+\ell$; the other side is bounded by $(a/d)^\ell$ or $(d/b)^\ell$. For each oriented conditional variable $X_m$, $s_m(u)=\lfloor u\sqrt m\rfloor/\sqrt m$ satisfies
\[
e^{2s_m(u)X_m}\le1+e^{s_m(2u)X_m},\qquad
e^{s_m(u)X_m}\mathbf1_{X_m<-K}\le e^{-uK/2}.
\]
The $2u$ transform provides uniform integrability and controls escape to $+\infty$; the second bound controls the negative tail. The written $u\downarrow0$ argument excludes missing mass, and exponential tilting at an interior positive exponent gives uniqueness. These are sufficient written steps for the conditional weak limits **if** the uniform moment estimate and side probabilities hold; no pointwise density or conditional variance convergence follows merely from them. The fixed-shift counterexample in the disposition therefore identifies an old inference gap, not a counterexample to this repaired argument.

## Independent-sum route and graph residual

The prior BM-input note reports compact uniformity for the standardized cubic law, the fourth-cumulant correction and both local tail prefactors. The incoming comparison §§4.2–4.3 then writes the two moment saddles, their separated neighborhoods, strict compact-complement gap and low/high end bounds, with bounded derivatives and nonzero curvatures uniformly in a small fixed $c$ neighborhood. Its §§2 and 4.3 give the centering transfer $R_{n,m}=U_{n,m}(1+O_C(m/n))$ uniformly for $m\le C\sqrt n$, and the radial correction $\log(Q/R)=-9m(m-1)/n+O_C(m^3/n^2)$. These written bounds cover $m+k$ for each fixed $B$ and $|k|\le B\sqrt m$. They are a substantive route to the **total** two-term estimate; this pass did not independently reprove the localization or reread the imported theorem.

The graph proof adds a different assertion. With fixed cutoff $K=\lfloor\delta m\rfloor$, fixed before shrinking the $c$ neighborhood, its lines 68–90 define the exact all-small contribution $S(m)$ and exact one-large contribution
\[
 L=\sum_{j>K}(m)_{\underline j}\,(c_j/b_1^j)S(m-j),\quad
 L\sim\frac{n e^{-1+mF_c(t)+15c^2(1-t)^2}}{\sqrt{2t-1}},\quad
 R_{n,m}=S(m)+L+o(L).
\]
The connected coefficient, uniform small-block bound, merging gap for multiple large blocks, and lattice saddle are written in lines 53–90. In particular the gap is measured relative to the large saddle even where $F_c(t)<0$. Hence $\Pr(J>K)=(L+o(L))/R_{n,m}$, with one large component asymptotically unique, and the conditional size has the stated normal limit about the moving center $mt_+(c)$. This is the residual graph contribution: an event-level relative equivalent and conditional size law on both sides, including exponentially rare subcritical regimes. The positive single-jump contribution in the sum-tail calculation has matching asymptotic shape but is not identified with that graph event.

The obstruction to replacing this graph estimate is precise: total relative error $o(S+L)$, the transfer error $O(m/n)$, and even $S(m)=e^{15c^2}+o(1)$ are generally much larger than $L$ when $F_c(t)<0$ is fixed. Subtracting approximations therefore cannot yield $L(1+o(1))$. A replacement would require an event-specific comparison or errors $o(L)$, plus a local-in-$j$ estimate for the conditional size law. The written graph argument claims those bounds; their complete independent verification remains an explicit release-readiness check, not a demonstrated counterexample.

## Mystery ledger · ej + tt

* Settled in this comparison: growing signed shifts and transform tails are explicitly written, while the need for a separate rare-event estimate follows quantitatively from the scale of the total errors. The graph and sample variances concern different conditional variables and require no coupling.
* Open evidence gate: independently check the uniform connected-coefficient and multi-large-block $o(L)$ estimates and their local saddle, and complete the assembled-manuscript referee and existing attribution checks. The prior primary-source verification is partial and was not repeated here. Whether an upper sample peak identifies a single extreme observation is not established by a graph component.

Operational: one bundled read exceeded 10,000 original tokens and was truncated; its truncated output was not used as evidence. The needed passages were subsequently inspected in bounded source-filtered calls.
