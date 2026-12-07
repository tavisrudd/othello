<!-- C1382 red team: fresh Fable sub-agent, 2026-12-06; argument at a7e627485; verbatim -->
# Red-team report: C1382 argument (propagation of (47,40), v-line sieve, relative amplification)

The core chain N1–N5, N7, N8 and the −11 claim survive; I found no counterexample or failing step in them. The one real defect is in the general form N3′ (and so in N6 for seeds other than 23 and 47): it needs condition (4) to hold modulo 7, which a certificate does not guarantee.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| N1 (Frobenius criterion for arbitrary R) | Correct. |
| N2 (spread of the good residue, inert primes) | Correct. |
| N3 (propagation, P₄₇ of positive density) | Correct. |
| N4 (per-prime theorem on P₄₇) | Correct. |
| N5 (density one on the v-line) | Correct. |
| N3′ (general propagation under (G1), (G2)) | Correct with repair: add a mod-7 (or mod-7^k) form of condition (4); see B1. |
| N6 (relative amplification) | Correct for seeds 23 and 47. For a general N3′ seed it inherits B1 and needs an explicit per-prime statement (D1). |
| N7 (lift-independent criterion) | Correct (one typo, D2). |
| N8 (j = 1728 − d v²) | Correct, including the case analysis. |
| −11 redundancy | Correct, and stronger than stated: dropping the factor Q(√−11) does not change M at all (see section 4 below). |

Unverifiable from the material: thm:cert47 itself (imported), and the finite set S₀, which is ineffective, so no prime other than 47 is exhibited as a member of P₄₇.

### Focus 1: transport of each condition to q ∈ P₄₇

- **Condition (4), Q_b.** The kernel of b restricted to G_{Q(A)} is normal and b is inflated from Gal(Q_b/Q), exactly as in the paper's Section "Density one". The proof of lem:frobenius-criterion uses nothing about E₀. The last assertion of N1 is sound: inertia at 47 acts trivially on A, so an inflated class restricts to the zero homomorphism on it. loc₄₇ b ≠ 0 follows from thm:cert47(2), which is a mod-7 statement, plus lem:return.
- **lem:return, conjugate case, at q.** Its only hypotheses are a good residue, K_v = Q_p, and p ≥ 5, p ≠ 7. The hypothesis p ≢ 1 (mod 7) is the standing hypothesis of Appendix C's computation of the seed class (subsec:cert-setting) and is not used by lem:return, lem:local-h1 or thm:certificate. In any case every q ∈ P₄₇ has q ≡ 5 (mod 7), because Q(ζ₇) ⊂ Q(R[7]) and the determinant of Frobenius is transported.
- **Trace condition (T).** Frobenius on R[3] and R[7] gives 3 | a_q and a_q ≡ 6 (mod 7), so a_q ≠ 0. The trace is even, so the parity clause is unavailable; Q(√−1) gives q ≡ 3 (mod 4), and machinery.tex states that j = 1728 curves then have trace 0. This is necessary, not a convenience (see D3).
- **Cycle and predecessor via Q(y₀).** y₀ ∈ Ñ is fixed by φ, so it lies in Q_q; lem:local-tower gives exactly two roots; ū = 729/ȳ₀ is in T_q (ū ≠ 0, −27 since J̄ ≠ 0); f(ū) = t̄; prop:tower-at-p's uniqueness makes ū the predecessor. Sound.
- **Sibling sign via M′.** Each of the two Legendre factors is decided by whether φ fixes a specific square root, at 47 and at q alike; only the product −1 at 47 is needed, and it follows from prop:certificate-47's count (a_{47²} = 58 = −(36 − 94)) and prop:sibling-sign. The unit conditions hold at q because S contains 2, 3, 5, 7 and the numerator primes of J − J₁(5).
- **M₄₇ Galois and unramified at 47.** Yes. The step the text passes over quickly: all conjugates δ(t₀)δ(y′) must be units at every prime above 47. They are, because the proof of prop:sibling-sign shows δ is defined and nonzero at all four roots of Q̄_J.

### Focus 2: the sieve

lem:sieve(2) is a statement about rationals ordered by H(g/h) = max(|g|, h) and applies to v by renaming. The two residues ±v̄₀ are distinct and are all solutions, so the local density is 2/(q+1); independence over finite sets is the lemma itself. Inclusion–exclusion and the divergence of Σ 2/(q+1) over a positive-density set of primes follow the proof of thm:density-one. The CM values are v ∈ {0, ±24, ±2024}; 0 and ±24 are not in V. The exclusion of ±2024 is vacuous (Deuring), as the text says.

### Focus 3: N6–N8

- (Loc) ⇒ (Gal) by the decomposition-group argument is right, and no ramification hypothesis on Ω at p is needed.
- Simplicity of the root is indeed not needed for a fixed lift.
- N8: at 23, v² = −9/d, so the condition is (−d/23) = 1. At 47, v² = 21/d with 21 a square mod 47, so the condition is (d/47) = 1, which is (−d/47) = −1. A brute-force count over all d mod 23 and mod 47 agrees.

## 2. Blocking defects

**B1. argument.md §4.1 (N3′), and through it §4.2 (N6) and §0 item 5; paper labels def:certificate(4), lem:frobenius-criterion.**
N3′ is stated for "a certificate (p, w̄)". def:certificate(4) asks only that cl(X̄_w̄) ≠ 0 in H¹(F_p, T_R) = T/(Fr − 1)T, a finite group that may contain nonzero classes divisible by 7. N1 as used needs loc_p b ≠ 0 for b = cl mod 7. So "the proof of N3 goes through verbatim" fails at step (4) for a certificate whose class vanishes mod 7.

Repair, either of:
- Add hypothesis (G0): the image of cl(X̄_w̄) in H¹(F_p, T/7T) is nonzero. Both existing seeds satisfy it (thm:cert23(2), thm:cert47(2)).
- Run N1 with A_k = T/7^k T for k with 7^k T ⊂ (Fr − 1)T. The proof of N1 is unchanged (finite module, Q(A_k) ⊂ Q(R[7^k]), p ≠ 7), and nonvanishing of loc_q(b mod 7^k) still gives loc_q cl ≠ 0.

This does not touch N3, N4, N5 or N8. It blocks only the sentence "for any certificate" in §0 item 5, and the listing of N3′ and N6 as proved in §5.

## 3. Non-blocking defects and missing hypotheses

- **D1. N6, general seed.** The proof cites "N4 (resp. thm:per-prime)", but N4 is stated only for P₄₇. A general-seed N4′ (same proof) must be stated. N3′ also never spells out its S: primes dividing numerator or denominator of t₀, t₀+27, t₀−5, t₀+3, the denominator of J, the numerator of J − J₁(5), plus 2, 3, 5, 7, ℓ₀ and the ramified primes.
- **D2. N7 typo.** "h̄(v̄) ≠ 0" should be "H̄(v̄) ≠ 0"; h belongs to N6's notation.
- **D3. (G1) is misleadingly symmetric.** Since disc(R_t) has square class t (eq:disc-model), Q(√t₀) ⊂ Q(R_{t₀}[2]). Conjugate markings therefore force a transposition on R[2] and an even trace. So for every conjugate-marking seed (G1) is exactly p ≡ 3 (mod 4), and "a odd" occurs only with rational markings. Every conjugate-marking certificate this method can propagate has p ≡ 11 (mod 12). Say so.
- **D4. N6 setup.** "g nonconstant" is an extra hypothesis, not a consequence of f nonconstant (f = j₀ + 1/v). A solution of f(v) = j₀ at v = ∞ is not covered; state the hypothesis as such.
- **D5. N8 scope.** v_p(d) = 0 is assumed; d with even nonzero valuation needs a rescaling of v, whose effect on height density is not argued (and not claimed). "A quarter of the classes mod 23·47" counts only d that are units at both primes.
- **D6. Redundant factors in M₄₇.** Q(√−3) sits in both Q(R[2]) and Q(R[3]). Harmless, but the text locates it only in Q(R[3]).
- **D7. Evidence limits (stated in §5 and §7, repeated here because they bound what the bundle supports).** The small-prime table selects on a_q ≡ 6 (mod 42), q ≡ 11 (mod 12) and 2-torsion type. Of its six primes only 47 and 719 have q ≡ 5 (mod 7), so the others cannot share 47's Frobenius class on R[7]. The table checks the sibling-sign formula, not propagation. No q ≠ 47 is shown to be in P₄₇, and condition (4) is never tested at q ≠ 47.
- **D8. Citation.** "All six cycle residues are non-squares" is a sentence after prop:certificate-47, not part of the proposition.

## 4. The −11 claim: what it changes

The claim is right. def:good-residue and lem:return cover both marking types, so lem:spread's proof works at primes of Q(√−11) of either degree and its clause "at which −11 is a square" can be dropped.

Two additions the argument does not make:
- core(disc E₀) = −11 (PARI), so Q(√−11) ⊂ Q(E₀[2]) ⊂ M. The factor Q(√−11) in the paper's M is literally redundant; removing it leaves M, φ, and the set of primes of prop:chebotarev unchanged.
- For every prime of prop:chebotarev, −11 is still a square: φ acts on E₀[2] by a 3-cycle, which fixes √disc. So rem:square-class ("every certificate of prop:chebotarev ... at a prime where −11 is a square") remains true. If the factor is deleted in phase 2, that remark's justification must be re-sourced to E₀[2]; and no reader should infer that seed 23 can now reach j = 1728 − 3v².

Net effect of the simplification: wording only.

## 5. What I ran

All in a scratch copy outside the repository; nothing in the repo was modified.

- `sha256sum -c SHA256SUMS`: all four files OK.
- `python3 -I c1382_checks.py --check`: "c1382_checks.json OK" (about 2 s).
- `gp -q -f c1382_replay.gp | diff - c1382_replay.txt` via `nix shell nixpkgs#pari`: identical.
- Independent PARI script (/tmp/claude-1000/s/870373334841/scratchpad/ind.gp):
  - core(disc R_{t₀}) = −3 = core(t₀); core(disc E₀) = −11; j(E₀) = J₃(w).
  - J ≡ 12, J₁(5) ≡ 24, J₃(t₀) ≡ 15 (mod 47).
  - Q_J factors over Q as degree 1 × degree 3, with roots {40, 46} mod 47.
  - a₄₇(R_{t₀}) = 6, with exactly one 2-torsion root mod 47.
  - (21/47) = 1, (33/23) = −1, (−11/23) = 1; J₃(9) ≡ 12 (mod 23), J₃(40) ≡ 15 (mod 47).
  - N8's two residue criteria, brute force over all d mod 23 and mod 47: no mismatch.
  - CM list: (1728 − j)/3 is a rational square exactly for j ∈ {0, 1728, −12288000}.
  - Scan of q < 6000 with q ≡ 11 (mod 12), a_q ≡ 6 (mod 42), transposition on R[2]: t₀ non-square and exactly two F_q-roots of Q_J in every case.
- By hand: factorizations of t₀+27, t₀−5, t₀+3, J, j₀; v₀ mod 47 = 17; 729/23 ≡ 46; eigenvalues 5^{i−2} on A.

## 6. Overall

Yes, after repairs. N1–N5 and N8 (the (47,40) propagation, the density-one theorem on j = 1728 − 3v², and the d-family) can go in as argued. N3′ and the general form of N6 can go in once B1 is repaired and D1 is written out. D2–D4 are small text corrections; the −11 simplification is safe but purely editorial, with the rem:square-class justification to re-source.
