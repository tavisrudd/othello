# Claims, proofs and scope

| Claim | Status | Evidence and scope |
|---|---|---|
| Height as an adelic mean (prop:gu-reduction) | Proved, given (H1) | Gu, Theorem 1.3 and Proposition 5.3, quoted in the paper and checked against arXiv v2 (literature cache key arXiv:2609.33223, SHA-256 e0415711...2ca73). (H1), the principal-divisor formula with canonical measures, is a hypothesis; the Gubler reference for the measures was not checked in this round. |
| Principal divisor (lem:principal) | Proved | Cohomological vanishing of the signed projector on H^4, Pic^0 and Hilbert 90. |
| Absolute height determinant (prop:height) | Proved from (H1)-(H6) | The integers d_A, d_B, k and (34,29,4) are proved from the hypotheses (lem:dyadic, lem:mixed, lem:source); the frames, local orders, identity-vertex avoidance, Haar constant term and ball enclosures are hypotheses (H2)-(H6), with outline arguments in Appendix A. |
| Primitive period | Proved with imported normalization | Dummigan-Watkins, Proposition 3.3(2), quoted and checked against the cached text (key 10.4310/PAMQ.2009.v5.n1.a4). |
| Local data and root number (lem:local-data) | Proved | Euler factors cross-checked with Dummigan-Watkins Section 4 (checked). The epsilon-factor formulas for chi x sp(n) and for the archimedean Hodge types are standard (Tate, Corvallis; Deligne) and were not checked against a source in this round. |
| Ordinary second derivative | Hypotheses (H7), (H8) | Trusted execution of the native evaluator; the portable checker decodes the certificate only. No open higher-precision run in this release. |
| Rational isolation and order implication (thm:comparison) | Proved on (H1)-(H8) | Every other rational in the interval has denominator above 1.5e13 (checked in portable.py and check-claims.py). L(2)=0 is not proved. |
| Parity test at 13 | Exact arithmetic under a conjecture formulated in the paper | v_13(c_13)=-1 (DW Prop. 4.2, checked); l-parts of c_3, c_13 trivial for l>=5 (DW Section 4 equations, Prop. 4.4, checked); c_infinity a power of 2 (DW Lemma 3.4, checked). 13q=1/(2^14*3) passes. |
| Exact leading-term identity | Open | Central vanishing, exact equality and the remaining 2- and 3-adic indices are open. |
