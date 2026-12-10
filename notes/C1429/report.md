# C1429: openings from the 2025–2026 advances brief across the paper portfolio

Date: 2026-12-09. Lane `gem-mining`. Inputs read completely: notes/recent-advances-in-math.org
(item numbers below refer to it), papers/summary/ABSTRACTS.md, papers/summary/README.md,
notes/C1422/recent-advances-connections.md (precedent; the A₅ cubic pencil is covered there and by
C1426–C1428 and is not redone here). Written by the scan agent; saved verbatim by the coordinator
(the agent's file write was refused by its harness).

Mode: working-conjecture. A claim from the briefing is used only to predict a statement about one of
our objects. An opening is listed only when that statement can be proved without the claim, either
by a direct proof for our case or by a different published route.

Status of the claims, from the briefing:

- RH and GRH for Dirichlet L-functions (1.3): machine-checked.
- The 7 December statements (1.4): Lean statements, no proofs.
- The OpenAI items (2.6): unrefereed claims, except Landau–Siegel (independently reproved) and
  quasi-RH (partly checked).

Some literature named in backfill routes is not in the briefing: Mazur–Kenku, Bilu–Parent–Rebolledo,
Česnavičius, Bach, van de Woestijne, Shioda, Schoen, Rouse–Zureick-Brown. It is cited from memory
and was not opened in this task. Each proposed card must check its sources first.

Outcome in one line: six openings, none of which needs an unproved claim once backfilled. The
strongest claims (abc, Szpiro, uniform torsion, effective Mordell) are numerically vacuous for our
finite cases. The one machine-checked result (GRH for Dirichlet L-functions) lands in exactly one
paper, `ame_lu`.

## 1. Openings, ranked

### 1.1 `cubic-stabilization-irrationality`: the rational pencil has no nontrivial isogeny partners

- Claim used: effective Zilber–Pink for pure Shimura varieties (1.4), here Y(1)⁸, with effective
  Shafarevich (1.4) as a second predictor.
- What the paper has:
  - For squarefree integers prime to six, the first stabilizations are pairwise nonbirational
    (Theorem "Separated first stabilizations", cubic_stabilization_irrationality.tex:128).
  - For a fixed rational t, only finitely many rational u have J(X_u) geometrically isogenous to
    J(X_t), by a unit-equation count with bound 2^{8(|S_L|+2)} (Corollary "Finiteness within the
    rational pencil", :1338).
  - The text says the finite set "contains necessary candidates, not a classification of the
    partners" (:1379).
- Specialized statement:
  - For t, u in ℚ^×, J(X_t) is geometrically isogenous to J(X_u) only if u = ±t, outside an
    explicit finite set of pairs.
  - Hence X_t × ℙ¹ and X_u × ℙ¹ are nonbirational over ℂ for all rational u ≠ ±t outside that set,
    while every X_t × ℙ² is rational.
  - Over ℚ̄, the Zilber–Pink prediction is that the nontrivial pairs (t, u) lie on finitely many
    curves and points of the plane. The pairs form a surface in Y(1)⁸, and an isogeny between the
    Jacobians imposes four modular relations.
- Why nontrivial for the paper: it replaces "infinitely many pairwise nonbirational members, at
  squarefree integers" and "finite partner sets of unknown content" by injectivity of
  t ↦ (birational class of X_t × ℙ¹) on positive rationals.
- Backfill route, no claim needed:
  1. J(X_t) ~ E₀ × E₁ × E₂ × E₊ × E₋ (:985). Here j(E₁) and j(E₂) are rational functions of
     s² = 16t²/27, and j(E_±) are conjugate over ℚ(√3) (table at :990).
  2. If E_i(t) ~ E_k(u) with i, k in {1, 2}, both j-invariants are rational. So a twist of the
     cyclic isogeny is defined over ℚ, and its degree is in the Mazur–Kenku list.
     - Each degree N gives a plane curve Φ_N(j_i(t), j_k(u)) = 0.
     - Degrees with X₀(N) of positive genus contribute finitely many known rational j.
     - Two such conditions, one for E₁(t) and one for E₂(t), intersect in a finite scheme
       computable by resultants, unless they share a component. u = ±t is the only shared
       component expected.
  3. If E₁(t) or E₂(t) matches E_±(u), a curve with rational j has two conjugate cyclic subgroups
     over ℚ(√3). Its mod-p image then lies in the normalizer of a split Cartan subgroup, and the
     Bilu–Parent–Rebolledo theorem (with level 13 settled by Balakrishnan et al.) bounds p.
     Prime-power levels need a bounded check.
  4. Parameters where a factor has CM, or where two factors of one member are isogenous, form a
     finite explicit set handled separately.
- Cheap test done (viability): notes/C1429/pencil_isogeny_scan.gp.
  - Domain: all 2203 parameters t = a/b with 1 ≤ a, b ≤ 60 coprime; 36 primes p ≡ ±1 mod 12 in
    [11, 400].
  - Invariant: the multiset of a_p² of the four non-CM factors.
  - Result: 0 unseparated pairs, at least 29 usable primes per parameter, and no parameter with a
    possible CM factor.
  - The script also re-derives j(E₂) and j(E_±) from the printed quartic models.
  - Two built-in near-coincidences explain why the answer is not obvious:
    - j(E₂) is invariant under t ↦ 27/(16t), so E₂(t) ≅ E₂(27/(16t)) geometrically. Pairs
      (t, 27/(16t)) are in the scanned range and are separated by the other factors.
    - j(E₁) is invariant under s² ↦ 1 − s², i.e. 16t² + 16u² = 27. This has no rational point,
      because 27 is not a sum of two rational squares.
- Cost: medium, one to two weeks. Work: the matching case analysis, about fifteen genus-zero levels
  with resultants in (t², u²), a CM list, and a write-up as a theorem replacing the corollary's
  caveat.
- Expected value: high for this paper. The result is unconditional and effective, and it upgrades
  the headline "infinitely many" to "all rational parameters".
- Prior-art risk: low. The pencil is ours, and the method (Mazur–Kenku rigidity in a family) is
  standard.

### 1.2 `sym5-griffiths-level3`: root numbers fix the parity of the two cubic-field covers (row 7)

- Claim used: BSD-type predictions (2.6, families 002 and 006). Those claims are over ℚ only, while
  the curves here are over K = ℚ(∛2). So the claim serves only as the source of the conjecture
  "rank parity = root number". The backfill is the proved 2-parity theorem for elliptic curves with
  a rational 2-isogeny over any number field (Dokchitser–Dokchitser, Česnavičius).
- What the paper has: rank F₁(K) ≤ 2 and rank F_δ(K) ≤ 3, from conservative 2-isogeny descent
  (sym5_griffiths_level3.tex:592). Elliptic Chabauty needs rank < 3, so F_δ "does not yet meet it",
  and row 7 (H₇) stays open (:629–632, :854–862).
- Cheap test done: notes/C1429/cover_root_numbers.gp (PARI 2.17.3 `ellrootno` over K).
  - Root numbers: w(F₁/K) = +1, w(F_δ/K) = −1.
  - Conductor norms: 2³·3²·5⁴·11·31·251 and 2⁴·3²·11·31⁵·251.
- Specialized statement (unconditional once the root numbers are certified): the 2^∞-Selmer corank
  of F₁/K is 0 or 2, and that of F_δ/K is 1 or 3.
- What this does and does not give:
  - Parity alone does not lower the F_δ bound from 3 to 2; the direct hope failed the test.
  - It does fix the next step. If a second 2-descent removes one dimension on each curve, then
    F₁(K) is finite, which settles the e = 1 cover by torsion alone, and F_δ has corank 1 < 3,
    which meets the elliptic Chabauty inequality.
  - It also predicts a point of infinite order on F_δ(K), not yet exhibited.
- Backfill route:
  1. Certify the two root numbers by an independent local computation; the dyadic place (α) is the
     delicate one.
  2. A second descent over K (Cassels–Tate pairing on the 2-isogeny Selmer groups), or a full
     2-descent, to separate {0, 2} and {1, 3}.
  3. A point search on F_δ(K).
  4. Elliptic Chabauty along t ∈ ℚ.
- Cost: medium to high. Step 1 takes days; steps 2–4 take two to four weeks without Magma.
- Expected value: medium–high. Success closes one of the three remaining level-three curves of the
  symmetric-fifth Griffiths problem. Risk: the true coranks may be (2, 3); then this cover is dead,
  and the paper's alternative ("replacing the cover", :859) is needed.
- Prior-art risk: none (the curves are ours).

### 1.3 `ame_lu`: deterministic witnesses for prime-field recognition

- Claim used: GRH for Dirichlet L-functions (1.3, machine-checked).
- What the paper has: decision is deterministic in O(m³ + log q) field operations, but compatible
  symplectic frames are built "by a Las Vegas algorithm with the same expected bound"
  (ame_lu/sections/03b-fast-recognition.tex:16; abstract, ame_lu/main.tex:103). Randomness enters
  the proof twice:
  - for rank r ≥ 2, sampling x until (1 − a x²)/b is a square (:44–49);
  - in Cipolla's square root, which samples t until t² − c is a nonsquare (:52–62).
- Specialized statement:
  - For prime q, exact witnesses are constructed deterministically in O(m³) + polylog(q) field
    operations.
  - The least quadratic nonresidue modulo q is below 2 (ln q)². This is Bach's bound, which
    assumes exactly GRH for the quadratic character and ζ. Tonelli–Shanks seeded with that
    nonresidue is deterministic.
  - The exponent of log q is to be settled in the card: the nonresidue search and the 2-Sylow
    discrete logarithm both cost more than O(log q) in the worst case.
- Backfill and alternative route:
  - The dependence is on a Lean-checked theorem, cited as such.
  - For rank r ≥ 2 no hypothesis is needed at all: solving a x² + b y² = 1 over F_q
    deterministically in polynomial time is van de Woestijne's theorem.
  - Only rank one, a square root of a prescribed element a₁⁻¹, uses GRH. Schoof's algorithm covers
    it unconditionally when a₁ comes from a bounded set.
- Why nontrivial for the paper: it removes the deterministic/expected split from the abstract and
  from Corollary "Fast prime-field recognition".
- Cost: low, two to four days, including the bit-complexity bookkeeping.
- Expected value: low–medium. It is a clean strengthening, and the only place in the portfolio
  where the machine-checked RH/GRH result changes a statement. A referee may regard it as routine.
- Prior-art risk: the ingredients are textbook; only the application is ours.

### 1.4 `cm-divisor-threshold`: the first exceptional class, Jac(y² = x⁹ − 1)

- Claim used: rational Hodge conjecture for CM abelian varieties (2.6, family 032; Lean for the
  main statement).
- What the paper has: its theorems and Conjecture `conj:cm-threshold` are restricted to
  nondegenerate CM type with full Hodge group (cm_divisor_threshold.tex:48–53). There Hodge classes
  are rationally products of divisors. The application is the integral Hodge conjecture on the
  cube of Jac(y² = x⁷ − 1).
- Specialized statement:
  - J₉ = Jac(y² = x⁹ − 1) ~ E × A₃, with E of j = 0 and A₃ simple with CM by ℚ(ζ₉).
  - H⁴(J₉, ℤ) contains Hodge classes that are not products of divisors (Shioda's example).
  - Task: determine the index of algebraic classes in the integral Hodge lattice of H⁴(J₉, ℤ).
    Target: the integral Hodge conjecture in codimension two on J₉, or the exact obstruction.
- Why nontrivial:
  - It is the first case outside the paper's hypothesis.
  - The claim says every such class is rationally algebraic on every CM abelian variety, so the
    integral question is well posed in general.
  - This case tests whether the paper's integral Fourier correspondence method reaches
    exceptional classes.
- Backfill route:
  - Rational algebraicity on J₉ does not need the claim: it is Schoen's theorem on Hodge classes on
    self-products of a variety with an automorphism.
  - Then compute the Hodge lattice in H⁴ (rank 70 ambient), the lattice spanned by divisor
    products, divided powers and Schoen's cycles, and their index, using the paper's
    multiplier-ring description.
- Cost: medium to high, two to three weeks.
- Expected value: medium. A positive answer is a new kind of integral Hodge result; an index
  greater than one is a clean obstruction statement.
- Prior-art risk: moderate. Integral Hodge on abelian varieties is active (Beckmann–de Gaay
  Fortman, and the preprints the paper's ledger lists), so a literature audit is required first.

### 1.5 `sym5-fano-family`: from density one to all but finitely many parameters

- Claim used: effective Mordell and uniform counts of rational points on curves (1.4), as the
  prediction that the exceptional parameters are the rational points of finitely many curves.
- What the paper has: seven-adic Selmer rank at least two for density one of rational u, with
  O(H^{3/2} log H) exceptions. The proof applies the Cohen–Serre quantitative Hilbert
  irreducibility theorem to the cover cut out by the generic image G (sym5_fano_family.tex:813,
  :1212).
- Specialized statement:
  - The exceptional parameters are the images of rational points of the covers attached to those
    maximal subgroups of G on which independence of the two classes fails.
  - If these covers have genus at least two, the Selmer rank is at least two for all but finitely
    many rational u.
  - `sym5-griffiths-exceptional` reports that at the prime 7 three modular curves of level 7 with
    infinitely many rational points survive. The expected final form is therefore "all rational u
    outside a finite set and the preimages of three explicit level-seven curves".
- Backfill route: Faltings' theorem and a genus computation for the maximal subcovers, reusing the
  affine-monodromy and gonality arguments of `sym5-griffiths-exceptional` for two classes instead
  of one. No claim is needed; the finite set stays ineffective.
- Cost: medium, one to two weeks, mostly group theory of G and genus formulas.
- Expected value: medium–low. It sharpens a density statement to a cofinite one over ℚ for Selmer
  rank. The Griffiths-rank half is largely subsumed by `sym5-griffiths-exceptional`.
- Prior-art risk: none beyond our own series.

### 1.6 `sym3-griffiths-cofinite`: a structured exceptional set for rational j

- Claim used: effective Faltings for subvarieties of abelian varieties and cosets (1.4), i.e.
  effective Mordell–Lang, as the prediction that Φ_d is computable.
- What the paper has: Φ_d is ineffective "because Cadoret's specialisation theorem relies on
  Mordell–Lang", and whether it can be made effective "remains open"
  (sym3_griffiths_cofinite.tex:87, :1242–1246).
- Specialized statement, d = 1: the non-CM part of Φ₁ is contained in the j-images of the rational
  points of an explicit finite list of curves. The list consists of 2-adic image curves and the
  trivialization curves of a mod-ℓ Abel–Jacobi torsor.
- Backfill route:
  - Replace Cadoret's theorem for d = 1 by the method of `sym5-griffiths-exceptional`: a torsor
    with full affine monodromy, a gonality bound, and a Galois-image criterion.
  - The 2-isogeny tower makes the level structure 2-adic, and the 2-adic images of non-CM elliptic
    curves over ℚ are completely classified with all rational points known (Rouse–Zureick-Brown).
  - The analogue of the three unresolved level-three curves of `sym5-griffiths-level3` may
    therefore close completely.
- Cost: high, a paper-sized project (four weeks or more).
- Expected value: medium. It answers the paper's stated open problem for d = 1 in structured form;
  full effectivity still needs the torsor-trivialization points.
- Prior-art risk: low.

## 2. Conditional hypotheses that these results or claims would remove or sharpen

| Paper                               | Where (file:line)                                                                  | Hypothesis or limit as stated                                                              | Result or claim                                       | Effect                                                                                                                     |
|-------------------------------------|------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------|-------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|
| `ame_lu`                            | ame_lu/sections/03b-fast-recognition.tex:16; ame_lu/main.tex:103                   | witnesses by a Las Vegas algorithm, expected cost                                          | GRH for Dirichlet L-functions (1.3), machine-checked  | removes randomness; opening 1.3                                                                                            |
| `cubic-stabilization-irrationality` | cubic_stabilization_irrationality.tex:1379                                         | partner set is a list of necessary candidates, not a classification                        | effective Zilber–Pink, effective Shafarevich (1.4)    | predicts partners {±t}; backfilled by Mazur–Kenku; opening 1.1                                                             |
| `sym5-griffiths-level3`             | sym5_griffiths_level3.tex:629–632, :854–862                                        | rank F_δ(K) ≤ 3 misses the elliptic Chabauty inequality                                    | parity from BSD-type claims (2.6); proved 2-parity    | fixes coranks to {0,2} and {1,3}; opening 1.2                                                                              |
| `sym5-griffiths-level3`             | sym5_griffiths_level3.tex:56–59, :743                                              | H₁ excluded only up to naive height 5×10⁶; global closure of H₁, H₄, H₇ open               | effective Mordell (1.4)                               | computable in principle; claimed height bounds are astronomically above 5×10⁶, so no practical change                      |
| `sym5-griffiths-exceptional`        | sym5_griffiths_exceptional.tex:307; cofinite.tex:36                                | exceptional set not effective: Faltings, and the uncomputed prime set P_η                  | effective Mordell and effective Faltings (1.4)        | removes the first of the two reasons in principle; P_η untouched; no usable bound                                          |
| `sym5-griffiths-exceptional`        | largeprimes.tex:89; cofinite.tex:50–58                                             | N_ℓ (non-surjective mod ℓ) finite by Faltings                                              | Serre uniformity, surjective for p > 2^2^161 (1.4)    | N_ℓ = ∅ for huge eligible ℓ; Remark `rem:ell-independence` already removes N_ℓ by varying ℓ                                |
| `sym3-griffiths-cofinite`           | sym3_griffiths_cofinite.tex:87, :1242–1246                                         | Φ_d ineffective through Mordell–Lang in Cadoret's theorem                                  | effective Faltings for cosets (1.4)                   | effective in principle, Ackermann-size; structured backfill for d = 1 is opening 1.6                                       |
| `sym5-fano-family`                  | sym5_fano_family.tex:813, :1212                                                    | density one with O(H^{3/2} log H) exceptions                                               | effective Mordell, uniform point counts (1.4)         | predicts finitely many exceptions off explicit curves; backfilled by Faltings; opening 1.5                                 |
| `cm-divisor-threshold`              | cm_divisor_threshold.tex:48–53                                                     | restricted to nondegenerate type with full Hodge group                                     | Hodge conjecture for CM abelian varieties (2.6, 032)  | makes the integral question well posed beyond the hypothesis; opening 1.4                                                  |
| `sym5-fano-heights`                 | sym5-fano-heights/sections/arithmetic.tex:302                                      | p-part of BSD from Miller's theorem, conductor below 5000, rank one                        | full BSD from Selmer corank ≤ 1 (2.6, 002)            | would subsume the citation; no statement changes (same finding as C1422 §4)                                                |
| `sym5-fano-selmer`                  | sym5-fano-selmer/sections/04-selmer-upper-bound.tex:1366–1377                      | none: "assumes no Riemann hypothesis"                                                      | ERH for Dedekind zeta (1.4)                           | nothing to remove; would only shorten class-group certification                                                            |
| `sym5-fano-selmer`                  | sym5-fano-selmer/sections/06d-leading-term.tex:119                                 | Bloch–Kato leading-term conjecture, motivic comparison, nondegenerate heights              | none                                                  | no briefing item concerns Bloch–Kato for symmetric powers                                                                  |
| `sym5-fano-second-fibre`            | sym5_fano_second_fibre.tex:33, :134                                                | local factors at 2 and 3 and the functional equation assumed; central vanishing assumed    | none                                                  | not addressed by any briefing item; the curve has rank ≥ 2, so family 002 does not apply (second_fibre_curve.out)          |
| `sym3-bst-comparison`               | sym3-bst-comparison.tex:380                                                        | hypotheses on the height computation and the L-value evaluation; L(2) = 0 not proved       | none                                                  | not addressed by any briefing item                                                                                         |

Remark on the scope of the proved GRH:

- It covers Dedekind zeta functions of abelian number fields, since these factor into Dirichlet
  L-functions.
- None of our class-group or regulator certificates lives in an abelian field where a
  GRH-conditional step was avoided at a cost.
- The fields in question are ℚ(∛2) (`sym5-griffiths-level3`, which records "No computation assumes
  BSD, GRH", sym5_griffiths_level3.tex:802) and a degree-48 field (`sym5-fano-selmer`). The scan
  agent took the latter to be non-abelian without checking it in the source.

## 3. Pairings ruled out

Disqualifying facts use a fixed vocabulary: bound vacuous for our cases; classical or already in the
paper; not backfillable; no matching object; prior art in the briefing; failed cheap test.
"ABSTRACTS:n" means papers/summary/ABSTRACTS.md line n; "briefing x.y" means
notes/recent-advances-in-math.org item x.y.

| Paper alias                              | Claim or technique                                          | Specialized statement                                                                       | Disqualifying fact                  | Evidence                                                                                                                        |
|------------------------------------------|-------------------------------------------------------------|---------------------------------------------------------------------------------------------|-------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|
| `cubic-stabilization-m1`                 | irrational cubic fourfolds with K3 categories (2.6, 054)    | first-stabilization invariants separate a cubic fourfold with a K3 category from rational   | not backfillable                    | ABSTRACTS:25: invariants are for fourfolds X × ℙ¹ with X a threefold; briefing 2.6 gives no method and no Lean                   |
| `cubic-stabilization-m1`                 | S⁶ complex threefolds (1.5)                                 | Hodge conservation applied to the new compact threefolds                                    | no matching object                  | ABSTRACTS:25: smooth projective Fano threefolds only; the S⁶ examples are non-Kähler                                            |
| `cubic-stabilization-m1` (six-axis)      | all claims                                                  | A₅ cubic pencil                                                                             | classical or already in the paper   | covered by notes/C1422/recent-advances-connections.md §7 and cards C1426–C1428                                                  |
| `cubic-stabilization-m1` (framed)        | all claims                                                  | reconstruction-tail and divisor-tagging hypotheses                                          | no matching object                  | ABSTRACTS:125: hypotheses are about quantum connections; briefing techniques index has no quantum cohomology                    |
| `cubic-gluing-resolvent`                 | all claims                                                  | A₅ cubic pencil, X₀(6) resolvents                                                           | classical or already in the paper   | covered by notes/C1422/recent-advances-connections.md §§1, 6, 7                                                                 |
| `cubic-stabilization-irrationality`      | effective abc over number fields (1.4)                      | explicit heights for the S-unit equation x + y = 1 behind the partner corollary             | bound vacuous for our cases         | briefing 1.4: T(n) = 2^2^2^(12n+90); paper already has the count 2^{8(\|S_L\|+2)} at :1373                                      |
| `cubic-stabilization-irrationality`      | effective Shafarevich (1.4)                                 | list all elliptic curves over ℚ(√3) with good reduction outside S                           | bound vacuous for our cases         | briefing 1.4 (Ackermann-type bounds); replaced by the Mazur–Kenku route of opening 1.1                                         |
| `cubic-stabilization-irrationality`      | abc ⇒ squarefree values of polynomials (1.4)                | enlarge the squarefree parameter set                                                        | no matching object                  | cubic_stabilization_irrationality.tex:126: the parameters themselves are squarefree; no polynomial values occur                 |
| `cm-divisor-threshold`                   | Hodge for CM abelian varieties (2.6, 032)                   | rational Hodge on powers of simple sextic CM threefolds                                     | classical or already in the paper   | cm-divisor-threshold/sections/low-degree.tex:4: Hodge group is the full torus, classes are divisor products                     |
| `cm-divisor-threshold`                   | modularity of abelian surfaces (4.1)                        | RM abelian surfaces in the threshold theorem are modular                                    | no matching object                  | ABSTRACTS:67: complex abelian varieties, no arithmetic statement                                                                |
| `elliptic-integral-hodge`                | Hodge for CM abelian varieties (2.6, 032)                   | rational Hodge on products of CM elliptic curves                                            | classical or already in the paper   | ABSTRACTS:77: "Rational Hodge classes on products of elliptic curves are known to be algebraic"                                 |
| `elliptic-integral-hodge`                | Zilber–Pink, abelian and pure (1.4; 2.6, 016)               | the open block of ten isogenous non-CM factors in codimension five                          | no matching object                  | ABSTRACTS:79: open case is an integral lattice question over ℂ; unlikely-intersection results say nothing integral             |
| `blown-up-theta-lattice`                 | all claims and techniques                                   | integral cohomology of the theta divisor                                                    | no matching object                  | ABSTRACTS:91; briefing 4.7: no 2026 result on cubic threefolds or intermediate Jacobians                                       |
| `discrepancy-one-flips`                  | all claims and techniques                                   | Givental cone membership, Barnes sector at ν = 1                                            | no matching object                  | ABSTRACTS:103–105; briefing techniques index has no Gromov–Witten item                                                          |
| `hodge-atom-marker-ledger`               | irrational cubic fourfolds (2.6, 054)                       | rank-two bundle obstruction for cubic fourfolds with K3 categories                          | not backfillable                    | ABSTRACTS:115: needs an atom not carried in dimension ≤ n − 1; briefing 2.6 gives statement only                                |
| `sym3-griffiths-cofinite`                | Landau–Siegel zeros (2.6, 003; reproved)                    | explicit list of CM j of degree ≤ d inside Φ_d                                              | classical or already in the paper   | sym3_griffiths_cofinite.tex:822: finiteness is classical and Φ_d stays ineffective for the other reason (:1242)                 |
| `sym3-griffiths-cofinite`                | Serre uniformity (1.4)                                      | remove Serre's open image theorem from the general proof                                    | classical or already in the paper   | sym3_griffiths_cofinite.tex:132: the theorem is used per curve, where the open image theorem already suffices                   |
| `sym3-griffiths-cofinite`                | Hodge for CM abelian varieties (2.6, 032)                   | infinite-dimensional Griffiths group of E³ for CM E                                         | no matching object                  | sym3_griffiths_cofinite.tex:1244: open question is about homologically trivial cycles, not Hodge classes                       |
| `sym5-fano-selmer`                       | ERH for Dedekind zeta (1.4)                                 | skip class-group certification in the degree-48 descent                                     | classical or already in the paper   | sym5-fano-selmer/sections/04-selmer-upper-bound.tex:1366: proved without any Riemann hypothesis                                 |
| `sym5-fano-selmer`                       | GRH for Dirichlet L-functions (1.3)                         | certified Hecke L-value of the octic field                                                  | no matching object                  | ABSTRACTS:147: a Hecke character of an octic field, not a Dirichlet character                                                   |
| `sym5-fano-selmer`                       | theta lifts, unitary groups, GGP toolkit of 1.3             | new proof of central vanishing by the RH-proof machinery                                    | not backfillable                    | briefing 1.3: key steps unproved in prose; C1422 §5 found no concrete question                                                  |
| `sym5-fano-selmer`                       | modularity over imaginary quadratic fields (2.6, 030)       | automorphy input over the biquadratic field                                                 | classical or already in the paper   | ABSTRACTS:147: E is defined over ℚ, so base change is classical                                                                 |
| `sym5-fano-heights`                      | full BSD from Selmer corank ≤ 1 (2.6, 002)                  | p-part of BSD for the rank-one curve of conductor 4400                                      | classical or already in the paper   | sym5-fano-heights/sections/arithmetic.tex:302: Miller's theorem covers it                                                       |
| `sym5-fano-heights`                      | Lang–Silverman, height conjecture (1.4)                     | lower bound for the Beilinson–Bloch height determinant R                                    | no matching object                  | briefing 1.4: stated for abelian varieties; R is a height of cycles of codimension three                                        |
| `sym5-fano-family`                       | Goldfeld (2.6, 006)                                         | density of twists over ℚ(√δ(z)) with given Selmer rank                                      | no matching object                  | ABSTRACTS:173: the twist δ(z) varies with the curve; C1422 §4                                                                   |
| `sym5-fano-family`                       | rank stability in quadratic extensions (1.1)                | Selmer rank over ℚ(√δ(z)) equals rank over ℚ                                                | no matching object                  | briefing 1.1: existence of some abelian variety per extension, not a statement about a given motive                             |
| `sym5-griffiths-tower`                   | Serre uniformity (1.4)                                      | Galois image of the 3-isogeny tower of 176c2                                                | no matching object                  | ABSTRACTS:183: the image is 3-adic for one curve; the claim is about mod-p surjectivity for huge p                             |
| `sym5-griffiths-tower`                   | uniform torsion (1.4)                                       | fields of definition of tower classes                                                       | bound vacuous for our cases         | briefing 1.4: bound (ack(6, g+9)·d)^ack(6, g+9)                                                                                 |
| `sym5-griffiths-all-depth`               | all claims                                                  | Kummer certificates at 17, 43, 107; conditional on companion papers only                    | no matching object                  | ABSTRACTS:193: the conditions are internal to the series, not conjectures                                                       |
| `sym5-griffiths-density`                 | GRH for Dirichlet L-functions (1.3)                         | effective Chebotarev in the density and sieve step                                          | no matching object                  | ABSTRACTS:203: Chebotarev in nonabelian extensions; density one needs no error term                                             |
| `sym5-griffiths-density`                 | Szpiro with explicit constant (1.4)                         | conductor–discriminant control in the height ordering                                       | bound vacuous for our cases         | briefing 1.4: explicit but astronomical constants; the density count does not use conductors                                   |
| `sym5-griffiths-exceptional`             | Serre uniformity (1.4)                                      | N_ℓ = ∅ for one huge eligible ℓ                                                             | classical or already in the paper   | sym5-griffiths-exceptional/cofinite.tex:50–58 (Remark `rem:ell-independence`); largeprimes.tex:107–112                          |
| `sym5-griffiths-exceptional`             | effective Mordell, effective Faltings (1.4)                 | effective exceptional set Σ                                                                 | bound vacuous for our cases         | sym5_griffiths_exceptional.tex:307: also needs P_η; briefing 1.4 bounds are Ackermann-type                                      |
| `sym5-griffiths-exceptional`             | effective Zilber–Pink for mixed Shimura varieties (1.4)     | finiteness of parameters where the Abel–Jacobi class is torsion                             | no matching object                  | ABSTRACTS:213: the variation is Sym⁵ of weight five, not of abelian-variety type, so not mixed Shimura                         |
| `sym5-griffiths-level3`                  | parity alone                                                | rank F_δ(K) ≤ 2                                                                             | failed cheap test                   | notes/C1429/cover_root_numbers.out: w(F_δ) = −1, so corank 1 or 3; domain: the two curves of eq:Fe; see 1.2                    |
| `sym5-griffiths-level3`                  | uniform counts of rational points (1.4)                     | number of rational points of X_{H₁}, X_{S₃}, Y                                              | bound vacuous for our cases         | briefing 1.4; the paper needs the exact sets (sym5_griffiths_level3.tex:58)                                                     |
| `sym5-griffiths-level3`                  | Lang–Silverman (1.4)                                        | height lower bound for saturation in F₁(K), F_δ(K)                                          | classical or already in the paper   | sym5_griffiths_level3.tex:856: saturation for one explicit curve is a standard computation                                      |
| `sym5-griffiths-level3`                  | full BSD from Selmer corank ≤ 1 (2.6, 002)                  | exact ranks of F₁, F_δ from analytic ranks                                                  | no matching object                  | briefing 2.6: claim is for E over ℚ; the covers are over ℚ(∛2)                                                                  |
| `optimal-selmer-fields`                  | all claims                                                  | Galois-image and detector hypotheses of the conditional rank bound                          | no matching object                  | ABSTRACTS:233: hypotheses are internal to the series; the group theory is unconditional                                        |
| `sym5-fano-second-fibre`                 | full BSD from Selmer corank ≤ 1 (2.6, 002)                  | BSD for E: y² = x³ − 3024x − 26136                                                          | failed cheap test                   | notes/C1429/second_fibre_curve.out: conductor 150336, two independent points, rank ≥ 2; domain: this one curve                 |
| `sym5-fano-second-fibre`                 | pro-modularity at 2 (2.6, 010)                              | local factor at 2 of L(Sym⁵E, s)                                                            | no matching object                  | sym5_fano_second_fibre.tex:134: needs local Weil–Deligne data, not modularity of a 2-dimensional representation                 |
| `sym3-bst-comparison`                    | BSD and Goldfeld (2.6, 002, 006)                            | central vanishing L(Sym³E, 2) = 0 for 39a4                                                  | no matching object                  | ABSTRACTS:253: a degree-four L-function; the claims concern L(E, s)                                                             |
| `clebsch-rigidity` and companion         | all claims and techniques                                   | conic-filling arcs, q = 11 uniqueness                                                       | no matching object                  | ABSTRACTS:265–277: finite projective planes; finiteness in q is already proved and effective                                    |
| `clebsch-factorization`                  | all claims and techniques                                   | trade classification over odd finite fields                                                 | no matching object                  | ABSTRACTS:287                                                                                                                   |
| `clebsch-passages`                       | effective statements of 1.4                                 | exact finite set of primes where the incidence comparison spreads out                       | no matching object                  | ABSTRACTS:305: a spreading-out question; no briefing item gives effective spreading out                                        |
| `chordal-conference-reconstruction`      | all claims and techniques                                   | A₅ pencil members                                                                           | classical or already in the paper   | same pencil as C1422; ABSTRACTS:315                                                                                             |
| `conference-cut-spectra`                 | GRH for Dirichlet L-functions (1.3)                         | Paley conference matrices of prescribed order in short intervals                            | no matching object                  | ABSTRACTS:325: results hold for every symmetric conference matrix; no existence-in-range statement                             |
| `conference-noise-metastability`         | all claims and techniques                                   | Kuramoto metastability                                                                      | no matching object                  | ABSTRACTS:337                                                                                                                   |
| `clebsch-cubic-phase`                    | Patterson's first moment for cubic Gauss sums (2.6, 023)    | average over primes of a cubic-phase resource measure                                       | no matching object                  | clebsch-cubic-phase/sections/02-spectrum.tex:43: only quadratic Gauss sums enter, through Hessian ranks                         |
| `q13-passant-code`                       | code bounds in OpenAI's ten advances (2.4)                  | distance of the [78,36,12]₂ code                                                            | no matching object                  | briefing 2.4 names no specific bound; ABSTRACTS:357: the distance is proved exactly                                            |
| `high_weight_grs_cosets`                 | Stepanov-type auxiliary determinants (1.3; 2.6)             | lower the field-size threshold of the genus-one count                                       | classical or already in the paper   | ABSTRACTS:375: an exact genus-one count; Hasse's bound is sharp for it                                                          |
| `high_weight_grs_cosets`                 | Skolem decidability (1.4)                                   | zeros of the binary Lucas carrier                                                           | no matching object                  | ABSTRACTS:373: the carrier is explicit at r in {6, 7}; no recurrence-zero question is open                                     |
| `arcs_complete_outside_conic`            | Erdős–Szemerédi with explicit constants (1.4)               | secant-coverage lower bound from sum-product                                                | no matching object                  | ABSTRACTS:387: an exact second-moment identity over finite planes; briefing 1.4 statement is not over finite fields            |
| `arcs_complete_outside_conic`            | Lean comparator and independent kernels (4.6)               | stronger trust statement for the Lean-checked identity                                      | no matching object                  | process change only (build-sys lane); no mathematical statement changes                                                         |
| `secant_hyperplane_defects`              | sphere packing and code bounds (2.4)                        | exclusion of further caps at the counting bound                                             | no matching object                  | briefing 2.4 gives no statement about caps; ABSTRACTS:399                                                                       |
| `integral_secant_arcs`                   | effective statements of 1.4                                 | explicit threshold for "all sufficiently large q"                                           | no matching object                  | integral_secant_arcs/sections/05-modular-stability.tex:30: thresholds are not of the Diophantine kind 1.4 addresses (source of the thresholds not traced) |
| `continuation-graph-rigidity`            | Erdős–Szemerédi (1.4)                                       | field recovery from multiplication and translation                                          | classical or already in the paper   | ABSTRACTS:419: exact reconstruction for every field with at least nine elements                                                 |
| `m0n-forgetful-rigidity`                 | all claims and techniques                                   | forgetful-map graphs                                                                        | no matching object                  | ABSTRACTS:429                                                                                                                   |
| `equivariant-robust-completion`          | all claims and techniques                                   | conjugate-pair extensions of eight-arcs                                                     | no matching object                  | ABSTRACTS:443                                                                                                                   |
| `mds_css_transversal_groups`             | GRH for Dirichlet L-functions (1.3)                         | deterministic classification algorithm                                                      | classical or already in the paper   | ABSTRACTS:471: the group is decided by one Schur-square codimension, already deterministic                                     |
| `compositional-recovery`                 | all claims and techniques                                   | labelled recovery costs                                                                     | no matching object                  | ABSTRACTS:483                                                                                                                   |
| all arithmetic papers                    | record-rank curves (1.5), H10 (1.1, 4.2; 2.6, 004)          | none found                                                                                  | no matching object                  | briefing 1.5, 4.2; C1422 §6                                                                                                     |
| all arithmetic papers                    | quasi-RH (2.6, 003), zeta zero proportions (1.2)            | none found                                                                                  | prior art in the briefing           | briefing 1.3 supersedes both for Dirichlet L-functions                                                                          |

## 4. Papers with no opening

Each line points to the paper's rows in section 3.

- `cubic-stabilization-m1` (main paper and both companions): rows 1–4.
- `cubic-gluing-resolvent`: its row (covered by C1422).
- `elliptic-integral-hodge`: two rows.
- `blown-up-theta-lattice`, `discrepancy-one-flips`, `hodge-atom-marker-ledger`: one row each.
- `sym5-fano-selmer`: four rows. `sym5-fano-heights`: two rows.
- `sym5-griffiths-tower`: two rows. `sym5-griffiths-all-depth`: one row.
- `sym5-griffiths-density`: two rows.
- `sym5-griffiths-exceptional`: three rows. Its ineffectivity is listed in section 2 and is
  addressed through `sym5-griffiths-level3`.
- `optimal-selmer-fields`: one row. `sym5-fano-second-fibre`: two rows. `sym3-bst-comparison`: one
  row.
- One row each: `clebsch-rigidity` with its companion, `clebsch-factorization`, `clebsch-passages`,
  `chordal-conference-reconstruction`, `conference-cut-spectra`, `conference-noise-metastability`,
  `clebsch-cubic-phase`, `q13-passant-code`.
- `high_weight_grs_cosets`: two rows. `arcs_complete_outside_conic`: two rows.
- One row each: `secant_hyperplane_defects`, `integral_secant_arcs`, `continuation-graph-rigidity`,
  `m0n-forgetful-rigidity`, `equivariant-robust-completion`.
- `mds_css_transversal_groups`, `compositional-recovery`: one row each.

Directories under papers/ that are not in the summary portfolio were not examined, for example
`golden-operator`, `nofil-finite-geometry-outcomes` and `completion-core-rigidity`.

## 5. Proposed cards (for the coordinator to allocate)

1. **Rational isogeny partners in the cubic pencil of `cubic-stabilization-irrationality`.**
   - Goal: prove that for t, u in ℚ^× the Jacobians J(X_t) and J(X_u) are geometrically isogenous
     only when u = ±t, outside an explicit finite set. Deduce that the first stabilizations
     X_t × ℙ¹ are pairwise nonbirational over all rational parameters.
   - Method: Mazur–Kenku on the two factors with rational j; the split-Cartan theorem for matches
     with the conjugate pair E_±; resultants of modular correspondences; a separate CM list.
   - Start from notes/C1429/pencil_isogeny_scan.gp (no counterexample of height at most 60), and
     check all cited theorems at source.
   - Gate: a proof with a replayable resultant bundle; then a manuscript edit replacing the caveat
     after Corollary "Finiteness within the rational pencil".
2. **Second descent on the cubic-field covers F₁ and F_δ of `sym5-griffiths-level3`.**
   - Certify the root numbers w(F₁/K) = +1 and w(F_δ/K) = −1 (notes/C1429/cover_root_numbers.out)
     by an independent local computation.
   - Use the 2-parity theorem and a second 2-descent over K = ℚ(∛2) to decide the coranks within
     {0, 2} and {1, 3}.
   - If they are 0 and 1, exhibit a generator on F_δ(K) and run certified elliptic Chabauty to
     settle row 7 (H₇).
   - Gate: either a closed row 7 or a certified statement that this cover cannot work.
3. **Deterministic witness construction in `ame_lu`.**
   - Replace the Las Vegas step of Corollary "Fast prime-field recognition" by a deterministic one:
     van de Woestijne's algorithm for rank at least two, and Tonelli–Shanks seeded by the least
     quadratic nonresidue for rank one. The latter rests on the Lean-checked GRH for Dirichlet
     L-functions through Bach's bound.
   - Settle the exact field-operation and bit bounds, and state the dependence on the formal proof
     precisely.
   - Update the reference implementation and its tests.
4. **Integral Hodge classes on Jac(y² = x⁹ − 1) for `cm-divisor-threshold`.**
   - First, a literature audit: Shioda, Schoen, recent integral Hodge preprints.
   - Compute the integral Hodge lattice in H⁴ of this CM fourfold, the sublattice spanned by
     divisor products, divided powers and Schoen's cycles, and their index.
   - Deliver either the integral Hodge conjecture in codimension two or the exact obstruction, as
     the first case outside the full-Hodge-group hypothesis.
5. **Cofinite Selmer rank in `sym5-fano-family`.**
   - Replace quantitative Hilbert irreducibility by Faltings' theorem.
   - List the maximal subgroups of the generic image G on which the two Fano classes become
     dependent, and compute the genera of the corresponding covers of the u-line.
   - Prove seven-adic Selmer rank at least two for all rational u outside a finite set and the
     explicit genus-zero and genus-one loci.
   - Reuse the monodromy and gonality results of `sym5-griffiths-exceptional`.
6. **A structured exceptional set Φ₁ for `sym3-griffiths-cofinite`.**
   - For rational j, replace Cadoret's specialisation theorem by a mod-ℓ Abel–Jacobi torsor over
     the Landen tower base, with a gonality bound and a Galois-image criterion.
   - Compare the resulting level-2-power subgroups with the Rouse–Zureick-Brown classification of
     2-adic images.
   - Deliver an explicit list of curves whose rational points contain the non-CM part of Φ₁, and
     decide which of them have no non-CM rational point.

## Computations

Working directory: repository root. PARI/GP 2.17.3, from `nix shell nixpkgs#pari`. PARI is used
because these are a few lines of elliptic-curve arithmetic (traces of Frobenius, root numbers over a
cubic field, a rank over ℚ) that Ergodis does not express. Hashes: notes/C1429/SHA256SUMS.

| Script                             | Replay command                                                                 | Output                               | Certifies                                                                                                    | Does not certify                                                                                   |
|------------------------------------|--------------------------------------------------------------------------------|--------------------------------------|--------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------|
| notes/C1429/pencil_isogeny_scan.gp | `nix shell nixpkgs#pari --command gp -q notes/C1429/pencil_isogeny_scan.gp`    | notes/C1429/pencil_isogeny_scan.out  | j-invariant formulas of the paper's table; no isogeny partners among t = a/b, 1 ≤ a, b ≤ 60                  | anything beyond height 60 or negative t; the non-CM guard is a heuristic count of zero traces      |
| notes/C1429/cover_root_numbers.gp  | `nix shell nixpkgs#pari --command gp -q notes/C1429/cover_root_numbers.gp`     | notes/C1429/cover_root_numbers.out   | PARI's value of the global root numbers and conductor norms of F₁, F_δ over ℚ(∛2)                            | an independent check of the local root numbers, in particular at the dyadic place                  |
| notes/C1429/second_fibre_curve.gp  | `nix shell nixpkgs#pari --command gp -q notes/C1429/second_fibre_curve.gp`     | notes/C1429/second_fibre_curve.out   | conductor 150336 and two independent rational points on the second-fibre curve (rank ≥ 2)                    | the rank upper bound, which may use GRH-conditional class groups inside `ellrank`                  |

Outputs include PARI's stack-size warning line where the script raises the stack. No independent
replay exists for any of the three. Each is a viability test for a proposed card, not a
paper-facing claim, and each card's contract includes the independent check.

## Closeout: unexplained features

- w(F_δ/K) = −1 predicts a point of infinite order on F_δ(K) that the paper's descent does not
  exhibit. Owner: proposed card 2.
- E₂(t) ≅ E₂(27/(16t)) geometrically, yet t and 27/(16t) are not isogeny partners in the scanned
  range. The involution t ↦ 27/(16t) of the pencil's parameter line has no stated geometric meaning
  in the paper. Owner: proposed card 1.
- The second symmetry, s² ↦ 1 − s² for E₁, has no rational fixed pairs because 27 is not a sum of
  two rational squares, but over ℚ(i) it does. Whether partners exist over quadratic fields is open,
  and is the first test of the Zilber–Pink prediction beyond ℚ. Owner: proposed card 1.
- Discovery track: no entry. Everything above was looked for.
