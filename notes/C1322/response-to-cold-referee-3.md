# Response to the third cold referee report on Paper B

Report: `notes/C1322/cold-referee-report-3.md` (restricted packet: the 47-page PDF and
`verification/README.md`; recommendation major revision with a focused second review of the
computational proof). Manuscript: `papers/sym5-fano-selmer/`; labels are LaTeX labels of the
revised source. Rendered numbers of the revised PDF (49 pages): the enumeration lemma is now
Lemma 4.16 (`lem:directed-fp`), the index bound Lemma 4.17 (`lem:packing`), the Hecke value
Proposition 4.20 (`prop:hecke-value`), the conditional-order remark Remark 8.2
(`rem:conditional-order`).

## Code against argument

Both new arguments were written from the code, then checked line by line against it.

- Enumeration (`hecke_unit_separation.py`, `enumeration_data`; `hecke_unit_shell.c`, `enumerate`):
  the code does what the new lemma proves. Box limits are exact integer square roots of
  ⌊R (Q⁻¹)_ii⌋; slopes are nearest integers to 2^16 u_ij (error ≤ ½); the centre slack is
  Σ_{j>i} L_j, twice the needed ½ Σ L_j; diagonals are ⌊2^10 d_i⌋ with d_i' > 0 asserted; the
  pruning test is `cost > remaining`, the exact negation of the inequality `eq:fp-prune`; overflow
  is excluded by asserts before the run. No mismatch.
- Euler-product compression (`hecke_prime_moments.cpp`, `hecke_value_integral.py`): the code
  matches the new step (iii). Recomputed from the formulas: Taylor bound 4.7447e-27 (printed
  4.75e-27) and prime-power bound 8.133e-29 (printed 8.2e-29). One wording defect, fixed: the old
  text expanded "from the bin centre", but the code's `centre` is the left endpoint of the bin (the
  offset lies in [0, m/128)). The bound used the one-sided offset correctly, so no number changes.
- Step 3 of the index bound said the certificate tests the congruence "modulo four primes"; the
  code evaluates at four degree-one primes forming two σ³-orbits and tests at two of them. The
  condition is σ³-invariant, so the two statements are equivalent. The text now says exactly what
  the code does.
- The companion remark (`rem:paper-a`) said Paper A proves the integral Künneth projectors of an
  intermediate Jacobian to be algebraic. Paper A v0.4.0 does not state this. The remark now
  describes Paper A's actual results. Context only, as before.

## Major comment 1: access to the computational proof

The archive is named in Section 7.4 under the concept DOI 10.5281/zenodo.24802771 (`\supplementdoi`),
which resolves to the latest version. Every version has its own DOI and label, so the version
reviewed can be cited exactly. A new paragraph, "What a computational referee receives", lists the
contents: the article source and PDF; `verification/` with README and `SHA256SUMS`; every program
(SageMath, PARI/GP, the two C programs, the C++ program); every output and witness file; and the K1
and K2 marked sums. It also says what is not archived: the prime data and moment table, which are
regenerated and checked by hash, and the K4 working directories. The opening of Section 7 points to
this list. The supplement README has a new section, "Where the proofs meet the code". It maps each
inequality of `lem:directed-fp` and each bound (i)–(iii) of `prop:hecke-value` to the function and
variables that implement it. The history sentence in Section 7.3 (how the octic program was
extended) was removed. No claim is made about a computational audit.

## Major comment 2: enumeration completeness

A new lemma before the index bound, `lem:directed-fp` (Directed Fincke–Pohst enumeration), states
and proves the invariant. Its hypotheses are Q = Σ d_i (y_i + Σ_{j>i} u_ij y_j)² with integers
s_ij, δ_i, d_i' satisfying |s_ij − S u_ij| ≤ ½, δ_i ≥ ½ Σ_{j>i} L_j and 0 < d_i' ≤ V d_i. Define
e_i = max(0, |S y_i + c_i| − δ_i) and κ_i = d_i' e_i². Then every y with Q(y) ≤ R satisfies
|y_i| ≤ L_i and κ_i ≤ R V S² − Σ_{j>i} κ_j at every level. The proof gives the one-sided
inequality at each step: the box by Cauchy–Schwarz; the centre error bounded by δ_i; e_i ≤ S|t_i|;
κ_i ≤ V S² d_i t_i². A remark records the direction of each rounding. Step 2 of `lem:packing` now
gives the parameters as the code uses them (R = 707, S = 2^16, V = 2^10, δ_i = Σ_{j>i} L_j,
d_i' = ⌊V d_i⌋), the exact LDL^T, the LLL transform, the sign symmetry and the overflow asserts. The
`qfminim` agreement at radius 250 is now labelled a check of the program, not of the lemma.

## Major comment 3: the Euler-product compression

Step (iii) of `prop:hecke-value` is now explicit:

- the power sums a_k(p) ∈ Z[ξ], computed by Newton's identities, with |a_k| ≤ 8;
- the bins m, defined as n with its last max(0, ⌊log₂ n⌋ − 7) bits cleared, so 0 ≤ η_n < 2⁻⁷;
- the integer moment table μ_{m,j} = Σ (lcm(1..44)/k) a_k(p) (n − m)^j;
- the expansion of log L_{K,X} with the remainders E_T and E_P;
- the ratio bound (|w| + j)/(128 (j + 1)) ≤ 72/(22·128) for j ≥ 21, using |w| < 51 at the nodes;
- the first omitted term ≤ C(71,21)·128⁻²¹, and the absolute mass ≤ 8 (129/128)³ log ζ(3), which
  give E_T < 4.75e-27;
- the Rankin bound with b = 3/4 and N = 2⁴⁴, which gives E_P < 8.2e-29;
- how the balls are formed: phases by repeated multiplication, the binomial recurrence, an error
  interval of radius E_T + E_P on the real and imaginary parts, then exponentiation, with ψ̄ by
  conjugation at w̄.

The direct-product comparison for p ≤ 197 is labelled a check. The code locations are in the
supplement README. The small error bounds follow from these inequalities, not from mesh agreement
or K3.

## Major comment 4: Remark 6.3

The remark moved to the questions section as Remark 8.2 ("A possible route"). It was shortened to a
strategy with four named inputs:

- (a) a nonzero class of A over F = Q(√3, √−11) at a prime satisfying the conditions of Peng's
  Theorem 5.1.8, which is not computed here;
- (b) Peng's Hypothesis 3.2.3 for unitary groups of rank six and seven (his Proposition 3.2.4
  asserts it for F⁺ ≠ Q and defers the proof to a sequel);
- (c) the reciprocity law of the proof of Theorem 5.1.8;
- (d) Lee's Theorem 2.0.1.

The remark says that the implication from (a)–(d) has not been shown. Peng's Theorem A and
Proposition 3.2.4 were read for this (literature-audit record 43). Dropped: the unnamed levels, the
modulo-29 claim (data not supplied), the sentence about specialist checking and the
publication-status sentence. Kept: the three certified twist values of `cm_transfer`. These show
L(Sym⁵E,3) = 0 ⇔ L_F(Sym⁵E,3) = 0. The pointers in Sections 1 and 6 were updated.

## Major comment 5: references and archive

- No printed bibliography entry carries "UNVERIFIED", "not consulted", "publication data not
  checked", "preprint" or "Read as". Version notes moved to BibTeX comments and the audit. Two
  entries keep notes that are locators, not status notes: Lee and Goldfeld–Jacquet ("theorem
  numbers refer to the version at …").
- Bosch–Lütkebohmert–Raynaud: located in the literature cache and read from the page images
  (§1.2, pp. 12–15). The locator is now §1.2, Proposition 8, used twice in Section 3 (record 29).
- Collino: Crossref confirms Parts I (pp. 209–218) and II (pp. 219–220). The text was not reached.
  The paper cites the result through Beauville §3 (secondary, as before), and the status note is
  gone (record 21).
- Hartshorne V Ex. 1.1 and III Thm 9.9 had never been consulted. They were replaced by verified
  Stacks project tags: 0BEM, 0BEP, 0BEU and 0BEY for the intersection number as a coefficient of
  the Euler-characteristic polynomial, and 0B9T for local constancy of χ in flat proper families.
  The four-term formula is derived in the text as a second mixed difference (record 42).
- Bloch–Kato: cited without a locator, in the form of Dainobu Prop. 5.2 (as before); the
  printed note was removed.
- BCDT: DOI from Crossref; printed note removed.
- [Rud26] now cites the Zenodo release: "The Integral Hodge Conjecture in Codimension at Most Four
  for Products of Elliptic Curves", concept DOI 10.5281/zenodo.24770027, version v0.4.0. It is
  cited once, in `rem:paper-a`, for context only.
- The archive identifier is covered under major comment 1.

## Minor comments

1. Lemma 3.3: "As in Step 1 below" now reads "As in Step 1 of the proof of Theorem 3.2".
2. Theorem 3.2(2): the hypothesis ΠY = Y was added. The proof explains why only the (1,1)
   components of the graph classes then enter.
3. Lemma 4.13: the factorisation is written as (x − [5])(x − [3]) with Teichmüller lifts [a]. The
   text says that 5 and 3 are roots only modulo seven. The bracket notation avoids the existing
   ω of Section 4.1.
4. Page 4: the dated search sentence is replaced by "To our knowledge, …". The ledger rows N1 and
   N2 were updated first.
5. K2 and K4: the heuristic probabilities 1/49 and 1/13 were removed.
6. Problem 8.5: the sentence now says that the octic step is the largest computation of the upper
   bound and replays in minutes. What a structural proof would remove is the audit of its error
   bounds and of the enumeration. The longest lower-bound replays are the markings at 653.

## Records changed

- Ledger: B4, B11, B12, B15 (summary cell and section), B16, N1, N2 and the companion note.
- Literature audit: records 21, 29, 42–44; citation table; coverage; closing checklist.
- The checklist lists `papers/summary/ABSTRACTS.md` as **stale**: it quotes the old dated
  priority sentence for Paper B and is outside this task's allowed paths.

## Build and audit

`make -C papers/sym5-fano-selmer check` passes with no warnings; the PDF has 49 pages.
`verification/SHA256SUMS` was refreshed for the changed README; the coordinator's
`lint_tex_spacing.py` entry is kept, and `sha256sum -c` is clean.

## Audit fixes

Presentation fixes from the internal computational audit (notes/C1322/computational-audit.md,
discrepancies 1 to 7). No number used in a proof changed.

1. Producer of `tab:raw` (discrepancy 1). Section 7.1 and the K1 row of `tab:certificates` now
   attribute `tab:raw` to the K1 outputs (`marked-sums-k1/`). The text and the README state that
   `twist_fixed_lines.json` records the w-markings at 23 with the opposite sign (logarithms against
   (0,3) on a rescaled model, a point mapping to −G_R), and that its own transport gives the same
   entry of B at 23. The archived file was not regenerated.
2. Sign of ρ (discrepancy 2). Section 2 now gives ρ(u,r) = (k²(αu²+β/3), k³αr) for
   f = αv³+βv²+γv+δ and says the other sign negates every log of `tab:raw` and changes no minor.
3. Section 7.1 (discrepancies 3 and 4). The Lefschetz assertion is stated for the four classes
   h_2, h_5, h_5′, h_3 (identity not enumerated). The chord check is described as the archive
   asserts it: agreement wherever it runs, at least one check per class, with recorded counts
   equal to the number of orbits in every output at 23 and 97 (the test primes 29 and 31 of
   `twist_fixed_lines.json` have fewer). The K1 chord description now says it recomputes the
   coordinates carrying the five raw logarithms, not all five star coordinates.
4. Detector row (discrepancy 5). `lem:detector` says h_p for p ≡ 2 is determined only modulo
   (1,3,3,3,0) and every choice gives the same h_p·r.
5. σ³ (note 6). `hecke_unit_separation.py` now asserts that its σ³ polynomial sends the generator
   of M to a root of the defining polynomial and permutes the 48 roots mod 65731 as a
   fixed-point-free involution. Rerun (2.5 min) byte-identical to the archived JSON; manifest
   hashes of the program and README updated; `lem:packing` step 3 and the README Provenance say so.
6. qfminim wording (note 7). "31 vectors counting 0 and both signs".

No audit item marked "not independently checked" is contradicted by the manuscript, which already
claims only replays and the stated second routes for those items; no text change was needed there.
`make -C papers/sym5-fano-selmer check` passes.
