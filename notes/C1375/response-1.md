# C1375 response to cold referee read 1 (sym5-griffiths-density)

2026-12-06. Answers `notes/C1375/coldread-1.md`, with the binding items of
`appendix-certificate-report.md` ("left for the response round"),
`redteam-astra-what-forces.md` (Placement), `redteam-detector-proof.md`,
`redteam-detector-calibration.md`, `redteam-appendix-certificate.md` (supervisor relay: appendix
cleared for edits) and `notes/C1376/report.md`. Literature additions:
`notes/C1375/literature-additions-1.md` (sub-agent, read depths recorded per conventions).

## Summary of the revision

1. The certificate at 23 is now proved in the paper (Appendix B, computer-assisted through
   `prop:cert-computation`). "Assume the certificate at 23" is gone from the abstract, introduction,
   Theorems 1.1–1.3, `prop:certificate-23`, `prop:chebotarev`, `thm:per-prime`. §2.3 states `eq:C23`
   as the statement proved by `thm:cert23` and `cor:loc23`; `eq:loc23` is cited from `cor:loc23`;
   the detector Λ_p, `eq:detector` and the Thm 3.2(1)/Step 7 derivation are removed. The value
   (0,6) appears only in `rem:cert-normalization` and as a corroboration (Appendix A, README).
2. New `prop:sibling-sign` (§3.3): the referee's closed form, **proved**, in the form
   a_{p²}(R_s) = (5J(J−J₁(5))/p)·(δ(x₁)δ(x₂)/p)·(a²−2p), with (δ(x₁)δ(x₂)/p) = sgn(a(R_{x1})a(R_{x2}))
   when a ≠ 0. Used to make M′ explicit and to replace the ψ′ argument in `prop:chebotarev`.
3. New `prop:653` (§7): condition (5) fails at 653 for the residues 468 (of w) and 642 (of −11).
4. New bundle `verification/arithmetic/sibling.py` → `sibling.json` (in `replay.sh`, SHA256SUMS,
   evidence entry `sibling`).
5. Condition (1) of a certificate is now p ≡ 2 mod 3; the j = 1728 exclusion is condition (T)
   (automatic for a odd or p ≡ 3 mod 4), so 653 is admitted.
6. Notation table (Table 2, §2), renames, §3.4 as Setup 3.9; related work rewritten; trust
   boundary paragraph and dependency table rewritten; no `notes/` references remain in the paper,
   READMEs, ledger or the paper's literature record.

Title (Tavis's call, not changed): proposed **"Infinite-Dimensional Symmetric-Fifth Griffiths Groups
for Almost All Elliptic Curves over Q"** (title case; "over Q" makes the arithmetic scope explicit,
as the referee asks). The current title is kept until you decide.

## Major comments

**M1 (dependence on the unrefereed companion).** Resolved as far as this paper can: Appendix B
proves the certificate at 23 without the companion's Theorem 3.2, Lemma 3.3, Lemma 3.7 or
Proposition 3.9 (red team: logically independent). What remains imported from sym5-fano-selmer is
the construction of §2 only — the pencil, (2.1), Lemmas 2.1–2.2, Definitions 2.3, 2.5, 2.7, 2.10,
Propositions 2.4, 2.6, 2.11 — plus the arguments of its Propositions 4.1(1) and 5.3, which are
reproduced. From the tower paper: Lemma 3.4 (coordinate, now including "(E_t, ker φ̂_t) has
coordinate t with quotient R_t"), Proposition 3.7, Lemma 3.8, and Lemma 3.2 (residual image) in a
remark. The direct evaluation the referee asks for is exactly the appendix's functional Θ. The
paper still depends on §2 of the companion being correct; that is stated in the trust-boundary
paragraph and Table 1.

**M2 (sibling sign closed form).** Verified first, then proved.
- Verification (`sibling.py`, plain Python; Ergodis was considered first: as recorded for the
  detector bundle it has no extension fields above order 256 and no elliptic-curve group law, and
  this check needs F_{p²} up to p = 653, so plain standard-library Python): for every prime
  11 ≤ p ≤ 199 and every J ∉ {0, 1728, J₁(5)} with exactly two F_p-roots of Q_J, direct point counts
  of R_s over F_{p²}: 1019 cases at 42 primes, all agree with the closed form and with the sign
  identity. Domain and stop condition stated in `verification/README.md`. Replay:
  `bash verification/replay.sh` (≈14 s). `sibling.py` SHA-256
  `7a5a1e74b32cf5b9646c3319166fb9fb58819abb9c4ab8e90c23bbda0efa1f21` (11638 bytes), `sibling.json`
  `c009c1581fdb761001c2fdae4850cc16ea7f9bb780eb32f136f8f1e4cc1294da` (8011 bytes). Independent
  cross-checks: the counts at 23 (567, 493, 493) agree with `density23.py` and `independent.py`;
  the counts at 653 agree with the referee's scratch value 427707.
- Proof (`prop:sibling-sign`): lift the curve to Z_p; for each root ỹ of Q_J, Lemma `lem:moduli`
  identifies (𝒞̃, C_ỹ) and (E_ỹ, ker φ̂_ỹ) (tower Lemma 3.4), so R_ỹ ≅ 𝒞̃/C_ỹ twisted by the
  quadratic character of √(δ_𝒞 δ(ỹ)), δ(x) = −2(x−5)(x²−486x−19683)/(x+243) = B/A of E_x. Traces
  follow by Néron–Ogg–Shafarevich; the norm over the four roots is
  2⁴Q_J(5)Q_J(r)Q_J(r′)/Q_J(−243) = 2⁴3¹²5³(J−1728)²(J−J₁(5))/J by the identities (checked in
  `sibling.py`). This is the referee's sketch made rigorous; the referee's formula is correct.
- Uses: Definition 4.1(5) is restated as ς = −1; `prop:certificate-23` computes ς at 23
  (Legendre 1, traces 3 and −3); the "computed coincidence / no structural reason" narrative in the
  introduction and §7 is replaced; `prop:chebotarev` now uses
  M′ = Q(√(5J(J−J₁(5)))) · normal closure of Q(y₀, √(δ(w)δ(y₀))), J = j(E_w), and M is unramified
  at 23, so φ is Frob₂₃ (also settles minor 12). The cubic Q_J/(X−w) is irreducible (no root mod 19,
  checked). The factor J − J₁(5) is explained by the factor t − 5 of the models; the S–S analogue
  (Lemmas 13.4–13.5) is cited.

**M3 (653).** `prop:653`, proved by `sibling.py`: 653 ≡ 2 mod 3, a = 3 (odd, so (T) holds),
w ≡ 468, −11 ≡ 642, both cycles of period 20 (predecessors 204, 590), sibling count 427707 =
p²+1−(a²−2p) for both, so (5) fails; ς = 1 in both, consistent with the closed form (factors 1,1 and
−1,−1). h(−2603) = 20 = period. Open Problem 1 now asks for a prime outside {23, 97, 653}. All the
referee's figures confirmed.

**M4 (positioning).**
- Very general complex curves: one sentence after Theorem 1.3 says the content is arithmetic and a
  transcendental-j statement would follow by specialization; no Fulton citation, because Fulton
  §20.3 was not reached (SpringerLink blocked), so no pinpoint could be verified.
- Shnidman–Sweeting curves: the related work now states that Griff³(E⁵) is already
  infinite-dimensional for their curves via Z ↦ Z × E × {O} (with the retraction), killed by Π, and
  that their curves have full rational 2-torsion, O(X^{1/2}) up to height X (proof in one line in the
  text).
- Added, each with recorded depth: Clemens (partial), Voisin (review only), Ceresa (review only +
  secondary via BDP), Gross–Schoen (partial), BDP 2017 (partial; non-torsion of individual classes,
  not infinite dimension), Gao–Zhang, Hain, Kerr–Tayou (partial, arXiv versions), the second
  Shnidman–Sweeting paper (full text; Corollary C), Buhler–Schoen–Top Theorem 4.8 (now partial).
- **Declined: "Schoen E³".** The reviewer attribution (transcendental j, Griff²(E³_C) not finitely
  generated) to Schoen 2002 could not be verified (AMS 403) and conflicts with Totaro's description
  (Fermat cube, a CM curve); no E³ statement is attributed to Schoen. Recorded in the ledger's
  "not to be written" list.
- ELS: pinpointed (Props 2.7, 3.3; Thm 3.7). The old sentence was inaccurate: ELS use Chebotarev to
  show certificates exist for non-torsion classes with large image, not to find primes that prove
  non-torsion; reworded.
- Secondary-only pinpoints checked: Jannsen (3.23) is only the continuous cycle class — now cited
  with Remark (6.15)(c) for the Abel–Jacobi map; Altman–Kleiman now "(3.3), (4.2)" (projectivity is
  (3.3)); BLR §1.2 Prop 8 confirmed against the page image; SGA 4½ Cycle §2 has no numbered
  proper-pushforward statement in §2.3, so Lemma 2.1's proof now factors through the graph:
  Jannsen (3.25)(b) for the closed immersion, SGA 4½ Cycle Définition 2.3.2 (trace
  characterization) with the projection formula for the projection.

**M5.** Abstract ends: "This step is not effective: no certificate at a second prime is exhibited,
and neither the excluded set of primes nor the Chebotarev density is computed." Also §7 and the
README lede paragraph.

**M6.** Status register: "We prove" in the abstract is now accurate (certificate proved,
computer-assisted, stated as such). Notation: Table 2 (principal notation); renames: field B → K⁺,
period k → ν, scalar m → μ, sieve modulus m → n_𝒬, class c → b (Q_b), field M of §3 → L₀,
F_m → K̃_m, matrix u → γ, index a → i, set D → 𝒯_p, D′ removed, κ (density) → d_𝒫, κ_p → c_p,
τ̄ → t̄, a_s removed (θ = 6/(s−1)), Weierstrass (A,B) → (a₄,a₆), Lemma 2.4's γ → Y, Prop 2.6's
a_i → α_i, κ_w's scale inlined, the half trace ν_* → tr_*, Lemma 3.2's generic prime p → 3. The
cycle B and the appendix's k = F₂₃ are kept (noted under Table 2). §3.4 is Setup 3.9. `notes/`
references removed from the paper, README, verification README (Ergodis replay dropped), ledger and
the paper's literature record (now self-contained, with the verdict table and coverage).

## Minor comments

1. `lem:local-h1`: now proves H¹(L,V) = 0 (inflation–restriction; tame pro-7 inertia Z₇(1); no
   eigenvalue 1 or q), so the isomorphism claim stands.
2. Theorem 4.2 "likewise for its class": replaced by Lemma 2.1 applied to ψ∘[ε(g)], with
   Sym⁵(−1) = −1.
3. `lem:base-change`: Fulton not reached (see M4); the proof is a self-contained spreading-out
   argument and now also says that base change preserves homological triviality. No citation added.
4. Done after checking: p ≡ 3 mod 4 was used only to exclude j = 1728 in `lem:local-tower`. New
   condition (T): 3 | a, a ≠ 0, no curve over F_p with trace a has j = 1728 (automatic for a odd —
   y² = x³+bx has a point of order two — or p ≡ 3 mod 4); symmetric under a ↦ −a. In
   `prop:chebotarev`, Q(i) is replaced by Q(E₀[2]) (Frob₂₃ fixes no 2-torsion point, 21 odd), giving a
   odd. 653 is admitted (and then fails (5)).
5. n ≥ 1 in `lem:regular`; Setup 3.9(1) states that G_{K_m} = Stab uses J₃(t_j) ≠ 0, 1728.
6. `lem:separation` says only a² enters.
7. Reworded after Definition 4.1.
8. Theorem 1.2 and abstract: "whatever its reduction at 23"; curves with additive, potentially good
   reduction are included (δ₂₃ remains the good-reduction density; the full density is not claimed).
9. Theorem 4.2(2) now asserts AJ injective on the direct sum, with the multiplicity-free argument in
   the proof.
10. Period renamed ν.
11. `lem:sieve`: implied constants depend on 𝒬 and the S_q; number of cosets bounded in 𝒬.
12. Settled by M2: M is unramified at 23, φ is Frob₂₃, Chebotarev on its class.
13. `lem:spread`: both markings reduce at the same degree-one prime; "w admissible" stated and used.
14. "in k̄" added; Φ_s leading coefficient checked by `detector-23/identities.py` (I2), cited.
15. Moot: the detector factorization is no longer used.
16. Added after `prop:certificate-23`: returns to 13 satisfy (5) (siblings 9±6i, 493) but R₁₃ has
   trace −3, eigenvalues −2^{i+1} ≠ 1 mod 7, so H¹(Q₂₃, T_{R₁₃}) = 0. Referee is right.
17. LMFDB labels: 176c2 = 176.a1, 176c1 = 176.a2 (LMFDB pages consulted); the class has two curves.
18. Appendix A rewritten: three arithmetic programs plus detector-23; Ergodis replay dropped.
19. ShnidmanSweetingFamilies now cited (Corollary C). RuddSelmer pin v0.6.0 (0fb7435) vs mirror
   HEAD 3dbbb37: the diff is README/export-manifest only, so the pinned numbering is current; kept.
20. "For every finite 𝒬 ⊂ 𝒫".
21. `rem:crater`: crater of a 3-volcano, cycle length = order of a prime above 3 in the class group
   [Sutherland, Thm 7(iii)–(iv), Rem 8, due to Kohel]; h(−83) = 3 at 23, h(−2603) = 20 at 653
   (computed). Fouquet–Morain metadata only, not cited.

## Astra-derived remarks (Placement, binding)

- `rem:local-group` (after `eq:loc23`): H¹(F₂₃, T/7) is a plane (eigenvalues 2,4,1,2,4,1); Θ and
  Λ₂₃ each read one coordinate [Selmer Rem 3.6]; Λ₂₃(cl A) = O [Prop 3.9] does not show
  loc₂₃(cl A mod 7) = 0. **Not stated:** that A's local class at 23 is nonzero — the only support is
  the red team's uncommitted scratch computation and no companion statement, so the remark stops at
  "does not show vanishing".
- `rem:cross-check`: second route via [Selmer Cor 5.2, Prop 4.9, Prop 3.9 (Λ₆₅₃(cl B) ≠ O), Thm
  4.22], sharing the detector theorem at 653 and adding the upper bound; the injectivity of
  localization at 23 on the unit plane is not in the companion and is explicitly "not certified
  here".
- `rem:equidistribution` (§6): Gal(Q_b/Q(E₀[7])) ≅ 𝒜 of order 7⁶ (residual image GL₂(F₇) [tower Lemma
  3.2]; Sah-type vanishing proved in two lines via −I); relative density 7^{−d(g)} of loc_p b = 0;
  d = 2 at Frob₂₃. Uses only B, so no independence of A, B is needed.
- No 59 certificate; no holdout or quadratic-character remark (as bound).
- C1376: F1 and F3 not used. F1 (Z₋ₛ = Z_s) is a sketch and the appendix already notes the
  marking swap; F3 is of the holdout type the Placement section excludes.

## Appendix repairs (supervisor relay, `redteam-appendix-certificate.md`)

Θ reads one of the two coordinates (type x̄²ȳ³; the x̄⁵ coordinate unseen); F*x = x now via
O*F*x = O*x = 0 (and F*y = 2y by H¹(k,F₇(1)) = 0); c_s ∈ {±1,±2,±4,±8,±16}, product ±16, "only
7 ∤ c_s is used", γ_s² ∈ {1,2,4} glossed as "γ_s is a unit"; "twisted cubic" → twisted form of the
cubic threefold; Collino flagged as essential where H¹ mod 7 is used; Beauville used only for the
rational isomorphism ∧²H¹ ≅ H², the mod-7 isomorphism now from the rank 45 of I₀ (Prop
cert-computation(2)), index two demoted to `rem:cert-index`; Altman–Kleiman locator (3.3) added. No
new standard reference for transversal pullback was added (none verified beyond SGA 4½ 2.3.8(ii),
now image-checked by the literature sub-agent).

## Trust boundary as stated in the paper

Proved here: §§3–6 and Appendix B. Computer-checked: `prop:cert-computation` (detector-23:
`smoothness.py`, `run.py`, `certificate.py`, `identities.py`; one code base), census and identities
(`density23.py`, second route `independent.py`), sibling checks and 653 (`sibling.py`). Imported:
Selmer §2 construction and the arguments of its Props 4.1(1), 5.3; tower Lemma 3.4, Prop 3.7,
Lemma 3.8. Classical: Altman–Kleiman, Clemens–Griffiths, Collino (secondary only, through
Beauville), Beauville, BLR, SGA 4½, Jannsen, Serre open image, Serre Chebotarev, Silverman (secondary
only), Néron–Ogg–Shafarevich; Bertini and the lines on a smooth cubic surface by name. The value
(0,6) is a corroboration.

## Gates

- `make -C papers/sym5-griffiths-density`: exit 0, no warnings or overfull boxes; 33 pages.
- `make release-check`: exit 0; 36 statements, 18 imports, 5 evidence entries; PDF byte-identical.
- `make detector-check`: exit 0 in 6 min 29 s; Λ₂₃(cl B) = (0,6), all controls, N₃ = N₋₃ = 5.

## Surfaces updated

Manuscript (all `.tex`), `README.md` (lede unchanged; body and verification table), verification
`README.md`, `claim-map.json`, `evidence.json` (`sibling` added, `detector23` now corroboration),
`imported-sources.json` (`cert23` removed; `cycleclass` → Jannsen; pinpoints), `claim-ledger.md`
(rows C1–C9, N2/N3 text, evidence pointer), the paper's `literature-audit.md` (rewritten,
self-contained, 35 external works: 1 full text, 25 partial, 4 review only, 4 secondary only,
1 metadata only), `notes/C1375/literature-audit.md` (addendum), `refs.bib` (nine entries).
