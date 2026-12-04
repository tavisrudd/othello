# C1322: internal computational audit of the Paper B archive

Date: 2026-12-03. Status: INTERIM. Everything below is final except the packing-lemma
enumeration rerun, which is still running (see "In progress").

Scope: this is the computational-referee role that the third cold referee asked for
(notes/C1322/cold-referee-report-3.md, comment 1). It works through the checklist in subsection 7.4
of papers/sym5-fano-selmer/sections/07-computational-checks.tex, in that order, plus the
remaining computer-assisted premises (field models, detector rows, Lefschetz counts, transport).
The audit worked only from the manuscript sections and the archive
papers/sym5-fano-selmer/verification/. It did not consult earlier referee responses or the ledger.

Independence rule: "independent" means fresh code written from the manuscript definitions
(PARI/GP 2.17.3 via `nix shell nixpkgs#pari`, plain Python, or C), with no archive module imported,
copied or run. The only exception is where a row says "archive code replayed". Archive witnesses
(polynomials, unit coordinates, torsion bases) are read as data. Every check shares PARI (or
Singular for one smoothness test) with the archive as a trusted library.

All scripts and outputs are under notes/C1322/computational-audit/<area>/. Each area folder has
its own SHA256SUMS manifest.

## Discrepancies (none affects a theorem)

1. **Sign of the w-rows at 23 in the cited producer.** Table tab:certificates names
   `twist_fixed_lines` as the producer of the entries at 23. Its output twist_fixed_lines.json
   records, for the w-markings r = ±3, raw logarithms that are the negatives of Table tab:raw:
   (4,4,2,2,1) and (0,4,5,5,1), with shadow log 3, where tab:raw has (3,3,5,5,6), (0,3,2,2,6)
   and 4.
   - Cause: twist_fixed_lines.py line 280 uses the divisor −12 for the w-markings and takes logs
     against (0,3) on a rescaled model, and that point maps to −G_R.
   - The script's own transport is consistent with this. It still lands on Λ_23(cl B) = (0,6), so
     Proposition prop:independence is unaffected.
   - tab:raw actually matches marked-sums-k1/23-w-±3.json, the K1 outputs, which use G_R=(0,9).
   - Action for the manuscript: the sentence in subsection 7.1 that tab:raw "is read off from
     these" and the producer column of tab:certificates should name the K1 outputs, or note the
     sign.
2. **The sign of the quotient map ρ is not fixed by the text.** Section 2 identifies r² = f(v)
   with R_z only "up to k⁴, k⁶". The choice Y = αr reproduces every sign in the tables; the choice
   Y = −αr negates every log entry. Rank and independence are unchanged either way. This is a
   one-line specification gap.
3. **"The program asserts this equality for every class" (subsection 7.1) is slightly overstated.**
   The archive enumerates class_representatives()[1:], so the identity class is never counted. The
   audit counted it: 375 lines at 23 and 13815 at 97, both equal to the Lefschetz value.
4. **The chord-check assertion is weaker than the text.** twist_fixed_lines.py line 198 asserts only
   that at least one chord check ran. The text says one transverse edge of every orbit is
   rechecked. In every inspected output, chord_checks equals the number of closed points, so
   nothing was missed in practice.
5. **The detector row h_p for p ≡ 2 is determined only modulo the raw relation.** This is a
   presentation point, not an error. The fresh computation gives h_2 = (4,2,6,4,1); the paper prints
   (5,5,2,0,1). The difference is exactly the relation vector (1,3,3,3,0), and the space of valid
   κ produces exactly that one-dimensional ambiguity. Both give identical values on every member,
   because all eight p ≡ 2 members satisfy r₁+3r₂+3r₃+3r₄ = 0. The text could say that h_p is
   unique only modulo the relation.

Notes from the packing audit. None affects a claim.

6. **The archive never asserts that its σ³ polynomial is an automorphism.**
   hecke_unit_separation.py lines 40–42 pair each root x mod 65731 with σ³(x), but never check that
   σ³(x) is a root. Since ±1 pass the test under any map, a wrong σ³ would make the test weaker,
   and the archive could not detect it. The audit settles this independently: Aut(M) is cyclic of
   order 6, σ³ is its unique involution, and that involution agrees with the archive's σ-orbits of
   places at 65731 (packing/sigma_check.out). The units audit also identifies σ itself
   independently. The certificate should still assert that σ³(x) is a root.
7. **Wording of the qfminim comparison.** "31 vectors" at radius 250 counts 0 and both signs. PARI
   reports 30 nonzero vectors (15 representative columns).
8. **The fixed-point widening δ_i = Σ_{j>i} L_j (line 66) is twice what is needed.** The manuscript
   already says so. This is conservative and correct.

## Per-statement results, in the order of subsection 7.4

### 1. The Hecke value (prop:hecke-value, lem:trapezoid, lem:prime-tail, tab:hecke-budget, cor:delta-zero)

Folder: hecke-value/ (replay: `run_all.sh`, about 6 minutes on 8 threads; `replay_archive.sh`).

| Check | How | Independent? | Result |
|---|---|---|---|
| Code implements eq:hecke-contour (D^{w−1}Γ⁴g_c, two terms, ε, x₀=3, a=1, h=1/12 and 1/13, \|t\|≤50) | line-by-line reading of hecke_value_integral.py (l.139–173, 241–242) | review | confirmed |
| Bounds (i)–(iii) equal the printed formulas, rounded upward; enclosures widened by (i)+(ii); squared-modulus disk valid | reading (l.117–173, ceil/floor on every output) | review | confirmed |
| Euler-factor rule, scalar-class test, codes at 2, 7, 11 | reading hecke_ray_character.py, hecke_prime_stream.c, hecke_prime_moments.cpp | review | confirmed (the p≠41 exception is redundant and harmless) |
| W_c exact | residues of eq:weight-rational, fresh GP | yes | 7848090412646400/86822723 and 45524312064000/392863, exact match |
| S_X, (i), J₂, J₄, discretization, node tail, Taylor 4.7447e−27, prime powers 8.1335e−29 | fresh GP | yes | all match the table and JSON |
| cor:delta-zero inequalities | fresh GP | yes | −8.316365e−9 and +8.316332e−9 lie within ±8.3164e−9; 1/22776299 = 4.3905e−8 |
| Conductor 2¹²7², ray class group [6,6,2,2], root number | PARI bnrinit, bnrrootnumber on K | yes (PARI) | confirmed; ε agrees with the archive's exact value to 7e−75 |
| ψ versus ψ′ versus ψ̄ (conv:psi, K3 paragraph) | enumeration of order-6 characters matching the Frobenius rule | yes | exactly ψ and ψ′ match; ψ̄ fails at 147 of 200 primes; K3's choice is ψ′, as the text says |
| Euler factors | rule against PARI chareval at all 1226 primes in [3, 10⁴] other than 7, 11 | yes | 0 mismatches (184 with repeated eigenvalue, 5 scalar) |
| Prime data | own GP generator of the class codes up to 4·10⁸ | yes | 21,336,326 codes, byte-identical to the archive stream |
| Archive prime-stream and moment-table hashes | archive C code replayed (8 jobs, about 2 min) | archive code replayed | both SHA-256 values reproduced |
| Value of L_K(1,ψ) | own contour evaluation on Re w = 3/2, c = 8, 10, 12, own Euler products | yes, not rigorous | 0.9265382650882 − 0.0292978924055 i, \|L\|² = 0.8593315231720; inside the certified ball, 3e−13 to 7e−13 from its centre; a wrong ε makes the result depend on c at the 1e−5 level |

Not checked independently: the rigorous 192-bit Arb quadrature itself was not rerun with fresh
ball code. It was audited by reading, and its ball agrees with the fresh double-precision value to
3e−13. The exact Gauss-sum code was not rerun; only its output was compared with PARI.

### 2. The index bound (lem:packing, eq:P0)

Folder: packing/.

| Check | How | Independent? | Result |
|---|---|---|---|
| Gram matrix, rounding < 0.51, G = R − 25I | fresh gram.gp: nfinit, 800-digit roots, round(2²⁰T₂) − 25I | yes (floating point, not balls; rounding margin 0.0119) | SHA-256 of the integral form 1eaf2371…603a0b equals the archive's integral_form_sha256; max \|E_ij\| = 0.498100 |
| Gershgorin (dimension 48, 48·0.51 = 24.48 < 25) | reading (l.19–32, the assert is a ball comparison) and fresh values | both | confirmed; max row sum of \|E\| = 13.45; min eigenvalue of 2²⁰T₂ − G = 21.36 |
| PARI basis is the maximal order | nfcertify | yes (PARI) | certified |
| LLL transform, LDL^T, coordinate bounds | reading l.50–59, 106–108, 138, 45 | review | det ±1 checked and applied consistently; LDL^T exact and asserted; isqrt bound correct |
| Directed rounding of the Fincke–Pohst recursion | line-by-line reading of hecke_unit_shell.c l.28–49 and the fixed-point setup l.60–70 | review | every rounding is in the safe direction: d′ = ⌊V d_i⌋, centres widened by the accumulated error, distance = max(0, \|Sk + c\| − err), int128 cost, pruning "cost > remaining"; overflow asserts adequate; sign reduction valid |
| Test u·σ³u ≡ 1 at 65731 | reading l.18, l.133–141 | review | exact int64 test; survivors reconstructed and asserted to be exactly ±1 (see note 6 on σ³) |
| Complete enumeration | fresh PARI forqfvec over a freshly LLL-reduced G at radius 707·2²⁰, filter u·τ(u) ≡ 1 at two τ-pairs above each of 67033 and 88607 (not the archive prime), τ from nfgaloisconj, survivors checked exactly | yes (PARI Fincke–Pohst is floating point internally) | 32,660,259 vectors including 0 and both signs; qfminim independently gives 32,660,258 nonzero vectors; the only survivor is u = 1. The archive's 41,368,797 is a superset, as its relaxation requires. See "In progress" for provenance. |
| vol(𝓑) ≥ 145541563595939920671/(2·10¹⁵) | fresh Python, Decimal at 80 digits, different summation order | yes | exact match; the radius cap 3 is inactive (largest index 290 of 300) |
| Hexagon area 3r₀², inequality 2(cosh2a+cosh2b+cosh2(a−b)) ≤ 2+4cosh2r, constant 20 | shoelace, convexity argument checked by hand, grid | yes | confirmed |
| Index bound 22776299 | 2⁸·covol/vol with \|det Ω\|²/290709 | yes | 22776299.1126…; the packing step is valid in dimension 8 |
| H₀ and eq:P0 | (4π)⁸\|det Ω\|²/(290709·q_ψ), q_ψ = 4685095001818857472 | yes | H₀ = 0.85933152317251472…, inside eq:P0 |

The premises \|det Ω\|² and [𝒢′:𝒢] = 290709, which the packing audit took from the manuscript, are
recomputed independently in the units section below.

### 3. The unit rows (subsec:kummer, prop:unit-kernel, lem:index-prime, lem:overgroup, eq:regulator-constant)

Folder: units/ (replay: `python3 export_witnesses.py ../../../../papers/sym5-fano-selmer/verification > witnesses.gp`,
then `gp -q fields.gp`, `gp -q units.gp`, and `python3 compare_markings.py <archive> places_independent.txt`;
each takes seconds).

| Check | How | Independent? | Result |
|---|---|---|---|
| K: signature (2,3), \|d_K\| = 2⁴7⁷11⁶, class number 1 | bnfinit + bnfcertify | yes (PARI) | confirmed, unconditionally certified |
| K is the line field | ψ₇(E) over K factors as 3 + 21; the archive h_ℓ is the cubic factor | yes | confirmed |
| d = Res(h_ℓ, x³−x²−77x+289) | recomputed | yes | equals the archive d |
| M₃ = K(x(Q)), Q in the kernel of the dual isogeny | Vélu over K (ellisogeny), ψ₇(E/ℓ) has exactly one cubic factor over K, field isomorphic to the archive M₃ | yes | confirmed |
| M: tower images, degree 48, signature (6,21), \|d_M\| = 2⁶⁴7⁴⁹11³⁶ | polmod checks, nfinit | yes | confirmed |
| Hash of the PARI integral basis | nfinit(M).zk, one element per line, SHA-256 | yes | 15cceba9…bdc3fd, equal to descent_models.json |
| σ with θ(σ) = 5 | nfgaloisconj gives 6 automorphisms, all over K; at 65731 each place is attached to (line, generator) independently, by matching the images of a, b, c against h_ℓ roots, y(v)y(2v)y(3v), and x of the Vélu image of w with e₇(v,w) = 50842; exactly one automorphism shifts every place v ↦ 3v (pairing fixed), i.e. θ(σ) = 3⁻¹ = 5 | yes | confirmed, and the same σ at 67033 and 88607 |
| Four units: integral, N = 1, u·σ³u = 1, u·σ²u·σ⁴u = 1 | exact | yes | confirmed |
| Line-log matrix at lines 0..3 (θ weights 3^j) | residue symbols at own places | yes | equals the printed matrix; det ≡ 3 |
| θ⁻¹ matrix (weights 3^{−j}) | same | yes | equals the printed matrix; det ≡ 4 |
| mom = ((0,4),(0,4),(0,1),(0,4)) | 6 Σ x_L v_L, and the direct 48-place sum | yes | confirmed; both agree |
| Character convention consistent with the induced module | f(tv) = t⁵ f(v) at all 48 places, all four units | yes | holds; a wrong generator σ would give degree 1 instead |
| Global check of the place convention | moments of the kernel vectors u₁u₃⁶u₄ and u₂u₃³ at 67033 and 88607 | yes | both vanish at both primes |
| loc₇ = (0,2,4,4) | unique prime 𝔓 of M above v₁ (e=2, f=3, σ-stable, over the degree-one prime of K); ideallog in (O/𝔓³)^×, cyc [2394,7,7,7,7,7]; θ-projection proportional to z_θ | yes | confirmed; the θ-part is a line (checked on 20 further elements) |
| Kernel basis and minors | arithmetic | yes | (1,0,6,1) and (0,1,3,0); minor 6 |
| residue_markings.json | own attachments compared with the archive | yes | 24 lines (generators and the six places in σ-order) and 32 unit residue rows identical at 65731, 67033, 88607 |
| lem:overgroup | 8 units integral, norm 1, relative; the 8 product identities exact; exponent det = −290709 = −3⁴·37·97 | yes | confirmed |
| \|det Ω\|² = 1882169407600798.95521339629… | covolume of 𝒢 in the (a,b) coordinates of the four free orbits, at 600-digit precision; the σ-orbits on archimedean places are 6,6,6,6,3; the shape (a,b,b−a,−a,−b,a−b) holds to 1e−489 | yes, not ball-rigorous | agrees to 40 digits, and also via the overgroup units × 290709 |

Not checked independently: the constant 256·12⁴ of eq:regulator-constant was not recomputed as a
determinant; only the text derivation was read. The 4096-bit ball claim (width < 1e−300) was not
redone with balls; the 600-digit value agrees.

### 4. The fixed lines (lem:smoothness, lem:detector, tab:raw, tab:transport, prop:independence)

Folders: fixed-lines/ and detector/.

| Check | How | Independent? | Result |
|---|---|---|---|
| Section 2 formulas (A₅ of order 60, ι, κ, the triples, g₃, conic splitting) | sec2_checks.gp | yes | confirmed |
| lem:smoothness, all 12 markings at 23, 97, 653 | singular locus via Singular std/dim; separability of f; residues | yes (Singular as library) | confirmed |
| Fixed-line enumeration at 23: all 4 markings × classes 1, h2, h5, h5′, h3 (plus h5⁻¹, h3⁻¹) | own C enumerator (hyperplane recursion) and a brute-force echelon search over all 2-planes, set-for-set | yes | counts 375, 555, 530, 530, 588 equal Lefschetz; orbit lengths equal the archive |
| Incidence and raw logs at 23 | own implementation of def:edge-maps: all 30 ordered edges, star assembled through defined edges, f_ji = −f_ij, triangle relation (0 inconsistencies), tangent double count, L_w = 0 ↦ O | yes | r equals tab:raw for all four markings (with the ρ sign of discrepancy 2) |
| 97: all 4 markings × 5 classes | same code | yes | counts 13815, 10483, 9410, 9410, 8676 equal Lefschetz; r equals tab:raw |
| 653: sample | counts only, h2 at s=51 and h3 at r=−231 | yes | 427695 and 427728, equal Lefschetz; raw logs at 653 not recomputed |
| Lefschetz formula values | a_p(R) = 3, −7, 3 | yes | all eight printed counts confirmed |
| tab:transport, Λ_p points, minors 4, 2, 6 | own Vélu, κ₀, twists | yes | every entry confirmed |
| lem:detector: dim 𝓛 = 3, span dimensions 2 (p≡2) and 3 (p≡6), (p−1)²/10·𝖣 in the span, h_p | detector/detector.py, fresh F₇ linear algebra of eq:system from the definitions | yes | confirmed; h_6 = (0,2,2,5,3) exactly; h_2 as in discrepancy 5 |
| Shapes of log σ_{h,·} and centralizer invariance | detector.py | yes | confirmed |
| Raw relation and last column of tab:raw (all 12 rows) | detector.py | yes | relation holds at 23 and 653; every 8 h_p·r matches |
| Archive geometric audit | reading fixed_lines.py, k1_lines.py, twist_fixed_lines.py | review | echelon completeness, polar conditions (p > 3), skip test for edges meeting ℓ₀, tangent and infinite charts: no defect; class permutations in every output are 013254, 024153, 045231, 120534 |

### 5. The analytic order (thm:analytic-order, tab:central-budget)

Folder: central-derivative/.

| Check | How | Independent? | Result |
|---|---|---|---|
| central_derivative.py implements the text (B(c,k,θ), D(c), bounds (1)–(3), trapezoid normalization, L″ = [z²]Φ + (β²−β′)L) | line-by-line reading | review | confirmed term by term |
| Error components | fresh budget_recompute.gp, 60 digits | yes | k=1: 1.342e−5, 1.34e−8, 2.3e−13 (ceilings in millionths [14,1,1]); k=3: 6.85e−8, 1.49e−9, 5.8e−14 ([1,1,1]); match the table and JSON |
| Q, β, β²−β′, conductor 659664896, outward-rounded interval | fresh GP | yes | Q = 103.543318992, β = 5.408343071, β²−β′ = 26.565372578; (40.1465775, 40.1470055) rounds out to the printed (40.146577, 40.147006) |
| Value | PARI lfun on lfunsympow(E,5), ε = +1 | not rigorous; shares PARI's lfunsympow | L″(3) = 40.14679123, inside the certified interval |

Not checked independently: the 96-bit ball sum itself. The analytic inputs of lem:sym5-analytic
and the a_n from lfunsympow are shared with the archive.

## Premises taken from computation without an independent check

1. The rigorous ball arithmetic of the octic value (192-bit Arb). The formulas and rounding
   directions were audited by reading, and a fresh non-rigorous evaluation agrees to 3e−13, but
   no fresh ball computation was run.
2. The raw logarithms at 653, which carry the third row of prop:independence. Only two fixed-line
   counts were sampled there. The row's minors with 23 and 97 (2 and 6) rest on archive K1
   outputs; the 23/97 minor 4 alone already gives independence and is fully recomputed.
3. The archive's second (chord) incidence evaluator, which was not audited in detail.
4. The constant 256·12⁴ as a computed determinant (the text derivation was read), and the
   4096-bit ball width of |det Ω|².
5. Library correctness throughout: PARI (bnfcertify, nfinit, bnrrootnumber, chareval, ellap,
   ideallog), Singular (smoothness), GMP and Arb.
6. Cohomological inputs: the Lefschetz formula was checked numerically, not its derivation, as was
   Theorem thm:graph-functional with its factor 8.
7. The integral basis beyond nfcertify, and PARI's floating-point Fincke–Pohst in the fresh
   enumeration. The fresh count is cross-checked by qfminim, but neither is a rigorous
   fixed-point enumeration. The archive's directed-rounding enumerator was audited by reading
   only.

## In progress

The fresh full enumeration rerun, packing/enum.gp (PID 1497869), has been running for about 2.5 h
of CPU. The mathematical result is already recorded in packing/enum.firstrun.log (about 15 minutes,
with the counts and survivor quoted above). That first run used an earlier copy of enum.gp whose
prime guard raised a spurious GP error ("user error: prime 67033 … skipping file"); the remaining
output was nevertheless printed in full. The rerun uses the corrected guard (the lcm of the
coefficient denominators of the basis) and is otherwise identical.

What it will settle: only that the committed enum.gp reproduces enum.firstrun.log with a clean log.
It cannot change the mathematical conclusion.

Remaining time: the auditor cannot estimate it. Its output is buffered, so nothing is visible until
it exits. It has already run about ten times longer than the first run without explanation, so it
should be treated as suspect. If it has not finished, the record stays as it is now: the fresh
enumeration evidence is enum.firstrun.log, with the guard caveat above. This report will be
updated when the rerun finishes.

## Overall verdict (interim)

Every computer-assisted premise checked so far is confirmed by independent recomputation. The
discrepancies are all presentation or specification gaps: a sign in an intermediate archive file,
the unpinned sign of ρ, an overstated assertion, a weak assertion, and the non-uniqueness of h_2.
None changes a number used in a proof. The packing enumeration (the only proof step whose
completeness has not yet been reproduced from scratch) is pending.
