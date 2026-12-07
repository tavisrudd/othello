# C1392 red team (fresh Fable, 2026-12-07)

Recorded by the supervisor from the sub-agent's final message. Read-only
review of notes/C1392/prelim/level3-rszb.tex, the card result, the bundle
and pinned RSZB data, against the sym5-griffiths-exceptional mirror and the
cached RSZB text. Not a cold journal-style referee read.

**Summary verdict: no blocking mathematical defect.** The theorem and
corollary hold as stated; replay reproduced every output byte for byte. Not
stampable as is: one overstatement, one wrong import locator, certificates
cited by a private path, no cold referee read yet.

## Items
1. Reduction holds. Ht contains scalars and -I, surjective det, an
   involution of det -1 (asserted in script). Transpose: g^T =
   det(g)·J^{-1}g^{-1}J, so Ht^T = J^{-1}HtJ when Ht contains scalars; script
   tests both. Level 9 suffices (Γ sees only PGL2(Z/9); 27.36.0.1 reduced mod
   9; level-3 groups lifted with full kernel). Γ model in rszb3.g equals the
   paper's jline-full.g; monorepo and mirror generator hashes identical.
2. Labels, genera, verdicts hold. RSZB Cor 1.3.1 quoted exactly (all non-CM
   E/Q with rational 3-isogeny, fourteen groups, no separate exceptional j;
   Table 3: zero exceptional subgroups for l = 3). Rows 5, 6, 8 need less:
   the fourteen groups have index <= 36; Ht_6, Ht_8 index 108; Ht_5 index 36
   but genus 1. Row 2: every index-81 subgroup of GL2(Z/9) is the preimage of
   a Sylow 2-subgroup of PGL2(Z/9), so the label is forced; emptiness
   confirmed independently from the 9.27.0.1 j-map (j a cube only if
   3(2t^3+3t^2-3t-5) is, fails 3-adically; no point over j = 0). Row 3 matches
   RSZB §8.1; row 8 matches §8.3. Unresolved RSZB case 27.243.12.1 touches no
   row.
3. Rows 4, 7, 1 hold (two index-16 genus-3 overgroups of H_4, both letter
   stabilizers; one index-24 genus-3 overgroup of H_7, the sheet stabilizer;
   z^2 = P8 and z^2 = D birational over Q; sign choice of rho immaterial; row
   1: P_1 = PGL2(Z/9), H_1 ∩ M_sib trivial, no proper overgroup).
4. Corollary on Σ holds: prop:level-three lets Σ^(3) be read from X_{H_1},
   X_{H_4}, X_{H_7} plus the explicit part. Branch quartic = (j+12288000) ×
   irreducible cubic, so the branch hypothesis is vacuous for non-CM E.
5. Exposition: not stampable as is.

## Defects
| #  | Severity           | Location                                   | Defect                                                                                                                                                         |
|----|--------------------|--------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1  | major              | note 191-194; card 102                     | "so it is not exceptional": Frobenius at 47 in C shows only the image does not avoid C (j not from any X_{H_r}); membership in Σ also depends on the explicit part of Σ^(3), N_l, W_l, unchecked. |
| 2  | major              | note 179-180                               | Certificates cited as notes/C1392/bundle/ "of the author's repository" (unreachable); replay.sh reads monorepo papers/sym5-griffiths-exceptional/verification/level3. |
| 3  | major              | note 62, 84-85, abstract                   | X_{S_3} and "letter" not defined in the cited paper (only jline-full.g; Lemma 6.3 "four letters" nearest). "Explicit models" claimed for both genus-3 curves; X_{S_3} model (quartic F_w) only in lettersearch.gp, checked numerically at one w. |
| 4  | major (process)    | disclosure                                 | Attests cited sources checked; Elkies not read first-hand (not cached), RSZB only partly. Gap for Tavis; disclosure text itself verbatim.                     |
| 5  | minor, must fix    | note 146; card 89, 103                     | Elkies item (11) is in RSZB §4 (Bookkeeping), not §1.1 / §1.                                                                                                  |
| 6  | minor              | bibliography                               | [Exc] lacks DOI 10.5281/zenodo.24942644; RSZB lacks arXiv version or journal reference.                                                                       |
| 7  | minor              | Corollary                                  | No proof line (non-CM and non-branch reduction).                                                                                                               |
| 8  | minor              | abstract 27                                | "maximal subgroup H of Γ that avoids" misreads: H_r maximal among avoiders with two side conditions; only H_1 maximal in Γ.                                   |
| 9  | minor              | table caption                              | Rows 5, 6 "finite" come from the data file's rank 0 and Faltings, not RSZB text.                                                                               |
| 10 | minor              | 117-120                                    | Transpose invariance asserted without the one-line adjugate identity.                                                                                         |
| 11 | minor              | rszb-data/                                 | No provenance file with fetch URL and commit.                                                                                                                  |

## Sources
Checked: card result, note, all bundle scripts/outputs, full replay, quoted
hashes vs manifests; RSZB cached text (Thm 1.1.6, Cor 1.3.1, §4 item (11),
Table 5, §8.1, §8.3); pinned data rows for the six labels and gl2data.m
semantics; mirror levelthree.tex, criterion.tex (Lemmas 6.2, 6.3),
cofinite.tex, Thm 1.1, open problem 2, PDF numbering, jline-full.g header,
sheets.txt; own PARI checks (F4 and P_j factorizations, 9.81.1.1 3-adic
obstruction). Not checked: Elkies arXiv:math/0612734 (not cached); RSZB
Magma files and rest of paper; pinned commit vs upstream; style-guide
compliance; independent re-derivation of the Frobenius-at-47 test.
