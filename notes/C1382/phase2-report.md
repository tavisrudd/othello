# C1382 phase 2: the red-teamed argument in sym5-griffiths-density

Worker: claude-c1382-p2, 2026-12-06. Input: notes/C1382/argument.md (phase 1),
notes/C1382/redteam-fable.md (binding), supervisor decisions in the dispatch.
Paper: papers/sym5-griffiths-density/ (v0.5.0 + this change; no export, no mirror writes).

## 1. What went where

| Argument item | Paper label                                   | File                            | Form                                                                       |
|---------------|-----------------------------------------------|---------------------------------|----------------------------------------------------------------------------|
| N1            | `lem:frobenius-criterion` (extended)          | applications.tex §6 opening     | general R, b; unramifiedness at any good p₀ with inflated loc; E₀ clause   |
| N2            | `lem:spread-lift` (new)                       | applications.tex §6.1           | any rational t₀ good at one prime; split and inert primes                  |
| N3′           | `prop:propagation` (new)                      | applications.tex §6.1           | general seed under (G0), (G1), (G2); explicit S; marking type transported  |
| N4′           | `thm:per-prime-lift` (new)                    | applications.tex §6.1           | per-prime theorem on P_{t₀}                                                |
| N6            | `thm:relative` (new)                          | applications.tex §6.1           | (Gal) / (Loc), g nonconstant as a hypothesis                               |
| N7            | `lem:lift-criterion` (new)                    | applications.tex §6.1           | simple root of Ḡ − J₃(w̄)H̄ ⇒ (Loc) for every lift                         |
| N3 data       | `lem:lift-47` (new)                           | applications.tex §6.1           | t ∈ −3Q^{×2} criterion, t₀ = −1323, v₀, (G0)–(G2) at 47, ℓ₀ = 7, explicit S |
| N5, N8        | `thm:quadratic-family` (new, introduction)    | sym5_griffiths_density.tex §1   | d-family theorem; d = 3 explicit set and CM members; proof in §6.1        |
| −11 sentence  | prose after `lem:spread-lift`                 | applications.tex §6.1           | restriction harmless: Q(√−11) ⊂ Q(E₀[2]), φ fixes √−11                     |
| reach         | `rem:square-class` (one sentence added)       | applications.tex §5             | propagated certificates (q, −1323 mod q) reach the family at 2 classes     |

N3 itself is not a separate statement: it is `prop:propagation` applied with `lem:lift-47`.
`prop:chebotarev` and `lem:spread` are unchanged (supervisor decision); a paragraph after
`prop:propagation` says that `prop:chebotarev` is the same argument for (23, 9), t₀ = w.

Other surfaces updated: abstract (one sentence), README second paragraph (same sentence, Unicode),
README verification table (new row; propagation in the "proved" row; table realigned),
introduction (new theorem, a paragraph after it, strategy paragraph, trust paragraph, dependency
table and caption), §7 "What is not claimed" (excluded sets, certificates used, height of v, places
over 47 and P_{t₀}), open problems 1, 2 and 4 rewritten, Appendix A (new paragraph on
`propagation-47`, replay paragraph), claim ledger rows C14–C16 (added; no existing row changed),
claim map (7 new rows, `lem:frobenius-criterion` re-digested), evidence registry
(`propagation47`), verification README (new section, byte table), `replay.sh` and
`check-claims.py` (new directory wired in).

## 2. New statements (exact text, LaTeX stripped)

**thm:quadratic-family.** Let d ∈ Q^× be such that either d is a unit at 23 and −d is a square
modulo 23, or d is a unit at 47 and −d is not a square modulo 47. Then the set of v ∈ Q such that
every elliptic curve E over a number field with j(E) = 1728 − dv² and without complex
multiplication has ΠGriff³(E⁵_Q̄)_Q and ΠGriff³(E⁵_C)_Q infinite-dimensional has natural density
one in Q, ordered by height. For d = 3 this set contains every v ∈ Q that is q-integral with
v ≡ ±191832/7 (mod q) for some prime q of a set of primes of positive natural density containing
47; and 1728 − 3v² is the j-invariant of a curve with complex multiplication only for
v = 0, ±24, ±2024.

**Conditions** (for a certificate (p, w̄), p ≠ 5, a the trace of R_w̄):
(G0) the image of cl(X̄_w̄) in H¹(F_p, T_{R_w̄}/7T_{R_w̄}) is nonzero;
(G1) a is odd, or p ≡ 3 (mod 4);
(G2) J₁(w̄) ≠ J₁(5) in F_p.
S = {2, 3, 5, 7, ℓ₀} ∪ primes of num/den of t₀(t₀+27)(t₀−5)(t₀+3) ∪ primes of num(J − J₁(5))
∪ primes ramified in M ∪ primes where t₀ mod q is not a good residue; M = Q_b·Q(R[2])·Q(R[3])·
Q(R[7])·Q(R[ℓ₀])·Q(√−1)·M′, ℓ₀ ≠ p a prime not dividing a.

**prop:propagation.** Let (p, w̄) be a certificate with p ≠ 5 satisfying (G0), (G1) and (G2), and
t₀ ∈ Q a p-integral lift of w̄, with M, φ and S as above. For every prime q ∉ S whose Frobenius
class in Gal(M/Q) is C_φ, the pair (q, t₀ mod q) is a certificate, whose markings are rational if
and only if those of w̄ are. The set P_{t₀} of these primes contains p and has natural density
|C_φ|/[M:Q] > 0.

**thm:per-prime-lift.** As thm:per-prime, for q ∈ P_{t₀} and j(E) ≡ J₃(t₀) (mod v).

**thm:relative.** Let (p, w̄), t₀, M, φ, P_{t₀} be as in prop:propagation, j₀ = J₃(t₀). Let
f ∈ Q(v), f − j₀ = g/h with g, h ∈ Z[v] coprime and g nonconstant, Ω the splitting field of g,
and suppose (Gal): some σ ∈ Gal(MΩ/Q) with σ|_M ∈ C_φ fixes a root of g. This holds if (Loc): g
has a root α ∈ Q̄ with ι_p(α) ∈ Q_p. Then the set of v ∈ Q, not poles of f, such that every
elliptic curve over a number field with j = f(v) and without CM has the property has natural
density one in Q, ordered by height.

**lem:lift-criterion.** (p, w̄) as in prop:propagation, f = G/H, G, H ∈ Z[v], H ≢ 0 (mod p). If
Ḡ − J₃(w̄)H̄ has a simple root v̄ with H̄(v̄) ≠ 0, then for every p-integral lift t₀ of w̄ the
numerator g of f − J₃(t₀) is nonconstant and satisfies (Loc).

**lem:lift-47.** For t ∈ Q^×, (1728 − J₃(t))/3 is a rational square iff t ∈ −3Q^{×2}; for t = −3c²
it is the square of 3c³ − 18c − 9/c. With t₀ = −1323 = −3·21², v₀ = 191832/7: t₀ ≡ 40 (mod 47),
J₃(t₀) = 1728 − 3v₀², (47, 40) with t₀ satisfies (G0)–(G2); ℓ₀ = 7 and
S = {2, 3, 5, 7, 11, 83, 499, 1399} ∪ ramified primes of M ∪ non-good primes of t₀.

**lem:spread-lift.** If t₀ ∈ Q is p-integral and t₀ mod p is a good residue for some prime p, then
for all but finitely many primes q, t₀ is q-integral and t₀ mod q is a good residue.

**lem:frobenius-criterion (added clause).** If R has good reduction at a prime p₀ ≠ 7 and
loc_{p₀} b is inflated from H¹(F_{p₀}, A), then Q_b is unramified at p₀.

## 3. Red-team items and resolution

| Item          | Resolution                                                                                                         |
|---------------|--------------------------------------------------------------------------------------------------------------------|
| B1            | (G0) added (mod-7 form, the cleaner one); text says both seeds satisfy it (thm:cert23(2), thm:cert47(2)).          |
| D1            | thm:per-prime-lift stated; S written out in the setup before prop:propagation, and explicitly for 47 in lem:lift-47. |
| D2            | lem:lift-criterion uses H̄(v̄) ≠ 0 (G, H notation throughout).                                                     |
| D3            | Paragraph before lem:spread-lift: conjugate markings ⇒ transposition on R[2] ⇒ a even ⇒ (G1) is p ≡ 3 (mod 4), p ≡ 11 (mod 12). |
| D4            | thm:relative takes g nonconstant as a hypothesis, with a sentence on f = j₀ + 1/v.                                 |
| D5            | thm:quadratic-family assumes d a unit at the prime used; intro and open problem 2 say nothing is claimed otherwise, incl. de². |
| D6            | Sentence after lem:lift-47: Q(√t₀) = Q(√−3) lies in both Q(R[2]) and Q(R[3]).                                       |
| D7            | Small-prime table not carried into the paper bundle; nothing in the paper relies on it.                            |
| D8            | Non-squareness of 40 cited to Appendix A, not to prop:certificate-47.                                              |
| −11 remark    | lem:spread and prop:chebotarev unchanged; one sentence notes the restriction is harmless (Q(√−11) ⊂ Q(E₀[2])); rem:square-class unchanged and still correctly justified. |

## 4. Evidence bundle in the paper tree

papers/sym5-griffiths-density/verification/propagation-47/: `propagation47.py` (stdlib, `--check`),
`propagation47.json`, `propagation47.gp` (PARI/GP, no shared code), `propagation47-gp.txt`,
`SHA256SUMS` (all four entries tracked; `.txt` chosen so nothing is caught by the `*.out` ignore).
Adapted from notes/C1382/c1382_checks.py and c1382_replay.gp; added: the N8 residue criteria by
brute force over all unit d mod 23 and 47 (agree in both programs: 11 and 23 values of d), the
seed-23 values (J₁(9) ≡ 15, J₁(5) ≡ 14, J₃(9) ≡ 12, trace 3), factorizations of t₀ + 3 etc. for S,
the discriminant −2⁴·11³ of E₀'s cubic (core −11 in PARI); dropped: the small-prime consistency
table. Wired into `replay.sh` (default: checksum + `--check`; `--detector`: gp output compared
byte for byte), `check-claims.py` inventory, `evidence.json` (`propagation47`), the verification
README byte table. Ergodis reason recorded in the verification README.

## 5. Gates

- `make release-check` (replay, claim checker, clean-build PDF identity): pass; PDF rebuilt and
  committed (57 pages; no overfull boxes or warnings).
- `make detector-check`: pass (exit 0, 9 min 28 s), including the PARI/GP replay of propagation-47.
- Process-word grep of the paper tree (`reviewer|referee|red team|forecast|registered|fixed
  before|draft|C13..|honest`): only the AI disclosure's "drafting" and two pre-existing
  literature-audit lines quoting zbMATH "reviewer's summary" (bibliographic, not process).
- Every SHA256SUMS entry of propagation-47 tracked (`git ls-files --error-unmatch`).

## 6. Open questions for the supervisor / Tavis

1. Novelty: no novelty row was added for thm:quadratic-family (no literature audit in scope).
   If the family result is to be quoted with "to our knowledge", a bounded audit is needed.
2. The abstract now has two Chebotarev sentences (the new one and the existing "carries the single
   certificate"); acceptable, but the cold read may want the second paragraph reworded.
3. Not done (editorial, deferred by decision): simplifying lem:spread / prop:chebotarev by dropping
   the −11 clause and the factor Q(√−11).
