# C1377 literature audit: residual (mod-ℓ) Abel–Jacobi classes in a one-parameter family, affine monodromy, finiteness and thinness of the vanishing set

Audit date: 6 December 2026. Conventions: `notes/literature-audit-conventions.md`. Input claims:
`notes/C1377/astra-claims.md` (unverified, under red team). Earlier records reused:
`notes/C1375/literature-audit.md` ("C1375 audit" below).

## Opening summary

**Question.** For a one-parameter family of homologically trivial cycles (Fano-surface cycles in
the `Sym^5` part of `E_t^5` over a modular curve), is the following programme, or a key step of
it, pre-empted?

- (i) the mod-`ℓ` residual Abel–Jacobi class as a torsor / affine local system over the base;
- (ii) full affine monodromy from one nonzero specialization, by irreducibility and Sah's lemma;
- (iii) finiteness of rational parameters with vanishing mod-`ℓ` class, by Riemann–Hurwitz and
  Faltings;
- (iv) thinness of the exceptional parameters, by Hilbert irreducibility and Chebotarev;
- (v) expander / gonality uniformity (Ellenberg–Hall–Kowalski) for such affine towers.

**Read depth.** This audit names **43 external sources**. **One is at full text**, and only by
the C1375 audit's record (Shnidman–Sweeting arXiv:2612.00332v1; re-read here in part). **No
source was newly read at full text in this audit.** Fourteen are `partial`, one `review only`,
thirteen `secondary only`, fourteen `abstract/metadata only`. The central source, Cadoret 2021
(item P1), is `partial`, read from an author copy, not the published text. The verdicts below
therefore rest on targeted partial reads and screened sets.

**Verdicts.**

| Step  | Verdict                                                                                                                                                                                                                                                                                                                              |
| ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| (i)   | **Pre-empted as a construction** with `Z_ℓ`/`Q_ℓ` coefficients: Hain–Matsumoto §4.1, Charles §1 and §3, Cadoret §4. The reduction mod `ℓ` is a formal consequence; no source was located that names or studies it for a cycle family at a fixed small `ℓ`. No novelty sentence is supportable for the object.                         |
| (ii)  | **Method pre-empted.** Kerr–Tayou Corollary 2.9(iii) (irreducible `V`: non-torsion iff unipotent radical of monodromy is `V`); Ribet-type Kummer theory with Sah's lemma (Jossen Theorem 6.2); Cadoret Lemma 2.3.2. The specific finite-group statement for `Sym^5 F_7^2 ⋊ SL_2(F_7)` was not located.                               |
| (iii) | **Pre-empted in general form** for `Q_ℓ` coefficients and, for `ℓ ≫ 0`, for `F_ℓ` coefficients: Cadoret Theorem 2.6 and Corollary 4.4.2, resting on Cadoret–Tamagawa (Mordell/Faltings). Not located: an unconditional statement at one fixed small `ℓ` with an explicit Riemann–Hurwitz genus, or any statement for this family.    |
| (iv)  | **Pre-empted in general form**: Cadoret Fact 2.5.1 / Theorem 2.6.1.1, 2.6.2.1 / Corollary 4.4.1 (Hilbertian base field); Charles (Terasoma's lemma); Shnidman–Sweeting Theorem B (thin sets, "100%"). Not located: the composite cover with certificate classes, or a thin-set statement for a `Sym^5` Griffiths summand.           |
| (v)   | **Programme-level idea pre-empted**: Cadoret Fact 2.5.2.2 and Theorem 2.6.2.2 already feed Ellenberg–Hall–Kowalski and Cadoret–Tamagawa gonality/genus results into the universal affine extension `Ẽ_ℓ`, uniformly in `ℓ ≫ 0`. Not located: an expansion or gonality theorem for towers mod `ℓ^n` built from Abel–Jacobi extensions. |

**Result type "all but finitely many members have nonzero Abel–Jacobi image / non-torsion
class".** Located: Cadoret Corollary 4.4.2 (general, `ℓ`-adic); Laga–Shnidman Theorem 1.4
(bielliptic Picard family, Chow class, heights); Gao–Zhang Theorem 1.1 (Ceresa and Gross–Schoen
cycles on an open subset of `M_g`, Northcott); Shnidman–Sweeting Theorem B ("100%" of a
one-parameter family). Details in § Findings, step (iii).

**What survives as possibly new** (auditor's inference, to be confirmed by the red team, not a
verdict of the literature): a fixed-prime (`ℓ = 7`), fully explicit instance, with the affine
monodromy group computed, an explicit genus bound for the torsor curve, and a consequence for
the `Sym^5` Griffiths summand. This is an explicit instance of a known mechanism, not a new
mechanism.

**Terminology collision.** Hain (item P10) uses "residual normal function" for the normal
function induced on a boundary divisor by a normal function defined off it. The card's "residual
normal function" (mod-`ℓ` class) must be renamed in any manuscript, for example "mod-`ℓ`
Abel–Jacobi class of the family".

**Gate.** MathSciNet was not reachable; every novelty-type sentence keeps "to our knowledge".

## Findings per step

Quotations are from the versions named in § Sources. "Auditor's inference" marks statements that
are not the source's.

### Step (i): the relative class as an extension of local systems

- **Hain–Matsumoto §4.1 (P6).** For `f : X → B` proper smooth over a geometrically connected
  stack `B` over `K` and a relative cycle homologically trivial on fibres, they define "the
  (ℓ-adic) Abel-Jacobi mapping `A : Cyc^r_hom(X/B) → H^1_ét(B, R^{2r−1} f_* Z_ℓ(r))`" as the
  class of "this extension of smooth `Z_ℓ`-sheaves over `B`", `0 → R^{2r−1} f_* Z_ℓ(r) → E →
  Z_ℓ → 0`, obtained by pulling back a Gysin sequence; for `B = Spec K` it "coincides with the
  usual ℓ-adic Abel-Jacobi map". §4.3–4.4 state that the class "is respected by base change" and
  pulls back from the universal curve. This is the object of step (i) with `Z_ℓ` coefficients.
- **Charles §1, §3 (P5).** Works with "the exact sequence `ν_ét` of `Ẑ`-sheaves on `S`
  associated to `Z ↪ X`" and its `ℓ`-adic part, and with the étale Abel–Jacobi invariant
  `aj_ét(Z_s) ∈ H^1(G_K, H̃^{2i−1}(X_s̄, Ẑ(i)))` of the fibres. The splitting of the sequence over
  `S` is compared with vanishing at points (Theorems 2 and 4).
- **Cadoret §4 (P1).** Sets up the specialization diagram for the first graded piece
  `Gr_ℓ^{i,1}` of the `ℓ`-adic Abel–Jacobi filtration inside `H^1(Π, V_ℓ)`, `Π = π_1(S)`, and
  states: "To simplify the exposition, we work with `Q_ℓ`-coefficients. Our arguments can be
  basically transposed as they are to `F_ℓ`-coefficients provided `ℓ ≫ 0`."
- **Bouali (M1)** uses the phrase "etale normal function" in the abstract; not read further.
- **Mod-`ℓ` non-vanishing for a generic member** (not a family statement over a number field):
  Rosenschon–Srinivas 2011, per the zbMATH reviewer (R1): the Ceresa cycle of the generic genus-3
  curve is nonzero in `Griff^2(J(C)) ⊗ Z/ℓ` for all but finitely many `ℓ`, "generalizing earlier
  partial results" of Bloch–Esnault and Schoen (S4, S5). Reviewer's statements, unverified
  against the papers.
- **Not located:** the mod-`ℓ` reduction of the relative class studied as an `F_ℓ`-torsor over
  the base at a fixed small prime; the terms "normal function mod ℓ" or "residual Abel–Jacobi
  class". arXiv and zbMATH queries for these returned nothing (§ Screened sets, A1, Z1).
- **Auditor's inference.** The torsor / affine local system of astra-claims item 1 is the
  reduction mod `ℓ` of the Hain–Matsumoto extension. The relative construction and base-change
  compatibility should be cited, not claimed. Integral subtleties (torsion in cohomology,
  the twist, the passage from the `Sym^5` projector to an `F_7`-lattice) are not addressed by any
  consulted source and remain proof obligations.

### Step (ii): full affine monodromy from one nonzero specialization

- **Kerr–Tayou Proposition 2.7 and Corollary 2.9 (P7).** For an admissible normal function `ν`
  with extension `E_ν` and geometric monodromy group `H`: "(iii) If `V` is irreducible and
  non-constant, `ν` is generic if, and only if, it is nontorsion", where by (i) "`ν` is generic
  if and only if the unipotent radical of `H` (the geometric monodromy group of `E_ν`) is
  isomorphic to `V`". Proof: "If `V` is simple, then non-semisimplicity of `H` is the same as
  having `U = V`." They attribute the surrounding framework to André (S9). This is step (ii) for
  the `Q`-Zariski closure of topological monodromy.
- **Jossen Theorem 6.2 (P12)**, generalising Ribet (S2) and Hindry (S3): the image of the Kummer
  map `ϑ_ℓ` is open in `V_ℓ P(M)` and equals `T_ℓ P(M)` for all but finitely many `ℓ` under a
  condition `(⋆)` on `H^1(L, A[ℓ] × μ_ℓ)`, which is verified by "a refinement by Serre of a
  theorem of Bogomolov" (a homothety in the Galois image) and "Sah's Lemma". This is the
  Galois-image form of step (ii), with integral and mod-`ℓ` control, for 1-motives.
- **Cadoret §2.3 (P1).** Lemma 2.3.2 works with `N_E = ker(Δ_Ẽ → Δ_V)` under semisimplicity
  ("resp. and `ℓ ≫ 0` compared with the `Λ`-rank of `V`"); the Theorem of §2.6 adds condition
  (I), "no Π-Lie-coinvariants" (resp. "quasi-coinvariants"); §5.2.3 identifies `N_E ⊗ Q_ℓ` with the unipotent part predicted by the
  Mumford–Tate conjecture for 1-motives, citing Jossen.
- **Eskandari–Murty (M6)**: unipotent radicals of motivic Galois groups of extensions via a
  result of Deligne; abstract only.
- **Not located:** `H^1(SL_2(F_7), Sym^5 F_7^2) = 0` or the group `Sym^5 F_7^2 ⋊ SL_2(F_7)` as a
  monodromy group of a cycle family. Not expected in the literature; it is a finite computation.
- **Auditor's inference.** The deduction "global class nonzero, `V` irreducible with no
  invariants, centre acts by `−1`, hence translation subgroup is all of `V`" is the finite-group
  transcription of the Ribet/Bashmakov argument and of Kerr–Tayou 2.9(iii). Cite as method; no
  novelty.

### Step (iii): finiteness of rational parameters with vanishing class

- **Cadoret Theorem 2.6 and Corollary 4.4.2 (P1).** Abstract: "We describe an elementary method
  to study the locus where a finite family of linearly independent 1-cohomology classes for the
  étale fundamental group remains linearly independent under specialization. We illustrate this
  method with the study of the injectivity of the specialization morphism on the second graded
  piece of the ℓ-adic Abel-Jacobi filtration on Chow groups varying in the fibers of a smooth
  projective morphism. When the base scheme is a curve this provides a generalization (to Chow
  groups and arbitrary finitely generated fields) of a theorem of Silverman". Method (§1.3):
  attach to `E ⊂ H^1(Π, V)` "a 'universal' extension `0 → V → Ẽ → E → 0`" and note
  `S_0(Ẽ) ⊂ S^0(V, E)`, where `S^0(V, E)` is the set of closed points at which restriction is
  injective on `E` and `S_0(Ẽ)` the set where the image of `Π_s` in `Π_Ẽ` is open of index
  invertible in `Λ`. Theorem (2.6.1.2): for a curve `S` over a finitely generated field, `V_ℓ`
  Lie-perfect with no Lie-coinvariants, the complement of `S^0(V, E)` among rational points
  (resp. points of degree `≤ d` in characteristic zero) is finite. Theorem (2.6.2.2): the same
  with `Λ_ℓ = F_ℓ` for `ℓ ≫ 0` under conditions (T), (P), (I). Corollary (4.4.2): "for all but
  finitely many `s ∈ S(k)` (resp. for every integer `d ≥ 1` and all but finitely many
  `s ∈ |S|^{≤d}`), the specialization morphism" on `G̃r_ℓ^{i,1}` is injective (statement read
  through its first clause; the page break truncated the extraction). Corollary 5.2.4.1 is a
  worked `F_ℓ` example for abelian schemes.
- **Cadoret–Tamagawa I, Theorem 1.1 (P2)**: for a curve `X` over a finitely generated field of
  characteristic zero and a geometrically strictly rationally perfect `ρ : π_1(X) → GL_m(Z_ℓ)`,
  "the set `X_ρ` of all `x ∈ X(k)` such that `G_x` is not open in `G` is finite"; "Mordell's
  conjecture (Faltings' theorem) is one of the key ingredients". Part II (P3) extends this to
  closed points of bounded degree via gonality. Both parts contain worked affine examples built
  from Kummer cocycles over a base (I §3.5, on `G_m`; II §5.2 and Theorem 5.4, on an elliptic
  curve), there as counterexamples when the perfectness hypothesis fails. The zbMATH reviews
  (Zbl 1305.14016, Zbl 1279.14056) call the hypothesis "geometrically Lie perfect"; the
  preprints read here say "GSRP".
- **Chow-level finiteness by heights.** Laga–Shnidman Theorem 1.4 (P11): for
  `C_t : y^3 = x^4 + 2tx^2 + 1`, the Beilinson–Bloch height of the Ceresa class vanishes iff the
  class is torsion, and the set of `t` of bounded height and degree is finite; "there are
  finitely many curves `C_t` with `κ_∞(C_t)` torsion that can be defined over `Q`". Gao–Zhang
  Theorem 1.1 (P8): on a Zariski open dense `U ⊂ M_g`, a lower bound and Northcott property for
  the heights of Ceresa and Gross–Schoen cycles. They state "for each number field `K`, there
  exist at most finitely many `s ∈ π^{-1}(U)(K)` such that" a height is negative, and conjecture
  the same shape for general families (Conjecture 9.3); Gao–Zhang 2026 (P9) asks (Question 7.2)
  whether `Z_s` is non-torsion at all points off the Betti stratum. Finiteness of `K`-points of
  `U` with torsion Ceresa class is the auditor's inference from the Northcott statement.
- **Silverman's specialization theorem (S1)**, as described by Cadoret §5.2.2: for abelian
  schemes over a curve over a number field the set where specialization is non-injective "is of
  bounded height". This is the classical ancestor of step (iii).
- **Hodge-theoretic zero and torsion loci** (Brosnan–Pearlstein M2, Saito M3, Schnell P13,
  Charles P5, Kerr–Tayou P7, Gao–Zhang P9, Achter–Casalaina-Martin–Vial M11): algebraicity and
  fields of definition of zero loci; over a curve the torsion locus of a non-torsion normal
  function is a countable set of points (Kerr–Tayou Theorem 1.1 context). None of the parts read
  gives finiteness of *rational* points of the torsion locus on a curve by these methods.
- **Not located:** a finiteness theorem for the vanishing of a mod-`ℓ` Abel–Jacobi class at one
  fixed small prime, proved by bounding the genus of the torsor curve by Riemann–Hurwitz; any
  finiteness statement for cycles on `E_t^5` or on a symmetric-power summand.
- **Auditor's inferences.** (a) Astra-claims item 4 is the `F_7` instance of Cadoret's mechanism:
  a zero specialization is a rational point of the cover defined by a stabiliser in the image of
  `Π` on `Ẽ`, and Faltings applies once the genus is at least two. Cadoret's `F_ℓ` statements are
  for `ℓ ≫ 0` and for a family of primes; they do not by themselves give `ℓ = 7`. (b) If the
  `ℓ`-adic class has Lie-perfect geometric image with no Lie-coinvariants, Cadoret 2.6.1.2
  would give finiteness of rational `t` at which the 7-adic class restricts to zero without any
  genus computation; this is weaker than vanishing mod 7 being finite (a class can vanish mod 7
  and be nonzero 7-adically), so the explicit mod-7 genus bound, if correct, says more. Neither
  (a) nor (b) is asserted by a source.

### Step (iv): thinness via Hilbert irreducibility and Chebotarev

- **Cadoret Fact 2.5.1 and Theorem 2.6.1.1, 2.6.2.1, Corollary 4.4.1 (P1).** "Assume `k` is
  Hilbertian and the Frattini subgroup of `Π_V` is open in `Π_V`. Then there exists an integer
  `d ≥ 1` such that `S_0(V)^{≤d}` is infinite", attributed to Serre "[Se89, §10.6]" (S8); applied
  to `Ẽ` this gives infinitely many closed points of bounded degree with injective
  specialization, for `Q_ℓ` and for `F_ℓ` coefficients.
- **Charles, proof of Theorems 2 and 4 (P5).** "According to a lemma by Terasoma ... there exists
  such an `L`-valued point `s'`, with `L` a number field, such that `G_L` and `π_1^ét(S, s)` have
  the same image in the linear group `GL((H_ℓ)_s)`", applied to the mixed sheaf `H_ℓ`, hence to
  the affine representation. zbMATH returns this paper as the only hit for
  `"normal function" & "Hilbert irreducibility"` and for `"Abel-Jacobi" & "Hilbert
  irreducibility"`.
- **Hain–Matsumoto §3 (P6)**: equality of Galois and monodromy images "holds for the general
  curve (in the sense of Hilbert's Irreducibility Theorem)".
- **Shnidman–Sweeting 2612.00332, proof of Theorem B (F1).** "the rational points in the image
  of `π_H` are thin (in the sense of Serre) and hence form a density 0 subset"; the exceptional
  set for non-vanishing of `[Δ_{C_t}]` in `Gr_1 ⊗ Q` is contained in a finite union of thin sets
  coming from the *linear* 2-adic image; Theorem A uses Zywina (S10) for density one. Their
  mechanism is large linear image plus a local torsion-order bound, not an affine torsor.
- **Chebotarev on a cycle class**: Ellenberg–Logan–Srinivasan Theorem 3.7 (P14, as recorded in
  the C1375 audit).
- **Not located:** a composite Galois cover combining the torsor with division, marking,
  sibling and cyclotomic data and a set of "certificate classes"; a thin-set statement for
  finite-dimensionality of a Griffiths summand; a statement on the `j`-line.
- **Auditor's inference.** Step (iv) is the standard Hilbert-irreducibility argument (Serre,
  Terasoma) applied to one explicit finite cover. Claim no novelty for the mechanism; the
  conclusion about the `Sym^5` summand is new only to the extent the C1375 audit's verdicts for
  that summand stand.

### Step (v): expander / gonality uniformity

- **Ellenberg–Hall–Kowalski (P4).** Theorem 3: for an infinite family of étale covers `U_i` of a
  curve `U` over a number field whose Cayley–Schreier graphs form an esperantist family, "for
  any fixed `d ≥ 1`, the set `∪_{[k_1:k]=d} U_i(k_1)` is finite for all but finitely many `i`".
  Applications (Theorems 4, 6, 7, Corollary 5) concern linear mod-`ℓ` representations of abelian
  schemes. A keyword screen of the full text (§ Screened sets, T1) found no affine group, torsor,
  Abel–Jacobi class or normal function. §6.2 compares with Cadoret–Tamagawa and notes that
  "vertical" towers could be treated using expansion of `SL_d(Z/p^n Z)` (Bourgain–Gamburd,
  Dinai), which they "have not considered".
- **Cadoret Fact 2.5.2.2 and Theorem 2.6.2.2 (P1).** Cites "[EHK12] and [CT16b, §7]" for a
  uniform bound `[Π_{V_ℓ} : Π_{s,V_ℓ}] ≤ B` for all but finitely many points of bounded degree
  and `ℓ ≫ 0`, and transfers conditions (T), (P), (+) from `V_ℓ` to the universal extension
  `Ẽ_ℓ`. This is the horizontal (varying `ℓ`) form of step (v) for affine extensions, including
  those from `ℓ`-adic Abel–Jacobi classes. Cadoret–Tamagawa, *Genus of abstract modular curves
  with level-ℓ structures* (S6), is reached only through this citation.
- **Vertical towers (mod `ℓ^n`, fixed `ℓ`).** Cadoret–Tamagawa I–II (P2, P3) prove genus, resp.
  gonality, tends to infinity along the tower attached to any Lie-perfect `ℓ`-adic
  representation, by methods that Ellenberg–Hall–Kowalski call "strikingly different" from
  expansion.
- **Salehi Golsefidy–Varjú, *Expansion in perfect groups* (M8)**: title only. Auditor's
  inference: the groups `V ⋊ SL_2` are perfect and not semisimple, so this is the place to look
  for the expansion input; nothing was read.
- **Not located:** an expander or esperantist statement for Cayley–Schreier graphs of
  `(V/ℓ^n) ⋊ SL_2(Z/ℓ^n)` arising from Abel–Jacobi extensions; an explicit gonality bound for
  such towers. Citing sets of Ellenberg–Hall–Kowalski and of Cadoret–Tamagawa I were screened
  (§ Screened sets, C1, C2); the only member applying these results to cycle classes is Cadoret
  2021.
- **Auditor's inference.** Qualitative uniformity for affine towers from Abel–Jacobi extensions
  (finiteness at bounded degree, for `ℓ`-adic towers and for `ℓ ≫ 0`) is already available from
  Cadoret and Cadoret–Tamagawa, subject to checking their hypotheses for the `Sym^5` extension.
  An explicit expansion constant or effective range of `ℓ` for these towers was not located.

## Screened sets

All queries were run on 6 December 2026.

- **A1. arXiv API** (`https://export.arxiv.org/api/query`, `max_results` between 3 and 14, relevance order),
  `search_query` verbatim with `totalResults`. Fields: title, authors, date. Discriminator
  (manual): does the title indicate (a) a mod-`ℓ`/`ℓ`-adic Abel–Jacobi class or normal function
  in a family, (b) finiteness/thinness of a vanishing or torsion set at rational parameters, or
  (c) Galois or monodromy images of extensions from cycles? Zero totals were HTTP 200 with
  `totalResults` 0.
  `abs:"normal function" AND abs:"torsion locus"` 2;
  `abs:"Abel-Jacobi" AND abs:"Hilbert irreducibility"` 0;
  `abs:"normal function" AND (abs:"mod p" OR abs:"l-adic" OR abs:"étale") AND abs:monodromy` 0;
  `abs:"normal function" AND abs:"zero locus"` 14;
  `abs:"Abel-Jacobi" AND abs:"all but finitely many"` 3;
  `abs:"Abel-Jacobi" AND abs:"thin set"` 0;
  `abs:"Abel-Jacobi" AND abs:Faltings AND abs:"rational points"` 1;
  `abs:"Abel-Jacobi" AND abs:"mod" AND abs:monodromy AND abs:family` 0;
  `abs:"normal function" AND abs:"Galois"` 0;
  `abs:Ceresa AND abs:"finitely many"` 2;
  `abs:"Ceresa" AND abs:"torsion" AND abs:family` 7;
  `abs:"Kummer theory" AND abs:"motives"` 6;
  `abs:"Hilbert irreducibility" AND abs:Selmer` 0;
  `abs:"specialization" AND abs:"Abel-Jacobi" AND abs:"l-adic"` 0;
  `abs:gonality AND abs:expander AND abs:Galois` 2;
  `abs:"etale normal function" OR abs:"étale normal function" OR abs:"l-adic normal function" OR abs:"ℓ-adic normal function"` 1;
  `abs:"Abel-Jacobi" AND (abs:"modulo l" OR abs:"mod l" OR abs:"mod p" OR abs:"modulo p") AND abs:family` 0;
  `abs:"uniform open image"` 0;
  `abs:"specialization" AND abs:"Griffiths group"` 2;
  `abs:"Hilbert irreducibility" AND (abs:"algebraic cycles" OR abs:"Chow group" OR abs:"Griffiths group")` 0;
  `abs:"Néron" AND abs:"specialization theorem" AND abs:cycles` 0;
  `abs:"image of Galois" AND abs:"extension" AND abs:"unipotent radical" AND abs:motive` 0;
  `abs:"non-torsion" AND abs:"Abel-Jacobi" AND abs:"family" AND abs:"rational"` 1;
  `abs:"Ceresa" AND (abs:"Chebotarev" OR abs:"Galois image" OR abs:"monodromy")` 3;
  `abs:"Abel-Jacobi" AND abs:"Selmer" AND abs:"family"` 1;
  `abs:"algebraic cycles" AND abs:"Mordell" AND abs:"normal function"` 0;
  `ti:"specialization of algebraic cycles"` 0; `au:Cadoret AND ti:specialization` 0;
  `abs:"abstract modular curves"` 0.
  Promoted: Kerr–Tayou, Gao–Zhang (two), Hain, Bouali, Brosnan–Pearlstein, Saito, Charles,
  Schnell, Laga–Shnidman (two), Lupoian–Rawson, Eskandari–Murty, Ellenberg–Hall–Kowalski.
  Not promoted on title: Vigni and Pati–Ponsinet–Vigni (Hida/Coleman families of modular forms;
  `p`-adic variation, not a geometric parameter), Longo–Vigni, Dimitrov–Gao–Habegger
  (Mordell–Lang for curves), Rahmati, Amini–Corey–Monin, Pirola–Torelli, De Clercq–Florence,
  Pearlstein–Schnell, Kerr–Pearlstein, Raviolo, Saito–Schnell, Brosnan–Pearlstein–Saito,
  Brosnan–Fang–Nie–Pearlstein, Kerr–Li–Qiu–Yang, Eskandari–Nemoto, Bhatnagar et al., Corradini,
  Laterveer, Kreck, Ellenberg (*Superstrong approximation for monodromy groups*). The arXiv
  search is blind to Cadoret 2021, which is not on arXiv; it was found only through the citation
  graph (C1, C2).
- **Z1. zbMATH Open** (`https://api.zbmath.org/v1/document/_search`, `search_string` verbatim,
  `results_per_page=100`). "0" is HTTP 404 with the service's "Entry not found" body, its
  empty-result response. Fields: title, authors, year. Same discriminator.
  `"normal function" & "Hilbert irreducibility"` 1; `"Abel-Jacobi" & "Hilbert irreducibility"` 1;
  `"normal functions" & "Hilbert irreducibility"` 1; `"Abel-Jacobi" & "thin set"` 0;
  `"normal function" & "Faltings"` 0; `"normal function" & "rational points" & "finitely many"` 0;
  `"Abel-Jacobi" & "mod l" & family` 0; `"etale Abel-Jacobi" & family` 5;
  `"l-adic Abel-Jacobi" & "monodromy"` 1; `"normal function" & "l-adic"` 0;
  `"algebraic cycles" & "Hilbert irreducibility"` 3; `"Abel-Jacobi" & gonality` 11;
  `"normal function" & "torsion locus"` 3; `"normal functions" & "number field" & "torsion"` 1;
  `"Ceresa" & "finitely many"` 3; `"Griffiths group" & "thin"` 0; `"Griffiths group" & "Hilbert"` 7;
  `"algebraic cycles" & "Kummer theory" & "Galois"` 1; `"expander" & "gonality"` 3;
  `"homologically trivial" & "family" & "finitely many" & "rational"` 0;
  `"Abel-Jacobi" & "specialization" & "Galois"` 2; `"normal function" & "Galois representation"` 0;
  `"uniform open image"` 4.
  For the queries with 7 and 11 results only the first six, resp. seven, records were displayed
  and screened; the 11 `gonality` hits shown were Brill–Noether and Kähler-metric papers.
  Promoted: Charles 2010, Hain–Matsumoto 2005, Rosenschon–Srinivas 2011, Kerr–Tayou 2026,
  Ellenberg–Hall–Kowalski 2012, Cadoret–Tamagawa 2012/2013, Tamagawa 2018.
  Not promoted on title: Castella, Longo–Nicole, Vigni, Pati–Ponsinet–Vigni (`p`-adic families
  of modular forms), Wan, Pál, Kerr 2006 survey, Acuña–Akman–Kerr, Akman (*The A-factor locus of
  a normal function*), Dutta–Jensen, Türkelli, Ambrosi, Schoen 1995, Fakhruddin, Müller-Stach,
  Bloch 1985, Lewis, Maruyama–Suwa, proceedings volumes.
- **T1. Full-text keyword screens** (case-insensitive regular expressions over the pdftotext
  extraction; hits read in context).
  Ellenberg–Hall–Kowalski:
  `affine|torsor|abel-jacobi|normal function|semi-?direct|division|mordell-weil|extra.{0,10}algebraic cycle|Cadoret|unipotent|Frey|Faltings|Sah`;
  no hit for `affine` other than a reference title, none for `torsor`, `abel-jacobi`, `normal
  function`, `Sah`.
  Cadoret–Tamagawa I and II:
  `affine|extension of|1-motive|semi-?abelian|mixed|kummer|section|cycle|abel-jacobi|torsor`;
  the Kummer-cocycle examples were found this way.
  Shnidman–Sweeting 2612.00332: `thin|Hilbert|100%|Zywina|mod ℓ|torsor|affine|monodromy`; no
  hit for `torsor`; `affine` only as "affine chart".
  Hain–Matsumoto:
  `universal|specializ|restriction of|pulls? back|Hilbert|non-?trivial for|generic|mod ℓ|Fℓ`.
  Kerr–Tayou, Gao–Zhang 2026, Hain 2024: `unipotent radical|And92|André`.
  Gao–Zhang 2026: `rationality|torsion loc|finitely many|number field|Galois|l-adic|ℓ-adic|étale`;
  no hit for `Galois`, `l-adic`, `étale`.
- **C1. Works citing Ellenberg–Hall–Kowalski** (union of OpenAlex and Semantic Scholar lists, 55
  distinct normalised titles). Fields: title, year. Mechanical discriminator on titles,
  case-insensitive:
  `cycle|Abel|Jacobi|normal function|Chow|Griffiths|Ceresa|affine|torsor|Selmer|Kummer|extension|mixed|motiv|section`.
  Ten matches; promoted: Cadoret 2021, Tamagawa 2018. Others matched on "Abelian" or
  "extensions" (torsion sections, level structures, open image, small points) and were not
  promoted.
- **C2. Works citing Cadoret–Tamagawa I** (union, 45 distinct normalised titles; one title
  appears twice under two spellings). Same fields and discriminator. Fifteen matches; promoted:
  Cadoret 2021, Kahn 2021, Tamagawa 2018. Seen and not promoted: *Variation of motivated
  motivic Galois groups and motivated cycles under specialization* (Semantic Scholar only; no
  OpenAlex record found by exact title; pure, not mixed, by title), Mumford–Tate and torsion
  papers.
- **C3. Works citing Charles 2010** (union, 17), **Hain–Matsumoto** (union, 23), **Kerr–Tayou**
  (union, 14), **Cadoret 2021** (union, 5): all titles read. Promoted: Bouali, Saito,
  Achter–Casalaina-Martin–Vial, Laga–Shnidman (two), Akman 2026, Gao–Zhang 2026,
  Shnidman–Sweeting (two), Ellenberg–Logan–Srinivasan, Cadoret–Tamagawa *Genus of abstract
  modular curves*. No title indicates a mod-`ℓ` torsor, a Faltings-type finiteness for a cycle
  class, or a thin-set statement beyond the promoted items.

## Citation-graph counts

Seeds resolved by DOI only. Queries: OpenAlex `GET https://api.openalex.org/works/doi:<DOI>`,
then `GET https://api.openalex.org/works?filter=cites:<W-id>&per-page=200&cursor=*`; Crossref
`GET https://api.crossref.org/works/<DOI>` (count only, no public list); Semantic Scholar
`GET https://api.semanticscholar.org/graph/v1/paper/DOI:<DOI>?fields=title,year,citationCount,externalIds`
and `.../citations?fields=title,year,externalIds&limit=1000`.

| Seed (pinned DOI)                                        | OpenAlex                          | Crossref count | Semantic Scholar   |
| -------------------------------------------------------- | --------------------------------- | -------------- | ------------------ |
| Ellenberg–Hall–Kowalski, 10.1215/00127094-1593272        | `W2049565021`: count 48, list 43  | 22             | count 52, list 52  |
| Cadoret–Tamagawa I, 10.1215/00127094-1812954             | `W2034660870`: count 33, list 33  | 23             | count 35, list 35  |
| Charles, 10.1093/imrn/rnp184                             | `W1993002631`: count 14, list 14  | 1              | count 13, list 13  |
| Hain–Matsumoto, 10.1017/S1474748005000095                | `W2102888001`: count 22, list 20  | 11             | count 20, list 20  |
| Kerr–Tayou, 10.1017/S1474748026101728                    | `W4400142044`: count 15, list 13  | 0              | count 7, list 7    |
| Cadoret 2021, 10.1090/conm/767/15406                     | `W3159155835`: count 4, list 4    | 0              | count 3, list 3    |

Empty versus error: every seed request returned HTTP 200 with a record whose title matched the
seed; no list was empty. The script retried Semantic Scholar on HTTP 429; all recorded results
are from HTTP 200 responses. Crossref exposes `is-referenced-by-count` only, so its sets could
not be screened.

Disagreements (reportable): for every seed the three counts differ. Per seed the OpenAlex-only /
Semantic-Scholar-only titles in the union are 5/13 (Ellenberg–Hall–Kowalski), 10/13
(Cadoret–Tamagawa I), 4/4 (Charles), 3/3 (Hain–Matsumoto), 7/1 (Kerr–Tayou). Crossref's counts
are the smallest throughout (0 for the 2026 Kerr–Tayou article and for Cadoret's chapter).
Cadoret 2021 appears in both graphs as citing Ellenberg–Hall–Kowalski and Cadoret–Tamagawa I.
The union was screened in each case.

## Sources and read depths

Cache keys refer to `/tmp/persistent/tavis/lit-search`. arXiv PDFs were fetched from
`https://arxiv.org/pdf/<id>` (latest version); the version read is the one printed on the
extracted first page. All reads are of the pdftotext extraction.

### Full text

- **F1. Shnidman–Sweeting, *Griffiths non-vanishing in families of triple products of curves*,
  arXiv:2612.00332v1.** `full text` by the C1375 audit's record (its item F1), cache
  `arXiv:2612.00332`, SHA-256
  `38ce5dd7ca02d87b6ce5e0bc361ec6a70ca15c9bbff83b5111071c9fc264c291`. Re-read in this audit:
  the strategy list (1)–(3) of the introduction, the proof of Theorem B, the closing discussion.

### Partial

- **P1. Cadoret, *Representations of étale fundamental groups and specialization of algebraic
  cycles*.** `partial`: abstract, §1 complete, §2.2.1, §2.3 (Lemma 2.3.1 with proof, statement
  of Lemma 2.3.2), §2.5, the Theorem of §2.6, opening of §4, §4.4 Corollary (4.4.1 complete,
  4.4.2 first clause), end of §5.1, §5.2 through Lemma 5.2.4.2, reference entries CT14a–EHK12
  and Si83. Not read: §2.4, §2.7–2.8, §3, §4.1–4.3. Author copy
  `https://webusers.imj-prg.fr/~anna.cadoret/Specialisation.pdf`, cache key
  `10.1090/conm/767/15406` (cached 29 November 2026 by an earlier task), SHA-256
  `6d772d8d4bef171dcb51510f058310b883f1a50f26a0f7794252032afa0e1af9`. A second author copy
  (`.../Frey.pdf`, SHA-256 `da4597789176ca7a6393f3e52cdb4a0fc0b16957a9f830456da187019c2a8464`)
  was downloaded and not compared. Published version (Contemporary Mathematics 767, *Abelian
  Varieties and Number Theory*, 2021, pp. 181–200, DOI 10.1090/conm/767/15406; data from
  Crossref) **not read**; statement numbering is the author copy's.
- **P2. Cadoret–Tamagawa, *A uniform open image theorem for ℓ-adic representations, I*.**
  `partial`: abstract, §1 complete, opening of §2, §3.5 opening and the start of 3.5.1. Author
  preprint `http://www.math.u-bordeaux1.fr/~cadoret/uoi1_4.pdf`, fetched for this audit, cache
  key `10.1215/00127094-1812954`, SHA-256
  `6745287806d62cc66c75f844823b29a5b518ea1cd3dbaea7b48ce687b6f3af44`. Published version (Duke
  Math. J. 161 (2012), no. 13, 2605–2634; data from Crossref and zbMATH Zbl 1305.14016) **not
  read**; its terminology differs per the zbMATH review.
- **P3. Cadoret–Tamagawa, *A uniform open image theorem for ℓ-adic representations, II*.**
  `partial`: abstract, opening of §1, §5.2 through the statement and first lines of the proof of
  Theorem 5.4. Author preprint `.../uoi2_4.pdf`, fetched for this audit, cache key
  `10.1215/00127094-2323013`, SHA-256
  `17a52c594cb38143c5a5e1e5b0cd66a6b31650339443106e81f145b28012cbe2`. Published version (Duke
  Math. J. 162 (2013), no. 12, 2301–2344; Crossref, Zbl 1279.14056) **not read**.
- **P4. Ellenberg–Hall–Kowalski, *Expander graphs, gonality and variation of Galois
  representations*, arXiv:1008.3675v4 (28 September 2011).** `partial`: abstract, §1 complete,
  §2 through Theorem 8, end of §6.1, §6.2, §6.3, opening of §6.4; whole text keyword-screened
  (T1). Fetched for this audit; cache `arXiv:1008.3675`, SHA-256
  `0b752f0f8011f8026baccd2e4437a805009ca4ef7fef84db0d4d2251ebbd16bf`. Published version (Duke
  Math. J. 161 (2012), no. 7, 1233–1275, DOI 10.1215/00127094-1593272; zbMATH Zbl 1262.14021)
  **not read**.
- **P5. Charles, *On the zero locus of normal functions and the étale Abel-Jacobi map*,
  arXiv:0902.1948v3 (30 June 2009).** `partial`: abstract, §1 complete (Theorems 2–4), the proof
  passage "(ii) ⇒ (iii)" in §3.1, the Calabi–Yau theorem and its proof in §3.2, opening of §3.3.
  The extraction drops the letter "c"; quotations above restore it. Fetched for this audit;
  cache `arXiv:0902.1948`, SHA-256
  `524784c4fc270b64c564bc72104c3580248e49bb176c549cc8ad048d8ef9588c`. Published version (Int.
  Math. Res. Not. 2010, no. 12, 2283–2304, DOI 10.1093/imrn/rnp184; zbMATH Zbl 1235.14012,
  reviewer C. Vial) is in the cache under its DOI and was **not opened**.
- **P6. Hain–Matsumoto, *Galois actions on fundamental groups of curves and the cycle
  `C − C^−`*, arXiv:math/0306037v1.** `partial`: opening of §1, last paragraph of §3, §4.1
  complete, Proposition 4.2 and §4.4, opening of §5.3. Fetched for this audit; cache
  `arXiv:math/0306037`, SHA-256
  `590d6fddaf48b9b6deb931930c7ad3ac081b03366dd5aa8355273de34a25b089`. Published version (J.
  Inst. Math. Jussieu 4 (2005), no. 3, 363–403, DOI 10.1017/S1474748005000095; zbMATH
  Zbl 1094.14013, review text withheld) **not read**.
- **P7. Kerr–Tayou, *On the torsion locus of the Ceresa normal function*, arXiv:2406.19366v2
  (29 October 2024).** `partial`: abstract, §1 through Remark 1.4 opening, §1.2, opening of
  §2.1, Proposition 2.7 through Corollary 2.9. Cache `arXiv:2406.19366` (already cached), SHA-256
  `d667b8eae40709dfd690d89dbb2b56765d6dd0a7f1e7a5124ccb9b73a5835516`. Published version (J. Inst. Math. Jussieu 25 (2026), no. 4,
  1977–1995, DOI 10.1017/S1474748026101728; zbMATH) **not read**.
- **P8. Gao–Zhang, *Heights of Ceresa and Gross–Schoen cycles*, arXiv:2407.01304v4 (17 January
  2026).** `partial`: abstract, opening of §1, Theorem 1.1 (lower bound and Northcott parts),
  Remark 1.3, §9.1 end through Conjecture 9.3. Cache `arXiv:2407.01304`, SHA-256
  `520f869f4125bf21265039eafcfb24e04183a8b6994d753b996e2ebe72b911fe`.
- **P9. Gao–Zhang, *Rank of normal functions and Betti strata*, arXiv:2601.11805v2 (22 August
  2026).** `partial`: abstract, §1.1, opening of §1.2, §7 (Conjecture 7.1, Question 7.2).
  Fetched for this audit; cache `arXiv:2601.11805`, SHA-256
  `6d04f7282a33cb0dbd7ab3916ff556fadc301cf8b7316258a8a7d983e18189bb`.
- **P10. Hain, *The rank of the normal functions of the Ceresa and Gross–Schoen cycles*,
  arXiv:2408.07809v4 (21 July 2025).** `partial`: table of contents and the introduction
  paragraph defining the residual normal function. Read only for the terminology collision.
  Cache `arXiv:2408.07809` (already cached), SHA-256
  `54272438ee7860f91fb07d223f4fcadfe4e870db3d1b859fb2ddfb4e6ef72efc`.
- **P11. Laga–Shnidman, *Ceresa cycles of bielliptic Picard curves*, arXiv:2312.12965v2
  (19 December 2024).** `partial`: abstract, Theorems 1.3–1.5 with the surrounding text, §1.1.
  Cache `arXiv:2312.12965` (already cached), SHA-256
  `b35be2eebd1a1ab99880483ce0f1c2d739b0b85c6a020584894e2cd7b11a9b91`.
- **P12. Jossen, *On the Mumford–Tate conjecture for 1-motives*, arXiv:1107.5259v2.**
  `partial`: the introduction passage on Ribet's theorem, the proof passage invoking Sah's lemma
  for Lie algebra cohomology, Theorem 6.2 with condition `(⋆)` and the paragraph verifying it.
  Fetched for this audit; cache `arXiv:1107.5259`, SHA-256
  `86ba446ac45f4c28011a7860107aedcd63e7934f49df470bdd2602e614592ecd`. Published version not
  looked up.
- **P13. Schnell, *Two observations about normal functions*, arXiv:0904.0235v2.** `partial`:
  abstract, §1 complete, opening of §2. Hodge-theoretic; no arithmetic content. Fetched for this
  audit; cache `arXiv:0904.0235`, SHA-256
  `6d27bc4a210958a04cde9e2f2bc7e6d7609bd67ed5a38ef5700811dd01e8c69b`.
- **P14. Ellenberg–Logan–Srinivasan, *Certifying nontriviality of Ceresa classes of curves*,
  arXiv:2412.02015v1.** `partial` by the C1375 audit's record (its item P2); not re-read here.

### Review only (zbMATH Open)

- **R1. Rosenschon–Srinivas, *The Griffiths group of the generic abelian 3-fold*, in *Cycles,
  motives and Shimura varieties* (Mumbai 2008), Narosa / TIFR, 2011.** `review only`: zbMATH
  Zbl 1222.14010, reviewer W. Kleinert. Theorem statements as quoted by the reviewer; unverified
  against the paper.

### Secondary only

- **S1. Silverman, *Heights and the specialization map for families of abelian varieties*, J.
  Reine Angew. Math. 342 (1983), 197–211, DOI 10.1515/crll.1983.342.197 (Crossref).**
  `secondary only`: through P1 (`partial`), §5.2.2.
- **S2. Ribet, *Kummer theory on an extension of an abelian variety by tori* (Duke 46 (1979),
  745–761) and *Dividing rational points on abelian varieties of CM-type* (Compositio Math. 33
  (1976), no. 1).** `secondary only`: through P12 (`partial`), introduction and Theorem 6.2;
  data from P12's reference list (page range of the 1976 paper not consulted).
- **S3. Hindry [Hin88], Appendix 2.** `secondary only`: through P12; title not consulted.
- **S4. Bloch–Esnault, Math. Ann. 304 (1996), no. 2, 303–314.** `secondary only`: through the
  zbMATH review R1 (`review only`); title not consulted.
- **S5. Schoen, Asian J. Math. 4 (2000), no. 4, 987–996.** `secondary only`: through the zbMATH
  review R1. Item M3 of the C1375 audit (`abstract/metadata only` there).
- **S6. Cadoret–Tamagawa, *Genus of abstract modular curves with level-ℓ structures*.**
  `secondary only`: through P1, Fact 2.5.2.2 and proof of 5.2.4.1 ([CT16b]). DOI
  10.1515/CRELLE-2016-0057 and year 2019 from the Semantic Scholar citing list.
- **S7. Terasoma's lemma.** `secondary only`: through P5, proof of Theorem 2 ("[28], theorem
  2"); no bibliographic data consulted.
- **S8. Serre, "[Se89, §10.6]" (Hilbertian fields and Frattini subgroups).** `secondary only`:
  through P1, Fact 2.5.1 and its footnote; the reference entry was not read, so no title is
  given.
- **S9. André "[And92]".** `secondary only`: through P7, §2.1;
  no bibliographic data consulted.
- **S10. Zywina, *Families of abelian varieties and large Galois images*.** `secondary only`:
  through F1; see C1375 audit item S5.
- **S11. Rouse–Zureick-Brown, 2-adic images.** `secondary only`: through F1, proof of Theorem B;
  see C1375 audit item S6.
- **S12. Jannsen, continuous étale cohomology.** `secondary only`: through P5 §1 ("[14]") and P6
  §4.1 ("[16, Lem. 9.4]"); no bibliographic data consulted.
- **S13. Zhang "[49, Theorem 1.3.5]" (Northcott property for Gross–Schoen heights over
  projective bases).** `secondary only`: through P11 §1.1; no bibliographic data consulted.

### Abstract/metadata only

- **M1. Bouali, *Complex vs etale Abel Jacobi map for higher Chow groups and algebraicity of the
  zero locus of etale normal functions*, arXiv:2211.15317v11.** Abstract and first introduction
  paragraph, from the cached PDF text (cache `arXiv:2211.15317`, SHA-256
  `d5da8a01c444cf5de7f7f7918c647d857897db191ccbcf268c9e04379789f10e`).
- **M2. Brosnan–Pearlstein, *On the algebraicity of the zero locus of an admissible normal
  function*, arXiv:0910.0628v3.** Abstract and Theorem 1.2 (cache `arXiv:0910.0628`, SHA-256
  `bf9ab1fa941d78cccaa5c4d01936fb043f0486b28d3bd75aa16b930123b39ba5`).
- **M3. Saito, *Normal functions and spread of zero locus*, arXiv:1304.3923v3.** Abstract and
  first introduction paragraph (cache `arXiv:1304.3923`, SHA-256
  `cb2f34ca46bb6bb8249c9a75b54883708e5808973f4948cbcd0d7c727b7a2524`).
- **M4. Laga–Shnidman, *Vanishing criteria for Ceresa cycles*, arXiv:2406.03891v2.** Abstract
  (cache `arXiv:2406.03891`, SHA-256
  `07ce53369c2bb9af56e552c0e93ae84a736c418ae23c2ad67703ef2f99ea8e6a`). The abstract states a
  bound on torsion orders over number fields of bounded degree for Picard curves.
- **M5. Lupoian–Rawson, *Ceresa cycles of `X_0(N)`*, arXiv:2501.14060v3.** Abstract (cache
  `arXiv:2501.14060`, SHA-256
  `074132762382fd9de412c6ddf42963ff1a930007630c934821140af9e6ec7f87`): "there are finitely many `X_0(N)` with torsion Ceresa cycle"; a sequence
  of curves, not a family over a base.
- **M6. Eskandari–Murty, *On unipotent radicals of motivic Galois groups*, arXiv:2201.05708v1.**
  Abstract and §1.1 (cache `arXiv:2201.05708`, SHA-256
  `db02f6303b584be5e0762933c8461d5c5d5896fc67c068179e0a943534be0131`).
- **M7. Hain, *Rational points of universal curves*, arXiv:1001.5008v3.** Table of contents only
  (cache `arXiv:1001.5008`, SHA-256
  `4ec07f8b3295b1c9714961b0c4a31ae4643349435a55281c0ebc902dc6939fde`).
- **M8. Salehi Golsefidy–Varjú, *Expansion in perfect groups*, arXiv:1108.4900v3.** arXiv API
  title record only.
- **M9. Kahn, *Albanese kernels and Griffiths groups*, Tunisian J. Math. 3 (2021), no. 3,
  589–656, DOI 10.2140/tunis.2021.3.589.** OpenAlex abstract; data from Crossref. Non-vanishing
  in `Griff(C × S)` "for infinitely many members of the pencil".
- **M10. Achter–Casalaina-Martin–Vial, *Normal functions for algebraically trivial cycles are
  algebraic for arithmetic reasons*, Forum Math. Sigma 7 (2019), DOI 10.1017/fms.2019.34.**
  OpenAlex abstract; data from Crossref.
- **M11. Akman, *Finiteness of torsion loci and normal functions arising from cycles on Hadamard
  products*, dissertation, Washington University in St. Louis, 2026, DOI 10.7936/3qn4-je67.**
  OpenAlex abstract (A-polynomials, Zilber–Pink; higher cycles). Not about rational parameters
  of a cycle family, per the abstract.
- **M12. Tamagawa, *Specialization of ℓ-adic representations of arithmetic fundamental groups
  and applications to arithmetic of abelian varieties*, in *Algebraic geometry: Salt Lake City
  2015*, DOI 10.1090/pspum/097.2/01716.** zbMATH author summary (Zbl 1451.14099): includes
  "specialization results for first cohomology groups" with Saïdi.
- **M13. Acuña–Akman–Kerr, *Real regulator maps with finite 0-locus*, arXiv:2407.10392v2.**
  arXiv API title record only.
- **M14. Charles, *Progrès récents sur les fonctions normales*, arXiv:1301.7235v1.** Title
  record; the PDF was fetched (cache `arXiv:1301.7235`, SHA-256
  `42aafadce23de95fa2d614f596f613ae4f1758726599f49fe75f866b64077ffb`) and **not read**.

## Coverage statement

**NOT COVERED (could not access, or not attempted; licenses nothing):**

1. **MathSciNet.** A publications-search URL redirected to an institutional sign-in page
   (`connect.liblynx.com/wayf`). Every novelty-type sentence keeps "to our knowledge".
2. **Google Scholar.** Not attempted; blocks automated access.
3. **Crossref citing lists.** Counts only; the Crossref sets were not screened.
4. **Published versions** of P1–P7 and P12; all were read as preprints or author copies.
5. **Unread parts of the central sources:** Cadoret §2.4, §2.7–2.8, §3, §4.1–4.3 (including the
   exact hypotheses (SS), (I), (P) for motivic `V` and the complete statement of 4.4.2);
   Cadoret–Tamagawa I §§2–5 and II §§2–5.1; Ellenberg–Hall–Kowalski §§3–5 and appendices.
   Whether the `Sym^5 ℰ[7](−2)` extension satisfies Cadoret's hypotheses was **not checked**.
6. **Sources reached only at second hand:** Silverman 1983, Ribet 1976/1979, Hindry, Terasoma,
   Serre, André 1992, Jannsen, Bloch–Esnault, Schoen 2000, Cadoret–Tamagawa *Genus of abstract
   modular curves*, Zywina, Zhang.
7. **Named in the task and not consulted:** Green–Griffiths; Qiu–Zhang (named only inside
   Laga–Shnidman); Brosnan–Pearlstein and Saito beyond abstracts; Hain 2011 beyond its contents;
   Bogomolov and Serre on homotheties beyond Jossen's citation; Néron's specialization theorem.
8. **Literatures not searched:** Kolyvagin-type and Euler-system arguments (Chebotarev applied to
   mod-`p` Abel–Jacobi classes of Heegner cycles; Galois groups of the fields cut out by such
   classes); `p`-adic families (Hida/Coleman) beyond noting the titles; Saïdi–Tamagawa on
   specialization of first cohomology and "discrete Selmer groups"; Ambrosi's positive-
   characteristic uniform open image theorem; expansion in perfect or non-semisimple groups
   beyond one title; forward citations of Silverman 1983, Jossen, Gao–Zhang, Laga–Shnidman.
9. **zbMATH result lists longer than the display bound** (two queries, see Z1) were screened
   only on the displayed records.

**Searched and found nothing (licenses a negative within the stated domain):**

1. arXiv abstracts, queries of A1: no abstract combines an Abel–Jacobi class or normal function
   with Hilbert irreducibility, thin sets, a mod-`ℓ` or `ℓ`-adic monodromy statement in a
   family, or Faltings on a torsor curve, other than Charles and Bouali.
2. zbMATH Open, queries of Z1: the only records combining normal functions or Abel–Jacobi maps
   with Hilbert irreducibility or Galois specialization are Charles 2010 and Hain–Matsumoto
   2005.
3. Citing sets of Ellenberg–Hall–Kowalski, Cadoret–Tamagawa I, Charles, Hain–Matsumoto,
   Kerr–Tayou and Cadoret 2021 (OpenAlex and Semantic Scholar unions, titles only): no work
   applying expansion/gonality or uniform open image results to Abel–Jacobi classes other than
   Cadoret 2021; no mod-`ℓ` torsor finiteness result for a cycle family.

These negatives are title/abstract-level. They do not exclude a statement inside a paper whose
title and abstract do not advertise it; Cadoret 2021 itself was invisible to the arXiv search.

**Cache.** Added by this audit: `arXiv:1008.3675`, `arXiv:2601.11805`, `arXiv:0902.1948`,
`arXiv:2211.15317`, `arXiv:0910.0628`, `arXiv:1304.3923`, `arXiv:0904.0235`, `arXiv:2406.03891`,
`arXiv:1301.7235`, `arXiv:math/0306037`, `arXiv:1001.5008`, `arXiv:1107.5259`,
`arXiv:2201.05708`, `10.1215/00127094-1812954`, `10.1215/00127094-2323013` (the last two are
author preprints, flagged as such in their cache titles). API responses were not cached.

## Recommended claim-ledger wording

No ledger row exists for C1377; rows come first, then quotation. The claims are still under red
team, so every row is conditional on the mathematics surviving.

- **Row R1 (object; no novelty).** "The relative `ℓ`-adic Abel–Jacobi class of a family of
  homologically trivial cycles, as an extension of lisse sheaves on the base compatible with
  base change, is standard (Hain–Matsumoto §4.1; Charles; Cadoret §4). We use its reduction
  modulo 7."
- **Row R2 (monodromy; no novelty).** "The passage from a nonzero class with irreducible linear
  monodromy to full translation part is the finite-coefficient form of a standard argument
  (Ribet's Kummer theory with Sah's lemma, cf. Jossen Theorem 6.2; Kerr–Tayou Corollary 2.9 for
  normal functions)."
- **Row R3 (finiteness; comparison mandatory).** "Cadoret [Contemp. Math. 767 (2021)] proves,
  for a curve over a finitely generated field and under perfectness and no-coinvariant
  hypotheses, that restriction to all but finitely many points of bounded degree is injective on
  a finitely generated subspace of `H^1(π_1(S), V_ℓ)`, with `Q_ℓ` coefficients and, for `ℓ ≫ 0`,
  with `F_ℓ` coefficients, and applies this to the `ℓ`-adic Abel–Jacobi filtration. Our
  statement is an explicit instance at `ℓ = 7` for one family, with the monodromy group and a
  genus bound computed. To our knowledge no explicit fixed-prime instance for a family of cycles
  of codimension greater than one is in the literature. Evidence:
  `notes/C1377/literature-audit.md` (central source read in part from an author copy; MathSciNet
  not covered)."
- **Row R4 (thinness; no novelty for the mechanism).** "Thinness of the exceptional set follows
  from Hilbert's irreducibility theorem in the form used by Serre and Terasoma (cf. Charles;
  Cadoret Fact 2.5.1); thin-set arguments for non-vanishing of cycle classes in one-parameter
  families appear in Shnidman–Sweeting [arXiv:2612.00332, Theorem B]."
- **Row R5 (uniformity; programme only).** "Uniform finiteness for the affine extensions
  attached to Abel–Jacobi classes, in `ℓ ≫ 0` and at bounded degree, is available from Cadoret
  2021 via Ellenberg–Hall–Kowalski and Cadoret–Tamagawa." No "to our knowledge" sentence for the
  uniformity programme; an explicit expansion statement for these towers may be phrased only as
  a question.
- **Heights comparison (wherever "all but finitely many rational parameters" is stated):**
  "Finiteness of rational parameters with torsion Chow class is known by height methods for the
  Ceresa cycle in the bielliptic Picard family (Laga–Shnidman, Theorem 1.4) and on an open
  subset of `M_g` (Gao–Zhang, Theorem 1.1)."
- **Do not write:** "normal function mod `ℓ`" or "residual Abel–Jacobi class" as new notions;
  "first finiteness result for vanishing of Abel–Jacobi classes in a family"; "first application
  of Hilbert irreducibility to Abel–Jacobi classes"; "first application of
  Ellenberg–Hall–Kowalski to affine or Abel–Jacobi towers"; "residual normal function" as a
  name (Hain's term means something else).
- **Before R3 is quoted anywhere:** read Cadoret §3 and §4.1–4.3 in full, against the published
  text if obtainable, and check whether its hypotheses hold for the `Sym^5` extension; if they
  do, state the `7`-adic finiteness as a corollary of Cadoret and present the mod-7 genus bound
  as the explicit refinement.

Surfaces repeating a verdict of this audit: none updated by this task. Surfaces to reconcile
when rows are written: `notes/C1377/index.org`, `notes/C1377/astra-claims.md` (item 5 presents
the uniformity programme without the Cadoret precedent; item 4 without Cadoret or
Cadoret–Tamagawa), the `papers/sym5-griffiths-density` manuscript and its ledger once they
exist, and the lane handoff.
