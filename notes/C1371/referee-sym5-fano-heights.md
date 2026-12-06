# Referee report

**Manuscript:** Tavis Rudd, *Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve*, December 2026 draft, 118 pages, with the accompanying README.

**Recommendation:** Major revision, with further mathematical and computational verification before acceptance.

**PDF SHA-256:** `632ee83f3d8146ef57d578c318e2d1c61ae5e968b096db0908a868cd537d2bbd`

## Scope of this report

My sole review inputs were the supplied PDF and README. I read the complete manuscript, including its bibliography, and examined the README. I used text extraction and inspected selected rendered pages. I did not consult the companion papers, the verification directory, linked artifacts, external literature, or another referee. Consequently, references below to the contents of cited works describe the manuscript's use of those works; they do not certify the accuracy of the citations or the external results. Likewise, I distinguish checking arithmetic displayed in the paper from independently replaying its computer-assisted proof. The latter has not been performed in this review. Page numbers are the manuscript's printed page numbers.

## 1. Summary and contribution

The manuscript studies two explicitly specified projected Fano-surface cycles on the fifth power of the elliptic curve

\[
E:y^2=x^3-x^2-77x+289
\]

and compares their Beilinson–Bloch height determinant with the central quadratic coefficient of the symmetric-fifth-power L-function. Its central numerical assertion is

\[
\left|\frac{L''(\operatorname{Sym}^5 E,3)}{2\Omega Rq_0}-1\right|<5.08\cdot10^{-45},
\qquad q_0=\frac1{2^{13}11^3}.
\]

The paper treats this as a computer-assisted theorem about proximity, not an exact rationality theorem. The height computation does not use the analytic leading coefficient as an input.

There are several substantial contributions rather than a single numerical experiment:

- Theorem 1.1 and Section 2 compute the finite height matrix in specified rational frames. Its only nonzero entry is the second diagonal entry, \((496/45)\log 11\); the dyadic contribution is zero.
- Section 5 identifies normal-function continuations with absolute Haar heights and determines the arithmetic corrections needed to place them in those rational frames. The mixed correction is \(144\log 11\). Proposition 5.44 gives a narrow enclosure for the global determinant, approximately \(128422088.58607498\).
- Section 6 encloses the analytic quantity independently, with a second, sharper enclosure using the imported central-vanishing theorem.
- Section 7 proves small-prime divisibility and finite-local-condition statements, detects a nonzero mod-five cycle class by specialization at 181, determines the primal/dual Selmer-lattice index at five in rational rank two, and proves a conditional square-order statement at five. It also computes local factors and formulates a conditional exact leading-term criterion.
- Section 3 develops a separate diagonal-height formula on the source Jacobians. Its proposed numerical cross-check remains unfinished, and the manuscript expressly does not use it to prove the Section 5 result.

The overall undertaking is ambitious and potentially important. The most interesting feature is the identification of a global height of named higher-codimension cycles, with all scalar conventions controlled, independently of the L-value. The extensive arithmetic analysis is valuable but should not obscure the distinction between that achieved comparison and the unresolved exact conjectural formula.

## 2. Significance, scope, and literature

If the geometric identifications and computational certificates withstand independent verification, this is a significant example in explicit arithmetic geometry. A rank-two central comparison for a symmetric-fifth motive, involving actual algebraic cycles and a global height determinant, goes well beyond merely observing an apparent rational value of an L-function divided by a period. The finite correction matters numerically: its inclusion changes the determinant by about 2.4%, so this is a genuinely global calculation.

The scope is nevertheless one principally studied elliptic curve and two specific cycles, with important imported inputs from [46]. The exact equality with \(q_0\), rationality of the quotient, the absolute dyadic exponential volume, the dyadic global dual index, and the remaining absolute cycle indices and Bloch–Kato group orders remain open. Proposition 7.9 is an equivalence under realization and finiteness hypotheses, not a proof of the leading-term conjecture.

The literature discussion on p. 2 is unusually careful about distinctions that are essential here: central versus noncentral evaluation, ordinary height pairing versus higher Chow regulator, explicit cycles versus extension data, and rank one versus rank two. The references to Heegner and Gross–Kudla–Schoen cycles, Golyshev, Buhler–Schoen–Top, and the two noncentral rank-two comparisons give a plausible intellectual setting. The discussion of limiting Hodge structures and tropical local heights also indicates the relevant computational background.

I cannot verify the two priority claims from the supplied materials alone. Their repeated “to our knowledge” qualification is appropriate, but a journal version should make the comparison more precise. A compact paragraph or table identifying the motive, centrality, rank, kind of regulator, and independently evaluated quantities in the nearest examples would make the claimed novelty assessable. In particular, the existence of a height formula and the prior independent numerical evaluation of both its sides are different achievements; the present wording should explain that distinction explicitly. The Hodge-level qualification should also be connected directly to the non-CM symmetric-fifth realization in this example rather than left mainly as a definition preceding the priority claim.

The bibliography is broad and generally supplies useful theorem-level references. It covers the major geometric, cohomological, nonarchimedean, and arithmetic ingredients. Its adequacy as a verified bibliography remains a separate matter because its sources were not among my review inputs. Several entries need bibliographic completion or firmer version identification: [7], [11], [35], and [62] omit some standard publication metadata; [43] and [60] rely on linked authors' manuscripts without a clear dated version in the visible reference; [60] should give the authors' full bibliographic names. The embedded link in [14] does pin a repository revision, which is helpful, but the visible entry should expose that version information. The important unpublished inputs [24], [46], and [47] should have fixed, accessible versions suitable for coordinated refereeing.

The README names *Selmer Rank in a Symmetric Fifth-Power Family*, with a progression and density-one assertion. That is not the title of [46], and the supplied manuscript does not establish that family claim. Please identify and link the precise companion, explain its relation to [46], and state its status. This is an attribution/documentation request, not a finding that the family assertion is false.

## 3. Correctness and evidence boundaries

### Finite heights and normalization

The finite-height argument is one of the stronger parts of the manuscript. Proposition 2.1, pp. 4–5, explicitly tracks the Fourier-height sign, the single surviving projector denominator, the factor from inversion, and probability Haar normalization. Lemma 2.3, pp. 5–6, separates the fourfold global trace factor from a comparison of individual local frames. This is exactly the sort of distinction that can otherwise invalidate a numerical height comparison.

Lemma 2.5, pp. 7–9, gives a substantial local-degree argument rather than assuming that a tropical lattice index is automatically the scheme-theoretic multiplicity. The coupled smoothing calculation in Section 2.5 and the worked crossing on pp. 14–15 are also useful. The manuscript correctly says that the two counters share their geometric input; agreement of their totals is not independent evidence for chart coverage or the marked offsets.

I checked several displayed conversions directly. The local log-mean in Proposition 2.8 gives

\[
\frac{253952}{3\cdot7680}=\frac{496}{45}.
\]

Likewise, \(17694720/(16\cdot7680)=144\), and the expression for the reciprocal diagonal scalar on p. 91 gives \(-2678784\). These checks support internal normalization consistency; they do not verify the geometric inputs or the large enumerations.

### Archimedean transport

Section 5 contains the main burden of proof. It is not enough to solve the differential equation accurately: one must identify its source with the named cycles, fix the flat ambiguity, identify the continued potential with the Haar height, and compare the resulting rational frame at every relevant finite prime. The manuscript recognizes and addresses all four issues.

Particularly good are the separation of exact existence from an interval fit in Comparison 1 and pp. 93–94, the distinction between ordinary and compactly supported classes in Lemmas 5.9–5.12, and the harmonic uniqueness arguments in Propositions 5.19 and 5.33. A small numerical residual is expressly not used as a proof of exact monodromy compatibility. The source coefficient lattice and independent degree bounds are what allow numerical isolation to become exact arithmetic.

The uniform support arguments at three and two are also substantive, not just finite-field spot checks. Propositions 5.36 and 5.39 use finite flat kernels, based translations, minimal-class degrees, and extension of a Chow map to cover arbitrary traits and successive anchor specializations. The distinction between the open dyadic discs in Lemma 5.22 and the closed disk in Propositions 5.38–5.40 is important and is made in the text. I do not find it legitimate to dismiss these statements simply because a pointwise finite calculation would be insufficient: the manuscript supplies additional geometric arguments aimed precisely at that problem.

I have not, however, independently verified all the cited comparison and extension results or the finite identities that enter this chain. Several foundational statements are proved through long chains of forward references and repeated extension arguments. Before acceptance, those chains need a more explicit auditable presentation and the exact certificate package needs specialist checking. The numerical endpoint alone cannot resolve an error in one of these identifications.

Section 3 is commendably candid about its evidence boundary. The algebraic section construction, the fitted complex theta section, and the unevaluated elliptic correction are different objects or stages. The residuals reported on p. 23 do not certify the algebraic-to-complex section comparison. The paper says this clearly, and the incompleteness there should not be counted as a gap in Section 5, which explicitly does not depend on it.

### Analytic enclosure

Section 6 is relatively compact and understandable. It supplies the Euler-factor conventions, completion, central coefficient extraction, four error sources, quadrature parameters, and primitive period normalization. The wider interval does not need central vanishing, but it still uses the analytic continuation and functional equation imported from [46]. The sharper interval additionally uses \(L(3)=0\). These are accurately separated in the main text and README.

Direct multiplication of the displayed determinant center by \(q_0\) gives

\[
11.7780048727309211379299877492505141366301569672505727868\ldots,
\]

which lies inside both analytic intervals in Proposition 6.1. This is an internal check of the printed comparison. It does not independently validate the derivative quadrature or the 52-decimal-place determinant enclosure. The modestly rounded height entries in Proposition 5.44 cannot reproduce that latter enclosure; the unrounded balls are essential, as the paper acknowledges.

### Arithmetic consequences

The arguments in Sections 7.1–7.2 use substantially more than the real comparison. In particular, the mod-five specialization detects a specific integral class, and Lemma 7.3 controls the full relevant Selmer kernel, not merely the two cycle reductions. This is the right distinction for deducing an index for the entire primal/dual lattices. The fixed-point contributions on p. 107 also have the stated arithmetic: each marking contributes \(3\lambda\) in \(\mathbf F_5\), and the two markings contribute a nonzero \(\lambda\).

The square-order conclusion is explicitly conditional on finiteness, and its derivation includes the required perfectness argument, not just skew-symmetry of a rational polarization. The rank-two realization hypotheses are retained in Proposition 7.9; rank information at seven is not silently treated as a proof of every rational realization comparison.

The local-factor calculations, especially the ordinary diagonal factors at three and five on pp. 109–110, deserve focused checking against the exact versions of the cited determinant theorems. Their integral normalization is essential to the final powers of small primes. I regard this as a request for more explicit justification and external verification, not a demonstrated error in the values stated.

There is, however, a definite error in the abstract's description of the arithmetic conclusion. The equation in Proposition 7.9 is

\[
\frac{(I/180)^2}{s}=2^{10+k_2+j_2}.
\]

This is not a condition only at two. Writing \(N=I/180\), it still requires

\[
2v_\ell(N)=v_\ell(s)\quad\text{for every odd prime }\ell.
\]

The paragraph immediately after Proposition 7.9 expressly retains the unresolved equality at five, and also lists the conditions at three and all other primes. Square order at five gives parity of \(v_5(s)\); it does not determine its equality with \(2v_5(N)\). The README is more accurate here than the abstract. This is an overstatement of what has been reduced, not a counterexample to the height computation.

## 4. Exposition and organization

The opening theorem, Table 1, the worked wall crossing, and the discussion after Proposition 7.9 are effective passages. The latter is particularly good about what a real interval does and does not imply: it gives no rationality, denominator bound, or seven-adic valuation of the real quotient. The statement that the target lies outside the mixed zero arc, and that values on an arc alone do not determine the target height, is another useful clarification.

The abstract is informative about independent computation and the unresolved exact equality, but its “single condition at the prime 2” sentence must be corrected. The sentence that the five-primary index has “the value ... that the Bloch–Kato formula requires” should also be made more precise: the formula involves the other unknown five-primary valuations, and the demonstrated point is that this index is computed independently.

The README is a strong overview once one reaches “What is proved, assumed and open.” Its opening sentence is not literally accurate: the quotient of the second derivative by the height determinant alone is not \(q\); the normalization \(2\Omega\) is indispensable. The displayed formula immediately repairs the ambiguity, but the bold lede should say “the normalized ratio” and name the primitive period. The first “Proved” bullet should also keep the frame qualification adjacent to the finite matrix, since a vanishing finite entry is not intrinsic independently of the rational function's scalar.

The principal organizational problem is Section 5. It occupies roughly pp. 25–97, yet its differential system appears only on p. 92. The reader encounters many dozens of pages of source, frame, compactification, and arithmetic-specialization arguments before seeing the continuation being justified. The G2/G3 labels look like internal dependency labels rather than natural mathematical organization. Numerous forward references make it difficult to distinguish a genuine dependency from an explanatory comparison.

I suggest a short initial overview stating the differential system and the three exact comparison theorems, followed by separately numbered subsections for source identification, mixed-frame comparison, diagonal-frame comparison, and certified continuation. A dependency diagram should indicate the imported results and the computer-assisted steps. The long local-model arguments can remain in the article or an integrated mathematical appendix; they should not be replaced by vague references to software. Section 3 would work better later, as an independent alternative method and future cross-check, because its unfinished computations currently interrupt the main argument.

The title substantially understates the manuscript's present scope. The paper now claims a global height determinant, certified central comparison, and new arithmetic index result in addition to finite contributions. A title reflecting that wider outcome would help readers find and assess it.

## 5. Major comments requiring revision

1. **Correct the arithmetic headline.** Replace the abstract's assertion of reduction to a single condition at two by the actual conclusion of Proposition 7.9, p. 111. State that the explicit local denominator and five-primary dual index are computed, while absolute saturation/group-order relations remain, including at odd primes. Align the abstract, README, and concluding problem with the precise hypotheses. This is a demonstrated inconsistency between the abstract and the theorem it summarizes.

2. **Make the end-to-end proof dependency auditable.** Add one main comparison theorem or a compact dependency statement connecting Theorem 1.1, Proposition 5.1, Comparisons 1–3, Proposition 5.44, and Proposition 6.1. Identify which parts use [24], [46], [47], and [48], and which are proved in this article. In particular, explain clearly how the ordinary-to-compact comparison and boundary restrictions feed the exceptional order, and how the uniform closed-disk support includes the two anchor limits. The present text contains much of the necessary argument, but its arrangement makes a specialist audit unnecessarily difficult. I am requesting a clearer proof architecture, not alleging that the dependency chain is circular.

3. **Provide the exact computational proof package for refereeing, and distinguish check from regeneration in the headline reproducibility claim.** Table 3, pp. 113–114, honestly distinguishes retained-output checks from fresh regeneration. The README's `make release-check` description should preserve that distinction just as plainly. A referee must receive the package matching the printed manifest hash, including unrounded height balls, the full source-fit enclosure, coefficient-separation witnesses, initial-period data, and analytic quadrature outputs. Include the exact initial elliptic cubic and branch conventions used on p. 93 in the mathematical specification rather than relying solely on the named Python function. This review has not inspected or replayed that package, and therefore does not certify the advertised computational tolerances.

4. **Expand the integral normalization of the good ordinary local factors.** On pp. 109–110, spell out the rank-one determinant comparison in the stated tangent basis, including the role of the unramified unit-root character, the Tate-dual factor, and the integral passage through the three-step positive filtration. Give the precise hypotheses of [3] and [45] being used at \(p=3,r=3\). The manuscript explicitly avoids an unavailable weight-three Fontaine–Laffaille shortcut; the replacement argument should be equally explicit. This is a request for justification of a delicate normalization, not a finding that \(c_3=c_5=1\) is false.

5. **Stabilize the literature and companion dependencies.** Supply dated/versioned references for the indispensable preprints and authors' manuscripts, identify the family paper named only in the README, and sharpen the comparison supporting the priority claims. The finite-height theorem and analytic comparison should be presented as using those imported theorems, without implying that this article independently proves all their hypotheses and conclusions. The current status table is a good starting point.

6. **Recast or remove the candidate-set paragraph.** On p. 112, “bands” and their widths are not defined, although claims about meeting exactly one band are made. Also, the set is finite only modulo octave scaling, and its displayed search leaves \(j_5\) free even though the preceding theorem has determined it. The text candidly notes that the \(j_5=1\) representation of the chosen center requires denominator 2025 and is outside that search cutoff. This makes the paragraph a record of candidate discovery, not evidence for the final arithmetic criterion. I independently recover the stated 491 centers per octave from the given restrictions, but cannot check the undefined band assertions. Define them and explain the paragraph's limited purpose, or move it out of the main conclusion.

## 6. Minor comments

- In the README lede, replace “the ratio ... to the height determinant” by a description explicitly including \(2\Omega\). Keep the displayed inequality.
- Give a short notation table for the several roles of \(G,W,R,P,X,u\), and distinguish the different dyadic uniformizers. The warning on p. 2 helps, but does not cover the later reuse.
- Replace “G2 (proved)” and “G3(a–c) (proved)” on p. 25 by descriptive mathematical labels. Their repeated proof-status labels add less than a clean theorem dependency reference would.
- Explain once, near the first numerical height table, why the entries are negative in the chosen convention and why the regulator uses the absolute determinant. The later discussion is correct but comes after the reader has already encountered the signs.
- Add a theorem locator to the reference to the seven-primary leading-term calculation in [46] on p. 111. It is a substantial imported conclusion.
- Distinguish the PDF checksum from the checksum of `verification/SHA256SUMS` in the release documentation. The latter is printed on p. 113 and is not the hash of this reviewed PDF.
- On p. 112, replace “A finite candidate set” by “Candidate centers modulo powers of two” if that paragraph is retained.
- The error bounds in Proposition 5.44 are responsibly rounded, but a small note stating that the displayed matrix is for orientation and the full ball is the reproducible object would help prevent attempts to derive the determinant precision from the shortened entries.
- The AI-assistance disclosure is clear about authorial responsibility. It is neither evidence for correctness nor a reason to discount the mathematics; the same proof and reproducibility standards apply.

## 7. Editorial recommendation

I recommend **major revision**, followed by examination of the fixed companion versions and the exact computational proof package. The manuscript has a potentially substantial result, several well-designed safeguards against normalization errors, and an unusually explicit discussion of the limits of numerical evidence. I have not found a demonstrated counterexample to its finite-height or global-height formulas in the supplied text. I have found a definite overstatement in the abstract, an inadequately specified candidate-band discussion, and important obstacles to auditing the very long proof chain from these two documents alone.

Acceptance should require a corrected statement of the arithmetic outcome, a substantially clearer organization of the source/frame/continuation dependencies, explicit justification of the delicate small-prime determinant normalization, and independent verification of the computer-assisted inputs. It should not require solving the open dyadic volume problem or proving exact equality with \(q_0\): those are legitimate remaining problems, provided that the published claims describe them accurately.
