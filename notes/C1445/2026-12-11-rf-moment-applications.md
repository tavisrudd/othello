# C1445 · Applications of the moment algorithms

11 December 2026 · private research and commercial assessment. Companion to 2026-12-11-fast-weighted-moments.md §5, commit `9005310a1`. No implementation, performance measurement, demand study or priority assessment. The radio applications use the phasor side of the supplied packet. They do not require its skewness or K3 theorems.

## 1. Which jobs actually benefit?

1. **Most direct forward use.** Compare many candidate settings of a nonlinear receiver under random-phase inputs. For an input $Z$ and $H=|Z|^2$, an instantaneous response $Y=Z\sum_{k=0}^d c_k H^k$ has
\[
 \mathbf E |Y|^2=\sum_{k,l=0}^d c_k\bar c_l m_{k+l+1},\qquad
 \mathbf E[\bar ZY]=\sum_{k=0}^d c_k m_{k+1},\quad m_j=\mathbf E H^j .
\]
For a fixed input law, the same table through $2d+1$ handles every coefficient sweep. The optimal complex linear gain is the second expression divided by $m_1$ when positive. The residual power is the first expression minus the squared magnitude of the second divided by $m_1$. This removes phase sampling for those objectives. Constrained phase relationships, memory effects and spectral regrowth need more information. Compare against conventional low-order analytic calculations and reuse of a common Monte Carlo table. For small degree the elementary method can win.
2. **Most interesting inverse use.** Estimate a small number of dominant component powers and diffuse power from observations of total received power. Section 2 gives the population solution. It could initialize a constrained fit and supply a consistency check using extra moments. There is no claim to recover angles, delays, directions, coherent phase, temporal correlation or individual components with the same stable phase.
3. **Skewness.** For batches of Gaussian null moments, tilted expectations and characteristic functions use the forward algorithm. For small-sample skewness tests the direct density and tail formulas are the better starting point. Equal-weight null tables are reusable by anyone, which limits a standalone business. Inverse-weight recovery assumes the specific normalized sphere with Gaussian variances proportional to reciprocal weights. It is not a general procedure for inferring survey weights.
4. **Classical and quantum models.** One can sample the limiting six-state chain directly with exponential rate $5r$ and uniform choice among the other five vertices. This avoids resolving the microscopic dynamics only when the limiting observable suffices. The phasor return-amplitude series has certified analytic truncation on a bounded time range in the bounded-amplitude model. The bound does not carry over unchanged to unbounded Gaussian background. Neither result promises generic simulation acceleration.

## 2. Power-only identification with unknown diffuse background

Assume at most $K$ fixed-amplitude independent phasors, with independent uniform phases and powers $x_i\ge0$, padded by zeros. Let $Z=\sum_i\sqrt{x_i}e^{i\theta_i}+W$, where $W$ is an independent centred circular complex Gaussian of power $s=\mathbf E|W|^2\ge0$. Take $H=|Z|^2$. The mean-square convention matters.

**Claim.** The first $K+1$ exact power moments recover $s$ and the multiset of all nonzero $x_i$, including their count. A known cap is sufficient. For the open model with exactly $K$ distinct positive powers and $s>0$ this count of continuous scalar measurements is generically minimal by dimension.

**Proof.** Put $B(u)=\sum_{j\ge0}u^j/(j!)^2$ and $q_j=\sum_i x_i^j$. Rotational independence leaves only balanced powers in the multinomial expansion of $Z^j\bar Z^j$. As $\mathbf E|W|^{2j}=j!s^j$,
\[
 \sum_{j\ge0}m_j u^j/(j!)^2=e^{su}\prod_i B(x_i u).
\]
The linear logarithmic coefficient is $m_1=s+q_1$. For $2\le j\le K+1$, divide the order-$j$ logarithmic coefficient by $[u^j]\log B(u)$ to recover $q_j$. These divisors have strict alternating signs by the Riccati argument in the companion §5.

Only $q_1$ is missing. Form
\[
 E_j(v)=[z^j]\exp\left(vz+\sum_{l=2}^{K+1}(-1)^{l-1}q_l z^l/l\right).
\]
At $v=q_1$ these are the elementary symmetric functions $e_j$ of the padded power list through degree $K+1$. In particular $e_{K+1}=0$. The true $q_1$ is the **largest real root** of $E_{K+1}$. Indeed for $h>0$
\[
 E_{K+1}(q_1+h)=\sum_{l=1}^{K+1}e_{K+1-l} h^l/l!>0.
\]
Then $s=m_1-q_1$ and the $E_j(q_1)$ give the monic degree-$K$ polynomial with the powers as roots. This proof uses an algebraic root step in addition to series operations. It does not give a quasi-linear bound including root isolation.

**Conditioning.** For $r$ positive powers the largest root has multiplicity $K+1-r$. At full count its derivative is $\prod_i x_i$. Padding, weak components and close roots can all make a naive plug-in estimate unstable. Even one component has $x_1^2=2m_1^2-m_2$, illustrating the cancellation in diffuse-dominated conditions. Sampling noise can put the data outside the model.

For two feasible lists there is a weak global bound on total dominant power. Put $\epsilon=\max_{2\le j\le K+1}|\Delta q_j|^{1/j}$. Then $|\Delta q_1|\le K\epsilon$. To see this, order the lists so $h=\Delta q_1\ge0$. In the ratio of their elementary generating polynomials the logarithm coefficientwise dominates $hz-\sum_{j\ge2}(\epsilon z)^j/j$ through degree $K+1$. Exponentiate by factoring out $(1-\epsilon z)e^{(h+\epsilon)z}$. The remaining series has nonnegative coefficients to that order, with constant one. If $h>K\epsilon$ the factored series has strictly positive coefficients through degree $K+1$. Multiplying by the denominator then gives a positive degree-$K+1$ coefficient in the numerator, a contradiction. This does not bound individual root errors or the error in converting empirical moments to $q_j$.

## 3. Commercial test and mystery ledger

* **Settled algebraically.** The diffuse Gaussian adds a single linear term in logarithmic coordinates. The extremal-root argument closes the apparent missing equation. Independent targeted hand checks confirmed the recovery and multiplicity. The bound above concerns feasible inputs only.
* **First product experiment.** Test two through four dominant paths with varied diffuse fraction, spacing and number of effective independent observations. Compare the two-path case with established moment fitting. Compare constrained fits initialized with and without this solver at higher counts. Score held-out power distributions, lower-tail error, total and per-component power error, invalid fits and total runtime. Use a controlled emulator or measured traces before making a customer claim. A faster initial guess is useful only if it improves total fit cost or reliability.
* **Speed experiment.** Separately compare the forward kernel with vectorized direct power sums and positive series convolution, then Monte Carlo for actual receiver metrics. Include setup, required precision, reuse, unequal powers and one dominant component. Alternating log coefficients can necessitate more precision. The fast multiplication bound addresses large prefixes. A buyer who needs only low moments may benefit from the closed formula alone. No estimate of wall-clock speedup follows from minimum recurrence width.
* **Open.** Accuracy at realistic sample sizes and fidelity of the independent-phase model are the commercial gates. The plausible first offering is an evaluation and calibration component for existing test software, or paid engineering with one design partner. There is no demonstrated standalone demand, validated competitive lead or licensing assessment.

## 4. Context used for application selection

These are market and model examples only. No prior-art exclusion is intended. Zero full papers read for this application screen.

* Romero-Jerez et al., arXiv:1905.03567, **partial**, indexed abstract and PDF p. 3 around (11)–(13), version unverified. Supports the multiple dominant waves plus diffuse model, including the fixed-amplitude case. The inverse proof above is a separate deduction.
* *Joint Parameter Estimation for the Two-Wave with Diffuse Power Fading Model*, DOI 10.3390/s16071014, **partial**, publisher HTML abstract, introduction and opening moment discussion. Establishes the need to compare with existing two-wave moment estimators.
* Keysight Channel Studio Modeling Software, **abstract/metadata only**, public product search snippets on channel modeling. MathWorks Communications Toolbox `comm.RicianChannel`, **partial**, online description and KFactor and Doppler properties. These show adjacent commercial workflows, not vendor demand for this method. SciPy `scipy.stats.skewtest`, **partial**, online parameter documentation and notes on the minimum sample size of eight. This is one implementation boundary, not a benchmark.
