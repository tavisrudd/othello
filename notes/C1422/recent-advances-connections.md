# C1422: connections between the A₅ pencil and the 2025–2026 advances

Date: 2026-12-09. Lane `clebsch`. Input: notes/recent-advances-in-math.org (sub-agent briefing from
web sources; item numbers below refer to it). Statuses are the briefing's. RH/GRH (Dirichlet) is
machine-checked, but there is no paper and it has not been refereed. The abc-family items (1.4) are
Lean statements without proofs, and most OpenAI arithmetic items (2.6) are unrefereed claims.

**Verdict: no direct connection.** None of the new results is about cubic threefolds, intermediate
Jacobians or X₀(3) points of this kind, and the briefing found no 2026 work on cubic threefolds. The
links below are framings or possible future tools, ranked by expected value.

## 1. Zilber–Pink / André–Oort framing (best; conceptual, for the paper's introduction)

- The closure of the pencil's intermediate Jacobians in 𝒜₅ is a one-dimensional special subvariety
  (Hartlieb Prop. 5.7, in print). Gate 4 identifies it explicitly with X₀(3). The locus of
  intermediate Jacobians of cubic threefolds has dimension 10 in the 15-dimensional 𝒜₅. A special
  curve lying inside it is therefore an **atypical** intersection.
- Zilber–Pink for this locus predicts finitely many maximal atypical special subvarieties. This is
  the cubic-threefold analogue of Coleman–Oort, and Hartlieb's programme classifies such subvarieties.
- Alpöge's claimed effective Zilber–Pink for mixed Shimura varieties (1.4) and OpenAI's abelian
  Zilber–Pink (2.6, item 016) are claims. If proved, they would make that classification provably
  complete and effective, with the A₅ pencil as one entry.
- Theorem P adds a mixed-Shimura layer. The A₅-fixed points of the J-torsor are torsion translates,
  so the presentation curve (the ρ-line) is a torsion multisection of the universal J^{(2)} over
  this special curve. That makes it a special curve in the mixed Shimura sense.
- It also gives a clean consequence already in hand: every CM point of X₀(3) gives a member whose
  intermediate Jacobian is isogenous to E_CM⁵. So infinitely many cubic threefolds over Q̄ have CM
  intermediate Jacobians: the −3, −11, −12, −8 and −27 members of gate 4, and infinitely many more
  of higher class number. This is standard once the curve is special, but it is a good sentence for
  the paper.
- Action: cite in the introduction as context only. Do not use the unverified claims as inputs.

## 2. Effective Faltings and rational lines (future tool; claim only)

- The rational lines of X_h are rational points of the Fano surface S_h, a surface of general type
  inside J(X_h) ~ R_z⁵. Faltings (proved) gives finiteness modulo elliptic curves contained in S_h.
- Alpöge's claimed effective Faltings (1.4) would make the ℚ-lines of each member computable. That
  would complement `sym5-fano-selmer`, which counts lines fixed by twisted Frobenius over finite
  fields.
- Action: none until proofs appear.

## 3. RH/GRH and ERH versus our certificates (checked; no change)

- `sym5-fano-selmer` and `sym5-griffiths-level3` state that they assume no Riemann hypothesis. Their
  class-group steps use certified `bnfcertify` (sym5-fano-selmer §4, §7).
- The proved RH/GRH covers Dirichlet L-functions only (1.3). The class-group certification would need
  ERH for Dedekind zeta functions, which is only claimed (1.4). So nothing becomes simpler today.
- PARI's `ellrank` upper bounds in notes/C1422/selmer-test.md use class groups conditional on GRH.
  That test does not rely on the upper bounds.

## 4. BSD and Goldfeld claims (OpenAI 2.6, items 002 and 006)

- `sym5-fano-heights` already obtains the p-part of BSD for its rank-one curve from Miller's theorem
  (arithmetic.tex). The claimed full BSD for Selmer corank ≤ 1 would subsume that, but changes no
  statement.
- The pencil's motives of interest are Sym⁵ (Bloch–Kato at s = 3), which no new item addresses.
- R_z is a quadratic twist family (twist by d = z − 5), but the twisted curve varies with z, so
  Goldfeld-type density statements for a fixed E do not apply.

## 5. Shared toolkit with the RH proof (speculative)

- The RH method (1.3) runs on CM curves, primes inert in an imaginary quadratic field, theta lifts
  between definite unitary groups, and the Siegel–Weil and Rallis formulas.
- At the Klein and Fermat members, H₁(J) is a definite Hermitian lattice of rank 5 over 𝒪_{−11} and
  𝒪_{−3}, with PSL₂(11) and A₅ symmetry. At z = 27 the lattice is over the order of discriminant −48
  (gate 4). These are the kind of lattices whose unitary groups and mass formulas that toolkit uses.
- No concrete question was identified. Logged here only as a pointer.

## 6. No connection found

- Serre uniformity and uniform torsion (1.4): the bounds are astronomically large, and the pencil
  curves have rational 3-isogenies by design.
- Quasi-RH and cubic Gauss sums over ℚ(√−3) (2.6, item 003): this is the Kubota metaplectic cubic
  theory, not the level-3 Ramanujan–Borwein theory behind our Hauptmodul. CM elliptic Hecke
  characters have infinite order, outside its scope.
- Modularity over imaginary quadratic fields (2.6, item 030): the members over imaginary quadratic
  fields found so far (Klein, the −8 pair) are CM, hence already modular.
- Hodge conjecture for CM abelian varieties (2.6, item 032): the CM Jacobians here are isogenous to
  powers of elliptic curves, where the Hodge conjecture is classical.
- Irrational cubic fourfolds (2.6, item 054): concerns very general fourfolds. The A₅ × μ₃ cyclic
  cubic fourfolds over the pencil are special.
- Record ranks (1.5): the Selmer test's specialization ranks of R_z are 1 to 4, nowhere near the
  record range.

## 7. Working-conjecture mode (per the task owner, 2026-12-09)

Alpöge's unrefereed claims have been reliable on other papers. Treat them as conjectures to
specialize, then backfill each specialization with a direct proof, or find another route to it.
Specializations to the pencil, ranked:

1. **Effective Faltings / Mordell (1.4) → the ℚ-lines of each member.**
   - Specialization: S_h(ℚ) is finite modulo elliptic curves in S_h, and computable.
   - Concrete target: the lines meeting the base line ℓ₀, which are parametrized by the genus-two
     curve D_h: y² = f_h(x²) of `sym5-fano-family`. Its Jacobian splits as R_{h²} × (a second
     elliptic factor).
   - Backfill: elliptic Chabauty, or Chabauty on the second factor when its rank is 0 or 1, for
     specific members. It links to `sym5-fano-selmer`, which counts lines fixed by twisted
     Frobenius over finite fields.
   - Expected value: medium–high. It is a computation with a definite answer, and it adds
     arithmetic content the paper lacks.
2. **Effective Zilber–Pink (1.4) → special families of cubic threefolds.**
   - Specialization: the intermediate-Jacobian locus contains finitely many maximal special
     subvarieties, so an enumeration programme is well posed.
   - Backfill for our case, cheap: H₁ ≅ W₅ ⊗ U with W₅ absolutely irreducible. So the commutant of
     A₅ in Sp₁₀ is Sp(U) ≅ SL₂, and the A₅-equivariant Siegel locus is a Shimura curve. The pencil
     fills a component of it, identified with X₀(3) in gate 4. This makes "the pencil is a maximal
     special curve of its type" a short theorem for the paper.
   - Larger programme: run the Wei–Yu groups through the same commutant test to list every
     positive-dimensional special family of group-symmetric cubic threefolds. PSL₂(11), with
     absolutely irreducible 5-dimensional representations over ℚ(√−11), gives only a point.
3. **Effective Zilber–Pink / Masser–Zannier style, on Theorem P's torsion multisection.**
   - The ρ-line is a torsion multisection of the universal J^{(2)}. If the Selmer test's universal
     section P_univ ∈ R(ℚ(h)) exists, unlikely-intersection results constrain where P_univ is
     torsion.
   - Backfill target: find P_univ (the generic Mordell–Weil group of the K3 surface R over ℚ(h)).
     This is the same next step as in selmer-test.md.
4. **ERH (1.4).** Would only let the class-group certificates skip `bnfcertify`. A speed-up, not a
   new result.

## Next

Act now on item 1 of §1, as one paragraph of framing in the paper, and on §7 item 2's cheap
backfill as a proposition. The best new direction is §7 item 1 (ℚ-lines through D_h). It is
backfillable member by member and needs a new card. Discovery track: no entry. Everything here was
looked for.
