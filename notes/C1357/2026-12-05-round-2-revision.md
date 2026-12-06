# C1357 round 2: outside-reading revision (family paper)

**Lane**: `cubic-threefolds`

Revision of `papers/sym5-fano-family` answering a second outside reading. The AI-assistance
disclosure (task 6) was added separately by the supervisor (commit 5381b450c) and left untouched.

## Outcomes

1. Good reduction at seven (intro sentence). Proved; `lem:local` now states good reduction for
   every rational u (D, N, P are units at 7 because 5, 3, 6 are non-squares mod 7; with 7 | b they
   reduce to a^2, 5a^2, a^2). Checked against (U1): D, N, P never vanish over Q.
2. Nizioł re-verified (Theorem 3.2, hypotheses as stated; read depth in
   `notes/C1357/literature-audit.md`). Backup: Nekovář, Banff 1998 (CRM Proc. 24, 2000), Theorem 3.1(i),
   statement read in the author's PostScript; same conclusion for potentially good reduction;
   survey, proof elsewhere. Nekovář–Nizioł Theorem 5.9 (H^1_st) consulted and not cited.
3. Related work: Buhler–Schoen–Top (Example 6.8: Griff^2 rank two on an infinite congruence disk
   family; Remark 6.9: second cycle via an Atkin–Lehner isogeny), Shnidman–Sweeting (Theorem B,
   Corollary C: density one, rank >= 1, Sym^3), Collino–Naranjo–Pirola (Theorem 1.1, general
   cubic). Ledger row N1 added first, quoted verbatim in the manuscript ("to our knowledge";
   MathSciNet NOT COVERED). Search record in `notes/C1357/literature-audit.md` (the exporter treats audit files as internal, so it lives with the card).
4. Fricke structure: `prop:fricke-exchange` (proved): psi_u = phi_w tau_c^{-1}: E_u -> E_{27/u},
   degree 3 over Q; psi_* B_u = A_{27/u}, psi_* A_u = [3]_* B_{27/u}; A_{-u} = A_u, B_{-u} = -B_u.
   Key step: psi phi_z tau_{c'}^{-1} multiplies dx/y by 1/(cc') = 3, so equals [3] (End = Z
   generically). PARI sanity check of the twist identities (cc' = 1/3, E_u = R_w scaled by c,
   E_{27/u} = R_z scaled by c') at u = 7, 3/2, 9/5: all true (scratch only; the proof is
   conceptual). `prop:fricke-orbit` (proved): independence (Selmer and Griffiths) transfers along
   u -> -u, 27/u. `rem:fricke-operator` (proved): the induced operator F has F^2 = 3^5, no
   eigenvector over Q_7 (3 non-square mod 7), so A ± B are not eigen-combinations; A, B is the
   eigenbasis of the sign symmetry. Bearing on the companion paper's Problem 8.2: the sign in
   Λ_653(B) = -Λ_653(A) is a labelling choice (it flips at u = -7); the relation is equivalent to
   Λ_653(A_{27/7}) = ±3^5 Λ_653(B_{27/7}) on the partner fibre; the unsigned relation stays open.
5. Root numbers section (`prop:root-number`, `prop:third-fibre`): formula with split status
   (p >= 5, p != 11 proved from Rohrlich Prop. 2(v), 3(iii) and Martin–Watkins §4.3; 2, 3, 11
   numerical; signs imported from PARI); predictions conditional (BK, parity); u = 9/5 Selmer
   independence computer-assisted, analytic data numerical. Bundles imported card-free:
   `verification/root-numbers` (schema string renamed, data unchanged; release check replays
   identities and heights <= 100) and `verification/fibre-9-5` (graphs, invariants, lvalue).
6. Skipped (supervisor).

## Gates

`make manuscript` and `make release-check` pass. Export audit after commit: see the commit log
of this card.

## Mystery ledger (ej + tt)

| item | status | gap / owner |
|------|--------|-------------|
| Unsigned relation Λ_653(A) = ±Λ_653(B) at u = 7 | open | neither symmetry explains it; a computation on the partner fibre 27/7 would test the transported form |
| Factors at 2, 3, 11 of the root-number formula | numerical | Tate's algorithm at 2, 3 with wild Sym^5 tables; 11 is tame and needs only the reduction types |
| BST's classes in Selmer groups | not examined | BST state Griffiths rank; whether their classes lie in H^1_f was not read |
