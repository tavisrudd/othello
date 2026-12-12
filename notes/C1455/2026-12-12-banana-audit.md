# C1455 · Banana and sunset scalar orders · 2026-12-12

**0 full text, 11 partial, 0 abstract-only individual assessments.** Targeted
passages from the papers themselves. The approximate ten-work budget ran one
over because I counted the two coordinate-space papers together while selecting
sources. Private comparison only. No priority verdict or change to a ledger.

**Direct overlap.** The precise generic order is already Lairez–Vanhove's
Conjecture 4.0.1 [1]. Vanhove [4] states it as the order and gives exactly the
weighted series. The logarithmic profile and total period count appeared in
[2,3]. This pre-empts proposing the formula or identifying that series as a
banana period. Credit those results even if scalar minimality is established
independently. The recent proof [11] addresses a different rank. The passages
checked leave the proof status of the generic scalar assertion unresolved here.

## Identify the function before comparing ranks

Use n positive lengths, L = n−1 loops, masses m_i = w_i, t = p² and z = 1/t.
Independent uniform angles kill terms with unequal exponent vectors. Thus

    F(z) = Σ_{r∈N^n} (|r|! / ∏ r_i!)² ∏ (w_i² z)^{r_i},
    π(t) = t⁻¹ F(1/t).

This is [4] (35)–(36), the holomorphic maximal cut at infinity. The second
identity uses its series normalization. Inversion and multiplication by a
nonzero rational function preserve minimum homogeneous scalar order over
C(t) for fixed masses, and over the corresponding rational function field
with symbolic masses. This comparison concerns one germ. A relation for all
periods supplies an upper bound. Equality needs cyclicity and survival on this
cycle, e.g. irreducibility of the scalar operator as explained in [1] p. 15.
An inhomogeneous equation for the uncut integral alone does not certify that.
In [1] (4.11) the displayed sum omits the weights and prints an inconsistent
summation index. Use [4] for the weighted identity.

## Source comparisons

Bracket numbers also index the access register below. Statements about what
the evidence establishes are my assessment of the indicated passages.

1. **Lairez and Vanhove, Algorithms for minimal Picard-Fuchs operators of
   Feynman integrals.** §4, Conjecture 4.0.1 (4.6)–(4.8) gives
   2^n − binom(n+1, floor((n+1)/2)) for generic masses, n ≥ 2. Pascal's
   identity gives exactly the two subtractions in the question. The conjecture
   also describes the leading coefficient, including thresholds and apparent
   singularities. Order alone would settle only that part. The discussion
   after (4.9) gives equal-mass order n−1. They report the generic sequence
   1, 2, 6, 12, 29 for n = 2 through 6. In §4.6 the 58 for seven edges
   comes from fixed random integer masses modulo a large prime. Keep it as
   computational evidence. They explicitly distinguish this from a full
   computation. §§4.3–4.5 give the following useful comparisons. I have
   transcribed orders, without independently certifying minimality.

   | n | group sizes → reported order |
   |---|---|
   | 4 | 1111 → 6, 211 → 5, 31 and 22 → 4, 4 → 3 |
   | 5 | 11111 → 12, 2111 → 10, 311 and 221 → 8, 41 and 32 → 6, 5 → 4 |
   | 6 | 111111 → 29, 21111 → 23, 3111 → 17, 2211 → 18, 411 → 12, 321 → 13, 51 → 8, 42 and 33 → 9, 6 → 5 |

   In §4.5 the three-group heading includes 222, but the accompanying
   sentence specifies orders only for 411 and 321. In particular, counting
   distinct masses alone already fails at n = 6.

2. **Bönisch, Fischbach, Klemm, Nega and Safari, Analytic Structure of all
   Loop Banana Amplitudes.** (3.35) treats the vertical dimensions. §4.2,
   Table 4 and (4.9)–(4.14) propose the all-loop extension from explicit
   L = 2,3,4 calculations. Closed-cycle log degree k has count
   binom(n,min(k,n−2−k)), 0 ≤ k ≤ n−2. Leading terms are square-free log
   monomials at low degree and sums on complements at high degree. Their
   (4.13) is precisely the generic total above. Exclude the extra degree-L
   chain solution (4.14). These are several-variable Frobenius data.
3. **Bönisch, Duhr, Fischbach, Klemm and Nega, Feynman Integrals in
   Dimensional Regularization and Extensions of Calabi-Yau Motives.**
   §2.1 around (2.7)–(2.8) states the same D=2 generic-mass top-sector
   count and graded dimensions, compared with 2^n−n−1 at generic regulator.
   The derivatives there vary individual mass ratios. §3 links horizontal
   cohomology to maximal-cut contours and mirror vertical classes. The
   weight-filtration isomorphism (3.72)(ii) and the discussion of
   multi-parameter limiting Hodge numbers after (3.78) explain why these
   dimensions bear on Jordan blocks. They do not by themselves show
   independence of the restrictions to one fixed ray.
4. **Vanhove, The multiloop sunset to all orders.** §§3.1–3.2 (30)–(36)
   state the generic order as fact, cite a group of references including
   [1–3,5], and identify the homogeneous period. The paragraph after (34)
   attributes the reduction to integer-dimensional relations. There is no
   scalar lower-bound argument in that passage. Theorem 2.1 gives a generic
   expansion of the full integral. §4 explicitly uses minimal order L for
   equal masses, with the log ladder 0 through L−1 in Definition 4.1.
   Theorem 4.1 is an equal-mass integral representation. Neither theorem
   statement asserts generic scalar minimality. Treat (32) as a direct
   prior assertion even though its proof chain is not closed here.
5. **Maggio and Sohnle, On canonical differential equations for Calabi-Yau
   multi-scale Feynman integrals.** §§5.1–5.2 give two-parameter examples.
   For 31 and 22 the K3 period profile is (1,2,1). Quadratic elimination
   of the last period does not give a linear rank of three. For 41 they
   find six independent maximal-cut solutions at zero regulator with
   profile (1,2,2,1), (5.28)–(5.29). These agree with [1].
6. **Mishnyakov, Morozov and Reva, On factorization hierarchy of equations
   for banana Feynman amplitudes.** Around (36) they explicitly call the
   generic D=2 formula conjectural and distinguish the D-dependent problem.
7. **Mishnyakov, Morozov, Reva and Suprun, From equations in coordinate
   space to Picard-Fuchs and back.** Introduction (1), (136)–(138) and
   closing questions on pp. 40–41 distinguish the transformed equation
   from its right Picard–Fuchs factor. They leave extracting the order
   directly from position space and accounting for distributional
   solutions as problems. This is close methodological overlap.
8. **de la Cruz and Vanhove, Algorithm for differential equations for
   Feynman integrals in general dimensions.** §6.1 case 1111 gives order
   11 with regulator. At zero regulator five first-order factors precede
   the order-six operator on the right. Appendix A reports equal-mass
   computations through twenty loops.
9. **Vanhove, Picard-Fuchs Equations of Twisted Differential forms
   associated to Feynman Integrals.** §4.3 (4.22)–(4.25) gives the
   equal-mass order n−1 at zero regulator and reprises the four-mass
   factorization. Distinguish arbitrary n from varying spacetime D.
10. **Flieger, D-ideal of generic mass banana integrals in dimensional
    regularization.** §3.3 calculates ranks through eight loops and
    Conjecture 1 proposes generators with rank 2^n−1. This includes more
    than the homogeneous cut.
11. **Brunello, Flieger, Goto, Matsubara-Heo and Takayama, Banana
    D-modules** (20 November 2026). Theorem 1.1 proves rank 2^n−1 for
    their multi-variable module M(α), answering the rank question in [10].
    Theorem 6.1 requires nonintegrality of the indicated subset sums.
    In particular α₀+αᵢ = νᵢ+1 excludes integer propagator powers, as
    the authors point out. Here νᵢ=1 and D=2 give all αᵢ=1. The theorem
    cannot supply the required irreducibility. Theorem 7.3 concerns
    simultaneous triangularization under a particular integrable d-log
    ansatz. It is not a Jordan partition for the resonant radial cut.

## Access register and limits

The comparison above is from the focused source reader. The reader stopped before filing a complete search trail. I retained the partial substantive comparison, independently checked the central statements of [1] around (3.2)–(3.4) and (4.1)–(4.10), [4] at (30)–(35) and [11] at Theorems 1.1 and 6.1, and verified the following cache hashes. These entries identify the cached matching sources. The cache title for [3] is abbreviated to Banana geometry, and its PDF title page gives the full title above. For [6] the register uses the arXiv version. A matching journal version also exists in the cache. The incomplete original access trail prevents a closed search or novelty inference here. Any absence claim would require a new logged audit.

1. arXiv:2209.10962 · https://arxiv.org/pdf/2209.10962 · 503738f9aee64b767ba5e93bcd1ff9ea0eff763a40d177564c14fc78df00f717
2. arXiv:2008.10574 · https://arxiv.org/pdf/2008.10574 · 30aa3560e698a1c2464648af0e39590356d3a4147613f4cb56b8c3fb215f4379
3. arXiv:2108.05310 · https://arxiv.org/pdf/2108.05310 · 4d90f41d832c8ab4dd903399c3245e3fb8f018acd00ee7f3f10db09cbe173098
4. arXiv:2603.03183 · https://arxiv.org/pdf/2603.03183 · c0d096179ad2dfe8d82cf7d44290a033ad16c8538eb8fa63900d73b974b8915b
5. arXiv:2504.17757 · https://arxiv.org/pdf/2504.17757 · ab6e600ebb85e0f84f2354c7fdee2740d38e6459fe22b21ed8e9f9ac77d83a0b
6. arXiv:2311.13524 · https://arxiv.org/pdf/2311.13524 · c7ab2db78b3e214f068ab2c5fc7153ea4a5f72035cd8e6216c8ee26c5ca348c5
7. arXiv:2404.03069 · https://arxiv.org/pdf/2404.03069 · c35e9209bd255d64d385af00410cf44dd265de7a082ad78dbc15e4526712ed61
8. arXiv:2401.09908 · https://arxiv.org/pdf/2401.09908 · ca43bde2a12c449027b0f7275d4afa260bd2331b7d7975a4ec6573e28aa71574
9. arXiv:2604.09129 · https://arxiv.org/pdf/2604.09129 · b1a1ae71dd8f644cb06e3cca7e63e433a533e754d665026fd8c204f323eb1371
10. arXiv:2508.04309 · https://arxiv.org/pdf/2508.04309 · dbcc39b766f0095d2e97ce1704322a3bbbea1ce006b5fdfe7141374421598452
11. arXiv:2611.27546 · https://arxiv.org/pdf/2611.27546 · 7ec6a8f3cd18a6c898f677aef31f3df5af3b2a265382f4ae0487362b6fbd9a6b

On 12 December 2026 the supplementary metadata check used the shared cache and web searches for “arxiv Feynman Integrals in Dimensional Regularization Extensions Calabi Yau Motives Bönisch Duhr” and “arxiv Lairez Vanhove conjecture 4.0.1 order sunset proof all loop banana integrals rank generic masses proof minimal scalar operator 2026”. This confirmed the title of [3] and returned [4] among related sources. It did not amount to checking the forward graph. For the mathematical distinction between the single cycle and projective certificate, see `2026-12-12-projective-certificate.md`.
