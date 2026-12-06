# C1375 drafting report (Claude sub-agent, 2026-12-06)

Recorded by the supervisor from the sub-agent's final report (it could not
write this file). Paper: papers/sym5-griffiths-density/, "Infinite-Dimensional
Symmetric-Fifth Griffiths Groups for Almost All Elliptic Curves", 20 pp.
Commits 1c28e39c5 (paper, verification, Ergodis census), 5c59fd65e (citation fix).

## Theorems (conditional only on the displayed certificate eq:C23)
- thm:density-one: Sym^5 summand infinite-dimensional (Qbar and C) for a
  density-one set of E/Q (naive height, minimal short models) and of
  j-invariants by height.
- thm:explicit: every non-CM E with j 23-integral and j mod 23 in {12,15,21}
  (non-CM automatic over Q); good reduction case a_23 = ±3, density
  66·23^8/(23^10-1) ≈ 0.12476; 1/8 by j-height.
- thm:family: t ≡ 9, 1, 13 mod v, R_t non-CM: direct sum of absolutely
  irreducible induced pieces of dimension 3^n for G_B, B = K_{c-1}, c from Serre
  (non-effective); no G_Q structure, no trivial summand.
- Core: def:certificate + thm:certificate (certificate at p: good residue,
  nonzero local class, trace divisible by 3 and nonzero, sibling sign at the
  predecessor); prop:certificate-23; prop:chebotarev (positive density of p with
  (p, w mod p) a certificate); thm:per-prime.

## Imports
Selmer companion v0.6.0 (0fb7435d): Lemma 3.7, Prop 3.9 (computer-assisted),
Thm 3.2(1) + §3.2 Step 7, §2 geometry, Prop 4.1(1), proof of Prop 5.3. Tower
paper (DOI version, 77a05961): Prop 3.7, Lemma 3.4 (return lemma redone at
general p). Serre 1972 Intro (1) (page image); Serre 1981 Publ. IHÉS 54 §2.1
Thm 1 (Chebotarev; cached); Silverman Advanced Topics (13 rational CM j;
secondary only).

## Red-team repairs
A: lem:torsion, lem:integral-amplification (n >= 2). B: lem:regular,
lem:separation, thm:certificate. C/H: proof of thm:explicit (named residues,
wrong roots unused, non-CM automatic). J: lem:sieve with minimality. O:
lem:frobenius-criterion, lem:spread, prop:chebotarev, Limits section. Audit: no
novelty sentence in manuscript; S–S only via Rem. 13.6 and the sentence before
Thm 13.2; Brumer and RSZB not cited; N1–N4 only in claim-ledger.md.

## Departures after own check
- Sibling-character field may ramify at 23: single Frobenius lift φ, character
  unramified only at the needed prime of F over 23 (does not use "M unramified
  at 23").
- Sibling comparison via E_w/D' (no model at predecessor u needed; u may reduce
  to 5 mod p).
- Periodicity of the residue cycle proved (residue map injective).
- j = 0, 1728 excluded at p ≡ 11 mod 12 by a point count.
- κ model identities rechecked in the package.

## Declined
Uniform level 27 via RSZB and [F_n:Q] <= 72·3^n; G_Q structure / trivial
summand for general E; effectivity of c, S, prime density; conductor ordering;
other symmetric powers; the 653 contrast residues (unreplayed; stated
qualitatively); claim K.

## Computations
verification/replay.sh: density23.py (census 506, 33/33, j in {12,15,21};
chain and siblings 567/493/493; Hensel derivatives 18, 7, 2; marking scalars;
CM residues; identities; density fraction) and independent.py (second route,
F_23[r]/(r^2-5)). Ergodis census in notes/C1375/ergodis-census/ (native census,
Ergodis commit 17785ddd); roots and identities in Python (no Ergodis
root-finding / F_{p^2}); Evolve not applicable.

## Gates
make and release-check exit 0 (25 statements, 15 imports, 2 evidence entries;
PDF byte-identical). Slot reserved for the independent Λ_23 bundle.

## Open
Second certificate with local class independent of 23; effective constants;
other odd symmetric powers.
