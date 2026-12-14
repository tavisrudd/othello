# Referee report

## Inferred reader, question, result, mechanism and boundaries

**Reader.** The intended reader is a specialist in automorphic representations, unitary Shimura varieties and the Bloch–Kato conjecture, familiar with integral level raising, nearby cycles, polarized deformation theory and local theta correspondence. Even for such a reader, the argument requires substantial reconstruction.

**Question.** Can the existence of the specified nonzero rational finite Galois cohomology class for \(176\mathrm{c}2\) be used to force central vanishing at the particular coefficient prime \(29\), despite the absence of several of the usual integral comparison and multiplicity hypotheses?

**Claimed result.** Put
\[
 k=\mathbf Q(\sqrt3),\qquad F=k(\sqrt{-11}),\qquad
 T=\operatorname{Sym}^{5}T_{29}(E)(-2),\qquad V=T[1/29],
\]
where \(E=176\mathrm{c}2\). Write \(\Pi_0\) for the unitary-normalized symmetric-fifth base change to \(F\). The proposed implication, under the external inputs specified in the manuscript, is
\[
 0\ne z\in H_f^1(\mathbf Q,V)
 \quad\Longrightarrow\quad L(1/2,\Pi_0)=0.
\]

**Mechanism.** Assuming central nonvanishing, the authors construct a definite unitary period of ranks six and seven. They use a specially chosen moving inert prime to detect that period in the inertia restriction of an Abel–Jacobi class. A fixed polarized deformation ring bounds the loss in isolating the even character. An independently fixed odd tower and an inertia projector isolate a trivial odd Galois summand. A finite global coefficient map then gives a class pairing nontrivially with \(z\) at exactly one place, contradicting global reciprocity.

**Boundaries of this review.** I take the initial nonzero rational finite class as given. I review the implication above, including the proposed justifications for its other inputs. I separately examine the concrete replacement of the auxiliary places by the two places above \(13\). I do not evaluate the arbitrary forbidden-set extension, another curve, another proof, final numerical deductions or priority.

I read `notes/C1554/assembly.org` in full before following its dependencies. It governs the review wherever the notes disagree. All file references below are relative to `notes/C1554/`, unless otherwise indicated. References to §§6a–c mean the files in `papers/sym5-fano-selmer/sections/`. Source theorem numbers refer to the versions in the supplied packet.

---

## 1. Summary and contribution

The manuscript proposes a substantial modification of a unitary-group reciprocity argument. Its main contribution is a reduction in the strength of the integral comparison statements required to obtain a contradiction.

Three modifications carry most of the mathematical weight.

1. The authors construct a functional on the portion of inertia cohomology reached by the cycle. This avoids requiring an integral identification of the entire singular quotient with a definite automorphic module.

2. They replace a moving integral \(R=\mathbb T\) and module-freeness argument by an annihilator from a fixed polarized deformation ring. The annihilator has a denominator cost independent of the moving prime.

3. They replace a full odd-packet reconstruction by a rational dichotomy on the fixed odd character, followed by an integral inertia average. This eliminates a separate torsion loss from an odd eigenquotient.

These are mathematically meaningful changes. In particular, the first and second changes address different difficulties. Establishing the deformation-theoretic annihilator would be insufficient without the boundary functional, and the boundary functional alone would provide no global coordinate with the required local conditions.

**My principal mathematical finding is that I have not found a fatal error in the resulting conditional implication.** Several apparently serious objections fail upon following the revised dependencies. I did find a demonstrably false geometric assertion in a cited source, several places where the external hypotheses need more precise formulation, and arguments whose present exposition falls short of an adequate journal proof.

I would require major revision.

## 2. Significance and scope

The particular significance of the argument lies in its treatment of a prescribed coefficient prime. A theorem valid for all but finitely many coefficient primes does not settle the question at \(29\). The manuscript recognizes this distinction and genuinely attempts to discharge the resulting additional obligations.

The argument also isolates some potentially useful general principles.

- Spectral containment combined with sufficiently separated Hodge weights can recover more Galois information than spectral containment alone.
- A projected reciprocity calculation can survive integral defects that obstruct a full reciprocity isomorphism.
- Vanishing of a fixed characteristic-zero deformation tangent space can supply a uniform integral annihilator even when the moving Hecke algebra is poorly understood.
- Detection of an exponent in a finite quotient can suffice without constructing a characteristic-zero point lifting the prescribed congruence.

The scope should nevertheless remain narrow. The proposed proof uses special properties of the residual symmetric fifth, a carefully engineered auxiliary representation, the particular local geometry and a favorable coefficient prime. It does not establish a general integral packet comparison theorem, a general level-raising theorem, or a Selmer upper bound.

The manuscript should make these limitations part of the statement of its main result.

---

## 3. Correctness

### 3.1. What is assumed and what must be proved

The distinction is important because the list in `assembly.org:13–31` mixes several logically different kinds of input.

| Item | Status in my assessment |
|---|---|
| Existence of \(z\ne0\) in rational finite cohomology | Stipulated |
| Symmetric-power automorphy, base change and the associated characteristic-zero Galois representations | External input, with the particular application requiring verification |
| Unitary classification, local packet theory, local GGP, theta correspondence and doubling theory | External inputs |
| Compact induction of the prescribed inert local representations | Separate external input, expressly retained at `assembly.org:67` |
| Existence of the simultaneous global period with the required local properties | Intermediate assertion requiring proof |
| Appropriate Galois realizations and local compatibility for the contributing transfers | External input, whose precise scope matters |
| Integral concentration and freeness over the coefficient DVR | Listed input, with a proposed justification that can be tested |
| Actual raised even packet comparison and the fixed odd projector | Intermediate assertions requiring proof |
| Local models, filtered nearby cycles, specialization of supported fundamental classes and incidence identities | Geometric inputs, subject to the corrections discussed below |
| Existence of the tested boundary functional with the asserted valuation | Intermediate assertion requiring proof |
| Fixed polarized adjoint vanishing and the crystalline limit theorem | External inputs |
| Construction and uniformity of the annihilator and its action on the moving quotient | Intermediate assertions requiring proof |
| Regulator comparison and local duality | External inputs |
| Preservation of the finite local condition under the constructed coordinate | Intermediate assertion requiring proof |

In particular, I have not treated the desired reciprocity calculation, the actual even Galois comparison, the existence of the trivial odd image or the existence of the global finite coordinate as assumptions.

### 3.2. Arithmetic preliminaries and moving-prime conditions

**References.** §6b, lines 26–74, 315–329 and 484–505. §6c, lines 1–16 and 142–213. `assembly.org:162–183`.

I independently checked the elementary arithmetic used in the prime selection. The equation obtained from the twist convention of §6, `06-analytic-order.tex:77–79`, is
\[
 y^2=x^3-x^2-77x+289.
\]
Direct counting and reduction give the following checks.

| Prime | Trace or relevant check |
|---|---:|
| \(5\) | \(a_5=-3\) |
| \(11\) | Split multiplicative, discriminant valuation \(3\) |
| \(13\) | \(a_{13}=-4\) |
| \(23\) | \(a_{23}=3\) |
| \(29\) | \(a_{29}=0\) |
| \(349\) | \(a_{349}=14\) |

At \(5\), the Frobenius discriminant is \(-11\), a nonsquare modulo \(29\). Together with the nontrivial transvection at \(11\), this gives the asserted residual \(\mathrm{SL}_2\) subgroup. The elementary-unipotent argument survives restriction to the abelian field \(F\). Absolute irreducibility of the fifth symmetric power in characteristic \(29\) follows.

At \(13\), the two residual elliptic roots are \(5,20\). On the twisted fifth symmetric power I obtain the unsquared and squared spectra
\[
 \{1,5,13,20,22,23\},\qquad
 \{1,7,20,23,24,25\}
\]
in \(\mathbf F_{29}\). The fixed line of the square is simple and has positive unsquared sign. The latter check is essential for the affine argument.

In the inert unitary convention the even normalized Satake roots are
\[
 \{13,5,22,4,6,9\}.
\]
They constitute three inverse pairs, with sums \(11,22,26\). In particular \(p+p^{-1}=22\) modulo \(29\). I obtain
\[
 \begin{split}
 I&=p^9\prod_i(\mu_i+2)=6,\\
 D&=(p^{10}-p^8)
       \sum_j\prod_{i\ne j}(\mu_i-p-p^{-1})=19,\\
 -I(p+1)^3D&=7
 \end{split}
 \qquad\bmod 29.
\]
Here \(D\) denotes the derivative expression in this calculation only. These give the required unit determinant in the even incidence calculation. Also \(p^4\ne1\bmod29\).

The affine Chebotarev argument is sound. A particular point worth emphasizing is that the compact joint image used there must be the image **after all auxiliary choices**. In §6c, lines 167–187, reductivity of its algebraic closure, the Lie-algebra ideal argument, the elliptic unipotent directions and the nontrivial determinant give a central element acting by a nonidentity scalar on \(V\). This annihilates rational first cohomology of an open subgroup by the central cocycle identity. Restriction and corestriction give the needed vanishing for the image. Inflation–restriction then detects \(z\) on the kernel, and irreducibility gives spanning.

The prime-to-\(29\) part of the avoiding element has finite order. Taking that part preserves the residual spectra and lifts the simple fixed eigenvalue to an actual fixed eigenvalue. The computation
\[
 Pz((kg)^2)=2P\bigl(z(g)+z(k)\bigr)
\]
uses the positive unsquared sign and the origin of the cocycle over \(\mathbf Q\). It would be unjustified for an arbitrary class over \(F\). The stipulated class has the required origin.

The constants can therefore be fixed in the order stated. Corestriction also proves the initial rational restriction is injective.

### 3.3. The auxiliary period

**References.** `assembly.org:33–106`, `auxiliary.org:3–169,180–254`, `theta-repair.org:5–102`, `source-repairs.org:3–93`, `split-test.org:68–95`, §6b, lines 115–213.

#### Equal rank

I checked the replacement for the equal-rank invocation in Peng, arXiv:2509.18615, Theorem 4.4.4 and the proof of Theorem 5.1.8.

The printed dimension condition and splitting formulas cannot simply be applied as written. The revision is justified in separating the equal-rank argument from them.

For split \(W\) of rank six, Li, arXiv:2402.12159, §§2.4–2.5, gives the relevant equal-rank nonvanishing criterion and the coherence consequence of the doubling sign. The finite-factor assertion used in `auxiliary.org:78–85` is expressly stated in Li–Liu, arXiv:2006.06139, Remark 3.5, with Yamana's lemma cited there. At infinity the gamma arguments at the center are \(1,2,3\), each twice. The factors in the comparison are units at the relevant point.

The argument comparing orders of meromorphic germs is legitimate. It avoids any assertion of Euler-product convergence at the center. The factor \(L(1,\eta)\) is finite and nonzero. With the stipulated local real theta correspondence the coherent target is definite, and the convergence issue in the Rallis formula is resolved by anisotropy.

I also checked the conjugation convention against the PDF of Peng, particularly pp. 36, 39 and 42–43. The bars matter. In those conventions the intended choices must be written
\[
 \pi_0=\overline{\theta_{W_6,V_6}(\sigma_0)},\qquad
 \sigma_0=\theta_{V_6,W_6}(\overline{\pi_0}),\qquad
 \pi_1=\theta_{W_6,V_7}(\overline{\sigma_1}).
\]
These are consistent with the seesaw integral. The wording at `assembly.org:54–56` should give these formulas explicitly.

#### Inert local seesaw

The correction in `theta-repair.org:28–74` handles an actual logical problem. A functional on a big theta lift does not automatically descend through its irreducible quotient.

With the local unramified splitting character satisfying \(\mu^2=1\), the powers in Gan–Ichino, arXiv:1409.6824, §§5.1–5.2, give the required three splittings. The six-block \(B\) omits \(1\). The almost-equal-rank correspondence of Theorem 4.4(i) therefore supplies the desired small odd lift.

The map from the big odd lift onto the selected odd representation suffices. Composing with the Bessel functional and taking the maximal isotypic quotients successively gives
\[
 \operatorname{Hom}_{U(W)}
   \bigl(\Theta_{V\to W}(\pi_0^\vee)\otimes\omega,\tau\bigr)\ne0.
\]
This argument takes place in smooth representation categories at the prescribed finite places. The even input is tempered. Theorem 4.1(v), with the reversal of Hermitian and skew-Hermitian spaces explained in the note, gives the missing irreducibility. The local packet singleton argument then identifies the even member and the skew space.

I find this correction adequate conditional on the stated local correspondence and compact-induction input.

#### The additional split place

I checked the finite flag argument in `auxiliary.org:180–237` independently. The stabilizer of the appropriate flag-row pair is indeed
\[
 H=\operatorname{diag}(B_5^-,1).
\]
The successive choices of nonzero column characters use finite cuspidality correctly. If one of the indicated column groups fixed the chosen vector, the preceding choices would make the relevant proper parabolic radical fix it as well.

For \(h\ne1\) in \(H\), taking the last row differing from the identity gives a column character moved by \(h\). Orthogonality therefore shows that the \(H\)-average of a suitable Whittaker vector is nonzero. This proves the required occurrence in the permutation module. The argument applies to the dual type too.

The subsequent compact-type exclusion of proper parabolic induction is valid by compact exactness and Frobenius reciprocity. No central uniformizer has been prescribed or needs to be prescribed.

The separated-evaluation argument of §6b, lines 167–205, also survives the use of a finite sum of tensors. The two families span the respective finite-dimensional duals. Weak approximation gives the first separation, and a shrinking outside coset together with summable Schwartz bounds gives the second. The supercuspidal factor kills proper constant terms. An equivariant nonzero cuspidal projection retains the selected local types.

The classification issue at this point deserves an explicit qualification, discussed in Major Comment 2 below.

#### Identification of the transfers

Ichino, arXiv:2008.06174, Lemma 8.4, gives the split odd theta parameter for unitary unramified inducing characters. The revised order of argument supplies the required temperedness of the auxiliary six-dimensional transfer before applying this result. Its holomorphic dual has the six distinct half-integral exponents recorded in `source-repairs.org:69–75`. These have the rank-six algebraicity parity.

The equal-rank split calculation is consistent with the type-II support formula in Moss–Trias, arXiv:2312.12031, §1. In particular the inverse transpose in the right matrix variable and the equal modulus powers must both be included. Li's explicit model in §2.1 supplies the trivial determinant phases in this case.

A nontrivial Arthur string would give a ratio of two roots equal to the residue cardinality or its inverse. The resulting unitary spectrum excludes it. Ramakrishnan, arXiv:1806.08429, Theorem A, then applies to the isobaric transfers over the quadratic extension. Its degree-one condition is appropriate here. The order of these operations in `source-repairs.org:79–93` is important.

At \(29\), the normalized spherical Rankin integral gives the required nonzero local value. I checked the power of the determinant in Matringe, arXiv:1201.5506, §1, equation (4). For ranks seven and six it is \(s-1/2\). Temperedness makes the spherical factor finite and nonzero at the center. Local multiplicity one and compatible hyperspecial choices complete this part of the argument.

### 3.4. Concentration, packets and rational Galois comparison

**References.** `split-test.org:10–66`, `normalization.org:5–111`, `containment.org:11–94`, `reconstruction.org:27–94`, `packet-check.org:3–125`, `source-repairs.org:138–152`.

The new genericity test is logically preferable to the earlier attempt to attach Galois representations to all initially unidentified Arthur parameters.

For an individual contributor, choose a completely split test prime congruent to \(1\bmod29\) with distinct residual roots. A nontrivial Arthur string has adjacent roots whose ratio is the residue cardinality. The roots are units because the full normalized polynomial is integral with unit constant coefficient. Reduction would give a repeated root. This contradicts the chosen residual test.

The quantifiers here are correct. The exceptional set can depend on the contributor. The test need only be obtained outside that set. The necessary normal-closure Chebotarev argument works with degree-one primes of \(F\).

For integral concentration, Yang–Zhu, arXiv:2505.04329, Example 1.3 and Theorem 1.5, use the ratio condition for distinct positions. The condition allows the cyclotomic value \(1\) when the roots are distinct. The rank-six test at \(23\) has elliptic ratio \(6\), and none of the ratios \(6^i\), \(0<|i|\le5\), is \(23\) modulo \(29\). The rank-seven simultaneous wild test works in both split factors. The coefficient characteristic exceeds both Coxeter numbers. Properness combines the ordinary and compact-support bounds. The coefficient exact sequence and Nakayama give integral concentration and DVR-freeness.

For the Galois comparison, I checked Daniels–van Hoften–Kim–Zhang II, arXiv:2603.24921, §§5.3 and 5.5, especially Theorem 5.5.10 and the beginning of the proof of Corollary 6.1.2. The latter corollary's subsequent multiplicity-free argument is unavailable in the generality needed here. The manuscript uses the preliminary inclusion and the subquotient theorem, which suffice. The proper unitary datum has the required abelian-type lift, and acceptable levels can be reached by shrinking away from the test prime.

The normalization agrees with arXiv:2408.01348, Proposition 9.1 and Theorem 9.7, and the split general-linear compatibility of Fargues–Scholze, arXiv:2102.13459, Theorem I.9.6. The determinant-character calibration is convincing. Finite ray quotients detect unbounded orders of the local norm-one uniformizer, since global norm-one units are finite and the prescribed opposite valuations preclude the identity. Applying containment to sufficiently many powers rules out a wrong inversion.

For \(d=N-1\), the resulting candidate roots are
\[
 \begin{array}{c|c}
 \text{Frobenius} & \text{Candidate roots}\\ \hline
 \text{geometric} & p^{d/2}\alpha_i^{-1}\\
 \text{arithmetic} & p^{-d/2}\alpha_i .
 \end{array}
\]
The shared square-root convention removes the half-power sign ambiguity. The rank-one canonical-model comparison in LTXZZ, arXiv:1912.11942, Proposition 3.2.11, is adequate for the orientation check. Its unproved higher-rank assertion is unnecessary.

**Even rank.** The passage from containment to equality in `packet-check.org:26–71` is sound. Restriction to the lifted Hodge torus gives six distinct weights of \(W\). Spectral containment makes each a weight of \(D\). Equal dimension gives identical characters on the connected group. For the disconnected step, the permutation action on at most six connected summands has order prime to \(29\). Its kernel retains the residual elementary unipotents and hence residual irreducibility. The connected restriction of \(D\) is irreducible. The residual scalar ambiguity between the actions on \(W\) and \(D\) is eliminated by the unique extreme grading weight and the cycle-factor calculation.

This yields actual equality of the Galois representations. Equality of their semisimplifications suffices at the last step because that common representation is irreducible.

**Fixed odd character.** I checked the discrete-series labeling against Atobe, arXiv:1610.07794, Theorem A.4. The alternating signs with the one reversed coordinate give exactly the singleton-versus-six partition claimed. The use of the generic multiplicity formula must retain the chosen inner form. The packet bijection in KMSW, arXiv:1409.3731, Theorem 1.6.1(5), is over the appropriate union of forms.

The subsequent argument in `packet-check.org:92–125` is effective. In the joint reductive algebraic closure the kernel of projection to \(D\) is unipotent by containment, hence trivial. The order-seven element consequently acts centrally on \(W^{\rm ss}\). Testing all seven translates \(gh^j\) shows that the fixed part has only eigenvalue one. On the other part, comparison on wild inertia and the elementary bound on a union of six proper character kernels force the six prescribed characters. Tame transitivity then forces dimension six and irreducibility. Otherwise the Hodge-degree bound permits at most one trivial line.

This proves the actual dichotomy needed for the integral average. It requires no identification of the six-dimensional complement as a particular global representation.

### 3.5. Odd-level transport

**References.** `odd-reference.org:5–119`, `odd-minimum.org:85–112`, `assembly.org:135–140,187–193`.

The distinction between global similarity of the odd spaces and an identification of their definite and indefinite realizations is correctly maintained.

For rank seven the determinant-ratio construction gives the required similarity, including at the dyadic places. The argument using quadratic forms and successively splitting common lines is valid. The finite adelic correction by
\[
 \det(g)/c^3,\qquad N(\det(g)/c^3)=c,
\]
converts the discrepancy of similarities into an inner unitary conjugation. It preserves the specified split embeddings.

At the moving place the length-one dual-lattice condition is exactly LTXZZ Definition 5.2.6. Rescaling as in `odd-reference.org:72–91` gives a six-dimensional nondegenerate residue Hermitian quotient. A maximal isotropic three-plane produces the adjacent self-dual lattice.

For the intertwiner, the residual exclusion of \(-p,-p^{-1}\) makes the relevant scalar in LTXZZ Proposition B.4.3(1) a unit. Both principal-series invariant spaces have dimension one. Exactness of compact invariants and nonvanishing of the composite on the hyperspecial line force both lines into the same constituent. This proves equality of the rational ranks. The unit determinant on free integral lattices gives the required integral isomorphism.

The finite-support argument on the fixed joint image, including the target character, then makes the omission of the moving prime harmless. I see no hidden dependence of \(h_1\) on the moving prime.

### 3.6. The geometric boundary calculation

This is the most delicate part of the paper. I give a detailed assessment in Major Comments 1 and 3 below.

My conclusion is that the replacement by a tested boundary functional is mathematically credible and that its proposed algebraic descent works under the explicitly specified filtered geometric inputs. I have not verified an independent construction of those inputs from first principles.

### 3.7. Polarized annihilator and finite-coordinate argument

**References.** `adjoint-check.org:5–158`, `trace-action.org:25–37,47–87`, `integral.org:43–73`, `assembly.org:142–160,214–299`.

The deformation-theoretic construction is one of the stronger parts of the manuscript.

The prescribed finite-coefficient condition is closed under the operations required in `adjoint-check.org:17–34`. The compactness argument for the quotient defined by the intersection of kernels is valid in the finite local deformation category. Giving the finite test over that category, rather than over arbitrary characteristic-zero test objects, is essential.

A rational derivation at the target can be scaled into the dual numbers over \(\mathcal O\). The underlying rank-twelve lattice passes the crystalline test modulo every power of \(29\). Tong Liu's 2007 theorem, stated as Conjecture 1.0.1 and proved in the supplied paper, allows different crystalline lattice presentations at different finite lengths in the fixed interval. It gives the desired characteristic-zero crystallinity.

Away from \(29\), local genericity of the target gives the required equality with the finite local condition on the adjoint. This is the use of Newton–Thorne, arXiv:1912.11265, §1.1. At the added split place \(t\), the target is unramified tempered, which excludes the Tate obstruction. The restriction-corestriction argument descends the condition to \(k\).

Newton–Thorne Theorem 5.2 applies to the polarized adjoint. Example 2.35 gives the enormous-image condition from the full Steinberg block above \(11\). I checked that the stated example does not require this particular Steinberg place to be split over the real field.

The trace-generation argument at the residual point is valid. An absolutely irreducible residual representation makes the matrix trace pairing effective over the dual numbers. The remaining scalar discrepancy at complex conjugation is removed by a square since \(2\) is invertible. The trace elements consequently span the relative cotangent space and topologically generate the complete ring.

It follows that for \(I=\ker\theta\), the conormal module \(I/I^2\) is torsion over \(\mathcal O\). If \(I\) has \(b_0\) generators and \(\varpi^h I\subset I^2\), the adjugate construction gives
\[
 u_0 I=0,\qquad \theta(u_0)=\varpi^{hb_0}.
\]
This calculation neither requires \(R\) to be finite over \(\mathcal O\) nor requires a flat moving multiplicity module.

On the raised even side the matrix-units argument is applicable with \(S\) the reduced split Hecke image. Its conclusion is
\[
 A\simeq r_S^c(3)\otimes_S U
\]
with \(U\) finite over \(S\). The global matrix relations act trivially after inverting the uniformizer by the actual rational packet comparison, and therefore integrally by DVR-torsion-freeness. The further assertion in the older argument that \(U\) is free over the Hecke algebra must be discarded. The assembly does discard it.

I checked the local shape against the proof of LTXZZ deformation, arXiv:2108.06998, Corollary 2.3.7. The local support there contains the untwisted \(\mathrm{St}_2\) block. Proposition 2.3.3(2a) supplies the full Weil–Deligne comparison for these rank-six cuspidal transfers. In the arithmetic convention the two distinguished roots are \(p^{-6}\) and \(p^{-4}\). After twist three they are \(1,p^2\).

For \(X=T_{\rm tame}-1\),
\[
 X^2=0,\qquad \Phi X\Phi^{-1}=p^2X.
\]
Since \(p^4\ne1\bmod29\), \(X\) maps the first line to the second. The reversal of the printed direction in the older calculation is necessary. Taking inertia coinvariants and twisting by \(-1\) leaves \(U/xU\) on the distinguished primary part.

The quotient \(S/(x)\) is unramified at the moving place. Its polarization descends by trace comparison and the sign fixed by reduction. Its finite coefficient-place reductions are quotients of the integral crystalline lattice before imposing \(x\). Hence the map from \(R\) is justified without requiring the quotient to lift to an unramified characteristic-zero point.

The annihilator then has the two claimed effects on the primary part. It kills the split-character differences and its image is killed by \(\varpi^L\). At the target the polynomial evaluation at \(p^{-6}\) has the same valuation as the even definite relation, since
\[
 \begin{split}
 \prod_i(p^{-6}-p^{-5}\alpha_i)
   &=p^{-36}\prod_i(1-p\alpha_i)\\
   &=p^{-36}(-p)^3
       \prod_{j=1}^3(\mu_j-p-p^{-1}).
 \end{split}
\]
The factors relating this to the corrected Satake expression are units.

The remainder of the specialization argument is valid. In particular the shorter quotient \(S/J=A_j\) does not invalidate the claimed detection bound. I discuss this objection separately below.

### 3.8. Finite local conditions and reciprocity

**References.** `review-passages.org:93–165`, `assembly.org:301–311`, §6c, lines 574–627.

The rational projector used for the regulator is justified by the finite-dimensional rational correspondence algebra acting on Betti cohomology in degrees eleven and twelve. A rational local factor occurring in degree twelve cannot disappear at one selected characteristic-zero embedding while remaining nonzero in that rational factor. The Nakayama argument given in the note is appropriate.

The regulator reference needs careful handling. In the supplied PDF of Nekovář–Nizioł, arXiv:1309.7620, p. 59, the displayed statement of Theorem 5.9 contains \(H^{i+1}\) where the preceding definition and the final diagram in the proof use \(H^i\). Remark 5.10 supports the latter indexing. For \(r=6,i=11\), the relevant \(K\)-group is \(K_0\), and the leading Chern-class coefficient of a codimension-six structure sheaf is \(-5!\). The projection argument gives the required rational de Rham assertion.

At the coefficient prime the raised even constituents are crystalline by LTXZZ deformation Proposition 2.3.3(2b), with Hodge–Tate interval \([-3,2]\) after twist. Purity excludes a fixed crystalline Frobenius vector on the dual twist. The Bloch–Kato comparison of the dimensions therefore gives \(H_g^1=H_f^1\).

The integral passage through LTXZZ rank-zero Definitions 2.2.4–5 and Lemma 2.2.6 is applicable. The middle term of a pushout by the finite coordinate is a quotient of the direct sum described in `review-passages.org:144–153`. This is enough for the finite crystalline condition. No characteristic-zero lift of the finite coordinate is needed.

I also checked the argument removing the coefficient-field different. For every additive character of \(A_m\), postcomposition gives a map into the ordinary \(\mathbf Z_{29}\)-Pontryagin dual twist. The finite condition is preserved by the same pushout argument, and the dual interval is again \([-3,2]\). LTXZZ Lemma 2.2.7 over \(\mathbf Z_{29}\) gives zero, since its different is the unit ideal and the width bound is satisfied. Additive characters separate points of \(A_m\). Thus exact vanishing of the coefficient-valued pairing follows.

Away from \(29\), the order of operations again matters. First apply the integral odd coordinate. At the unraised good places the even lattice is unramified, rationally pure of weight \(-1\), and has zero rational local \(H^1\). Its integral localization restricts to a torsion element in a torsion-free inertia cohomology module. It is consequently unramified. This includes the other place above the moving rational prime. The finite pushout preserves unramifiedness.

At the finitely many fixed exceptional places the initially scaled \(z\) has zero localization. The good-place pairings away from \(w\) vanish. At \(w\) the dual rank-one summands are perfectly paired, including the cancellation of the singular Tate twist. The exponent bound is
\[
 m-a-h_0-h_1-c>0.
\]
Thus a nonzero single local invariant would contradict global reciprocity.

I find this final implication correct provided the earlier boundary detection has been established.

---

## 4. Major comments

### 1. A cited geometric assertion is false as printed

**References.** `cone-compatibility.org:5–17`, `strata.org:5–9,48–64`, `filtered-check.org:89–113`. LTXZZ rank-zero, Lemma 5.11.3(2),(5), pp. 98–99, Theorem 5.3.4 and Corollary 5.3.5.

**Classification.** Counterexample to an assertion of a cited source. Repairable in the present argument.

The exceptional edge
\[
 Q^{\dagger,\dagger}\longrightarrow P^{\dagger,\dagger}
\]
is described in Lemma 5.11.3 as a trivial projective-line bundle. Part (5) uses the class of an orbit of fibers as an element of \(H^2(1)\).

The degree assertion is untenable in the dimensions under review. The base has dimension
\[
 (6-2)+(7-2)=9.
\]
A geometric fiber of this projective-line bundle has codimension nine in the total space. Its cycle class is in \(H^{18}(9)\).

There is also a more substantive problem with triviality. Regard the edge as the exceptional divisor of the blow-up of the circle-circle vertex along the product of the two intersection strata. On geometric components, the normal bundle of the center in that vertex is the direct sum of the pullbacks of the two hypersurface normal lines. Theorem 5.3.4 identifies the hypersurfaces as Fermat hypersurfaces of degree \(p+1\). Thus, up to the projectivization convention, the bundle is
\[
 \mathbf P\bigl(\mathcal O(p+1,0)\oplus
                     \mathcal O(0,p+1)\bigr)
\]
over their product. Restricting to a line in the first geometric Fermat hypersurface and a point of the second gives the ruled surface
\[
 \mathbf P_{\mathbf P^1}(\mathcal O(p+1)\oplus\mathcal O).
\]
Such lines exist by taking a two-dimensional totally isotropic subspace of the residue Hermitian six-space. The ruled surface is nontrivial.

This is the strongest concrete error I found in the geometric chain.

**Does it break the proposed conditional implication?** I tried to make it do so. It does not appear to.

The actual triangular splitting in `strata.org:51–59` requires a section Gysin split by integration and a section restriction split by pullback. Both hold for the genuine projective bundle. The two triple strata give the requisite sections. The projective bundle formula holds with the relative hyperplane class \(\xi=c_1(\mathcal O(1))\), and
\[
 \pi_!(\pi^*a)=0,\qquad
 \pi_!(\xi\cup\pi^*a)=a.
\]
These are precisely the assertions needed in the relevant calculations.

The exceptional-source cancellation also survives. For the circle-circle exceptional source, restriction to the exceptional divisor uses its normal Chern class, whose degree on the fiber is \(-1\). This term cannot simply be declared zero. After integration its contribution is a Gysin from the product of the two intersection strata. The odd Gysin is killed by the odd incidence functional in the relevant bidegree. The other adjacent contribution has the same odd cancellation. The bullet-bullet exceptional source is reduced to the preceding one by the signed edge relation.

**Required repair.** State a corrected version of the geometric lemma for this application. Give the projective bundle, the two sections, the relative hyperplane class and the required push-pull identities. Remove the blanket import of the erroneous assertion. Write out the exceptional-source computation with its sign. The current reference to “the same odd cancellation” is too compressed given the error in the source.

### 2. The classification and Galois-realization hypotheses need an exact boundary

**References.** `assembly.org:13–25,88–100`, `auxiliary.org:239–250`, `split-test.org:20–32,59–66`, `normalization.org:63–111`, `reconstruction.org:12–25,35–43`.

**Classification.** Incomplete specification of an external input and an abbreviated intermediate justification. Potentially fatal under a narrower reading of the hypotheses.

There are two different uses of classification before the relevant parameters have been proved generic.

First, the weak decomposition of Chen–Zou, arXiv:2103.07956, Theorem 2.1, is needed for the prospective contributors. The generic formula of Theorem 2.6 cannot establish genericity.

Second, at the newly introduced split place \(t\), a prescribed supercuspidal representation is used to exclude a non-generic global parameter. This inference needs information at that particular, initially exceptional place. Weak transfer at almost every place cannot give it.

The proof of Chen–Zou Lemma 6.14, Case U, at source lines 2335–2350, invokes the quasi-split classification of Mok precisely at this stage. The manuscript identifies the correct argument in `auxiliary.org:239–250`. The initial list in `assembly.org:16–19`, however, is too narrow if “generic unitary classification” is its literal entirety.

The issue is especially important because the proposed proof does not have the luxury of presupposing that the auxiliary six-block is global cuspidal of the desired kind.

My attempt to refute this objection substantially succeeds. The manuscript does name the required argument, and on the globally split skew space the requisite quasi-split classification is the relevant external input. Once this use is admitted, the supercuspidal type at \(t\) rules out an Arthur string. The resulting generic parameter has local packet compatibility at \(q\). Its irreducible six-dimensional Weil parameter forces simplicity. This order is valid.

There is a related issue with the initial Galois realizations. Before the residual dimension argument, one must allow all possible dimensions of the generic cuspidal blocks. For a block of rank \(d\) in rank \(N\), the relevant regular-algebraic normalization is
\[
 \Pi_d|\det|^{(d-N)/2}.
\]
The rank-\(d\) Galois normalization then contributes the common factor \(|\det|^{(1-N)/2}\). In particular the six-block in rank seven requires \(|\det|^{-1/2}\).

The original conjugate-self-dual theorem for a unitary rank-six representation cannot automatically be applied to this half-twisted representation as a literally conjugate-self-dual representation. Varma, arXiv:1411.2520, Theorem (1ss), allows regular algebraic cuspidal representations and supplies the weaker compatibility needed in the preliminary dimension argument. The later use of full Weil–Deligne compatibility for the simple raised even transfer has its own justification.

**Required repair.** Give a separate proposition specifying the weak transfer, the exceptional split-place classification, the generic multiplicity formula, the archimedean regular-algebraicity test for every possible block, and the exact strength of local compatibility used at each stage. Include the twist displayed above.

The upstream classification reference should also be corrected. `assembly.org:18–19` says that `normalization.org` records the twisted classification dependency. I could not find that record there. The supplied arXiv:2410.13504, introduction, explains the remaining twisted weighted fundamental lemma dependency. ArXiv:2611.26750, §1.14, describes how its sufficiently-large-residue-characteristic theorem is used in the global stabilization. That argument does not impose a large-characteristic condition on each prescribed local place such as \(13\). I have not independently verified those enormous upstream proofs.

### 3. The boundary functional requires a proof in the filtered category

**References.** `assembly.org:195–212`, `cone-compatibility.org:46–136`, `filtered-check.org:10–87,115–157`, `truncated.org:22–82`, `coordinate.org:76–116`.

**Classification.** A serious potential invalid inference that is substantially repaired in the accompanying notes. The exact imported geometric compatibility remains an external dependency.

This is the point at which I initially expected the argument to fail.

The available spectral sequence, even together with a description of its first differentials, does not select the monodromy lift appropriate to the Abel–Jacobi class. Nor can one simply apply Liu, arXiv:1511.08268, Theorem 2.18, while dropping its hypotheses. One must relate the particular supported cone lift to the filtered monodromy map and to the specialization of the cycle.

The manuscript's proposed repair is better than a spectral-sequence comparison. In its notation write
\[
 C=(i_{Z!}Ri_Z^!\Lambda)|_{Q_s},\quad
 R=R\Psi\Lambda,\quad R'=R/M_{-2},\quad R''=R/M_0.
\]
For
\[
 F_C=\operatorname{cofib}(C\to R),\qquad
 E_\Lambda=\operatorname{cofib}(\Lambda\to R),
\]
the strict cone formula \(D_A(r,a)=Xr\) is well-defined on an equivariant diagram with the source carrying the strict trivial action. It gives
\[
 D_C=D_\Lambda j.
\]
After restriction to the chosen tame generator and forgetting the action for the derived comparison, the two maps \(uD_\Lambda\) and \(Nb\) agree on \(R\). Their difference factors through \(\Lambda[1]\). The required vanishing
\[
 \operatorname{Hom}(\Lambda[1],R')=0
\]
follows from the ordinary cohomological lower bound on the graded sheaf complexes. For a summand indexed by \((a,i)\), the shift is \([-a-2i]\), where \(i\ge\max(0,-a)\). This is indeed a nonnegative cohomological starting degree. The corresponding vanishing with \(C\) in place of \(\Lambda\) would be unjustified. The factorization through the constant sheaf is the essential repair.

I also checked the claimed comparison with the generic supported lift. Generic semipurity gives the lower bound twelve, and the nearby-cycle functor preserves this lower bound. The two compared lifts therefore differ by an ambient class. Applying \(X\) removes that ambiguity modulo the ambient \(X\)-image. LTXZZ Lemma 5.11.2 supplies the ambient comparison. No comparison theorem for the open complement has been established or is needed by this argument.

The two truncated exact sequences in `filtered-check.org:55–87` give the claimed edge quotient. The split triple injection and the odd-row injection dispose of the possible higher incoming ambiguity. The triple part of the denominator dies by \(d_1\mu=\mu d_1\) and \(d_1^2=0\). The remaining \(XH^{11}(R')\) denominator dies because its representatives lift through the intervening quotient, making the connecting map to \(H^{12}(\operatorname{gr}_0^M)\) zero.

These arguments justify the definition, on the indicated preimage \(Y\), of the scalar
\[
 \mu y'\longmapsto
 \lambda\nabla\operatorname{pr}_{\rm vert}(d_1y')
       \pmod{\varpi^L}.
\]

The finite-level support procedure is also important. The auxiliary multiplier should be applied before localizing the ambient terms. Passing to the union of finitely many translated supports is legitimate. The auxiliary finite group acts on the finite étale torsor of LTXZZ Definitions 3.5.4–5 and Notation 3.5.7. Evaluation on one geometric component of a freely permuted family gives exactness of this particular invariant operation, even when the group order is divisible by \(29\). One cannot generalize that assertion to arbitrary modules for the auxiliary group.

I checked that Liu's §2 permits finite coefficients \(\mathbf Z/\ell^n\), and that Steps 5–7 of the proof of Theorem 2.18 use the indicated filtered monodromy and specialization. The underlying Saito paper is absent from the packet. I therefore cannot certify from the primary paper the entire sheaf-level construction requested in `cone-compatibility.org:5–17`.

**Does this leave a hole conditional on the precise geometric inputs?** I do not see one. The cone comparison supplies the previously missing argument, provided the compatible filtered morphisms, supported specialization and naturality are included in those inputs. An assumption consisting solely of the ordinary ambient comparison and the displayed \(E_1\)-page would be insufficient.

**Required repair.** Incorporate the cone lemma into the manuscript as a formal lemma with hypotheses, the diagram in the derived category, the finite-coefficient passage and the two denominator calculations. Identify exactly which sheaf-level assertions are external. Preserve the distinction between the supported complex of the closure and nearby cycles of the generic supported complex.

### 4. The corrected incidence identities must be made part of the proof

**References.** `source-repairs.org:95–136`, `filtered-check.org:89–157`, `adjunction.org:68–95`. LTXZZ rank-zero, Theorem 5.7.8, Proposition 5.8.8, Lemmas 5.9.2–3, Proposition B.3.5 and Lemma B.3.6.

**Classification.** Incorrect printed formulas in an external source, with a credible correction in the notes. This concerns the actual congruence and cannot be dismissed as typographical without verification.

I checked the PDFs at pp. 82–83 and 157. The offending second factors really are printed \(p+3\) and \(q+3\). The factor required by the component count and the Satake expansion is \(q^3+1\).

Writing
\[
 A_d=\prod_{i=1}^d(q^{2i-1}+1),
\]
the corrected coefficient is
\[
 \frac{1-(-q)^d}{q+1}A_d.
\]
The excess top Chern number is \(1-q+\cdots+(-q)^{d-1}\), giving exactly this coefficient after summing over the components. The subtraction of the two spherical expansions gives
\[
 \phi_0((p+1)R^\circ-I^\circ)
   =-p^9\prod_i(\mu_i-p-p^{-1}).
\]
The derivative coefficient calculation in `source-repairs.org:124–133` agrees with the formula in Lemma B.3.4. The intertwining argument in B.3.6 works on the individual double cosets and therefore on the corrected combinations.

There is a second possible objection in the degree-four calculation. The matrix \(L_0j\) must be integrally invertible on the localized definite module, including contributors whose characteristic-zero character differs from the target. It would be invalid to deduce this solely from the target's characteristic-zero eigenvalues.

The objection can be discharged. Each definite contributor has the same residual normalized Galois polynomial at the moving place by the split test, residual Chebotarev and local compatibility. The determinant calculation above therefore gives units on every characteristic-zero constituent. The determinant on the free integral module is a unit. This proves the claimed splitting without any assumption that the reduced Hecke algebra acts semisimply.

For the upper bound on the complement of \(j\), only its rational \(\phi_0\)-part is relevant. At that character, the injection into degree four of the intersection and LTXZZ Proposition 5.6.4 give the ordinary part and the primitive term. Each automorphic contributor to the latter has the prescribed GL transfer by strong multiplicity one. Its local parameter is tempered and excludes the exact pair \(p,p^{-1}\). The residual test excludes \(-1,-1\). Lemma C.2.2(1) forces the hyperspecial vector, and Proposition C.2.1(2) bounds the primitive multiplicity by one. Counting with the same away invariants gives the bound needed in `filtered-check.org:133–147`.

The earlier use of the full degree-four theorem and its Case 3 would have required additional justification. The smaller argument here escapes that requirement.

The four vertex calculations are consistent with the advertised factorization of \(\nabla\). The product term with input bidegree \((4,6)\) gives the even potential relation times the odd functional. The term with input \((6,4)\) is killed by the odd Gysin identity. The exceptional sources require the clarification in Major Comment 1. The final diagonal factor
\[
 (p+1)\phi_0(I^\circ)\phi_1(T^\circ)\lambda(\delta)
\]
has the asserted valuation. The odd scalar in B.4.3(2) is a unit by exclusion of additional roots equal to \(1\).

**Required repair.** Collect the corrected identities and determinant calculation in a single lemma. Prove the residual assertion for every contributor used for integral invertibility. State the separate, weaker rational character bound used to kill the complement. These two quantifiers must not be conflated.

### 5. The descent through the moving Hecke quotient survives a serious objection

**References.** `assembly.org:214–299`, `packet-check.org:127–174`, `adjoint-check.org:122–158`, `trace-action.org:47–87`, `coordinate.org:22–74`.

**Classification.** A plausible counterargument to the proposed proof, successfully refuted by the revised order of operations.

The natural objection is that the extended functional need not descend through the desired global coefficient map. Moreover, an even quotient could have length \(j<m\), and a nonsaturated odd image could lose further precision. A period value in a large singular group does not by itself resolve either problem.

The older arguments in the notes contain examples illustrating these dangers.

The assembly first sets \(B_*=u_1B\) and factors the actual operator through its image,
\[
 B\xrightarrow{v}B_*\xrightarrow{i}B.
\]
The integral average over the seven powers of the specified inertia element is globally equivariant on \(B_*\) by the rational dichotomy and torsion-freeness. Its image is a free trivial module.

Let \(P\) be the residual-one primary projector on \(D(A\otimes B_*)\). The complementary odd summand is excluded because every surviving even residual root belongs to the prime field, whereas the six auxiliary roots lie outside it. The scalar
\[
 d\longmapsto f\bigl(D(1\otimes i)u_0Pd\bigr)
\]
is consequently killed by \(\varpi^L\) and has the required even eigencharacter.

There is no need to extend the functional equivariantly. On the particular element \(d=D(1\otimes v)y\), Frobenius invariance gives \(Pd=d\). The argument of \(f\) is exactly \(u_0u_1y\), which belongs to the original tested submodule. Thus its value in \(A_L\) has valuation \(a+h_0+h_1\). Reduction from \(A_L\) to \(A_m\) is made only at this point.

Write \(r=m-a-h_0-h_1\). Right exactness of tame coinvariants makes the specialized boundary have exponent at least \(r\). If \(S/J=A_j\), this implies \(j\ge r\). It does not imply \(j=m\), and the manuscript correctly refrains from claiming that.

Residual absolute irreducibility and equality of traces identify the specialized rank-six factor over \(A_j\). Decomposing the finite multiplicity module into cyclic summands permits the embeddings
\[
 A_i\hookrightarrow A_m,\qquad x\longmapsto\varpi^{m-i}x.
\]
They preserve the exponent of each element. In the final unramified modules, taking the relevant twisted Frobenius invariants preserves these injections. At least one global coordinate retains the exponent bound.

This refutes the objection. Neither injectivity of \(D(1\otimes i)\) nor saturation of \(B_*\) is needed. No second charge of \(m-j\) is incurred.

**Required repair.** Present this as a self-contained algebraic proposition. The distinction between an \(A_L\)-valued functional, its extension into \(K/\mathcal O\), its later reduction to \(A_m\), and an actual global coefficient homomorphism is central to the argument.

### 6. The trace descent should be proved over the actual coefficient category

**References.** `adjoint-check.org:17–65,102–132`, `integral.org:43–73`, `trace-action.org:72–89`.

**Classification.** An abbreviated proof with a standard repair.

The manuscript invokes Carayol descent and then argues with matrix units over \(S\). The relevant ring may have several characteristic-zero components and nontrivial congruences. A proof for a field-valued representation would be inadequate.

The standard trace-algebra proof applies here. Choose group elements whose residual images form a basis of the matrix algebra. Their trace-pairing determinant is a unit. The traces of all group elements belong to \(S\) by split Chebotarev and closedness. Solving against that trace pairing gives a rank-36 algebra over \(S\), with multiplication constants in \(S\), reducing to the split matrix algebra. Lifting matrix units over the complete local ring supplies the required free rank-six representation. Its common rational character is already specified by the contributing systems.

The polarization comparison uses the same full matrix algebra. In the convention of LTXZZ deformation Lemma 2.1.3 the residual sign and the value of the fixed multiplier at complex conjugation must both be recorded. The target symplectic pairing together with the anti-symplectic action of conjugation produces the required symmetric conjugate pairing for the untwisted representation. The sign is then constant on the local ring.

Finally, “finite-length local \(\mathcal O\)-algebra” should explicitly mean an object of the Artinian deformation category with the fixed finite residue field, as in arXiv:2108.06998, §3. Arbitrary rings of finite length over themselves are not the finite coefficient objects used in the compactness and crystalline-limit arguments.

I see no further obstruction once these points are made explicit.

---

## 5. Separate check of the concrete alternative at \(13\)

**References.** `assembly.org:38–47`, `combined-place.org:22–47,96–146`, §6b, lines 26–56 and 58–74, `theta-repair.org:12–26,76–98`.

I checked this construction independently of the proposed general forbidden-set result.

The rational prime \(13\) splits in \(k\) since \(4^2=3\bmod13\). The element \(-11=2\bmod13\) is nonsquare. Both places of \(k\) are consequently inert in \(F\). The trace \(-4\) gives ordinary good reduction, with the required even packet property.

Put
\[
 K=\mathbf Q_{13},\qquad K_1/K\ \text{unramified quadratic},
 \qquad M=K_1(u),\quad u^6=13.
\]
All sixth roots of unity are in \(K\). Let \(\tau(u)=\zeta_6u\), and let \(c\) act by residue conjugation on \(K_1\) while fixing \(u\). The element \(s=\tau^3c\) sends \(u\) to \(-u\).

The first-unit character
\[
 \xi(1+ux)=
 \exp\left(\frac{2\pi i}{13}
       \operatorname{Tr}_{\mathbf F_{13^2}/\mathbf F_{13}}(\bar x)\right)
\]
is killed on higher units and extended trivially on \(u\) and Teichmüller units. Its six tame conjugates are distinct. Induction to \(W_{K_1}\) is irreducible, and the six distinct characters remain distinct after reduction at \(29\).

The pairing lift over \(s\) inverts the character. Its square has character value simultaneously fixed and inverted, so that value is one by odd order. The coset pairing therefore has the required conjugate-orthogonal sign.

The arithmetic lift has a different task. Start with a Frobenius fixing \(u\). Its squared first-unit coordinate can be changed arbitrarily in the \(c\)-fixed quotient by inertia, since on fixed principal units squaring is an automorphism. Choosing coordinate \(1\) gives the six additive exponents
\[
 2\zeta_6^j,\qquad 0\le j<6.
\]
They are nonzero and distinct in \(\mathbf F_{13}\). Every resulting eigenvalue, and every ratio of two different eigenvalues, has order \(13\). As \(13\nmid28\), none belongs to \(\mathbf F_{29}^{\times}\).

The order-seven twist is available because
\[
 \left|\mathbf F_{13^2}^{\times}/\mathbf F_{13}^{\times}\right|=14.
\]
It is inverted by conjugation and is trivial on the arithmetic square. The original induction has image of order prime to seven. A pro-seven inertia element can therefore act by the required primitive scalar after twisting.

A separate wild inertia element gives the seven distinct eigenvalues in the joint concentration test. The six-element orbit and the inequality \(13>6\) are sufficient for the character-kernel argument in `packet-check.org`.

The use of conjugate local identifications at the two places above \(13\) is important. It permits the simultaneous wild test on both split factors after Chebotarev. The even residual data are unchanged by the inertia adjustment. At the first place the same adjusted arithmetic lift gives the avoidance condition.

**Verdict on this alternative.** The concrete local construction works. I found no arithmetic or representation-theoretic obstruction specific to \(13\) in the direct argument. The local tempered packet, theta and compact-induction inputs must still be available at this residue characteristic. The latter is cited indirectly through Peng p. 42, with references to MR18 and Fin21 whose texts are absent from the packet. I have not independently verified those original theorems or their complete hypotheses at \(13\).

This alternative requires fresh global representations, levels, coefficient ring and valuation constants. The manuscript correctly acknowledges that requirement. It does not need to satisfy the stronger numerical hypotheses of the packaged theorem it replaces.

---

## 6. Exposition and organization

The writing is presently below journal standard independently of the mathematical verdict.

The principal difficulty is that the proof exists as a sequence of corrections to other proofs. The reader must perform a substantial amount of logical editing to discover which assertions remain active. In particular, several references lead to files containing statements explicitly abandoned elsewhere.

The assembly should become a complete proof with the following organization.

1. A precise conditional theorem and a numbered list of external inputs.
2. Arithmetic of the fixed curve and construction of the local auxiliary parameters.
3. Global period construction, including the split type and all conjugation conventions.
4. Genericity, integral concentration and the two rational packet arguments.
5. Fixed odd tower and fixed polarized deformation ring.
6. Choice of the moving prime and the normalized Satake calculations.
7. The supported cone lemma and the integral tested incidence calculation.
8. The algebraic exponent-detection proposition.
9. Local finite conditions and the global reciprocity contradiction.

The dependencies of the sections should be visible. In particular the construction of the annihilator, the choice of the odd operator and the initial scaling of the class must precede the choice of the precision. The geometric argument establishing a nonzero raised localization must precede formation of the nonzero raised Hecke representation.

The symbols are unnecessarily overloaded. \(R\) denotes both nearby cycles and a deformation ring, \(T\) denotes a lattice, a tame generator and several Hecke operators, \(D\) denotes both representations and inertia cohomology, and \(P\) denotes different projectors. These collisions are especially dangerous in the central passage between the geometric and deformation arguments.

The manuscript would benefit from a commutative diagram of the actual global coefficient maps, with a separate diagram for the local functional. The distinction is mathematically substantive.

## 7. Minor comments

1. **`assembly.org:13–19`.** Give the symmetric-power automorphy and base-change input its own citation. The relevant part of Peng's Corollary 5.1.9 is its identification of the representation, not its subsequent cofinite-prime conclusion.

2. **`assembly.org:49–56`.** Specify the globally split skew space and the actual conjugated first lift explicitly. Remove the obsolete sign-adjustment instruction still present in §6b, lines 82–95, and `split-test.org:76–81`.

3. **`auxiliary.org:73–85`.** Distinguish the holomorphic archimedean convention in Li–Liu from the separate assertion on finite local units. Remark 3.5 is an adequate attestation of the latter. Yamana's underlying proof has not been supplied.

4. **`normalization.org:25–61`.** Include a single table giving the normalized Satake roots, the untwisted Galois roots and the twisted roots at both a split test prime and the inert raising prime. The residue cardinality in the latter arithmetic Galois calculation is \(p^2\).

5. **`reconstruction.org:12–25`.** Mark the initial non-generic Galois realization as superseded. Likewise remove the need to construct a swapped odd finite part in lines 45–53.

6. **`filtered-check.org:115–157`.** Distinguish the integral splitting of the two definite copies from the dimension count on the rational target character. The latter should explicitly count the automorphic summands in the function-space realization of LTXZZ (5.13).

7. **`strata.org:71–159`.** Identify which assertions are unnecessary for the revised proof. The remaining proof of N2 and the stronger freeness assumptions there invite an erroneous reading of the assembly.

8. **`assembly.org:226–254`.** Keep the corrected nilpotent convention. The displayed “monodromy operator” in the statement of deformation Corollary 2.3.7 is written as a unipotent matrix. Its proof identifies the Steinberg support needed here.

9. **`adjoint-check.org:156–158`.** Remove the obsolete \(b\) from its final inequality for this application. The fixed odd image and the subsequent averager have already removed that charge.

10. **`review-passages.org:125–130`.** The supplied arXiv version gives the regulator discussion in §5.2, p. 59. Cite the final proof diagram and Remark 5.10 explicitly, including the indexing discrepancy.

11. **§6c, lines 112–140 and 614–627.** Rewrite the table of exponents for this proof. Neither the former odd torsion charge nor the coefficient-field different should appear in the final inequality once the revised arguments are inserted.

12. **Bibliography.** Give the adjoint Selmer theorem its own bibliographic entry and distinguish it from symmetric-power functoriality. The same applies to the two different LTXZZ papers.

---

## 8. Extent of verification

I independently checked the following matters against the packet or by direct calculation.

- The indicated elementary curve traces, residual spectra, splitting tests and incidence unit calculations.
- The local residue-character construction, including the distinction between the pairing lift and the arithmetic lift, and the concrete \(13\)-construction.
- The finite flag argument, separated evaluations, compact-type exclusion and the logical order of the transfer comparison.
- The applicable local theta formulas and the conjugations in the displayed global seesaw, consulting the PDFs where text extraction obscured them.
- The distinction between weak transfer and generic packet classification, the split-root genericity test, the concentration hypotheses and the discrete-series label counts.
- The use of spectral containment, the determinant-character orientation argument and both reduced packet arguments.
- The odd similarity and lattice transport, the unit-intertwiner argument and the omission of the moving prime.
- The filtered-cone algebra, the two exact sequences, the denominator checks, the relevant first-page splittings and the bidegree cancellations.
- The incidence product corrections, including the conflicting printed factors, and the degree and bundle problem in Lemma 5.11.3.
- The polarized tangent argument, the crystalline limit application, the trace-generation argument, the matrix-units argument and the direction of the tame arrow.
- The finite-length specialization and exponent argument, the regulator indexing, and the finite local pairing argument over \(\mathbf Z_{29}\).

My source checks were directed to the use sites. They were not comprehensive verifications of the proofs of all the external theorems. In particular, I did not independently establish the general classification or twisted trace formula, the construction of the Shimura integral models, the general local Langlands correspondence, the full filtered nearby-cycle construction of Saito, the original compact-induction results cited through Peng, or Yamana's original local doubling lemma. Several of those primary texts are absent from the packet.

I did not verify the construction or nonvanishing of the initial Fano class. I did not use the older completed proof as evidence for any of the replacement arguments.

---

## 9. Editorial recommendation

**Major revision, with a further specialist review of the consolidated geometric section.**

On mathematical validity, I consider the proposed direct conditional implication substantially supported. The most threatening objections concern the passage from the actual cycle to the filtered edge functional, the absence of a full integral comparison, and the possibility that the final raised quotient has insufficient length. The revised arguments address these objections in a mathematically substantive way. I found no counterexample to the implication itself.

There is a genuine false assertion in the cited exceptional-divisor lemma. Its use can be replaced by the correct projective bundle computation. There is also a genuine need to specify the classification input before genericity and the Galois realization for the preliminary cuspidal blocks. These qualifications matter to the logical statement of the result.

On writing quality, the present collection of notes is unsuitable for publication. The reader is repeatedly required to determine which part of an earlier argument is being retained, to correct statements in external sources, and to reconstruct the exact category in which a new map is defined. For a proof whose purpose is to weaken familiar integral hypotheses, that burden is excessive.

I would reconsider a single consolidated manuscript containing the corrected geometry, exact external hypotheses, explicit filtered-cone comparison and complete finite-coordinate proposition. Subject to those revisions, the argument warrants serious consideration.
