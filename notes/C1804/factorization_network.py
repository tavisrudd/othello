"""Connections for Clebsch II. Edges are written out and each is checked against the text.

A result's proof is its proof environment. Theorem 1.1 has none: its proof is the chain of Sections 2, 3 and 4 and
Appendix A that the reading map of the introduction draws. An edge from a result to another result is recorded where
its statement, proof or the paragraphs around them name that result or rely on it, a source only where a passage
cites it, and the evidence of a computation through the verification appendix. A citation that only places the
result in the literature is marked as context. The Lean gates of the paper check structural implications, and
none is claimed to prove a statement in full.
"""
from html import unescape
import re

from factorization_manuscript import extract as labels, source_text, MAIN

PROVED = 'Manuscript'
COMPUTED = 'Computer-assisted'
LEAN = 'Lean-checked in part'
EVIDENCE = 'sec:verification'
PRODUCT = 'prop:matching-secant-quotient'

# key: (title, status, note, uses, context, sources). A note is at most two sentences of mathematics.
RESULTS = {
    MAIN: ('Quadratic trade classification and cubic orientation', PROVED,
        'The only full PGL₂(q) matching orbits whose strength-two trade space is one line with two values are B₃/𝔽₇ and H₃/𝔽₁₁, and their quotient ranks are 3, 6, 10. There the quadratic moments recover the two sheets, the first signed moment is a cubic, and the fixed line of the stabilizer carries q−2 further orbits with the same trade.',
        ['sec:matching-products', 'sec:rank-three', 'app:modular-detectors', 'sec:balanced', 'thm:rank-three-quotients',
         'thm:balanced-orbit-completeness', 'thm:balanced-cubic', 'cor:self-associated-gorenstein', 'thm:fixed-line-chow-rigidity'],
        [], ['RodriguezPajaresEtAl2025']),
    PRODUCT: ('Matching products differ by multiples of the conic', PROVED,
        'Every matching product restricts to the same form on the conic, so any two differ by a multiple of Q = XZ − Y². The quotients (P_M − P_{M₀})/Q therefore form an affine configuration, equivariant up to the factor det(g)^{2m−2}.',
        [], [], []),
    'lem:projective-trade-reduction': ('Both outer extensions of a detector embed', PROVED,
        'If the trade kernel is the sheet-sign line and a simple H-module S lies in k[Ω₊], both G-extensions S⁺ and S⁻ embed in Sym²E. Each embedding either lands in Sym²F or has a split pullback along i = ∂j.',
        [], [EVIDENCE], []),
    'lem:targeted-linear-detectors': ('The linear detector channels', PROVED,
        'For F = Sym^{(q−3)/2}L(2), Hom_H(St, F) = 0, and for q ≡ 3 mod 4 with e > 1 the module L(q−7) occurs in F only in the determinant-normalized outer parity. For e = 1, F is a multiplicity-one sum of the L(p−3−4j).',
        ['app:linear-detectors'], [], []),
    'lem:opposite-parity-quadratic': ('The opposite parity is absent from Sym²F', PROVED,
        'For St, L(q−7) and L(s) with s = 2, 4, 6, 8, 12, the opposite extension S^□ satisfies Hom_G(S^□, Sym²F) = 0. A finite-group map injects into Hom_{SL₂}(S ⊗ L(1) ⊗ L(1)^{(e)}, Sym²F), which vanishes source by source.',
        ['app:outer-parity-proof'], [], []),
    'lem:affine-class-contraction': ('The affine class survives contraction', PROVED,
        'If i: S ↪ F has an H-retraction ρ, the pullback along i contracts to (dim S)[c] + i_*ρ_*[c] in H¹(H, F). For the prime-field Fischer detectors this class is nonzero, because [c] is supported only on the top summand L(p−3).',
        ['app:contraction-proof'], [], []),
    'lem:uniform-sheet-exclusion': ('Each sheet has exactly q members', PROVED,
        'If the strength-two trade space of a full PGL₂(q) orbit is the sheet-sign line, each G⁺-sheet G⁺/K has q members. A sheet of size qλ with λ > 1 would put a detector S in k[G⁺/K] with S^□ in Sym²F or a split pullback, which the three detector lemmas rule out.',
        ['lem:projective-trade-reduction', 'lem:targeted-linear-detectors', 'lem:opposite-parity-quadratic', 'lem:affine-class-contraction'],
        [EVIDENCE], ['Faber2023']),
    'thm:balanced-orbit-completeness': ('Only B₃/𝔽₇ and H₃/𝔽₁₁ have a two-valued trade line', PROVED,
        'If the strength-two trade space of a full PGL₂(q) matching orbit is one line with two values, then (q, Ω) is (7, Ω_{B₃}) or (11, Ω_{H₃}). The orbit has 2q points, so a stabilizer of order (q²−1)/2 must be A₄, S₄ or A₅, each with a unique invariant matching.',
        [PRODUCT, 'lem:uniform-sheet-exclusion', 'prop:radical-hadamard', 'prop:modular-sheet-mechanism'],
        [EVIDENCE], ['Giudici2007']),
    'lem:shared-radial-cycle': ('Complementary matchings form one alternating cycle', PROVED,
        'For q = 7, 11 each edge lies in one matching of each sheet, and the two matchings form one alternating cycle on the other q−1 endpoints. A Dickson recurrence in c shows that the quotient Yψ_c has nonzero deepest radial projection.',
        [], [EVIDENCE], []),
    'rem:paley-carrier': ('The cross-sheet incidence is Paley', PROVED,
        'The cross-sheet incidence matrix is the circulant on {0} ∪ (𝔽_q^×)². Its bordered sign matrix is the Paley Hadamard matrix of order q+1.',
        [], [], []),
    'thm:rank-three-quotients': ('The quotient ranks are 3, 6, 10', PROVED,
        'The span W_T of the quotients is ℋ₁, ℋ₂ ⊕ 𝔽₇Q and ℋ₄ ⊕ 𝔽₁₁Q², of dimensions 3, 6, 10. For H₃ it is a proper subspace of the fifteen-dimensional R₄: the cocycle forces the irreducible M₈ and the alternating cycle gives the radial line.',
        [PRODUCT, 'lem:shared-radial-cycle'], [EVIDENCE], ['BraunNebe2025']),
    'rem:historical-radial-scalars': ('Coordinates check the radial scalars', COMPUTED,
        'Direct coordinates give Δ_QΦ = 4 for the displayed B₃ pair and Δ_Q²Φ = 10 for the displayed H₃ pair. These values check the two specializations of the alternating-cycle lemma.',
        ['lem:shared-radial-cycle'], [], []),
    'cor:h3-affine-origin': ('The H₃ configuration has no equivariant origin', PROVED,
        'The class [c₈] spans H¹(G, M₈) = 𝔽₁₁, so no translation makes the affine action linear. The homogeneous module E_{c₈} = M₈ ⊕ 𝔽₁₁ is the unique nonsplit extension of the trivial module by M₈.',
        ['thm:rank-three-quotients'], [EVIDENCE], []),
    'cor:h3-middle-layer': ('The H₃ quotient loses the middle radial layer', PROVED,
        'R₄ = ℋ₄ ⊕ Qℋ₂ ⊕ 𝔽₁₁Q², so W_{H₃} = {f : Δ_Qf ∈ 𝔽₁₁Q} and R₄/W_{H₃} ≅ Qℋ₂. The quotient keeps the nine-dimensional top harmonic part and the deepest radial line, and loses exactly the five-dimensional middle layer.',
        ['thm:rank-three-quotients'], [EVIDENCE], []),
    'prop:radical-hadamard': ('Radical–Hadamard recovery of the sheet sign', PROVED,
        'If each sheet has zero first moment, the sheets share their second moment, and the second-moment form has rank q−2 with a radical taking different constants on the sheets, then L^{∘2} is the hyperplane of equal sheet sums. Its annihilator is the sheet-sign line, so every strength-two trade is a multiple of it.',
        [], [EVIDENCE], []),
    'prop:modular-sheet-mechanism': ('B₃ and H₃ satisfy the radical–Hadamard hypotheses', PROVED,
        'In the irreducible module M_{q−3} the points of a sheet sum to zero, so the evaluations give P₀/S ≅ U_T and the sheet restrictions have rank q−1. The radial coordinate is the one-dimensional radical of the second-moment form, with distinct constants on the two sheets.',
        ['prop:radical-hadamard', 'lem:shared-radial-cycle', 'thm:rank-three-quotients'], [EVIDENCE], []),
    'thm:fixed-line-chow-rigidity': ('The fixed line has one split point', LEAN,
        'The K-fixed locus of the ambient conic fibre is the affine line P_{M_T} + 𝔽_qQ^{d/2+1} of q rational points in distinct G-orbits, and only P_{M_T} splits into linear factors. All q−1 noncoalescent orbits have the sheet sign as trade space, so q−2 of them satisfy the trade without being matchings.',
        ['thm:balanced-orbit-completeness', 'prop:modular-sheet-mechanism', 'prop:radical-hadamard'], [EVIDENCE], []),
    'rem:fixed-line-coalescence': ('The coalescence point', PROVED,
        'At t = c/2 the two radial constants agree and the fourth hypothesis of radical–Hadamard recovery fails. The square rank there is not used for the classification.',
        ['prop:radical-hadamard', 'thm:fixed-line-chow-rigidity'], [], []),
    'lem:hyperplane-square': ('A full-support quadratic relation forces the cube', LEAN,
        'If L^{∘2} is the hyperplane ε^⊥ for a full-support ε and dim L > 1, then L^{∘3} = k^Ω. Otherwise a vector η killing L^{∘3} would satisfy η∘f ∈ kη for every f ∈ L, forcing each f to be constant.',
        [], [EVIDENCE], []),
    'thm:balanced-cubic': ('The sheets are intrinsic and the first signed moment is a cubic', PROVED,
        'The sheets are, up to interchange, the only complementary halves with equal first and second moments, and the signed moments satisfy μ₁ = μ₂ = 0 and μ₃ ≠ 0. The cubic μ₃ does not depend on the reference matching, is fixed by G⁺ and negated by the outer coset.',
        ['prop:radical-hadamard', 'prop:modular-sheet-mechanism', 'lem:hyperplane-square'], [EVIDENCE], []),
    'cor:graded-evaluation': ('The graded evaluation algebra', PROVED,
        'dim L^{∘d} = 1, q, 2q−1, 2q for d = 0, 1, 2 and d ≥ 3. The homogenized configuration has Hilbert function 1, q, 2q−1, 2q, … and h-vector (1, q−1, q−1, 1).',
        ['prop:radical-hadamard', 'lem:hyperplane-square'], [EVIDENCE], []),
    'cor:self-associated-gorenstein': ('Self-association and Gorenstein duality', PROVED,
        'The 2q homogenized points are self-associated and arithmetically Gorenstein with socle residue vector ε, and every one-point deletion imposes independent conditions on quadrics. The Artinian reduction has Hilbert function (1, q−1, q−1, 1) and Macaulay inverse system 𝔽_qμ₃.',
        ['thm:balanced-cubic', 'cor:graded-evaluation'], [EVIDENCE], ['RodriguezPajaresEtAl2025']),
    'cor:secant-product-syzygies': ('The secant products have a cubic signed syzygy', PROVED,
        'Σε(M)P_M = 0 and Σε(M)P_M^{⊙2} = 0, while Σε(M)P_M^{⊙3} = Sym³(m_Q)(μ₃) ≠ 0. This follows from P_M = P_{M_T} + Qx_M and the vanishing of the signed quotient moments through degree two.',
        ['thm:balanced-cubic'], [], []),
    'thm:six-profile-reconstruction': ('Six profiles recover the double-coset row', COMPUTED,
        'The K-orbits on each H₃ sheet have sizes 1, 4, 6, and the depth profile D(M) ∈ 𝔽₁₁⁴ takes the six distinct values ±v₁, ±v₂, ±v₃. The singleton profiles recover their matchings and parents, although their span is only the plane 2a+2b+c = 0, 9a+8b+d = 0.',
        ['app:decorated-parent'], [EVIDENCE], []),
    'cor:decorated-sheet-classifier': ('The profile determines the sheet', COMPUTED,
        'D(M) determines the sheet of M, since the positive and negative profile sets are disjoint. The antipodal singleton pair ±v₁ recovers the unordered matching pair and the unordered parent pair.',
        ['thm:six-profile-reconstruction'], [EVIDENCE], []),
    'cor:profile-ray-weights': ('Orbit weights from the normalized profiles', COMPUTED,
        'The relation v₁ + 4v₂ + 6v₃ = 0 recovers the orbit sizes 1, 4, 6 and the stabilizer orders 12, 3, 2 in K ≅ A₄. Primitive ray generators have the relation 1 : 2 : 1, which loses these weights.',
        ['thm:six-profile-reconstruction'], [EVIDENCE], []),
    'prop:modular-depth-quotient': ('The depth quotient of the projective cover', COMPUTED,
        'The sheet module V = k[X₊] is the projective cover P(1) with Loewy dimensions 1 | 9 | 1. The profile map 𝒟 has kernel k·1 and induces an isomorphism P(1)^K/soc ≅ ⟨u₁, u₄, u₆⟩.',
        ['prop:radical-hadamard', 'thm:rank-three-quotients', 'thm:six-profile-reconstruction'], [EVIDENCE], []),
    'cor:h3-nine-space-bridge': ('The canonical nine-space bridge', PROVED,
        'There is a canonical G⁺-isomorphism rad P(1)/soc P(1) → M₈, sending Σa_M[M] to Σa_Mπ₈(x_M). The formula does not depend on the reference matching.',
        ['prop:modular-depth-quotient'], [], []),
    'cor:h3-homogeneous-projective-cover': ('The homogeneous projective-cover bridge', PROVED,
        'P(1)/soc P(1) ≅ E_{c₈} as G⁺-modules, by Σa_M[M] ↦ (Σa_Mπ₈(x_M), Σa_M), and this extension of the trivial module by M₈ is nonsplit. Adding the radial summand gives the full homogenization.',
        ['cor:h3-nine-space-bridge', 'prop:modular-depth-quotient', 'cor:h3-affine-origin'], [], []),
    'rem:ambient-intrinsic': ('Ambient and intrinsic sheet recovery', PROVED,
        'The M₀-projection is zero on X₊ and a nonzero constant on X₋, so with the Fischer decomposition kept it already separates the H₃ sheets. The quadratic theorem is stronger, since it recovers the sheets from the abstract affine configuration alone.',
        ['lem:shared-radial-cycle', 'sec:balanced'], [], []),
    'rem:bad-profile-primes': ('The profile table reduces away from 2 and 3', PROVED,
        'The 2-by-2 minors of the integral profile table have greatest common divisor 3, so the span drops below rank two only in characteristic 3. The six rows stay distinct away from characteristics 2 and 3.',
        ['thm:six-profile-reconstruction'], [], []),
    'lem:split-inert-frames': ('The marker polynomials split over 𝔽₇ and 𝔽₁₁', PROVED,
        't² − 2 is irreducible over 𝔽₅, and t² − 2 = (t−3)(t−4) over 𝔽₇ and t² − t − 1 = (t−4)(t−8) over 𝔽₁₁. In the split rows the involution of the marker algebra swaps the two rational roots.',
        [], [EVIDENCE], []),
    'thm:rank-three-arithmetic-gluing': ('Marker specialization and H₃ gluing', COMPUTED,
        'The A₃ marker datum is fused and the B₃ and H₃ data split into two rational sheets. For H₃ the singleton stabilizers H± ≅ A₅ meet in K ≅ A₄, generate PSL₂(11), and are exchanged by a projectivity J of nonsquare determinant that negates the depth profiles.',
        ['lem:split-inert-frames', 'thm:six-profile-reconstruction'], [EVIDENCE], ['Atlas1985', 'Giudici2007']),
    'lem:three-ray-cubic': ('Three rays force a nonzero cubic', PROVED,
        'If n₁u₁ + n₂u₂ + n₃u₃ = 0 with u₁, u₂ independent, the signed antipodal measure Σnᵢ(δ_{uᵢ} − δ_{−uᵢ}) has vanishing moments of degrees one and two. Its cubic moment is nonzero, since the coefficient of u₁^{⊙2}⊙u₂ is −3n₁²n₂/n₃².',
        [], [], []),
    'cor:mass-zero-cubic': ('The mass-zero cubic has a doubled line', PROVED,
        'If also n₁ + n₂ + n₃ = 0, the half-cubic is n₁n₂/(n₁+n₂)² · (u₁−u₂)^{⊙2} ⊙ ((2n₁+n₂)u₁ + (n₁+2n₂)u₂), with two distinct lines. Its Hessian recovers the doubled line.',
        ['lem:three-ray-cubic'], [], []),
    'rem:cubic-target-flag': ('The H₃ cubic flag', PROVED,
        'For H₃, 1+4+6 = 0 in 𝔽₁₁, so the profile-plane cubic is x³ + 7x²y + 5xy² + 9y³ = (x−y)²(x−2y), with Hessian 7(x−y)². The doubled and residual lines are internal to the decorated profile plane.',
        ['cor:mass-zero-cubic'], [], []),
    'prop:relative-cubic-tate-plane': ('The relative-cubic Tate plane', COMPUTED,
        'The invariants R and coinvariants M_G of Sym³(W)⊗χ both have dimension three, with rank π = 2, rank N = 1, im π = ker N and im N = ker π = ⟨[1:3:9]⟩. Contraction by the covector of the rank-one member of the invariant symmetric-form pencil gives the same quotient.',
        ['thm:rank-three-quotients', 'sec:balanced'], [EVIDENCE], []),
    'rem:tate-depth-boundary': ('The Tate plane and the depth plane do not glue', COMPUTED,
        'The labelled cubic orbit classes satisfy the relation [2, 9, 1] in M_G while the depth profiles satisfy [2, 8, 1], so no label-preserving linear map carries one to the other. With B = s(1, 4, 6) one has B² = 11B, which separates the source relation from the depth socle.',
        ['rem:cubic-target-flag', 'prop:relative-cubic-tate-plane', 'prop:modular-depth-quotient'], [], []),
}

# key: (title, status, note, uses, context, sources, number)
OTHER = {
    'sec:matching-products': ('Conic matching products', PROVED,
        'The Veronese pullback has kernel (Q), so all matching products agree on the conic and their differences lie in (Q). The four-endpoint switch L_{ab}L_{cd} − L_{ac}L_{bd} = [a, d][b, c]Q gives the same divisibility locally.',
        [], [], [], 'Section 2'),
    'sec:rank-three': ('Matching orbits, classification and quotient ranks', PROVED,
        'The base matchings of A₃, B₃, H₃ have stabilizers S₄, S₄, A₅ and orbits of size 5, 14, 22. The section proves that only B₃ and H₃ have a two-valued trade line and that the quotient ranks are 3, 6, 10.',
        [PRODUCT], [],
        ['Giudici2007', 'Edge1956', 'Dye1991', 'CameronKorchmaros1993', 'Han2025', 'KorchmarosPaceSonnino2018',
         'GiudiciLiPotocnikPraeger2006'], 'Section 3'),
    'sec:balanced': ('Balanced sheets and cubic orientation', PROVED,
        'For B₃ and H₃ the two G⁺-orbits of size q are recovered from the quadratic moments, and the first signed moment is a cubic. The fixed line of the stabilizer carries q−2 further orbits with the same trade and one split point.',
        [], [], [], 'Section 4'),
    'app:modular-detectors': ('Detector calculations for uniform exclusion', PROVED,
        'The detector interfaces of Section 3 are proved for F = Sym^{(q−3)/2}L(2) in SL₂(k)-modules. The finite-root degree bound makes maps into F algebraic, and an opposite-parity map into Sym²F would give a nonzero map out of S ⊗ L(1) ⊗ L(1)^{(e)}.',
        [], [], ['Steinberg1963', 'McDowellWildon2022'], 'Appendix A'),
    'app:linear-detectors': ('The linear detector channels', PROVED,
        'Root matrices of degree at most q−1 force maps from St and L(q−7) into F to be algebraic, so Hom_H(St, F) = 0 and L(q−7) occurs in only one outer parity. For q = p ≥ 5 the module F is tilting and equals ⊕L(p−3−4j).',
        [], [], [], 'Appendix A.1'),
    'app:outer-parity-proof': ('The opposite quadratic parity', PROVED,
        'A map of opposite parity splits into weights ±(q−1) and defines an SL₂-map out of S ⊗ Y₁ with Y₁ = L(1) ⊗ L(1)^{(e)}. For St the Weyl filtration Δ(2q), Δ(2q−2) of T(2q) lies above the top weight 2q−6 of Sym²F, and the other sources are handled by divided-power coefficients.',
        [], [], ['DotyHenke2002'], 'Appendix A.2'),
    'app:contraction-proof': ('Contraction and the prime-field affine class', PROVED,
        'Contracting the cocycle z_i(g)(t) = i(t)c(g) gives (dim S)c(g) + iρ(c(g)), and [c] ≠ 0 because [z^{p−2}]c(u(z)) = −rX^{r−1}. The class [c] is supported only on the top summand L(p−3), so the contraction is (s+1)[c] or (s+2)[c], nonzero.',
        ['lem:projective-trade-reduction'], [], [], 'Appendix A.3'),
    'app:decorated-parent': ('The decorated parent correspondence', COMPUTED,
        'Each H₃ matching M_A comes from a six-point set A in the orbit of A₊: the conic through A∖{a} meets the conic 𝒞₀ in a pair, and the six pairs form M_A. That A ↦ M_A is a G-equivariant bijection onto the 22 matchings is an exact finite input.',
        [], [], ['RuddRigidity2026'], 'Appendix B.1'),
    EVIDENCE: ('Verification architecture', PROVED,
        'The exact finite inputs are prime-field certificates checked against hashed outputs with independent replays, and the Lean gates check structural implications. The all-field detector arguments, the group identifications and the tame subgroup types remain human and classical inputs.',
        [], [], [], 'Appendix G'),
}

SOURCES = {
    'Atlas1985': ('Conway, Curtis, Norton, Parker and Wilson · Atlas of Finite Groups', 'Subgroup structure of PSL₂(11)',
        'Used in the theorem. The classical subgroup names S₄, A₄, A₅ and PSL₂(11) are cited inputs and are not inferred from orders.'),
    'Edge1956': ('Edge · conics and orthogonal projectivities in a finite plane', 'Exceptional conic configurations',
        'Context only. The matching orbits and their stabilizers are classical, and no new orbit count is claimed.'),
    'Dye1991': ('Dye · hexagons, conics, A₅ and PSL₂(K)', 'Incidence geometry of the configurations',
        'Context only. Dye identifies the exceptional finite conic configurations and substantial parts of their incidence geometry.'),
    'CameronKorchmaros1993': ('Cameron and Korchmáros · one-factorizations with a doubly transitive group', 'Doubly transitive case',
        'Context only. The exceptional one-factorizations precede this work.'),
    'KorchmarosPaceSonnino2018': ('Korchmáros, Pace and Sonnino · one-factorisations from ovals', 'External points of an oval',
        'Context only. A neighbouring construction from partitions of the external points of an oval, not secant matchings on a marked conic.'),
    'Han2025': ('Han · symmetric factorisations of complete graphs', 'Classification of symmetric factorizations',
        'Context only. The classification contains the triples (PSL₂(7), S₄, 8, 7) and (PSL₂(11), A₅, 12, 11).'),
    'Giudici2007': ('Giudici · maximal subgroups of almost simple groups with socle PSL(2, q)', 'Theorem 2.2 and Lemma 2.3',
        'Used in the proof. The maximal subgroups of PSL₂(q) leave only Borel, dihedral, subfield and A₄, S₄, A₅, and the exceptional subgroup has no outer normalizer.'),
    'GiudiciLiPotocnikPraeger2006': ('Giudici, Li, Potočnik and Praeger · homogeneous factorisations of graphs and digraphs', 'Homogeneous factorization framework',
        'Context only. A group fixing the factors and a larger group permuting them is a different architecture from the conic-quotient mechanism here.'),
    'Faber2023': ('Faber · finite p-irregular subgroups of PGL₂(k)', 'Theorem C',
        'Used in the proof. A p′-subgroup of PGL₂ is cyclic, dihedral, A₄, S₄ or A₅, which makes the detector cases exhaustive.'),
    'DotyHenke2002': ('Doty and Henke · tensor products of modular irreducibles for SL₂', 'Lemmas 1.1, 1.3 and 1.4',
        'Used in the proof. The bottom-alcove identities St ⊗ L(1) ≃ T(q) and St ⊗ Y₁ ≃ T(2q), and the two Weyl sections of T(p).'),
    'McDowellWildon2022': ('McDowell and Wildon · modular plethystic isomorphisms', 'Corollary 1.5',
        'Used in the argument. The symmetrization Sym^d(Sym²E) ≃ Sym²(Sym^dE), valid because 2 < p.'),
    'Steinberg1963': ('Steinberg · representations of algebraic groups', 'Theorems 1.1 and 7.4',
        'Used in the argument. The tensor-product theorem classifies the simple modules of SL₂(q) used here.'),
    'RodriguezPajaresEtAl2025': ('Rodríguez-Pajares, Ruano and Salizzoni · self-associated points that fail to be arithmetically Gorenstein', 'Theorem 3.11 and Corollaries 3.12 and 3.13',
        'Context only. The Gorenstein defect of a self-dual code is measured by the defect of its Schur square, and the zero-defect case recovers the implication proved here directly.'),
    'RuddRigidity2026': ('Rudd · reconstructing the Clebsch code from its deep-hole syndrome locus', 'Clebsch decoding geometry',
        'Context only. The self-polar matching and Brianchon-support reconstruction obtained there has this secant-factorization counterpart.'),
    'BraunNebe2025': ('Braun and Nebe · orthogonal representations of SL₂(q) in defining characteristic', 'Fact 3.1',
        'Used in the proof. The symmetric powers of highest weights 2, 4 and the degree-eight restricted module are absolutely irreducible.'),
}


def extract(article):
    info = labels(source_text()[1])
    nodes = {}

    def node(key, title, number, detail, status, uses=(), context=(), sources=()):
        nodes[key] = dict(title=title, number=number, page=info[key]['page'], coverage='absent',
                          statusText=status, detail=detail, uses=list(uses), context=list(context),
                          sources=['bib-' + s for s in sources])

    for key, (title, status, detail, uses, context, sources) in RESULTS.items():
        node(key, title, info[key]['kind'].title() + ' ' + info[key]['number'], detail, status, uses, context, sources)
    for key, (title, status, detail, uses, context, sources, number) in OTHER.items():
        node(key, title, number, detail, status, uses, context, sources)
    entries = dict(re.findall(r'<li id="(bib-[^"]+)">(.*?)</li>', article, re.S))
    for key, (title, where, detail) in SOURCES.items():
        target = 'bib-' + key
        entry = entries[target]
        text = unescape(re.sub('<[^>]+>', '', entry)).strip()
        nodes[target] = dict(title=title, number='Source', bib=target, detail=where + '\n\n' + detail,
                             citation=text, urls=re.findall(r'href="(https?://[^"]+)"', entry),
                             uses=[], context=[], sources=[])
    check(article, nodes)
    return nodes


def region(article, key):
    """A statement with its proof, or a section, up to the next statement or heading."""
    start = article.index(f'id="{key}"')
    rest = article[start + 10:]
    end = re.search(r'<div class="statement"|<h[24] id=|<h2 id=|<figure class="table"', rest)
    text = article[start:start + 10 + (end.start() if end else len(rest))]
    if f'id="proof-{key}"' in article:
        proof = article.split(f'id="proof-{key}"')[1]
        text += proof[:proof.index('class="qed"')]
    return text


def scope(article, key):
    """What a result's own words cover: the paragraph before it, the statement, its proof and the paragraphs after."""
    start = article.index(f'id="{key}"')
    text = article[max(0, start - 3000):start] + region(article, key)
    return ' '.join(text.split())


def check(article, nodes):
    """Each recorded edge must be anchored in the manuscript text."""
    missing_nodes = [(k, t) for k, n in nodes.items() for g in ('uses', 'context', 'sources') for t in n[g] if t not in nodes]
    assert not missing_nodes, missing_nodes
    pairs = set()
    for key, n in nodes.items():
        for g in ('uses', 'context', 'sources'):
            assert len(set(n[g])) == len(n[g]), (key, g)
            for t in n[g]:
                assert (key, t) not in pairs and (t, key) not in pairs, (key, t)
                pairs.add((key, t))
    # Edges whose target the text names without a reference link, each with the phrase that shows it.
    implicit = {
        (MAIN, 'app:modular-detectors'): 'Appendix A is required only at the detector node',
        (MAIN, PRODUCT): 'have equal restriction to the conic',
        (MAIN, 'thm:rank-three-quotients'): 'have difference ranks',
        (MAIN, 'thm:balanced-orbit-completeness'): 'are the only full perfect-matching',
        (MAIN, 'thm:balanced-cubic'): 'the unique complementary halves with equal first and second tensor moments',
        (MAIN, 'cor:self-associated-gorenstein'): 'self-associated with Gorenstein coordinate rings',
        (MAIN, 'thm:fixed-line-chow-rigidity'): 'the fixed locus in the ambient',
        ('app:contraction-proof', 'lem:projective-trade-reduction'): 'from (3.2b)',
        ('cor:h3-affine-origin', 'thm:rank-three-quotients'): 'used in the proof above',
        ('prop:modular-sheet-mechanism', 'thm:rank-three-quotients'): 'cocycle argument in Section',
        ('cor:secant-product-syzygies', 'thm:balanced-cubic'): 'signed quotient moments vanish through degree two',
        ('cor:profile-ray-weights', 'thm:six-profile-reconstruction'): 'The three positive vectors satisfy',
        ('prop:modular-depth-quotient', 'thm:rank-three-quotients'): 'absolutely irreducible',
        ('prop:modular-depth-quotient', 'thm:six-profile-reconstruction'): 'span the plane',
        ('cor:h3-homogeneous-projective-cover', 'cor:h3-affine-origin'): 'defined in (3.11b)',
        ('rem:bad-profile-primes', 'thm:six-profile-reconstruction'): 'profiles in (B.8) are integral',
        ('rem:tate-depth-boundary', 'prop:relative-cubic-tate-plane'): 'labelled cubic orbit classes',
        ('rem:tate-depth-boundary', 'prop:modular-depth-quotient'): 'labelled depth profiles',
        ('thm:six-profile-reconstruction', 'app:decorated-parent'): 'matching-decorated parent correspondence',
        ('prop:relative-cubic-tate-plane', 'sec:balanced'): 'signed cubic of Section',
    }
    # What the verification appendix says about each result that points to it.
    evidence = {
        'lem:projective-trade-reduction': 'projective pullback',
        'lem:uniform-sheet-exclusion': 'small-field trade bundle exhausts',
        'thm:balanced-orbit-completeness': 'structural Lean corroboration',
        'lem:shared-radial-cycle': 'independent Dickson replay',
        'thm:rank-three-quotients': 'matching-module bundle supplies',
        'cor:h3-affine-origin': 'equivariant-rank bundle checks',
        'cor:h3-middle-layer': 'equivariant-rank bundle checks',
        'prop:radical-hadamard': 'finite moments and ranks as cross-checks',
        'prop:modular-sheet-mechanism': 'independently reconstructs the permutation-module conclusions',
        'thm:fixed-line-chow-rigidity': 'structural Lean gate for the radial-translation implications',
        'lem:hyperplane-square': 'kernel-checked hyperplane-square implication',
        'thm:balanced-cubic': 'finite moments and ranks as cross-checks',
        'cor:graded-evaluation': 'cross-checks the moment data',
        'cor:self-associated-gorenstein': 'Gorenstein bundle checks',
        'thm:six-profile-reconstruction': 'profile-incidence bundle computes one row per double coset',
        'cor:decorated-sheet-classifier': 'decorated-parent bundle identifies a singleton matching with its parent',
        'cor:profile-ray-weights': 'profile-incidence bundle computes one row per double coset',
        'prop:modular-depth-quotient': 'invariant, coinvariant, and depth calculations with replay',
        'prop:relative-cubic-tate-plane': 'relative-cubic-depth bundle computes the modular and Tate rank patterns',
        'lem:split-inert-frames': 'check the displayed roots',
        'thm:rank-three-arithmetic-gluing': 'Lean gate and normalized certificate/replay',
    }
    start = article.index('id="sec:verification"')
    evidence_text = ' '.join(article[start:article.index('<h2 id="ai-assistance-disclosure"', start)].split())
    missing = []
    for key, n in nodes.items():
        if 'bib' in n:
            continue
        text = scope(article, key)
        for group in ('uses', 'context'):
            for target in n[group]:
                if target == EVIDENCE:
                    if evidence[key] not in evidence_text:
                        missing.append((key, group, target))
                elif (key, target) in implicit:
                    if implicit[key, target] not in text:
                        missing.append((key, group, target))
                elif f'href="#{target}"' not in text:
                    missing.append((key, group, target))
        for target in n['sources']:
            if f'href="#{target}"' not in text:
                missing.append((key, 'sources', target))
    assert not missing, missing
    assert {k for k, n in nodes.items() if EVIDENCE in n['context']} == set(evidence)
    for key in RESULTS:
        assert f'id="{key}"' in article, key


def claims(nodes):
    return {}
