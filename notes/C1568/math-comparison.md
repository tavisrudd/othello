# Independent referee report — sym5-fano-heights, A → B

## 1. Sources and coverage

I verified B’s PDF against the supplied SHA-256. I compared the changed TeX, bibliography and README with A, examined the corresponding PDF passages, the relevant results of `selmer7.pdf`, the analytic programs, retained certificates, and claim, import and evidence records. This was a focused review of approximately three minutes.

## 2. Cold identity and scope

The intended readers are arithmetic geometers and specialists in motivic \(L\)-functions. The abstract asks whether the independently evaluated quadratic Taylor coefficient for \(176\mathrm c2\), normalized by the primitive period and two-cycle height determinant, agrees with \(1/(2^{13}11^3)\).

Pages 1–3 identify the decisive mechanism — local intersection calculations and normal-function continuation on the geometric side, independent certified quadrature on the analytic side. The principal numerical conclusion is relative agreement within \(5.08\times10^{-45}\). Exact equality, rationality and the leading-term interpretation have separate logical requirements.

This framing fits the stated review scope. No separate charter was supplied.

## 3. Significance and correctness

An independent comparison involving explicit higher-codimension cycles and a rank-two regulator is significant. The qualified priority claims remain unverified in this review.

B remedies A’s consequential overstatement of central vanishing. The companion’s Lemmas 6.1–6.3 establish the analytic inputs and positive second derivative. Theorem 1.2 leaves orders zero and two possible, with either (P) or (D) sufficient for order two.

I checked the coefficient identity
\[
L''(3)/2=A_3/2+(b^2-b')A_1/4.
\]
The implementation retains the correction in the wider enclosure. Only the narrower calculation discards it. The zero-containment and companion-range checks are consistency tests and supply no proof of vanishing.

Independent rational endpoint calculations using the retained derivative and period certificates and Proposition 4.44’s wider printed determinant give absolute discrepancies below \(5.079\times10^{-45}\) and, conditionally, \(3.208\times10^{-49}\). Both signed intervals contain zero. I also checked the small-prime coefficient controls and bounded rational recognition.

The companion’s Theorems 1.1 and 6.14 support the seven-primary assertions independently of vanishing. Its subsequent reference to the numerical heights introduces no circular dependency. Proposition 6.9 now explicitly assumes vanishing and (H1)–(H5). The rank-two five-primary index and substitution \(I=180N\) correctly yield \(N^2/s=2^{10+k_2+j_2}\) at the proposed exact value.

## 4. Exposition and findings

The revised abstract, Table 1 and §7 distinguish the numerical result from its conjectural interpretation effectively.

**Major comments:** None within scope.

**M1 — Minor, claim-map.json, lines 116 and 166.** Both geometric entries refer to §5, now the analytic section. This obscures independence. Replace these references with §4.

## 5. Limits and recommendation

The supplied analytic manifest lacks its referenced Green target in this workspace. I could verify the published bounds independently but could not complete the packaged replay. I did not rebuild, reassess unchanged geometry, or independently establish imported theorems.

**Recommendation: minor revision.** Correct M1. The substantive changes adequately repair the dependency on central vanishing.
