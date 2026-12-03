# Second cold referee report on the symmetric-fifth Selmer manuscript

**Review record.** A fresh `gpt-6-astra` referee read the 44-page PDF from `832a13bfc` and the verification README from `935f06a7d`, both pinned at repository HEAD `76750caf6`. The referee received the PDF text and the README in an isolated session. The review scope excluded supplement programs and their outputs. References below to evidence absent from the submission describe what the referee could inspect. The subsequent enclosure update `ea26cc470` postdates the reviewed files.

---

**Referee report**

**Recommendation: major revision, with renewed consideration after the essential computational evidence is supplied and the Hecke-value certification is made fully auditable.**

This report concerns only the supplied 44-page manuscript and `verification/README.md`. I have not consulted external sources or executed supplementary programs. References to computations below distinguish checks possible from the printed material from assertions whose supporting artifacts are not included in this submission.

The manuscript proposes a substantial result: two explicitly constructed Fano cycles give a basis of the **integral** Bloch–Kato Selmer lattice for \(\operatorname{Sym}^5T_7(E)(-2)\), for one specified elliptic curve. Its proof combines an arithmetic intersection calculation giving independence modulo seven with a residual descent giving an upper bound. The upper bound ultimately depends on isolating a rational number through a certified Hecke \(L\)-value and a unit-index bound. A separate calculation establishes that the central analytic order is zero or two.

The printed mathematical architecture is coherent, and several delicate transitions receive convincing explanations. I have not established a fatal mathematical error in that architecture. Nevertheless, the main theorem depends on computational witnesses and outputs that the PDF and README describe but do not contain. Consequently, this submission does not presently permit verification of indispensable parts of either theorem. There are also specific omissions in the exposition of the decisive Hecke-value error bound.

**Contribution and precise scope.** If verified, Theorem 1.1 would be a significant explicit arithmetic application of Fano surfaces. Its strength is not merely the construction of two nonzero rational Selmer classes: their independence modulo seven, together with the residual upper bound, proves that they generate the specified integral lattice without an index divisible by seven.

The scope is appropriately specific: one elliptic curve, its symmetric fifth power, and the coefficient prime seven. Proposition 5.3 additionally asserts independence modulo algebraic equivalence over \(\mathbb C\). The paper does not establish central vanishing, exact analytic rank two, a height formula, or the full Beilinson–Bloch–Kato conjecture. Theorem 1.2 and Remark 6.3 generally maintain these distinctions carefully. The literature discussion provides a useful account of the intended contribution, but its priority claims cannot be independently assessed from the permitted materials.

**Mathematical steps checked.**

- **Projector and cycle construction, pp. 8–9, Propositions 2.6 and 2.11.** The signed permutation projector correctly selects the symmetric fifth power because the five degree-one factors contribute the Koszul sign. Its denominator is a unit at seven. The Hochschild–Serre argument isolates the \((1,5)\) term, and the half-trace and prime-to-seven isogeny construction are compatible with the claimed integral coefficient ring.

- **Calibration and arithmetic diagonal, pp. 12–15, Lemmas 3.3–3.5.** The printed infinite-order witness in Lemma 3.3 is internally consistent. Conditional on the stated incidence evaluations, the degree calculation gives \(\gamma^2=4\), explaining the scale in the cup form. Particularly importantly, Lemma 3.5 addresses equality in arithmetic cohomology, not merely geometric cohomology: the possible Hochschild–Serre ambiguity is annihilated because \(H^1(S)\) consists of copies of \(W\), whereas \(cH^2(S)\) contains none. This is a substantive strength of the proof.

- **Detector values and independence, pp. 15–18.** The derivation separates the cup-form scale, the inverse-surface factor, the projector, and the isogeny transport. The displayed detector rows and transports are consistent with the resulting rows \((0,1),(3,0),(5,2)\), whose minors are indeed \(4,2,6\) modulo seven. This checks the arithmetic after the raw fixed-line sums have been supplied; it does not verify those sums.

- **Residual descent, pp. 19–24, Propositions 4.1–4.9.** The moment-map exact sequence has the stated dimensions and equivariance, and its polynomial kernel argument uses \(5=7-2\) correctly. The Kummer-character convention is consistent with \(\mathbb F_7(\chi)=\mu_7\otimes\theta^{-1}\). The ordinary condition supplies a necessary vanishing condition, while the moment gives a separate global necessary condition. The printed unit matrices have the stated determinants, and the two proposed kernel vectors satisfy both displayed rows. The underlying unit evaluations remain computational inputs.

- **Class-number separation and integral conclusion, pp. 25–31.** The argument separates the faithful class-group component, the unit index, and the regulator normalization. The local regulator factors printed in Proposition 4.14 multiply to \(256\cdot12^4\). Conditional on the numerical and enumeration inputs, the rational-separation argument in Corollary 4.18 is valid: a rational \(N/d\) with \(d\le22{,}776{,}299\), lying within \(8\cdot10^{-9}\) of one, must equal one. Section 5 then correctly uses saturation and Nakayama’s lemma to obtain a basis, rather than merely rational independence.

- **Analytic order, pp. 33–36.** Taking the cited automorphy and compatibility results in their stated formulations, the local decomposition and completed functional equation give the required symmetry. The identity recovering \(L''(3)\) from the two Taylor coefficients of \(\Phi\) is correct. The printed error formulas are consistent with the rounded bounds in Table 5. Subject to the coefficient and ball computations, the conclusion is precisely order zero or two. A small numerical enclosure of \(L(3)\) does not settle its vanishing.

The Hodge-theoretic argument in Proposition 5.3, p. 32, also supplies the relevant obstruction to algebraic equivalence: the irreducible symmetric-fifth Hodge structure cannot receive a nonzero map from the indicated curve cohomology with only the two middle Hodge types.

**Major comments.**

1. **Essential computational evidence is absent from the submission.**

   Section 7 and the README describe an extensive archive, but neither constitutes that archive. Several proof-critical objects cannot be reconstructed or checked from the supplied material:

   - The field models, integral basis, four units, eight overgroup generators, and product identities supporting Propositions 4.9 and 4.14 and Lemmas 4.12 and 4.15.
   - The marked residue-field embeddings and character identifications used to turn unit residues into the localization and moment rows.
   - The fixed-line and incidence outputs, and the finite linear-algebra data underlying Lemma 3.8 and Proposition 3.9.
   - The enumeration and directed-rounding evidence for Lemma 4.16.
   - The root-number, quadrature, and unrounded ball outputs supporting Propositions 4.17 and Theorem 1.2.

   These are not ancillary implementation details: they supply premises of the proofs. For example, the determinant of the printed residue matrix proves independence only after that matrix has been established as the evaluation of the claimed units.

   A revision should make the actual archive available as part of the submission, with a stable identifier and manifest. Large intermediates need not necessarily be archived if their regeneration and verification are adequately specified. The compact witnesses, exact models, programs, and decisive outputs do need to be available.

   This is an evidentiary limitation, not a finding that the reported computations are incorrect.

2. **The Hecke-value certification needs a more explicit numerical proof.**

   Proposition 4.17, pp. 29–30, is the decisive analytic input to the Selmer upper bound. The contour formula and separation strategy are persuasive, but some steps between the formulas and Table 4 remain insufficiently specified.

   In particular, the text should state the explicit unconditional estimate for
   \[
   \sum_{p>4\cdot10^8}p^{-7}
   \]
   used to obtain the two Euler-product tail constants. Displaying this prime sum does not by itself establish the numerical bounds. The weighted-integral evaluation used to convert that tail into an error in \(L_K(1,\psi)\) should likewise be specified. Division by \(|w-1|\) or \(|w|\) introduces a square-root denominator; an explicit rationalizing substitution or a justified upper bound would complete the explanation of the asserted partial-fraction calculation.

   The quadrature certification should expose the actual bounds \(M_2,M_4\), the omitted-node estimates, and their outward rounding. The same applies to the claimed Taylor/binning error in evaluating the finite products. These details may reside in an accessible verifier rather than crowding the main text, but they are necessary to assess the enclosure.

   The Phragmén–Lindelöf passage on p. 29 also needs a short clarification: the displayed integrand has a pole at \(w=1\). One should remove that pole or formulate the argument outside a bounded region, and state the growth hypothesis used. This appears repairable and is not evidence against the numerical value.

3. **Independent controls should inform, but not replace, verification of the proof computations.**

   The manuscript deserves credit for distinguishing producers from verifiers and reproducibility from correctness. It also candidly identifies shared components and limitations of K1–K4.

   Those distinctions matter editorially. K2 tests compatibility after fitting a matrix; K3 gives empirical agreement without an enclosure; K4 tests a related geometric calculation at another member and coefficient prime. None independently establishes the precise enclosure needed in Corollary 4.18 or the principal detector rows.

   Before acceptance, a computational review should concentrate on the completeness and one-sided rounding of the unit enumeration, the character and local-marking conventions, and the rigorous Hecke-value error budget. A separate geometric audit should check the fixed-line enumeration and incidence evaluations. Merely reproducing the archived bytes would not settle these correctness questions.

**Minor corrections and exposition.**

- **Incorrect cohomology statement, p. 37.** The displayed assertion \(H^*(S)=\bigwedge^*(W\otimes U)\) is false for a surface. The exterior algebra on its ten-dimensional \(H^1\) has the wrong higher-degree dimensions. The fixed-point formula itself is consistent with the degree-two exterior-square identification and Poincaré duality. Replace the assertion with those precise facts.

- **Incorrect range for an estimate, p. 30(ii).** The finite Euler products are holomorphic for \(\Re w>0\), but the stated bound by \(\zeta(\Re w)^8\) is justified by the absolute Euler-product argument for \(\Re w>1\). This covers the lines actually used, so the correction need not change the computation.

- **Family argument, Lemma 3.3, pp. 12–13.** Specify the open parameter scheme over which the incidence maps extend to relative morphisms and the intersection number is constant. This would clarify the passage from the calibrated member \(s=3\) to all required members.

- **Specialization, Proposition 5.3, p. 32.** Expand the last sentence slightly: spread the finite algebraic-equivalence data over a finitely generated base and choose a suitable closed point, obtaining a relation over a number field.

- **Computational cross-reference, p. 22.** The manuscript attributes the field facts, including the class number of \(K\), to `selmer_descent_fields`; the README assigns the certified class-number calculation to `selmer_descent_rows`. Align these references.

The organization is generally effective. Table 1, the explicit proof dependencies, and the separation of unconditional results from Remark 6.3 help the reader navigate a technically diverse argument. The principal obstacle to acceptance is not the ambition or organization of the paper, but the gap between describing a computer-assisted proof and supplying its checkable evidence. The proposed result merits further consideration once that gap and the specified analytic details are addressed.
