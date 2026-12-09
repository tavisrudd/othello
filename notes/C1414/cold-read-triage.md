# C1414 cold-read triage: chordal-conference-reconstruction

Report: notes/C1414/cold-referee-report.md (recommendation: major revision).
Repair commit: 25b8728b5 (manuscript, PDF, README.md, verification/README.md).
Scope of the repair: defects only. The restatement work the report asks for
(Segre-cubic identification of the pencil, replacing the groupoid theorem,
the meaning of "recover", self-containment, notation) is deferred to the major
revision; the main theorem, labels, file names, schema strings and the coda
position are unchanged.

Dispositions: **fixed** (location), **deferred** (to the major revision,
with reason), **rejected** (with reason).

## Major comments

- **M1** (identify the pencil as Segre cubic plus conference cubic; chordal
  members √5 s ± 3c_B). Deferred: this restates the main theorem, which is out
  of scope for a defect repair. The identity h = 2s + 7c_B over 𝔽₁₁ was
  re-verified by exact computation during the repair (h = 2s + 7c_B, q fixes
  s, q c_B = −c_B), so the revision can start from it.
- **M2** (replace or explain the groupoid formulation). Deferred: reframing
  of the main theorem.
- **M3** (what "recover" means). Deferred: reframing; the abstract and
  theorem wording are unchanged by instruction.
- **M4** (self-containment, separate companion material). Partly fixed:
  the triangle cubic c_B is now defined (paragraph before
  Definition def:metric-chordal-shadow), and the companion bibliography
  entries carry their concept DOIs. Deferred: moving W, μ₃, T and the
  returns into one delimited section, deleting part (iii) of the theorem, and
  printing the node Hessian check in the text (structural or theorem-level
  changes).
- **M5** (status of "exactly six nodes"). Fixed. Remark
  rmk:node-count-complete now says the exactness is not proved in the text,
  names the one delegated step (degree six of the Jacobian scheme) and the
  human reduction, and states where exactness is used (the sentence after
  Lemma lem:six-point-alignment-recognition and the implication
  c ⇒ Sing(c) = Ω₀ in the new subsection subsec:dependencies); both places
  now cite the remark. README.md and verification/README.md no longer claim
  a structural (determinantal) proof: the determinantal checker is described
  as an 𝔽₁₁ cross-check not used by the manuscript. The determinantal proof
  was not added to the manuscript: the report recommends it but did not
  check it, and the step "rank ≤ 1 locus is the six frame points" has no
  short written proof yet (the checker enumerates it over 𝔽₁₁). A rank-two
  point cannot be singular (an MDS weight argument shows the annihilator of
  the image of M contains no rank-one matrix), so a full proof needs only
  the rank-≤1 locus; that is a task for the revision. The checker's own
  docstring and the JSON "role" string still call it a theorem proved
  without a computer; they were left unchanged because the JSON is pinned by
  sparse_shadow_export.sha256 and regeneration is out of scope (deferred).
- **M6** (proof gaps). Fixed, except the outer twist:
  - prop:special-orbit: proof rewritten to work over the given field K, with
    no descent to k and no PSL₂(11) detour (order-five elements of PGL₂ have
    two reduced fixed points; two Sylow 5-subgroups generate A₅; Borel
    subgroups are solvable; D₁₀ is not abelian). Splitness comes from
    μ₅ ⊂ k via the five rational eigenlines.
  - prop:outer-pencil-action: proof now shows q_Π² = 1, q_Π ≠ ±1, hence
    Π⁻ = k c_B is one-dimensional and (c_B, h) is a basis; the source of the
    coefficient 9 is stated. Re-verified by exact computation (q_Π c_B = −c_B,
    [x₀²x₁] q_Π h = 9, (q_Π − 1)h = 8c_B; τ = (3 4 5 6) normalizes G, τ ∉ G,
    τ² ∈ G).
  - lem:two-chordal-lines: the H¹ sketch replaced by (a) separability of the
    orbit map (the stabilizer contains PGL₂; an infinitesimal stabilizer
    preserves the Jacobian ideal, hence I_R, so it restricts to a vector field
    on R ≅ ℙ¹, and the kernel is scalars) and (b) the report's Reynolds
    averaging. Verified: the argument is correct, and exact linear algebra
    over 𝔽₁₁ gives dim{X ∈ gl₅ : X·H ∈ kH} = 4, dim{X : X·H = 0} = 3, and
    dim{X : X·f ∈ Π} = 4 for both chordal forms f.
  - "the unique binary-quartic projectivity U": reworded to "one
    projectivity carrying [h_M] to [H]", unique up to the projective
    stabilizer of [H], which contains PGL₂.
  - prop:commutator-heart: added the signed-lift construction (D_g unique
    up to ±I since B has no zero off-diagonal entry; −I acts trivially on M,
    so the action on M is well defined) and the explicit B (first row
    positive, pentagon 1 4 3 2 5 negative) and one-line notation for the two
    generators. Verified by exact computation that the printed s(a), t(a)
    are the signed-lift actions for that B (and not for the opposite class
    or the unsigned permutations), that they generate a group of order 60,
    M^G = 0, and |[G, M]| = 16.
  - "outer-twisted multiplicity-one identification" undefined. Deferred:
    defining it needs the companion's projective-representation convention,
    which this repair could not check without the companion source.
- **M7** (situate the lattice theorem; first sentence of
  thm:normalization-residue-intro is not a mathematical statement).
  Deferred: changes a theorem statement and needs a literature check of the
  icosahedral quasilattice sources.

## Correctness items of report section 3 not numbered elsewhere

- Gillespie §4.1 citation (3.2, 3.7). Fixed (introduction, literature
  paragraph). Checked against the cached source arXiv:1809.05739 (sha256
  3d8e2103…fa75): §2.2 states that every coherent triple of a regular
  two-graph lies in b coherent four-sets with n = 3a − 2b, citing Taylor,
  Regular 2-graphs, Proc. London Math. Soc. (3) 35 (1977) 257–274,
  Proposition 3.1; §4.1, Proposition 4.1 counts coherent and incoherent
  four-sets as designs. The text now cites Taylor Proposition 3.1 "as quoted
  by Gillespie §2.2" and keeps §4.1 for Gillespie's four-set counts. Taylor's
  paper itself was not obtained; the pin is Gillespie's. Also added: aligned
  four-sets are Gillespie's coherent and incoherent ones.
- Iranmanesh–Askari Farsangi (3.7). Fixed: now "the case of fourth powers in
  the eigenvalue power-sum bound". The displayed inequality was not obtained
  (same limitation as the report).
- Rauschning–Slodowy deductions (3.7, minor 4). Fixed: the two deductions are
  marked as consequences not stated in the source; the garbled
  "therefore classical" sentence replaced.
- Goethals–Seidel terminology (3.7). Fixed: "who speak of C-matrices and
  their equivalence".
- λ² = λ³ = 1 misdescribed in the proof of prop:strict-rigidity (3.4).
  Fixed: the metric gives λ² = 1 and (−F)_# h = −F_# h fixes the sign.
- Appendix trust-boundary items (3.8). Fixed in Appendix A: the opening
  sentence now lists what is printed and names the three inputs not proved in
  the text (coefficient vector, imported Hessian evaluations, delegated
  exactness); "independently reconstructs" replaced by "runs the companion's
  matching-module code ... a trusted execution"; the unsupported "independent
  implementation reproduces the vector" replaced by what the JSON records
  (hash of the normalized vector, for comparison); all four programs of the
  evidence target are named; replay command is `make check` from the paper
  directory, with the three CHECK OK lines and the export PASS. Schema string
  and hash prefixes removed from the prose. README.md and
  verification/README.md now give the same command and lines; the guide's
  "from the repository root" and "CHECK OK" corrected, frozen/ described,
  the export checker described, and the process narration ("now that the
  count is proved structurally", "optional successor theorem ... retained as
  research evidence") removed. The README verification table now marks the
  coefficient vector as a program output, the six nodes as proved with
  imported Hessian evaluations, exactness as delegated, and the determinantal
  presentation as an unused cross-check.
- Verdict token NO_MATCH confusing (3.8). Deferred: renaming changes the
  certificate and its pinned hash; the appendix and guide now explain it.
- Lemma lem:hankel-singular-locus valid in other characteristics (3.2);
  Theorem conference-saturation hypotheses "normalized"/"symmetric" (3.6,
  minor 30). Deferred: generality changes belong to the revision (M1).
- Lemma lem:conference-pair counting proof (3.2). Deferred: alternative
  proof, not a defect.
- Proposition prop:extension-line should name the von Dyck presentation
  (3.6). Deferred with M7 (it is implicit in "triangle relations").
- Cartesian square with singleton bottom row (3.6, minor 37). Deferred:
  statement change.

## Minor comments

1. Abstract slogan; V vs A₀, Ω vs Ω₀. Deferred: abstract rewrite (with M1–M3).
2. Abstract emphasis on non-isomorphism. Deferred: abstract rewrite.
3. "honest" before "metric groupoids" (line 108). Fixed (introduction, step three).
4. Separate Rauschning–Slodowy statements from deductions. Fixed (introduction).
5. Why det(I + J) = 6 is recorded. Deferred: expository.
6. c_B and q_Π used before definition; "literal". Fixed for c_B (triangle cubic defined before Definition def:metric-chordal-shadow); "literal" wording deferred with the notation pass.
7. α² = 8² as α = ±8. Rejected: equivalent statement; the revision replaces it by α² = 20 (M1).
8. μ₃ discussion misplaced. Deferred: reorganization.
9. Transitivity on the six pairs is imported. Deferred: with M4.
10. Character table of W|_G imported. Deferred: with M4 (the source results are already named two sentences later).
11. χ₅(g⁻¹) in the idempotent. Fixed (Section sec:placement).
12. "For completeness ... normalization leaf". Fixed (proof of prop:paper-ii-placement).
13. "Here is the complete finite calculation". Fixed: "The output of this calculation is as follows".
14. Unique U. Fixed (see M6).
15. "visible term by term, rather than inferred from a singular-point census". Fixed: deleted, together with the two closing sentences of that proof that did not belong to it (3.1).
16. Trust statement repeated after the placement proof. Deferred: kept as the reader's skip guidance; wording corrected ("recomputes" for "checks independently").
17. 1 − 6e_a as the D₁₀-fixed point. Deferred: with M3.
18. PSL₂(11) detour. Fixed (prop:special-orbit, see M6).
19. "Aligned-design faithfulness" import as context. Deferred: with M4.
20. "The point is causal ..." Fixed: deleted.
21. Class names 2A, 3A vs 2, 3. Fixed: Section sec:outer-companion now uses 1, 2, 3, 5A, 5B.
22. "linear, not merely projective". Deferred: style thinning of the "X, not Y" pattern belongs to the revision.
23. (3 4 5 6): labels and membership in N ∖ G. Fixed: proof of prop:outer-pencil-action states the labels (pairs of M in displayed order), cycle notation, and that τ normalizes G with τ ∉ G (re-verified).
24. Brauer characters. Fixed (proof of lem:two-chordal-lines).
25. "The line L is not cosmetic." Fixed: deleted.
26. Paragraph defending the groupoid definition. Deferred: with M2.
27. "dependency lattice". Fixed: subsection renamed "Dependencies among the retained data" (label subsec:dependencies); "records a dependency lattice" reworded.
28. u as the morphism (1, −I). Fixed (subsection subsec:dependencies).
29. "Conflating the two lattices ..." Fixed: deleted.
30. "normalized"/"symmetric" hypotheses. Deferred: statement change (with M7).
31. "not a scalar quotient". Fixed: sentence removed; the proof states φ̄ is neither zero nor the identity.
32. "This normalization-before-reduction is essential". Fixed: replaced by "For comparison".
33. "commutes with B": true for signed lifts only. Fixed (see M6).
34. Notation for the two permutations. Fixed: one-line notation on labels 0..5, with B specified.
35. "For completeness" (commutator vectors). Fixed: deleted.
36. F₄-structure from φ̄ in the SL₂(𝔽₄) identification. Fixed (proof of prop:commutator-heart).
37. Cartesian square. Deferred: statement change.
38. Section sec:residual-markings as a remark. Deferred: restructuring.
39. Schema strings and hash prefixes in Appendix A. Fixed: removed from the prose (the JSON holds them).
40. "independent implementation" location; "Every argument ... printed in the body". Fixed (Appendix A; see section 3.8 items above).
41. MSC 14N15. Fixed: replaced by 14J30.
42. Companion entries without locator; Cheltsov et al. version. Fixed for the four companions (concept DOIs from README.md). Cheltsov et al. version pin deferred: the version actually consulted is not recorded.
43. Coda verse and register. Rejected for this repair: the series coda is programme material outside the defect scope, and its content and position are fixed by instruction.
44. Reading-map arrow "selected line and strict inverse". Deferred: with M1, which replaces the diagram.
45. No open problems. Deferred: content addition for the revision.

## Verification of this repair

- `nix develop . --command make check` in the paper directory: exit 0; the
  four evidence lines CHECK OK (NO_MATCH), CHECK OK
  (EXACTLY_SIX_REDUCED_NODES), CHECK OK
  (DETERMINANTAL_PRESENTATION_CONFIRMED), Paper V sparse-shadow export: PASS;
  zero Overfull/Underfull/LaTeX/package warnings in the log.
- Process-word scan of manuscript, README.md and verification/README.md:
  hits only in the unchanged AI assistance disclosure.
- AI assistance disclosure, author line, license, citation block and \date:
  untouched.
- Exact checks (throwaway, sympy and plain Python over 𝔽₁₁ and ℤ): listed
  under M6 and M1 above; inputs were the committed
  verification/evidence/paper_ii_chordal_axis.json.
