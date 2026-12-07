# C1388 red team (fresh Fable, 2026-12-07)

Recorded by the supervisor from the sub-agent's final message (sub-agents may
not write under notes/). Read-only red team of the "Report 2026-12-07
(claude-c1388)" heading in notes/C1388/index.org and bundle notes/C1388/bundle/.

## Summary verdict

**Blocking defect: no.** I could not break the chain to the candidate theorem
(Griffiths nonvanishing for all but finitely many t of degree <= delta on the
S4 family): every transferred step survives at rank 4, l >= 5. The "viable"
verdict stands, subject to four non-blocking but material corrections: the
2-adic -> Betti -> mod-l bridge is larger than "as in integral.tex"; the
Gate (2) equivariance argument and the C3-twist design are already in
Ellenberg-Logan-Srinivasan (ELS) in parts the audit did not read; the novelty
statement is too strong (Shnidman-Sweeting (SS) do not name the bounded-degree
statement as open, and its Chow-level half appears to follow from Gao-Zhang);
and several "Proved" labels are conditional on the unwritten relative-class
lemma. Bundle replay: `C1388 replay: OK`; all four bundle files git-tracked.

## Items 1-6

### 1. Family facts: holds
- Singular fibres: C_t is the squaring pullback of the conic
  [[1,a,a],[a,1,a],[a,a,1]], a=(t-2)/2; det (1-a)^2(1+2a) gives t=4, t=1;
  tangency to a coordinate line has discriminant t(t-4); the conic never
  passes through a coordinate point. Singular members exactly t=0,1,4; t=∞
  trinodal. The bundle's charts cover P^2, so its "not a full projective
  discriminant" caveat is over-cautious.
- Kodaira: E_t is the (t-4)-twist of a Legendre curve: I2, I2, I0*, I2,
  Euler sum 12; agrees with check B.
- No twist, independent PARI: #C_t(F_p) = p+1-3a_p(E_t), 0 mismatches over 390
  pairs (5 <= p < 60, good t), testing H^1(C_t) = W⊗H^1(E_t) Galois-wise;
  `ellisisom` of the quartic Jacobian of C_t/<x->-x> with E_t: 0 failures in
  12 integer t.
- Characters by hand: chi_W = (3,-1,-1,0,1), <chi_W^3,1> = 1, ∧^3W = det W
  trivial, so dim(∧^3W)^{S4} = 1, (S_(2,1)W)^{S4} = 0; both involution classes
  trace -1.
- SL_2(F_l) monodromy: Borel-character argument transfers for all odd l
  (three unipotents, g_4 = -1, product one).

### 2. Gate (1): holds with repair
- Affine monodromy transfer holds: Sym^3 irreducible and faithful for l >= 5,
  -1 acts by -1; Sah's lemma and thm:affine-monodromy go through. Local orders
  l, l, 2, l at 0, 1, 4, ∞; mu_Y = 3/2 - 3/l.
- Relative class: plausible, one unmentioned adaptation. integral.tex builds
  its comparison projector P from [2]^* pullbacks on elliptic factors, absent
  on C^3. Either prove the correspondence-projector comparison, or pull the
  cycle back to E_t^3 as SS 2612.00336 Thm 13.1 does (then integral.tex is
  nearly verbatim).
- The chain arithmetic Q_2-class nonzero at one t -> geometric class nonzero
  (inflation-restriction, gamma_4 = -1 on H^3(C^3)) -> Betti non-torsion ->
  nonzero mod l for almost all l (Bockstein, thm:almost-all-primes) is
  logically sound; the projection loses nothing rationally (AJ(Δ_{e0}) is
  S4-invariant, S3-alternating, in the (1,1,1) component).
- Gap size moderate and understated: one new section of several lemmas, none
  in either sym5 paper. integral.tex treats only primes not dividing projector
  denominators; here the bridge is at l=2, where Π (denominator 144) and e0
  (denominator 2) are not 2-integral, torsion-freeness fails, the argument must
  run rationally, a continuous Z_2 relative class is needed, and its
  specialization must be identified with SS's AJ_{C^3,2}(Z_t).
- The nonvanishing input rests on two week-old unrefereed preprints (SS Prop
  5.5 -> Thm 2.4 -> 2612.00336 Thm A).

### 3. Gate (2): mathematics holds; attribution and novelty fail
- Local-group criterion holds (eigenvalues on Sym^3E[l](-1): α^2/β, α, β, β^2/α).
- Equivariance claim proved (contraction with an S4-invariant class is
  S4-equivariant, lands in (W⊗N)^{S4} = 0), but it is ELS Remark 12 nearly
  verbatim, not the author's inference.
- "Explains ELS Cor 4.4" is weaker than ELS's own proof (Lemma 4.2, Cor 4.3:
  V4 only, C/V4 ≅ P^1, exact 4-torsion for every semidiagonal quartic).
- C/C_3 genus 1 holds (trace 0 on W; Riemann-Hurwitz with fixed points
  [1:ω:ω^2], [1:ω^2:ω]).
- The twist escapes equivariance: only ∧^2W⊗Sym^2N contributes; g-g^{-1} ≠ 0
  exactly for order > 2, giving n^3 -> <F_0 n,n> n into N(1).
- Not new: σ∘Frob is the Frobenius of the σ-twisted form; ELS §4.2 (Prop 4.5,
  Cor 4.6) does this for the Fermat quartic (t=2) with a cyclic cubic twist.
  The two listed gaps are likely unnecessary: take a global cubic twist of C_t
  and run ELS Algorithm 3.5.
- Unverified lead: ELS Cor 4.6 reports M_p = 2368 = 2^6·37 for the twisted
  Fermat quartic, which may already give b_37 ≠ 0 at t=2 over the cubic field
  (normalization match unchecked).

### 4. Gate (3): holds with citation repairs
- Gonality holds: lem:signatures transfers for l >= 5; (3,3,4) excluded since
  |PSL_2(F_l)| >= 60 > 12; thm:gonality hypotheses hold; thresholds 17, 61,
  137, 241 reproduced in PARI.
- Frey / EHK Thm 9 verified against source.
- Torsion step holds (H^0(K,M_l)=0 makes H^1(K,T) torsion-free); lem:torsion
  is in sym5-griffiths-density machinery.tex, not sym5-griffiths-exceptional.
- Lemma 5.4 use holds (Lemma 3.4 is iff; 2e0 = P1+P2); CM exclusion finite in
  bounded degree.
- delta=1 image list holds but misquoted: largeprimes.tex needs l >= 37 or
  l ∈ {23,31}; "l ≡ 3 mod 4" belongs to thm:cofinite-ell and is irrelevant.
- delta>1 routine with one omission: only H^0=0 is needed, l free to be large,
  so any linear gonality bound for modular curves plus Frey closes it; det may
  fail to be surjective over K of degree <= delta (not noted).
- Tower analysis sound; SS condition (c) fails on a density-zero sieve set,
  not a thin set.

### 5. Headline: holds with repair
- No hidden blocking step; adaptation two bigger than stated; conditional on
  the SS preprints.
- Novelty overstated: SS §7 concerns "all but finitely many (possibly all)
  specializations" with no degree bound, and treats bounded-degree finiteness
  as the known shape. The Chow-level bounded-degree statement appears to
  follow from Gao-Zhang 2407.01304 Thm 9.4 (BB height dominant on S^amp,
  hence Northcott) once the normal function on T is non-torsion; ELS Remark 14
  says so. Statements of 9.4/9.5 read; hypotheses on T not checked in detail.
- What remains new is the Griffiths-level statement, which Northcott does not
  give.

## Defect list

| #   | Severity | Location                                           | Defect                                                                                                                       |
|-----|----------|----------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|
| D1  | major    | Gate (1) imported+gap; tt 3; Gate (4) row 1        | Bridge is at l=2 where integral.tex does not apply; pullback projector P has no analogue on C^3.                             |
| D2  | major    | Gate (2) bullet 2; mystery ledger "ELS shadows"    | Equivariance argument is ELS Remark 12 / Lemma 4.2 / Cor 4.3; ELS's version is stronger than "l ∤ 24".                       |
| D3  | major    | Gate (2) bullets 2-3; ej 2-3; Decisions 2; Verdict | C3-twisted shadow is ELS §4.2 (Cor 4.6 = t=2); "ELS blind" holds only untwisted; cost and two gaps likely moot.              |
| D4  | major    | Verdict para 2; Gate (4) last para; Decisions 1    | Novelty misframed: SS remark has no degree bound; Chow-level bounded-degree likely from Gao-Zhang Thm 9.4; Griffiths-level new. |
| D5  | minor    | Gate (1) bullets 3-4; Gate (3) bullet 1            | "Proved" monodromy, local orders, gonality conditional on unwritten relative class and b_l ≠ 0; SL_2 hand proof not written. |
| D6  | minor    | Gate (3) bullet 2                                  | largeprimes.tex misquoted; lem:torsion in density paper; det-surjectivity caveat for delta>1 missing.                       |
| D7  | minor    | Gate (1) bullet 5; mystery ledger item 2           | "No explicit l is known" overlooks candidate l=37 from ELS Cor 4.6 (unverified).                                            |
| D8  | minor    | Gate (3) last bullet                               | SS (c) fails on a density-zero sieve set, not a thin set.                                                                    |
| D9  | minor    | ej 1                                               | Omits dependency on two unrefereed preprints as sole nonvanishing source.                                                    |
| D10 | minor    | Literature audit                                   | ELS Remark 12, §4.1 proofs, §4.2, Remark 14 unread though decisive for Gate (2) and novelty.                                 |
| D11 | minor    | Bundle                                             | Check F monotonicity tested only l < 400 (true analytically); check E samples four translation vectors (orders forced).     |

## Literature

Checked against cached source text: SS 2612.00332 (Thm B, Cor C, Lemmas 3.1,
3.4, Prop 3.2, Cor 3.3, Lemmas 5.1-5.4, Prop 5.5 incl. order-16 computation,
Lemma 5.6, Cor 5.7, proof of Thm B, §6.2, all of §7; §7 quote accurate); SS
2612.00336 (Thm C, Thm 13.1, 13.2, Lemmas 13.3-13.5; description accurate);
ELS 2412.02015 (Remark 12, Def 4.1, Lemma 4.2, Cor 4.3, Cor 4.4, Prop 4.5,
Cor 4.6, Lemma 4.7, Remark 14, Lemma 4.8, Remark 15); EHK 1008.3675 Thm 9;
Gao-Zhang 2407.01304 (Conj 9.3, Thms 9.4, 9.5, statements); sym5-griffiths-
exceptional gonality.tex, integral.tex, largeprimes.tex, cofinite.tex in full,
torsor.tex lem:correspondences..lem:local-monodromy; sym5-griffiths-density
machinery.tex, lem:torsion, lem:integral-amplification.

Not checked: Cadoret Thm 2.6 (not cached); Howe-Leprévost-Poonen Prop 15; SS
Thm 2.4 and proof of 2612.00336 Thm A; ELS Prop 2.10 and Algorithm 3.5 in
detail; Abramovich; Kerr-Tayou, Hain, Hain-Matsumoto, Qiu-Zhang,
Laga-Shnidman, Gao-Zhang 2601.11805, Baldi-Urbanik, Bloch and Harris on the
Fermat quartic; SS arXiv dates and versions; forward citations and web search.
