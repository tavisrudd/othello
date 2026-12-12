# C1455 · Vanhove on generic sunset order · 2026-12-12

**One of five works read in full, four partial.** In Vanhove v2 [V], p. 8,
(32) is stated as fact. It is an input to §3. The closest projective
source [36] labels precisely that formula **Conjecture 4.0.1**.
[40] repeats it on the authority of [36]. [23] gives the same number
for a proposed multivariable period basis. [41] supports the weighted
series (36) and supplies the measure missing from (35).

For C1455, use the series identification. Leave both generic minimal
orders open on this evidence. Even granting the stated order for an
operator annihilating the period gives only an upper bound for this
particular germ. This is a bounded reading of the argument and its
citations. No priority or novelty assessment.

## Which order?

Write \(n=L+1\) for the number of lines, \(t=p^2\) (so the Euclidean
variable in [V] §2 is \(-t\)), \(a_i=m_i^2\), and
\[
 P=(\sum_i a_i x_i)(\sum_i x_i^{-1}),\qquad
 A_j=\sum_{|r|=j}\binom{j}{r_1,\ldots,r_n}^{\!2}\prod_i a_i^{r_i},
 \qquad \pi(t)=t^{-1}\sum_{j\ge0} A_j t^{-j}.
\]
Use rational functions of \(t\) with generic masses held constant
(e.g. \(\mathbb C(a_1,\ldots,a_n)(t)\)). The following distinctions and
checks are my reading.

1. **One cycle.** The minimal homogeneous scalar order for \(\pi\)
   is also the order for \(\sum A_j z^j\) after inversion and the
   rational prefactor. These changes preserve differential order in
   both directions. For planar steps of lengths \(m_i\), expanding
   \(|\sum m_i e^{i\theta_i}|^{2j}\) and averaging independent uniform
   phases forces the two multi-indices to agree, giving exactly \(A_j\).
   Thus (36) selects the moment Cauchy germ. A density, a transform
   with endpoints and a minimum recurrence degree each need their own
   transfer argument.
2. **All projective periods of the specified form.** Up to sign set
   \(F=\prod_i x_i\,(t-P)\) and \(\Omega=\Omega_0/F\) on
   \(U_t=\mathbb P^{n-1}\setminus V(F)\), with the standard projective
   numerator. [36] (3.2)–(3.4), (4.1)–(4.4) seek the first
   \(D\) with \(D\Omega=d_x\beta\), with no new poles on \(U_t\).
   This kills every transported closed \((n-1)\)-cycle pairing,
   including the torus in the chart \(x_n=1\). This tests the derivative
   span of one class, without identifying it with the entire cohomology
   of the complement or of a resolution. Exactness only on a smaller
   open set can miss cycles.
3. **The sunset integral.** The positive integration chain has boundary.
   Integrating the same identity can give a source after suitable
   boundary treatment. A scalar identity on the torus alone supplies
   neither that certificate nor the boundary evaluation.

Consequently the one-cycle minimum is at most the projective minimum.
The former minimal operator right-divides any common annihilator by
ordinary differential division. Equality would follow, for example,
from irreducibility of a common operator over the chosen field and
\(\pi\ne0\), or from enough independent continuations of this germ
to meet a matching common upper bound. See [36] p. 15 for the
irreducibility criterion. Counting solutions before restricting to a
one-parameter mass ray does not check either condition.

## Reading (30)–(36)

**(30)–(32).** [V] §§1–2 derive a large-momentum expansion by Mellin
residues (Theorem 2.1). §3.1 then posits an inhomogeneous equation,
writes a polynomial-coefficient operator, calls it Calabi–Yau and
assigns it order
\[
 b_n=2^n-\binom{n+1}{\lfloor(n+1)/2\rfloor}
     =1,2,6,12,29,58,130,\ldots\quad(n=2,3,\ldots).
\]
The introduction p. 3 uses minimality language. On p. 8 there is a
grouped citation, no construction at that order, independence proof,
or verification of Calabi–Yau operator properties for generic masses.
The remark about reduction from \(2^L\) is explanatory. At \(L=6\)
the formula gives 130 versus 64, so that description cannot hold
uniformly as printed. [40] §7.1 uses a different generic-dimensional
master count \(2^{L+1}-L-2\).

**(33)–(34).** Distinguish critical values in the torus, singularities
of a projective model and zeros of a scalar leading coefficient.
For nonzero masses write \(A=\sum a_i x_i, B=\sum 1/x_i\).
At \(AB\ne0\), criticality gives \(a_i x_i^2=A/B\) for every
\(i\), hence \(x_i=c\epsilon_i/m_i\). Substitution gives exactly
the nonzero signed squares, with simultaneous reversal counted twice
in (33). At zero one needs \(A=B=0\) in the torus. For two unequal
positive masses this is impossible, and [36] (4.14) has no extra
zero at the origin. [36] (4.5) also describes persistent projective
boundary singularities. The finite parameter list is no description
of all singular points of that model.

Even the restriction to *real* leading zeros needs qualification.
[36] (4.7) separates an apparent factor. Its explicit two-loop
(4.21)–(4.22) at masses \((2,3,4)\) gives thresholds
\(1,9,25,81\) and an additional factor
\(-3t^2+58t-135\). Both roots \((29\pm\sqrt{436})/3\) are real,
simple and outside (33), a separation stable under small perturbations.
These are apparent singularities according to [36]. The geometric
threshold list can still be useful.

**(35)–(36).** The PDF p. 8 prints \(dx_1\cdots dx_n\) over the
full unit torus divided by \(t-P\). Literally this vanishes for large
\(|t|\). Common phase rotation preserves the torus and denominator and
multiplies the numerator by \(e^{in\theta}\). [41] (39), (123)–(124)
resolve the intended convention. With the sign of (36) take
\[
 (2\pi i)^{-n}\int_{|x_i|=1}\frac{\prod_i dx_i/x_i}{t-P}.
\]
The redundant common phase integrates to one. Equivalently fix
\(x_n=1\) and use the remaining normalized logarithmic measures.
For \(|t|>n\sum|a_i|\) the geometric expansion is uniform there.
The constant term of \(P^j\) matches the two multinomial indices,
giving (36) directly. This suffices near infinity. For positive masses
the radii \(1/m_i\) also give the bound \((\sum m_i)^2\) and the
same Laurent coefficients. [V] §3.2 invokes homogeneous annihilation
by definition. It follows from a valid common certificate, whereas
the displayed integral itself gives no minimality test.

## What the references support

- **[36]** §4 pp. 20–22 formulates the projective problem and
  conjectures \(b_n\) in (4.6). The authors also identify the
  operator with the series annihilator after (4.11). That displayed
  series omits the mass weights, so use [41] for the generic series.
  The identification there supplies no separate all-\(n\) proof
  of equality of the two minima. The introduction and §3 discuss
  upper bounds and factorization. §4 says the large certificates
  are not presented. The list after (4.8) counts \(n=2\) through
  6 as shown. §§4.1–4.5 report orders 1, 2, 6, 12, 29, with numerical
  results indicated for six masses. For seven, read §4.6 itself
  over the summary's inconsistent subscript. It reports 58 at fixed
  random integer masses modulo a large prime and says the full
  computation was infeasible. This alone certifies no generic
  characteristic-zero upper bound. No computation was replayed here.
- **[40]** §7.1 states the same generic two-dimensional formula,
  citing its [46], verified to be [36] here. Its own §6.1 separates
  equal masses through 20 loops from a three-loop mass study.
  For four distinct masses (6.15)–(6.17) the order-11 regulated
  operator at regulator zero has five first-order left factors
  preceding the order-six operator. Compare (5.21), (5.28) at two
  loops. Specialization can retain redundant factors. This is concrete
  support for order reduction, with the general count referred back
  to the conjecture.
- **[23]** (3.35) counts primitive vertical pieces and discusses
  expected mirror duality. §4.1 gives the normalized maximal cut
  (4.4) and claims (4.5)–(4.6) up to multiplicities, checked for
  loops 2–4. §4.2 proposes the logarithm pattern from those loop
  cases, symmetry and Hodge considerations. Summing its closed-cycle
  multiplicities gives (4.13), exactly \(b_n\). The special chain
  solution (4.14) is additional. The discussion following (4.15)
  says completion of the differential system was checked through
  four loops. Even accepting that multivariable count, independence
  on a fixed mass ray and cyclicity of one period require more.
- **[41]** gives the canonical logarithmic period, identifies it
  with the sunset maximal cut and prints exactly the weighted
  multinomial squares. §§2.2–2.3 explain the role of a total
  derivative and the change of chain. §3.6.2 treats the unequal
  case via GKZ and states order six at three loops (130), with a
  specific example. It does not derive (32) there for arbitrary
  unequal masses.

## Cross-check and mystery ledger · ej + tt

- **Settled at the level of the printed series.** In [V] (18)–(23)
  only \(k=1\) contributes to \((\log t)^L\). With \(j=|r|\),
  \(c_1(j)=(-1)^{j+1}\) cancels the signs from the prefactor
  and the powers. The elementary symmetric polynomial contributes
  \(n(-1)^L\). Thus the top coefficient is \(n(-1)^L\pi(t)\).
  This independently identifies the germ despite (35). It also
  gives a conditional route to annihilation. If (30) holds with
  log degree below \(L\) on the right, comparing top coefficients
  forces \(\mathcal L_L\pi=0\).
- **Source still conditional in this argument.** §3.3 starts with
  annihilation to lower log degree, so feeding that bound back would
  be circular. Moreover (37) fails for ordinary derivatives already
  at \(L=r=2\), where the result is \((2-2\log t)/t^2\).
  The weaker drop by at least one when a derivative hits a logarithm
  suffices once annihilation is granted. It does not prove polynomial
  truncation of Laurent coefficients in (38). Proposition 3.1's
  proof discusses equal masses and cites finite checks. A generic
  boundary calculation or independent cancellation argument remains
  necessary. §§4–5 and Appendices A–B specialize to equal masses
  and do not fill this gap.
- **Open for this comparison.** The repeated number has a traceable
  origin. To use it for both targets, establish a generic projective
  relation at order \(b_n\) and a matching one-germ lower bound,
  or prove the two claims separately. Neither the variable count
  nor the Mellin coefficient comparison bridges that gap.

## Read register and coverage

2026-12-12. Five distinct arXiv preprints. Versions below are from
the PDF headers. Access via the shared lit-search cache, using
pdftotext extractions and PDF checks of [V] (18)–(19), (30)–(37)
and [36] (4.20)–(4.22). Cache README and per-key get before retrieval.
Four hits. [41] missed and was fetched from https://arxiv.org/pdf/1807.11466
and added. All five PDF SHA-256 values rechecked against the manifest.
No published-version inference. Partial entries give passage ranges
or anchors, including relevant surrounding discussion.

| Work and cache key | Depth and coverage | PDF SHA-256 |
|---|---|---|
| [V] Pierre Vanhove, The multiloop sunset to all orders, arXiv:2603.03183 v2, 15 Jul 2026 | full text · 28/28 pages in blocks 1–4, 5–8, 9–12, 13–16, 17–20, 21–25, 26–28 including tables and references. Relied on §§1–3, checked scope of §§4–5 and both appendices | c0d096179ad2dfe8d82cf7d44290a033ad16c8538eb8fa63900d73b974b8915b |
| [36] Pierre Lairez and Pierre Vanhove, Algorithms for minimal Picard-Fuchs operators of Feynman integrals, arXiv:2209.10962 v2, 16 Mar 2023 | partial · 59 pp. Introduction around (1.6), §2 after (2.13), §3 (3.2)–(3.4), p. 15, (3.20)–(3.23), §4 opening through (4.15), (4.20)–(4.29), (4.35)–(4.39), after (4.41), §4.6 and closing findings p. 52–53 | 503738f9aee64b767ba5e93bcd1ff9ea0eff763a40d177564c14fc78df00f717 |
| [40] Leonardo de la Cruz and Pierre Vanhove, Algorithm for differential equations for Feynman integrals in general dimensions, arXiv:2401.09908 v2, 18 Jun 2024 | partial · 47 pp. §5.1 (5.21), (5.28)–(5.31) excerpts, §6.1 (6.1)–(6.4), start of §6.1.2, (6.8)–(6.10), (6.13)–(6.17), §§7.1–7.2, Appendix A (A.1), ref. [46] | ca43bde2a12c449027b0f7275d4afa260bd2331b7d7975a4ec6573e28aa71574 |
| [23] Kilian Bönisch, Fabian Fischbach, Albrecht Klemm, Christoph Nega and Reza Safari, Analytic Structure of all Loop Banana Amplitudes, arXiv:2008.10574 v3, 14 May 2021 | partial · 42 pp. (3.34)–(3.35) and mirror discussion, §4.1 (4.3)–(4.7), §4.2 opening and end of (4.8) through end of §4.2 including Table 4, §5 opening | 30aa3560e698a1c2464648af0e39590356d3a4147613f4cb56b8c3fb215f4379 |
| [41] Pierre Vanhove, Feynman integrals, toric geometry and mirror symmetry, arXiv:1807.11466 v2, 11 Sep 2018 | partial · 43 pp. §§2.2–2.3 (17)–(21), §3 (38)–(39), discussion around (59), §3.6 (123)–(124), §3.6.1 opening, §3.6.2 (129)–(132) and end around (137), §4 opening and closing review p. 39 | 76beed0d3e2a57035b5babf1f79af263380bfaa6d73977151792a0adbe730c27 |

Bibliography via web.run open, metadata fields title and authors only
for these same five works. Exact URLs queried were
https://arxiv.org/abs/2603.03183,
https://arxiv.org/abs/2209.10962,
https://arxiv.org/abs/2008.10574,
https://arxiv.org/abs/2401.09908 and
https://arxiv.org/abs/1807.11466.
All five resolved. No private query terms.

Selection from [V] pp. 26–28, 51 entries by title and citation
placement, concentrating on §3.1–3.2. Four follow-ups chosen for
projective minimal order, dimensional reduction, generic closed
period count and exact torus convention. All four reached. Remaining
references are bibliography entries only, with no independent
assessment of their contents. In particular the remaining grouped
operator, cut and coefficient citations are open beyond these checks.
No external worksheets, forward graph, review services or broader
search. Reading coverage is distinct from proof verification.
