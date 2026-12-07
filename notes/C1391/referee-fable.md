# C1391 preliminary note: Fable referee/red team (2026-12-07)

Recorded by the supervisor (condensed; all verdicts and defects kept).
Target: notes/C1391/prelim/explicit_coefficient_prime.tex, notes/C1391/bundle/.

**Recommendation: stampable after minor fixes. No blocking defect.**

Correctness: (1) every Appendix C use of the coefficient prime checked at
(37,31), (37,43): units, H^1(k,F_l(1)) = 0 and distinct eigenvalues (p != 1
mod l), chi and x existence (l | #R; l | N only makes the local group
nonzero), F_l[A_5] semisimple, torsion-freeness, rank of I_0 and D in span.
Local group a line (37 has order 6 mod 31 and 43). Lemma C.11 bypass sound
(Lemma B.5: gamma^2 in {4^k}, all 25 combinations nonzero). Swap sign only a
check. Recomputed #R_3(F_37) = 31, #R_30(F_37) = 43, j = 2160, values 11 mod
31, 26 mod 43; Lefschetz h = 1 at w = 3 (715) by hand. (2) Diff vs upstream:
a5.py, gf.py identical; geometry.py, detector_la.py differ only in P/ELL,
import os, a docstring; cert.py is a rewrite (merges certificate.py, run.py,
smoothness.py; new T rule; adds Lefschetz/smoothness; drops the
results.json assertion), no behavioural change found; cert-23-7-9.json equals
upstream; SHA256SUMS verify. (3) Global step correct: Thm 4.6, 4.10 give
b_l != 0; Prop 5.4(3) + Thm 5.5 give l not in P_eta; Thm 10.1 needs only
l = 3 mod 4, l >= 23, l not in P_eta. (4) Trust gap closed by the referee:
upstream fixed-lines-23/enumerate.py patched for (p, chi) reproduces all
rows, counts (644, 2600) and triangle routes at both markings of both
residues (scratch driver, ~1 min/residue; NOT in the bundle).

Major: M1 Section 3 (256-275) does not say the Prop 3(3) rows come from one
implementation; add the second enumeration to the bundle. M2 solvability of
the 300 equations is vacuous at 37 (rank m = 3): N = 29r2+22r3+9r4+25r5 mod
31 and 12r2+40r3+3r4+21r5 mod 43; at 31, N = 25 r5 (nonvanishing rests on
the h3 entry 27); at 43, N = 0 iff r5 = 22; add the analogue of the density
paper's "N_s = 1 + 3r5" paragraph.

Minor: [Exc, Section 2.1] -> 3.1 and Lemma 2.1 -> 3.1 (lines 52, 238);
i = 2 coordinate type is x^2y^3 (122-123); "nothing beyond three conditions"
contradicts Prop 2's hypotheses (96-98); say (37,3) is not a 31-certificate
(37 = 1 mod 3) and none is needed; l used for prime and linear form
(177-178, 207); Remark 10.2 does not state Σ_31 ∩ Σ_43 (follows by applying
Thm 10.1 twice, Griffiths conclusion only); Prop 3(4) omits conjugation
extension of sigma; Remark 5 shorter argument (N_s = N_{-s} != 0, -1
nonsquare mod 31, 43); cert.py exit omits theta.all_nonzero;
upstream-detector-23.sha256 mixes base dirs and replay.sh never checks it;
smoothness at 37 SymPy only (no Singular cross-check; unstated); l = 23
conjugate-marking claim has no bundle evidence; give T in Table 1 ((0,11) on
y^2 = x^3+22x+10; (0,13) on y^2 = x^3+18x+21); no replay command printed and
bundle path internal. Mystery: exact cancellation at 31; zero h5 row at
(43, s = 17). Disclosure verbatim; digests match.
