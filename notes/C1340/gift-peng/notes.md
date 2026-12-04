# Working notes on the first Peng draft

Historical draft record. The second revision replaces the inert-element calculation below. Use [the corrected note](gift-note.pdf), [the admissibility audit](../report--peng-at-29.org), and the current checks.py for the square test.

Deliverable: `gift-note.tex` (compiles to `build/gift-note.pdf`, 4 pages). Arithmetic checks: `checks.py` (run with `python3 -I checks.py`).

## Sources read

- Peng, arXiv:2509.18615v1. Taken from the shared cache (key `arXiv:2509.18615`, sha256 `795c1038…c664`). The arXiv abstract page shows v1 as the only version (checked 2026-12-04).
  - Read in full: §1.1–1.3, Setup 3.0.1, Defs 3.1.1–3.1.6, Hyp 3.2.3, Prop 3.2.4, Defs 3.3.1–3.3.3, Setup 3.4.1, Assumptions 3.4.2–3.4.3, Lemmas 2.3.3–2.3.4, Def 3.6.1 (start), Thm 3.6.2 (statement), Setup 3.7.1–3.7.2, Assumptions 3.7.3–3.7.5, Def 3.8.1, Lemmas 3.8.2–3.8.3, Thm 3.9.2 (statement), Def 5.1.6, Lemma 5.1.7 with proof, Thm 5.1.8 with proof, Cors 5.1.9–5.1.10.
  - Not read: §4 (theta), §5.2, Appendix A, the bodies of §3.5–3.7 and §3.9.
- Paper B, read in full: 01-introduction, 06-analytic-order, 06a, 06b, 06c, 05-integral-basis, 08-questions.
  - Not read: 02, 03, 04, 07.
  - Theorem numbers come from `sym5_fano_selmer.aux`, which is newer than the sources.

## Candidates considered

1. **(a) Fixed-prime instance. Chosen as the main gift.** Reading Peng closely changed how the referee's question should be framed. Thm B (= Thm 5.1.8) is stated at *every admissible place*; "all but finitely many" enters only through Lemma 5.1.7. Every condition Λ1–Λ6 of Def 5.1.6 has an explicit witness at ℓ = 29, so Theorem B applies at 29.
   - The real remaining input is Hypothesis 3.2.3 for N = 6, 7 over F+ = Q(√3). Peng's Prop 3.2.4 attributes it to a *forthcoming* sequel to [KSZ21], so Peng's Theorems A–C are themselves conditional on that sequel.
   - Paper B's Thm 6.5 proves the localized instance it needs.
   - This is the precise answer to the cold referee: Peng's theorem can be applied at 29 once admissibility is checked. What it cannot be applied without is Hyp 3.2.3, and that is what §§6.5–6.6 of Paper B replace.
2. **(d) Small improvement. Included.** In the proof of Lemma 5.1.7(1), (Λ4-2) uses ℓ > 2^{4r−2}. Using a primitive root in place of 2 gives ℓ ≥ 4r+2, which coincides with Λ1.
   - Proved in the note, and checked numerically for r ≤ 8, ℓ < 400. The failing primes are exactly ℓ ≤ 4r+1.
   - Assumption: Peng's reduction ("distinct and −2 ∉ set suffices") is correct as he states it.
3. **(b) Companion-twist device. Included as Prop. "Biquadratic descent".** Base change to F+ = Q(√a), then twist by −b. This sidesteps both F+ ≠ Q and the parity "r[F:Q] even", at the cost of three twisted values.
   - A root-number lemma, w(V⊗χ) = w(V)χ(N)∏χ_v(−1)^r for χ prime to N, shows the sign constraints are compatible.
   - The sym-cube case is covered by the same device, but over Q Conjecture E for r = 2 is already known (Wang, Sweeting; Peng Rem 1.2.1(3)). So the new range is r ≥ 3. I said this explicitly rather than overselling the symmetric cube.
   - Not done: a rank-zero r = 3 numerical instance. It needs a sign +1 curve with three nonzero twists at conductors of about 10^9–10^10. This is listed as the natural follow-up.
4. **(c) Rank-two test case.** Included as a short remark only. It contains no new mathematics, so it is lower value for Peng.
5. **Typos in v1. Included.** (n)→(r) in Thm 5.1.8 and Cor 5.1.10; "condition (b)" in Rem 1.1.6; inconsistent LTX+22/24 Lemma 8.1.4 citation; "F_rflz"; "(Λ5-2)"; ρ_{Π0} in Def 5.1.6 (Λ3). Read from pdftotext; not checked against the PDF glyphs.

## Verified by me (checks.py, elementary)

- a_3 = −1, a_5 = −3, a_13 = −4, a_23 = 3, a_71 = −15, a_349 = 14.
- −11 is a nonsquare mod 29.
- The twisted Sym^5 eigenvalues at 13 are (13,23,5,20,22,1); their squares are (24,7,25,23,20,1).
- At 23 the ratio is 6, its powers miss 23, and 23 splits completely in F.
- The set {2^{±1,±3,±5}} mod 29 has six distinct elements and does not contain −2.
- The orders of 4, 3, 11 mod 29 are 14, 28, 28.
- 174 | 349²−1 and 7 | 350; 349 splits in Q(√3) and is inert in Q(√−11).
- det(1−Frob5) ≡ 14 mod 29.
- F_rflx = F because F is Galois (argued, not computed).

## Points depending on Paper B material I could not verify

1. Thm 6.4 (the nonzero class z at 29). This includes the trace sums at 71 and the tensor identity.
2. (Λ5) rigidity, i.e. minimal ramification at 2, 3, 11. Paper B §6.6 checks it via the inequalities of the LTXZZ deformation paper (proof of Prop 4.1.1). I copied the residue-order data and checked it, but not the local analysis at 2 (potentially good supersingular) or at 3.
3. Thm 6.5 (actual packet comparison) as a substitute for Hyp 3.2.3. This is the most delicate part of Paper B; I did not audit it. The note says so.
4. The companion twist enclosures and signs (§6.7 table), which are computer-assisted.
5. That Peng's proof of Thm 5.1.8 is uniform in admissible λ, with no hidden largeness of ℓ. I read the proof and found none beyond Λ1–Λ6; the auxiliary p and q come from Chebotarev. Paper B nevertheless re-derives the argument; the note frames it as "Thm 5.1.8 at 29 with Hyp 3.2.3 replaced".

## Flag for the user (Paper B, not the gift)

Corollary "Theorem B at 29" of the note suggests that Paper B could answer the referee in one paragraph:

- Cite Peng Thm 5.1.8 at λ = 29 with the admissibility table.
- State that Peng's Theorems A–C depend on Hyp 3.2.3 (Prop 3.2.4, forthcoming), which Paper B avoids through its Thm 6.5.

No repository file was edited.
