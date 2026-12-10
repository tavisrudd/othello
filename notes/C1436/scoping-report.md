# C1436 step 1: scoping report for the Lean formalization of icosahedral-cubic-pencil

Date: 2026-12-09. Read-only scoping; no Lean was edited or built. Manuscript read:
`papers/icosahedral-cubic-pencil/icosahedral_cubic_pencil.tex` (released v0.1.0). Proof standard:
the Clebsch series formal standard (`notes/handoffs/2026-07-13-clebsch-lane.md`, section "Formal
standard for the whole series"): every assertion maps to a kernel-checked declaration; no `sorry`,
no `native_decide` or compiled-evaluation axiom, no project axiom or assumed hypothesis; cited steps
are closed by proving them in the form the manuscript uses. Packaging and metadata follow the
`papers/cubic-stabilization-m1/lean/` layout (section 6). Size classes: S under one agent-day,
M several days, L weeks, XL research-scale (needs foundations Mathlib lacks).

## 1. Feasibility verdict

Full series strictness is feasible for the finite and algebraic core (Theorem A items (1)-(3) and
(5), the dictionary identities, Lemma `lem:rational-rho`, the Klein and Fermat locations, the
reduction at 11, the algebraic halves of the modular and CM statements) at roughly 6-9 agent-weeks,
and for most of the arithmetic tier (the curves, an explicit Vélu isogeny, the explicit kappa(P2)
identity over Q(rho), the specialization corollary) at roughly 5-8 further agent-weeks. It is not
feasible for the geometric tier. Theorem B(i)-(ii), Theorem C (`prop:isogeny`), the Siegel-locus
proposition items (2)-(3), the Torelli and Matsumura-Monsky steps, the Hauptmodul as an analytic
statement and the CM-theory inputs of `prop:cm-table` all require objects Mathlib does not have:
coherent sheaves and their moduli on projective varieties, Chern classes, intermediate Jacobians and
Abel-Jacobi maps, Hodge decomposition of smooth projective varieties, abelian varieties and their
isogenies, modular curves as algebraic curves, and the theory of complex multiplication. Each of
these is a multi-month to multi-year foundations project, so the manuscript as written cannot meet
the series standard in full. The narrowest fallback keeps every algebraic and finite step
kernel-proved and isolates the geometry in a small set of explicit hypothesis interfaces (section 4
lists their exact shapes); that fallback contradicts the series clause "no assumed hypothesis
standing in for a proof" and so needs an explicit per-row author decision.

## 2. Claim inventory

Labels are the manuscript's `\label`s. Several theorem-like environments and prose claims carry no
label; for those a semantic label is proposed in brackets (adding it is a manuscript edit and needs
a go-ahead). "Comp" means an exact computation with the named certificate under
`papers/icosahedral-cubic-pencil/verification/`; those certificates are SymPy/PARI scripts with
small JSON/text outputs (they record results and, for Theorem A, the integral matrices), so Lean
must recompute or re-check, not import.

| Label                                  | Statement (one line)                                                                                                         | Proof type                                                                                | Depends on                                    |
|----------------------------------------|------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|-----------------------------------------------|
| [def-pencil] (sec:pencil prose)        | c is PSL2(F5)-invariant (triangle sign constant on the two orbits of triples); odd PGL2(F5) elements negate c                 | in-text + comp `dictionary/dictionary.py`                                                 | none                                          |
| [inv-cubics-pencil] (intro prose)      | the A5-invariant cubic forms on H are exactly the span of s, c                                                               | comp `dictionary.py`                                                                      | def-pencil                                    |
| [model-identity] (sec:pencil prose)    | (h-1)Σx³+6g₃ = hs+3c on H                                                                                                    | comp `dictionary.py`                                                                      | def-pencil                                    |
| `prop:singular`                        | in char 0 the singular members are exactly t=0 (10 nodes), ∞ (6 nodes), ±3/√5 (singular along RNC), ±1/√-3 (5 A₂)           | cited: Paper V `RuddChordal2026` Prop. "Singular members" §5                              | def-pencil                                    |
| [rep-facts] (sec:pfaffian prose)       | faithful irreps of 2.A5 are U, U', Sym³U, V; irreps of A5 are 1,3,3',4,5; H ≅ Sym⁴U                                          | classical, unproved in text                                                               | none                                          |
| `def:presentation` + centre remark     | irreducible X forces central character scalar; presentations with V'≅V are points of P Hom(H,∧²V^∨)                          | in-text (Schur)                                                                           | rep-facts                                     |
| `thm:pfaffian` (1)                     | dim Hom_{2A5}(H,∧²V^∨)=2; integral basis N₀,N∞; Pfaffian identity `eq:pfaffian`; also `eq:binary-pfaffian`, s,c in K,Cat    | comp `theorem-a/theorem_a.py` over Q(ζ₅); `check_modp.py` mod 7 primes                    | rep-facts, def-pencil                         |
| `thm:pfaffian` (2)                     | Pfaffian map `eq:pfaffian-map` has degree 3, onto, Pf never identically 0; every member presented                            | comp (resultant 2¹⁰·3²·5)                                                                 | (1)                                           |
| `thm:pfaffian` (3)                     | fibre cubic, discriminant `eq:discriminant`; branch values exactly t²=9/5, -1/3, simple; counts 2 and 3                      | comp (Wronskian)                                                                          | (2)                                           |
| `thm:pfaffian` (4)                     | monodromy S₃; Galois closure unramified cyclic triple cover of y²=(5t²-9)(3t²+1), j = 71³/2160                               | in-text + comp                                                                            | (3)                                           |
| `thm:pfaffian` char-p clause           | items (1)-(4) over every alg. closed field of char p ≥ 7 (identity over Z[ζ₅,1/30])                                           | in-text                                                                                   | (1)-(4)                                       |
| `thm:pfaffian` (5)                     | smooth member: every equivariant presentation has V'≅V; exactly three presentations                                          | in-text classification (rep theory; P⁴∩Segre non-empty by projective dimension theorem)  | rep-facts, (3), `prop:singular` or `prop:no-smooth-branch` |
| ThmA/ThmB/ThmC (starred, unlabelled)   | introduction restatements of `thm:pfaffian`, `thm:torsor`, `prop:isogeny`+`prop:fermat`+`thm:klein`                         | aliases                                                                                   | those rows                                    |
| `cor:unirational`                      | smooth members are 2A5-equivariantly Pfaffian; with BDZ Thm 3.3 gives A5-unirationality                                      | cited BDZ2026 Thm 3.3                                                                     | (5)                                           |
| `tab:fibres`                           | presentation values ρ for Segre, conference, chordal, five-cusp, Fermat, Klein, z=27 members                                 | comp `theorem_a.py`                                                                       | (3)                                           |
| [rem:singular-members] (unlabelled)    | which members other V' present: Sym³U⊕U, 3⊕3 → chordal; 3⊕3' → Segre or conference                                          | in-text                                                                                   | (5)                                           |
| `rem:chordal-sl2`                      | β=0 gives Q₁, Pfaffian = catalecticant, chordal t=3/√5; outer automorphism acts (ρ,t)↦(-ρ,-t), swaps U,U'                   | in-text + comp                                                                            | (1)                                           |
| `lem:rational-rho`                     | the Gal(k̄/k)-set of presentations with V'≅V is the root set of 3ρ³+9tρ²+9ρ-5t                                              | in-text (descent; S₃ cover has no automorphisms)                                          | (2),(4), rep-facts                            |
| [eq-Rz-facts] (`eq:Rz` prose)          | x₀ generates kernel of 3-isogeny φ:R_z→E_z (Vélu); Galois modules of ker φ, ker φ̂; discriminants; smooth ⇔ smooth member   | comp + cited Vélu                                                                         | none                                          |
| `prop:hauptmodul`                      | j(R_z), j(E_z) formulas; z=(η(τ)/η(3τ))¹² gives j(3τ), j(τ); P¹_z ≅ X₀(3); Fricke z↦729/z                                    | cited RuddFamily/RuddResolvent; comp `modular/modular.py` (q-expansions to q⁴¹)           | eq-Rz-facts                                   |
| [fricke-no-lift] (prose)               | Fricke t↦1/(3t) does not lift to P¹_ρ                                                                                         | in-text                                                                                   | (3)                                           |
| `prop:isogeny`                         | every smooth member over char-0 k: J(X_t) k-isogenous to R_z⁵ (and E_z⁵)                                                     | cited RuddSelmer edge maps, Clemens-Griffiths, Faltings-Chai Prop I.2.7                   | eq-Rz-facts                                   |
| [point-counts] (prose)                 | 7≤p≤23: #X_t(F_p)=1+p+p²+p³-5p·a_p(R_z); fails for untwisted curve                                                           | comp `modular/pointcount.py`, labelled "evidence, not proof"                              | eq-Rz-facts                                   |
| `prop:equivariant-siegel` (1)          | centralizer of A5 in Sp(L_Q) is SL(M); fixed Siegel locus is an upper half-plane                                             | in-text linear algebra                                                                    | rep-facts                                     |
| `prop:equivariant-siegel` (2)          | ppav with pencil-type H₁ is isogenous to E⁵; locus is finite union of modular curves Γ\H                                     | in-text + Jordan-Zassenhaus                                                               | (1)                                           |
| `prop:equivariant-siegel` (3)          | H₁(J(X_t)) is of pencil type; Jacobians fill dense open of one component                                                     | cited Griffiths 1969 residues                                                             | `prop:isogeny`, `prop:hauptmodul`             |
| `prop:z-determined`                    | if irreducible A5's in Aut(X_t') form one class then X_t≅X_t' ⇒ z=z'; Klein has two classes                                  | cited Matsumura-Monsky; in-text Schur                                                     | `thm:klein`                                   |
| `cor:cm-dense`                         | every CM point of X₀(3) except z=-27 is a smooth member with CM Jacobian; infinitely many                                    | in-text from above                                                                        | `prop:isogeny`, `prop:hauptmodul`, `prop:singular` |
| [z5-not-cm] (prose)                    | cusps and z=5 are not CM points; j=2¹⁴/5 not integral                                                                        | in-text + CM integrality                                                                  | `prop:hauptmodul`                             |
| `imp:beauville` (I1)                   | linear Pfaffian presentations ↔ instanton bundles in M₀                                                                     | cited Beauville 2000 Thm B, Props 8.2, 8.5; Beauville 2002 Prop 1.1, Cor 1.3              | none                                          |
| `imp:open` (I2)                        | c₂: M₀ → J^(2) open immersion, image complement of F+F                                                                       | cited Iliev-Markushevich Thm 3.2, Cor 5.1; Druel Cor 2.6; Beauville 2002 Prop 5.2, Cor 6.4 | none                                          |
| `imp:blowup` (I3)                      | c₂: M̄ → J^(2) blow-up along Σ≅F(X); I_ℓ⊕I_ℓ' map onto F+F                                                                   | cited Druel Thm 4.8; Beauville 2002 §6 Thm 6.3                                            | none                                          |
| [functoriality] (prose after I3)       | I1-I3 commute with automorphisms of X ("the sources do not state this")                                                      | asserted, no proof                                                                        | I1-I3                                         |
| `lem:fixed-instantons`                 | A5-fixed points of J^(2) are c₂ of invariant instantons = bundles of presentations with V'=V; distinct ⇒ non-isomorphic     | in-text (no invariant line/pair; H²(A5,C^×)=Z/2; 2A5 perfect)                             | I1-I3, functoriality, (5)                     |
| `prop:no-smooth-branch`                | #presentations = |J^{A5}| = |H¹(A5,H₁(J,Z))|, constant on smooth locus; branch members singular                             | in-text (group cohomology LES)                                                            | `lem:fixed-instantons`, I2, Siegel (3)        |
| [sections-P1-P2] (prose)               | P₁, P₂ ∈ R_z(Q(h)) with the displayed coordinates                                                                            | comp `universal-section/sections.gp`                                                      | eq-Rz-facts                                   |
| `thm:torsor` (i)                       | J(X_t)^{A5} finite étale order 3, Galois module ≅ ker φ̂                                                                    | in-text + ACMV, Clemens-Griffiths, Bloch-Srinivas                                          | `lem:fixed-instantons`, `lem:rational-rho`, (3), eq-Rz-facts |
| `thm:torsor` (ii)                      | c₂ maps three presentations bijectively onto J^(2)^{A5}; simply transitive, Galois-compatible; étale algebra displayed       | in-text                                                                                   | (i)                                           |
| `thm:torsor` (iii)                     | over Q(h) class of Pres is ±κ_φ̂(P₂), non-zero; κ_φ̂(P₁) ≠ ±κ_φ̂(P₂)                                                         | comp `generic.gp`, `specialize.gp` (h=3,7)                                                | (ii), sections-P1-P2                          |
| `cor:specialization`                   | for rational h₀≠0 the two étale algebras agree; if a field then R(Q)/φ̂(E(Q)) ≠ 0                                           | in-text (finite étale over normal base)                                                   | (iii)                                         |
| `rem:p2-origin`                        | D_h's eight Q(h)-points map to ±P₁, ±P₂                                                                                      | cited RuddFamily + comp                                                                   | sections-P1-P2                                |
| `prop:golden`                          | for the 20 gluing kernels of RuddSixAxis, J^{A5}=Z/3 for 2 golden, Z/6 for 3 rational points; so gluing is golden           | cited RuddSixAxis Lem/Prop; comp `modular/lattice.py` (Smith normal forms)                | `thm:torsor` (i)                              |
| `prop:cm-table` + `tab:cm`             | members where R_z, E_z both CM by class-number-one orders are exactly the six table rows                                     | in-text + comp `modular.py` (13 discriminants; resultants)                                | `prop:hauptmodul`                             |
| [cm-table-prose]                       | Fricke image of the conjugate pairs is the complex conjugate; smooth members in table have CM Jacobians                      | in-text                                                                                   | `prop:cm-table`, `prop:isogeny`               |
| `prop:fermat`                          | X_t ≅ Fermat ⇔ z=-3                                                                                                          | in-text + comp `modular/fermat.py`; Aut(Fermat)=T⋊S5; H¹(A5,T)=F₃ via Shapiro             | rep-facts, MM (implicit)                      |
| `thm:klein`                            | Klein's cubic ≅ X_t ⇔ z=5±8√-11; members 9s±(4±√-11)c                                                                        | comp `klein/klein.py` over Q(ζ₁₁); cited Adler 1978 (Aut = PSL2(F11))                    | rep-facts                                     |
| `prop:klein-11`                        | Klein members integral at √-11, reduce to chordal 9s±4c; z²-10z+729 ≡ (z-5)²; 2s+7c is one                                   | comp `prime11/prime11.py`                                                                 | `thm:klein`                                   |
| [klein-good-reduction] (prose)         | Klein cubic has good reduction away from 11; torsor trivial over Q(√-11)                                                     | cited DLR2017 §4.5.2, Okazaki-Yamauchi Prop 2.1; `tab:fibres`                             | `thm:torsor`                                  |
| [z27-member] (subsection prose)        | z=27 smooth, j(R₂₇)=54000, CM by Z[√-3]; not Fermat; Jacobians not isomorphic as ppav (Torelli)                             | comp `modular/cm27.py`; cited Clemens-Griffiths                                           | `prop:fermat`, `prop:isogeny`                 |
| [rem:hartlieb] (unlabelled)            | the unique A5 in C₃×S₅ acts on C⁵ as 4⊕1                                                                                     | in-text                                                                                   | rep-facts                                     |
| [conclusion-generalization] (sec:open) | for any finite G fixing no line/pair of lines with H³(X,Q)^G=0, Schur-cover presentations form a torsor under H¹(G,H₁(J,Z)) | asserted "the same proof shows"                                                            | Theorem B proof                               |

Formally ambiguous statements (need an agreed formal reading before coding):

1. ThmA/ThmB/ThmC are starred and unlabelled; the claim map needs either labels or an explicit
   alias rule to their numbered counterparts.
2. `thm:pfaffian` (1) and (5): "the binary icosahedral group" over an arbitrary algebraically closed
   field must be fixed as a concrete group (for example the subgroup of SL2(k) generated by two
   explicit matrices over Z[ζ₅,1/5], plus a kernel proof that it has order 120 and is isomorphic to
   SL2(F5)). (5) quantifies over all six-dimensional representations, so it needs the full irrep
   classification, not only the explicit model.
3. `thm:pfaffian` (4): "unramified cyclic triple cover of a genus-one curve" is a statement about
   curves; a Lean version would be about function fields and places.
4. `thm:torsor` (ii) "compatibly with the Galois action" uses a Galois action on J^(2) that the proof
   deliberately avoids defining ("only differences are transported").
5. [functoriality] is asserted without source; under the series standard it is an unproved step.
6. `prop:equivariant-siegel` (2) "finite union of modular curves" and `cor:cm-dense` "infinitely many
   explicit cubic threefolds" have no fixed formal reading.
7. [conclusion-generalization] is a mathematical assertion in the conclusion with an unspecified
   Schur cover and "if there are any"; the claim map must either cover it (it is exactly the abstract
   affine-fixed-point lemma of section 4, which is cheap) or the author must declare it a remark.
8. [point-counts] is labelled evidence in the manuscript but is a finite mathematical assertion; the
   series standard still requires it to map to a kernel-checked declaration.

## 3. Existing Lean coverage

Mathlib (repo pin `571b8a8e`, Lean v4.32.0-rc1; the same modules exist at tag v4.36.0):

- Present and usable: `Matrix.det`; `Polynomial.resultant` and `Polynomial.discr`
  (`RingTheory/Polynomial/Resultant/Basic.lean`); `Cubic` and its discriminant
  (`Algebra/CubicDiscriminant.lean`); `Polynomial.Gal` (`FieldTheory/PolynomialGaloisGroup.lean`);
  `IsCyclotomicExtension`, `NumberTheory/NumberField/Cyclotomic/*`, `Zsqrtd`, `AdjoinRoot`;
  `WeierstrassCurve` with `j`, variable changes, `Affine.Point` with its `AddCommGroup` instance,
  division polynomials, `IsomOfJ`, `ModelsWithJ`; group cohomology with low degrees, long exact
  sequence, Shapiro's lemma, Hilbert 90 (`RepresentationTheory/Homological/GroupCohomology/*`);
  representations, Maschke, `FDRep`, Schur, character orthonormality `char_orthonormal` (needs
  `Invertible (card G)` and algebraic closure); `alternatingGroup` simplicity and maximal subgroups;
  Smith normal form over a PID (`LinearAlgebra/FreeModule/PID.lean`); Dedekind η, the discriminant
  modular form Δ with its S and T transformations, level-one dimension formula, Eisenstein series,
  q-expansions; Nullstellensatz; tactics `ring`, `linear_combination`, `decide`, `norm_num`.
- Absent: Pfaffians; isogenies of elliptic curves, Vélu formulas, dual isogeny, Weil pairing, Kummer
  descent maps; the analytic j-function, Γ₀(N)-modular functions beyond level one, X₀(N) as a curve,
  Hauptmoduln, modular polynomials; complex multiplication and class-number-one classification;
  abelian varieties, complex tori as varieties, Siegel space; intermediate Jacobians, Hodge
  decomposition of projective varieties, Griffiths residues; coherent sheaves on Proj in usable form,
  moduli of sheaves, Chern classes, blow-ups; automorphisms of hypersurfaces; ramification and genus
  of function fields; character tables or the theorem Σ(dim)² = |G| for a completeness check of an
  irrep list.

This repository:

- `lean/RelativeConicArcs/GoldenCommutatorPfaffian.lean` defines the 6×6 Pfaffian `pfaffianSix` by
  the fifteen-matching expansion over any commutative ring, and
  `lean/RelativeConicArcs/GoldenCommutatorDeterminant.lean` proves `det_eq_pfaffianSix_sq`. Small
  and Mathlib-only in substance; copy or re-prove locally (S).
- `lean/RelativeConicArcs/IcosahedralFaceAxes.lean` and `GoldenResidueAlgebra.lean` show the series
  pattern for quadratic fields: kernel `decide` in `Zsqrtd`, then transport along the unique ring
  map to any ring containing √5. Same pattern serves Z[ζ₅] and Z[ζ₁₁].
- Large finite identities in Papers I-III are discharged without `native_decide` by generated,
  module-sharded leaves (for example `~/src/lean/finitegeom-clebsch-q11-certificates`: a
  definitions-only base, a fast table evaluator bridged by a proved lemma such as
  `pointAction_eq_fast`, one kernel `decide` per leaf module, a light aggregator). Some Clebsch
  modules in `lean/RelativeConicArcs` still use `native_decide`
  (`ClebschWittHadamardExtendedCode.lean`, `ClebschTensorBridge.lean`, others); they are outside this
  paper and are a pattern to avoid.
- `papers/cubic-stabilization-m1/lean` (same Mathlib pin) already has a six-point PSL2(F5) action
  (`GraphLattices/SixPointProjectiveSpecialLinearAction.lean`, `AlternatingFiveIdentification.lean`)
  and the six-axis lattice model of `RuddSixAxis2026` (`GraphLattices/SixAxis*`, including
  `SixAxisTwoPrimaryExoticSelection.lean`), relevant to `prop:golden`.
- `lean/CubicThreefolds/` is empty; nothing in the repo models cubic threefolds geometrically.

## 4. Route and cost per row

Route column: the full-strictness route first; "fallback" only where strictness is XL.

### Tier 1: finite and algebraic

| Row                                   | Formal statement shape and route                                                                                                                                                                                                                         | Size  | Main risk                                                                  |
|---------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------|----------------------------------------------------------------------------|
| def-pencil, model-identity            | s, c : MvPolynomial (Fin 6) ℤ; A5 as the subgroup of `Equiv.Perm (Fin 6)` generated by two explicit permutations of P¹(F5) (copy from m1); invariance under generators by `ring`/`decide`, closure by `Subgroup.closure_induction`; model identity by `ring` | S     | none                                                                       |
| inv-cubics-pencil                     | over any field with 2,3,5 invertible: invariant cubic forms on the sum-zero hyperplane = span{s,c}; linear system on the cubic monomials, rank certificate (explicit left inverse) checked by `decide` over ℚ or Z[1/30]                                  | M     | statement over arbitrary char needs a uniform rank certificate             |
| rep-facts                             | 2A5 as explicit generated subgroup of SL2(Z[ζ₅,1/5]) mapped to SL2(k); order 120 and ≅ SL2(F5) by kernel enumeration in a computable model of Z[ζ₅]; H ≅ Sym⁴U by the explicit intertwiner λ_ω (det norm 2⁸5¹⁰); irrep list complete via Σdim²=120, which needs a Mathlib-level theorem (regular representation decomposition) | L     | completeness of the irrep list is the only non-routine piece               |
| `thm:pfaffian` (1)                    | N₀, N∞ explicit; equivariance = matrix identities for two generators (`decide` in computable Z[ζ₅] or `linear_combination` with the cyclotomic relation); dim = 2 by an explicit rank certificate or a Reynolds projector factorization P = A·B, B·A = I₂ over Z[ζ₅,1/30]; `eq:binary-pfaffian` by `ring` with copied `pfaffianSix`; s, c in K, Cat over Z[ζ₅]; transport to any field of char 0 or p≥7 containing ζ₅ via the ring map | M     | size of the Z[ζ₅] rank certificate; elaboration memory (shard leaves)     |
| `thm:pfaffian` (2)                    | Bézout certificate u·num+v·den = 2¹⁰3²5 by `linear_combination`; onto: fibre cubic has leading coefficient 3, root exists over an algebraically closed field                                                                                              | S     | none                                                                       |
| `thm:pfaffian` (3), `tab:fibres`      | `Cubic.discr` or `Polynomial.discr` equals `eq:discriminant` by `ring`; double root ⇔ disc = 0 (Mathlib `Cubic.discr_ne_zero_iff_roots_nodup`); fibre cardinalities from root multiplicities; table rows by explicit roots                                 | S-M   | API for counting distinct roots of a cubic                                 |
| `thm:pfaffian` (4)                    | Galois group of the fibre cubic over k(t) is S₃: irreducible over k(t) and discriminant non-square in k(t) (degree argument), then Gal ≅ S₃ (build small lemma); j(71³/2160) of the quartic model via an explicit Weierstrass transformation (`ring`). "Unramified" over the genus-one curve needs function-field ramification theory (absent): strict L-XL; fallback: prove the algebraic form that the fibre cubic over k(t,y) is cyclic (discriminant becomes a square) and that its splitting field has no place of ramification over the explicit finite set of candidate places via local discriminant computations | M + L | ramification for function fields is not in Mathlib                         |
| char-p clause                         | instantiate all of (1)-(4) over any field where 30 is invertible and ζ₅ exists (the route above is already ring-uniform)                                                                                                                                  | S     | none once (1) is ring-uniform                                              |
| `thm:pfaffian` (5), [rem:singular-members] | from rep-facts: enumerate six-dimensional V' with central character; for each, Hom(5, ∧²V') computed explicitly; when 5 occurs once the equivariant N is unique up to scale, so its Pfaffian is an explicit cubic and an explicit singular point replaces the projective dimension theorem; smooth members then only V≅V'                                    | L     | rides on rep-facts completeness; definition of "smooth" (gradient on k̄^5) |
| `prop:singular`                       | strict: for t outside the six values, Nullstellensatz certificates x_i^N·t(5t²-9)(3t²+1) ∈ Jacobian ideal over ℤ[t] (cofactors generated, checked by `linear_combination` in sharded leaves); singular points of the six members explicit; types: node and A₂ by Hessian-rank/cubic-term criteria, chordal locus = explicit RNC | L     | cofactor size unknown; A₂ type needs a local-algebra criterion            |
| `def:presentation` centre remark      | block-diagonal Pfaffian factorization; Schur on V                                                                                                                                                                                                         | S     | none                                                                       |
| `rem:chordal-sl2`, [fricke-no-lift]   | explicit substitutions; outer automorphism matrix; branch set not stable under t↦1/(3t)                                                                                                                                                                  | S-M   | none                                                                       |
| `lem:rational-rho`                    | define the Galois action on P Hom(H,∧²V^∨) by coefficientwise σ composed with the explicit intertwiner V^σ≅V for the generator ζ↦ζ² of Gal(Q(ζ₅)/Q); prove the map (a:b)↦ρ intertwines it with σ on roots (finite identity); avoids the abstract descent argument | M     | getting a clean definition of "Galois set of presentations"                |
| `prop:fermat` forward                 | explicit A4-eigenform ℓ, Σℓ_i³ = member h=-√-3 over Q(ζ₁₅) or Q(ζ₅,√-3) by computable-ring `decide`                                                                                                                                                      | S-M   | field size                                                                 |
| `prop:fermat` converse                | needs Aut(Fermat cubic) = μ₃⁵/μ₃ ⋊ S₅ (projective linear automorphisms preserving Σx³: provable algebraically, M-L) plus Matsumura-Monsky (all automorphisms linear; see Tier 3); complements via H¹(A5,T) with Mathlib Shapiro and a hand-built complements↔H¹ lemma (M) | L     | Matsumura-Monsky; complements-H¹ correspondence not in Mathlib             |
| `thm:klein` location                  | Weil representation matrices over a computable Z[ζ₁₁][1/11]; projective relation; A5 generators g, g'; intertwiner P; pulled-back cubic equals member with (z-5)²=-704, all by sharded kernel `decide`                                                    | M     | kernel time for degree-10 cyclotomic arithmetic; shard by monomial         |
| `thm:klein` exactness                 | two conjugacy classes of A5 in PSL2(F11) (finite enumeration, M); "a subgroup determines the member up to t↦-t" (Schur, M); Aut(Klein) = PSL2(F11) is Adler 1978: strict route = Matsumura-Monsky plus a linear-automorphism computation (L-XL)                | M + L-XL | Adler's theorem                                                         |
| `prop:klein-11`                       | arithmetic in F11 and in Z[(1+√-11)/2] by `decide`                                                                                                                                                                                                       | S     | none                                                                       |
| [rem:hartlieb]                        | character of the unique A5 in C₃×S₅ on C⁵ is that of 4⊕1 (finite character computation)                                                                                                                                                                 | S-M   | needs a concrete model of the C₃×S₅ action                                |
| `prop:golden` (lattice part)          | for each of the 20 gluing kernels: overlattice unimodular, A5-stable, and {x : (g-1)x ∈ L}/L ≅ Z/3 or Z/6, via Smith-normal-form certificates (U·M·V = D, det U = ±1) checked by `decide`; reuse the m1 six-axis model                                   | S-M   | none; the identification with H₁(J) is Tier 3                             |
| [conclusion-generalization]           | abstract lemma: G acting affinely on an AddTorsor over an abelian group J; non-empty fixed set is a torsor under J^G; with J=V/L, V^G=0, H¹(G,V)=0 gives J^G ≅ H¹(G,L) (Mathlib LES)                                                                       | S-M   | none                                                                       |

Tier 1 total at full strictness: roughly 6-9 agent-weeks, dominated by the irrep-classification
foundation, `prop:singular`, and the A(4) ramification clause.

### Tier 2: arithmetic

| Row                                   | Formal statement shape and route                                                                                                                                                                                                                         | Size  | Main risk                                                                  |
|---------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------|----------------------------------------------------------------------------|
| eq-Rz-facts: curves, discriminants, j | `WeierstrassCurve` over ℚ(z) (or `ℤ[z,1/…]`); Δ and j by `ring`; x₀ is a root of the 3-division polynomial (Mathlib `DivisionPolynomial`)                                                                                                               | S     | none                                                                       |
| eq-Rz-facts: Vélu isogeny             | strict: define φ, φ̂ by explicit rational maps; prove they map points to points (`ring`/`field_simp`), send O to O, and are additive by case analysis on Mathlib's addition formulas (generic case by `linear_combination` with generated cofactors; doubling, inverse, kernel cases separately); φ̂∘φ = [3] on x-coordinates | L     | additivity proof size; no morphism-to-homomorphism theorem in Mathlib      |
| eq-Rz-facts: kernel Galois modules    | ker φ = {O, (x₀,±y₀)} with y₀² = 108²d³(z+27): Galois character of d(z+27); ker φ̂ explicit 3-torsion on E_z, character of -3(z-5)(z+27); ker φ̂ ≅ Hom(ker φ, μ₃) without the Weil pairing by explicit characters                                       | M     | phrasing Galois modules over arbitrary char-0 k                            |
| `prop:hauptmodul` algebraic part      | j-formulas (`ring`), Fricke: j(R_{729/z}) = j(E_z) (`ring`); strict-feasible weaker form: (j(R_z), j(E_z)) satisfies the classical modular polynomial Φ₃(X,Y)=0 (explicit coefficients, `ring`)                                                         | S-M   | large Φ₃ coefficients (fine for `ring`)                                    |
| `prop:hauptmodul` analytic part       | z = (η(τ)/η(3τ))¹² and j(3τ), j(τ): needs analytic j, Γ₀(3) transformation of the η-quotient, valence/uniqueness on X₀(3); Mathlib has η and Δ at level one only: XL. Fallback: prove the algebraic Φ₃ form above and the parametrization of the genus-zero curve Φ₃=0 by z (birationality degree check), dropping τ | XL / fallback S-M | Γ₀(3) modular-function foundations                       |
| [point-counts]                        | strict: kernel point counting over F_p, 7≤p≤23, all members: about 23⁵ evaluations at p=23; needs a proved fast counter (fibre over four coordinates, count roots of a cubic in the fifth by a proved formula) and module sharding by (p,t); a_p(R_z) by direct counting | L     | kernel time; may be impractical without `native_decide`                    |
| [sections-P1-P2], `rem:p2-origin`     | P₁, P₂ satisfy the Weierstrass equation (`field_simp; ring`); the eight points of D_h and the explicit map to R_z (`ring`); the line-parametrization statement from RuddFamily is geometric (Tier 3)                                                    | S     | none for the algebra                                                       |
| `thm:torsor` (iii) explicit part      | Δ(Y) cubic over Q(h) from φ̂ (resultant, `ring`); Δ(Ξ(ρ)) = 0 after substitution h(ρ) (large rational identity, `linear_combination` in shards); irreducibility of Δ over Q(h) by specialization at a rational h₀ where the cubic has no rational root, with a proved specialization lemma | M     | identity size (degree 14 in ρ); specialization lemma                       |
| `thm:torsor` (iii) class statement    | needs Kummer map κ_φ̂ : R(K) → H¹(K, ker φ̂) with continuous Galois cohomology, plus "two Z/3-torsors with isomorphic étale algebras agree up to ±" (finite Galois-set lemma, M); strict route builds κ on Mathlib points over K̄ with Galois action: L                                              | L     | Galois cohomology of profinite groups is thin in Mathlib                   |
| `thm:torsor` (iii) κ(P₁) ≠ ±κ(P₂)     | at h=3,7: two explicit cubic fields differ (discriminant ratio non-square or no common root); specialization of κ                                                                                                                                         | M     | specialization of κ                                                        |
| `cor:specialization`                  | strict direct route: for rational h₀ ≠ 0, Ξ specializes where its denominator is non-zero; separately handle roots ρ₀ hitting the denominator; isomorphism of cubic étale algebras by explicit maps; "R(Q)/φ̂(E(Q)) ≠ 0" from the descent map                | M-L   | exceptional ρ₀; avoiding normalization theory                              |
| `prop:cm-table` algebraic part        | given the 13 class-number-one j-values and the conductor relation, resultants pin down the six rows (`ring`/`decide`)                                                                                                                                      | S-M   | none                                                                       |
| `prop:cm-table` CM part, [z5-not-cm], [z27-member] CM | needs: the class-number-one discriminant list (Heegner-Baker-Stark), j-values of CM orders, CM ⇔ j equals such a value, CM j-invariants are integral, related orders under 3-isogeny: XL. Fallback: hypothesis giving the 13 pairs (D, j_D) and the iff | XL / fallback S | no CM theory in Mathlib                                        |
| [cm-table-prose]                      | Fricke image = complex conjugate for the two pairs (`ring`/`norm_num` in Q(√-11), Q(√-2))                                                                                                                                                                | S     | none                                                                       |

Tier 2 total: strict-feasible rows about 5-8 agent-weeks (Vélu additivity, Kummer map and point
counts dominate); the analytic Hauptmodul and CM-theory rows are XL.

### Tier 3: geometric imports

Every row below is XL at series strictness. The fallback named is the narrowest explicit hypothesis
that lets all downstream algebra be kernel-proved; adopting it needs an author waiver of the series
"no assumed hypothesis" clause.

| Row                                              | Foundations missing for the strict route                                                                                                         | Narrowest fallback (exact hypothesis shape)                                                                                                                                                                                                                                                                                         | Fallback size |
|--------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|
| I1, I2, I3, [functoriality], `lem:fixed-instantons`, ACMV, Bloch-Srinivas | coherent sheaves on a projective threefold, stability, moduli spaces, Chern classes, Abel-Jacobi map, intermediate Jacobian, blow-ups, Galois models | one structure `PresentationTorsorInput t`: an abelian group J, an `AddTorsor J J₂`, an A5-action on J by automorphisms and an affine A5-action on J₂ with that linear part, an injective map c₂ from the Tier 1 presentation set Pres(t) (roots of the fibre cubic) to J₂ whose image is exactly the A5-fixed set, and a Gal(k̄/k)-action on J commuting with A5 such that c₂(σp) - c₂(σp') = σ(c₂p - c₂p') | S-M |
| `prop:no-smooth-branch`                          | the above plus a local system H₁(J,Z) over the smooth locus                                                                                     | J ≅ V/L with L ≅ Z¹⁰ an A5-lattice, V = L⊗ℝ with V^{A5} = 0, and L_t ≅ L_{t'} as A5-lattices for all smooth t, t'. With it, |H¹(A5,L)| constant and the branch-members-singular conclusion are kernel-proved (Mathlib LES + Tier 1)                                                                                                     | S-M |
| `thm:torsor` (i), (ii)                           | as for I1-I3                                                                                                                                     | none beyond `PresentationTorsorInput`: |J^{A5}| = 3, torsor structure, sign-of-affine-permutation = linear part on F₃, Galois character = discriminant character (`Polynomial.Gal` + sign), J^{A5} ≅ explicit ker φ̂ as Galois modules are all kernel-proved                                                                     | M |
| `prop:isogeny` (Theorem C first sentence)        | abelian varieties, isogenies, Albanese of the Fano surface, Faltings-Chai extension over normal base, the RuddSelmer edge maps                   | the hypothesis would be the statement itself (J(X_t) k-isogenous to R_z⁵); no algebra remains to prove, so the row would be uncovered; no useful fallback                                                                                                                                                                     | none |
| `prop:equivariant-siegel` (1)                    | none (linear algebra)                                                                                                                            | strict: Schur over ℚ for absolutely irreducible H, invariant alternating forms b⊗θ, stabilizer SL(M), complex structures commuting with A5 = 1⊗ι, positivity ⇔ upper half-plane: kernel-proved at M                                                                                                                       | M (strict) |
| `prop:equivariant-siegel` (2)                    | complex tori and abelian varieties, Jordan-Zassenhaus, arithmetic subgroups                                                                      | prove the lattice form: with I = 1⊗ι, L contains Λ₀⊗M_Z of finite index (an isogeny of complex tori stated as a finite-index lattice inclusion compatible with complex structures, M); finiteness of lattice classes as a hypothesis (Jordan-Zassenhaus)                                                                     | M |
| `prop:equivariant-siegel` (3)                    | Hodge decomposition, Griffiths residues, period maps                                                                                             | hypothesis H^{2,1}(X_t) ≅ H as A5-representations and H³ = H^{2,1}⊕H^{1,2} with conjugation; deduce H³(X_t,Q) ≅ H_Q⊗Q² (M); non-constancy of the period map rests on `prop:isogeny`                                                                                                                                    | S-M |
| `prop:z-determined`, [z27-member] Torelli         | automorphisms of hypersurfaces (Matsumura-Monsky), Clemens-Griffiths Torelli                                                                     | hypothesis: every isomorphism X_t ≅ X_t' of smooth members is induced by g ∈ PGL5(ℂ) carrying the form of X_t to a multiple of that of X_t' (Matsumura-Monsky in the used form); normalizer of irreducible A5 in PGL5 = PGL2(F5) and t' = ±t then kernel-proved (Aut(A5) = S5 by finite computation). Torelli as hypothesis "isomorphic ppav Jacobians ⇒ isomorphic cubics" | M |
| `thm:klein` exactness, `prop:fermat` converse     | Adler 1978; Matsumura-Monsky                                                                                                                     | Matsumura-Monsky hypothesis above, plus either a proved linear-automorphism computation (L) or a hypothesis "the projective linear automorphism group of Klein's cubic is the image of the Weil representation"                                                                                                             | M (+L)   |
| `cor:unirational`                                | equivariant unirationality, BDZ Thm 3.3                                                                                                          | map the row to `thm:pfaffian` (5); the BDZ consequence stays a cited remark with no Lean content                                                                                                                                                                                                                         | S |
| `cor:cm-dense`, [z5-not-cm], [z27-member] CM     | CM theory, `prop:isogeny`                                                                                                                        | CM hypothesis of Tier 2 plus `prop:isogeny`; algebra (z = 5 has j = 2¹⁴/5) kernel-proved                                                                                                                                                                                                                                 | S |
| `prop:golden` (identification)                   | H₁ of the intermediate Jacobian; RuddSixAxis geometric identification                                                                            | hypothesis: H₁(J(X_t),Z) ≅ one of the 20 overlattices as A5-lattices; selection of the golden points then follows from Tier 1 lattice part and |J^{A5}| = 3                                                                                                                                                                   | S |
| [klein-good-reduction], `rem:p2-origin` geometry | smooth reduction of hypersurfaces; Fano surfaces of lines                                                                                       | good reduction is checkable as a finite smoothness certificate over Z[1/11] (Nullstellensatz certificate, M-L, strict-feasible); the lines parametrization stays cited                                                                                                                                                       | M-L |

Tier 3 at strictness: XL (multi-year foundations). Tier 3 with fallbacks: about 2-3 agent-weeks,
mostly the deductions, not the hypothesis statements.

## 5. Gap list

Rows that cannot meet the series standard without foundations Mathlib lacks:

1. `imp:beauville`, `imp:open`, `imp:blowup`, [functoriality], `lem:fixed-instantons`,
   `thm:torsor` (i)-(ii): need moduli of sheaves, Chern classes, Abel-Jacobi maps, intermediate
   Jacobians, blow-ups, and the ACMV Galois models.
2. `prop:no-smooth-branch`: needs the local system H₁(J,Z) over the smooth locus (Hodge theory and
   families).
3. `prop:isogeny` (Theorem C's first sentence): needs abelian varieties, isogenies, Albanese of Fano
   surfaces, Faltings-Chai.
4. `prop:equivariant-siegel` (2)-(3): complex tori and abelian varieties, Jordan-Zassenhaus,
   Griffiths residues.
5. `prop:z-determined`, `prop:fermat` converse, `thm:klein` exactness, [z27-member] Torelli:
   Matsumura-Monsky, Adler, Clemens-Griffiths Torelli.
6. `prop:hauptmodul` analytic half and the τ-statements: modular functions for Γ₀(3), X₀(3).
7. `prop:cm-table` CM half, `cor:cm-dense`, [z5-not-cm], [z27-member] CM: CM theory and the
   class-number-one classification (Heegner-Baker-Stark).
8. `cor:unirational`: equivariant unirationality.
9. `thm:pfaffian` (4) "unramified": ramification theory of function fields (L-XL, borderline).

Rows strict-feasible but with real risk: [point-counts] (kernel time without `native_decide`),
`prop:singular` (certificate size), rep-facts completeness (a Mathlib-level theorem to build),
Vélu additivity and the Kummer map (L each).

Ambiguous formal statements: listed at the end of section 2.

## 6. Packaging and metadata

Layout (modelled on `papers/cubic-stabilization-m1/lean/`):

- `papers/icosahedral-cubic-pencil/lean/lakefile.toml`: package `IcosahedralCubicPencil`, one
  `[[require]] mathlib` pinned by rev, a library whose roots are the modules under
  `TavisRuddFiniteGeom.Papers.IcosahedralCubicPencil.*` plus the thin entry
  `TavisRuddFiniteGeom.Papers.IcosahedralCubicPencil.PaperInterface`, and a second library
  `IcosahedralCubicPencilVerification` rooted at `...IcosahedralCubicPencil.Verification.AxiomAudit`.
- `lean-toolchain`, `lake-manifest.json`, `flake.nix`/`flake.lock` (elan, git, gmp as in m1),
  `README.md` (reviewer entry point, axiom audit, trust boundary, build and check commands; no
  internal workflow vocabulary, per `lean/AGENTS.md` referee-facing rules and the public README rule
  in `notes/export-and-mirror-conventions.md`).
- `verification/claims.json`: one row per theorem-like environment keyed by manuscript label
  (fields as in m1: `manuscript_label`, `coverage`, `declarations`, `objects`, `hypotheses`,
  `conclusion`, `cautions`, `statement_digest`, `terminal_digest`), plus a `machinery` bucket with a
  reason per declaration and an exact partition of reviewer terminals vs machinery. Under the series
  standard every row must reach `complete`; m1's `fragment`/`absent`/`conditional_deduction` values
  would only appear for rows the author explicitly waives. The checker requires labels, so the
  unlabelled environments in section 2 (ThmA-C, the two unlabelled remarks) need labels or an alias
  rule; the prose claims ([point-counts], [eq-Rz-facts], ...) are not environments and would be
  invisible to the m1 checker, so the series "every assertion" rule needs either new environments or
  an extension of the checker to prose anchors.
- `verification/expected_axioms.txt` (exact kernel-reported list per terminal; expected
  `propext, Classical.choice, Quot.sound` or a subset), `verification/check_formal_artifact.py`
  with `--source-only` and `--axiom-log` (it already rejects `sorry` and `native_decide`), and
  `refresh_claim_digests.py`, adapted from m1.
- Generated certificate leaves (Z[ζ₅] rank certificates, Pfaffian identity shards, Z[ζ₁₁] Klein
  identity, Nullstellensatz cofactors, Smith forms) under
  `.../IcosahedralCubicPencil/Certificates/`, each with a banner naming its tracked generator, which
  lives with the paper's `verification/` scripts.

Mathlib-only: every route above can live in a package that imports only Mathlib. Shared code wanted:
`pfaffianSix` and `det_eq_pfaffianSix_sq` (copy and re-prove, S); the six-point PSL2(F5) action and
the six-axis lattice model from the m1 package (copy the needed subset under the new namespace,
S-M, or re-derive); the Zsqrtd transport and generated-leaf patterns (patterns only). No route needs
`lean/FiniteGeom`, `RelativeConicArcs` imports, or a `~/src/lean/finitegeom*` package.

Toolchain: latest stable Lean is v4.36.0 (`git ls-remote` on 2026-12-09: newest non-rc tag; v4.37.0
exists only as rc1/rc2). Mathlib tag `v4.36.0` is commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`
("chore: bump toolchain to v4.36.0", 2026-11-16); its CI `Build` jobs succeeded, but the
`Upload to cache` jobs on that commit show as skipped, so availability of the pre-built cache for
that exact rev is unverified (Mathlib's cache is content-addressed and usually populated from the
merge build; confirm through the build queue's cache-restore step, with `--cache-mode require`, at
first build). The elan toolchain `leanprover--lean4---v4.36.0` is already installed on this host.
The repo's `lean/` tree and m1 pin Lean v4.32.0-rc1 with Mathlib `571b8a8e`; a different pin means a
separate Mathlib checkout and olean set (several GB) under the package's `.lake`, on ZFS, not `/tmp`.

Mathlib drift between `571b8a8e` and `v4.36.0`, checked at file level only: every module the routes
need exists at the tag (resultant/discriminant, `Cubic`, Weierstrass affine points, division
polynomials, `IsomOfJ`, group cohomology LES and Shapiro, `Character`, alternating simplicity,
`DedekindEta`, `Discriminant`, `PolynomialGaloisGroup`, `Zsqrtd`). `NumberTheory/ModularForms/Delta.lean`
present at the repo pin is absent from the tag listing (only relevant to the analytic Hauptmodul
route, which is not recommended). Nothing new at the tag closes a gap: still no Pfaffian, isogeny,
Weil pairing, analytic j, X₀(N) or abelian varieties. Declaration-level renames were not checked;
expect small fixes at first elaboration.

`lean/AGENTS.md` constraints on a paper-local package: never run `lake` directly; elaborate with
`lean/scripts/guarded-lean --root papers/icosahedral-cubic-pencil/lean <file>` and build through
`lean/scripts/lean-build-queue.py build|run --lean-root papers/icosahedral-cubic-pencil/lean`;
unknown work uses the `single` profile until a measured profile is added; shard generated
certificates across modules; referee-facing prose and naming rules apply to every file. AGENTS.md
does not forbid a toolchain different from `lean/`, and the queue records toolchain state per root;
the series standard itself says each paper owns its toolchain pins. One issue to raise with the
`build-sys` lane: the queue's lock file is keyed by Lean root (`lock_slug(lean_root)` in
`lean-build-queue.py`), so a build in the paper package does not take the `lean/` tree's lock, and
the host-wide one-heavy-build rule then rests only on the quiet preflight for foreign `lean`
processes. Mirror: the package ships inside the paper tree and reaches
`~/src/math-papers/icosahedral-cubic-pencil` only through `papers/scripts/export-paper-repos.py
sync`, one-way, after reading `notes/export-and-mirror-conventions.md`; no `~/src/lean/` repository is
involved. The paper's formal appendix and claim annotations would follow
`notes/formal-annotation-conventions.md` (routed read before step 2).

Packaging and metadata cost: about one agent-week (lakefile, flake, README, checker adaptation,
claims.json, axiom audit, first guarded build and cache validation).

## 7. Recommended scope decision

Option 1 (recommended first milestone): strict Tier 1 core. Kernel-prove the dictionary rows,
`thm:pfaffian` (1)-(3), (5) with the rep-facts foundation, the char-p clause, `tab:fibres`, the
remarks, `lem:rational-rho`, `prop:fermat` forward, `thm:klein` location, `prop:klein-11`,
[rem:hartlieb], the lattice part of `prop:golden`, and the abstract
[conclusion-generalization] lemma, in the standalone package with full metadata. Every row it
covers reaches `complete` under the series standard. Cost: about 5-7 agent-weeks plus one week of
packaging. Leaves A(4)'s ramification clause and `prop:singular` for milestone 2.

Option 2: Option 1 plus the strict-feasible Tier 2 rows (curves, explicit Vélu isogeny with
additivity, kernel Galois modules, Φ₃ form of the Hauptmodul, κ(P₂) identity and class statement,
`cor:specialization`, CM-table algebra, `prop:singular`, A(4)) and the Tier 3 deductions behind the
explicit hypothesis interfaces of section 4. Cost: about 14-20 agent-weeks in total. The hypothesis
interfaces and the uncovered `prop:isogeny` mean the paper cannot claim the series standard; the
author would need to waive the "no assumed hypothesis" clause per row, or label those rows as not
formalized in the claim map.

Option 3: full series strictness for the manuscript as written. Requires building algebraic-geometry,
Hodge-theory, abelian-variety, modular-curve and CM foundations in Mathlib; multi-year, not
recommended. Under the series rule that gaps are closed by strengthening Lean and never by narrowing
the manuscript, Paper VI as written cannot be declared series-compliant in any near-term plan.

Decision requested: which option, and for Option 2 whether hypothesis interfaces are acceptable for
the Tier 3 rows and for the Hauptmodul and CM rows.
