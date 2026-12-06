# C1357 referee revision (family paper)

**Lane**: `cubic-threefolds`

Revision of `papers/sym5-fano-family` answering a detailed referee read. No
novelty or priority claims were added.

## Points and resolution

1. Persistence on the disks at 23 and 97 (load-bearing). New
   `lem:persistence`. Route taken: the equivalent route through the imported
   evaluation formula, not a relative cycle over a two-dimensional base.
   Theorem 3.2(3) of the companion paper computes the graph value from the
   reduced marked cubic, the reduced root curve, p mod 7 and a generator. For
   u in the disk, z, w, c are p-adic units with the residues at u = 7, the
   markings lie in Z_p by Hensel (simple roots ±9, ±38), so the reduced data are
   identical. Trace and transport use specialization commuting with proper
   pushforward (Stacks Tag 0H4M, statement fetched and checked 2026-12-05) and
   Theorem 3.2(1),(2). Fulton, Intersection Theory §20.3 was not cited: its text
   was not available to verify (web search reached only secondary citations of
   Corollary 20.3 and Example 20.3.2).
2. H^1(Q_p, V) = 0 for p ≠ 7. New `lem:away`, proved for every elliptic curve
   over Q. Referee sketch checked: in the split multiplicative case over L with
   residue field of q elements, inertia invariants of Sym^5 V_7(E)(-2) are the
   line Q_7(1)^{⊗5}(-2) = Q_7(3), with arithmetic Frobenius q^3 ≠ 1 (q = p when
   the reduction is already split multiplicative over Q_p). Good case: weight
   q^{1/2}. Duality V'^∨(1) ≅ V' and the zero Euler characteristic finish.
3. Nizioł hypotheses stated where used (before `lem:local`). Read depth: cache
   key `web:niziol-imagereg`, SHA-256
   `f1a8c7e8585c36e071cb6bd349598a7a0ed7b6c58ae90428d20dbcbeb5ede846`; read §1,
   the opening of §2.1, Corollary 3.1, Theorems 3.1 and 3.2 (statements), and
   searched the full text for restrictions on dimension, twist or p (none in
   statements or standing assumptions). The proof's dependence on her earlier
   paper [14] was not audited. Hypotheses: complete DVR, char-0 fraction field,
   perfect residue field of char p; X smooth projective over it; any i. Applied
   with Z_7, the fifth power of the smooth Weierstrass model (projective via
   P^2), i = 3.
4. U defined by (U1)–(U4) with an openness proof; membership of 7 and 3/2
   argued.
5. `rem:fricke`: z is the eta-quotient Hauptmodul of Γ_0(3) value; j(E_u) =
   j(τ), j(R_z) = j(3τ); Fricke t ↦ 729/t from the η transformation; the
   parameter line is the double cover branched over the Fricke pair z = 5,
   729/5, on which δ(z) = (3u/z)^2. Checked by
   `verification/fricke-hauptmodul.py` (exact q-expansions to q^35 with the cusp
   pole-order bound that makes q^3 resp. q^1 decisive; Ergodis has no
   power-series layer, so standard-library Python).
6. Generic-fibre Griffiths independence promoted to `thm:generic-griffiths`,
   stated in the introduction (label renamed from `prop:generic-griffiths`; no
   external references to the old label existed).
7. `thm:graph` states the companion's Definition 3.1 and Theorem 3.2(1)–(3)
   precisely, including the fixed-line formula with equation references.

## Other citations added

- Silverman, Arithmetic of Elliptic Curves (1986), Proposition VII.5.4
  (semistable reduction). Read depth: number confirmed only through secondary
  citations; original not consulted.
- Silverman, Advanced Topics, Chapter V (Tate curve), chapter-level citation.
- Paper-internal fix: the Néron extension is cited to the companion's proof of
  Theorem 3.2, Step 1 (was "proof of Lemma 3.3", which is the calibration
  lemma), and membership of 7 to Lemma 3.7 only.

## Replay

From `papers/sym5-fano-family`:
`python3 -I verification/fricke-hauptmodul.py | cmp - verification/fricke-hauptmodul.txt`
(also run by `make release-check`). Hashes in `verification/SHA256SUMS`.
