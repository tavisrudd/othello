# Referee report

## 1. Inferred reader, question, result, mechanism and boundaries

**Reader.** The intended reader is a specialist in automorphic forms, the arithmetic of unitary Shimura varieties, and Galois representations. Substantial familiarity with the theta correspondence, Arthur parameters, integral nearby cycles, polarized deformation theory and Bloch–Kato local conditions is presumed.

**Question.** Let
\[
 E=176\mathrm{c}2,\qquad k=\mathbf Q(\sqrt3),\qquad
 F=k(\sqrt{-11}),\qquad \ell=29,
\]
and put
\[
 T=\operatorname{Sym}^5 T_{29}(E)(-2),\qquad V=T[1/29].
\]
Does the existence of the specified nonzero rational finite class \(z\) imply central vanishing for the unitarily normalized base change \(\Pi_0\) of the symmetric fifth?

**Claimed result.** Under the imports in `notes/C1554/assembly.org:13–31`, the proposed implication is
\[
 0\ne z\in H_f^1(\mathbf Q,V)
 \quad\Longrightarrow\quad L(1/2,\Pi_0)=0.
\]

**Mechanism.** Assuming central nonvanishing, the authors construct an auxiliary definite unitary period, use its integral value to detect the boundary of an Abel–Jacobi class at a carefully chosen inert prime, and extract a global finite-coefficient dual class. Its pairing with \(z\) is supposed to be nonzero at precisely one place, contradicting global reciprocity.

**Boundaries.** I accept the existence and stated finite condition of \(z\). I review the direct implication for this curve, including the proposed justifications of the other inputs. I have excluded the other example, alternative routes, subsequent numerical deductions and questions of priority.

I use the assembly as the governing argument. In particular, I have not required it to prove assertions about Hecke freeness, singular-cohomology isomorphisms or auxiliary packets that it expressly discards.

## 2. Summary and contribution

The proposed argument is mathematically substantial. Its most interesting feature is a reduction in the amount of integral reciprocity that must be established.

The original strategy would require very strong comparisons between the multiplicity spaces on different unitary groups and between integral singular cohomology and definite Hecke modules. The assembly instead proposes to do the following.

1. Construct a definite period with carefully prescribed auxiliary local parameters.
2. Detect a single diagonal boundary through an integral functional on a submodule of inertia cohomology.
3. Isolate the even target character using the vanishing of a polarized adjoint Selmer group.
4. Isolate the odd target using a fixed integral Hecke operator and a seven-element inertia average.
5. Retain the detected exponent through a possibly shorter even specialization and a global coefficient map.
6. Obtain exact vanishing of the other local pairings.

The changes in steps 2–5 deserve serious consideration. In particular, the distinction between detecting a class and identifying an entire singular module is productive. The authors have also recognized several genuine dangers in the earlier treatment, including the use of a reducible auxiliary parameter, the possibility of torsion in intermediate cohomology, and the difference between an integral local functional and a global Galois-equivariant map.

My assessment is that several of these replacements survive close examination. I found errors in supporting source formulas and a substantial omission in the justification of the auxiliary period. I also found a uniformity argument that needs to be supplied explicitly. I did not find a counterexample to the claimed implication.

## 3. Significance and scope

A successful direct proof would be of considerable interest. It would deduce a central vanishing statement from an individual nonzero Selmer class through a construction in auxiliary rank, under specifically identifiable automorphic and geometric hypotheses.

The most valuable aspects are potentially more general than the numerical example.

- The use of a fixed polarized deformation problem to isolate a characteristic-zero character avoids a particularly demanding integral comparison.
- The odd packet argument requires much less information than a complete identification of the Galois representations of all congruent automorphic forms.
- The boundary calculation attempts to separate geometric information actually needed for a particular cycle from stronger statements about an entire weight spectral sequence.

The present submission should nevertheless be assessed as a **conditional proof**. The hypotheses concerning concentration, local compatibility, theta correspondence, and the geometric cycle calculations are substantial. Their applicability is part of the mathematical content.

## 4. Correctness

### 4.1. What is assumed and what has to be proved

I interpret `assembly.org:13–31` as granting the indicated external theorems, in their applicable categories and with their actual hypotheses.

For clarity, throughout this report references to notes are relative to `notes/C1554/`. I abbreviate `papers/sym5-fano-selmer/sections/06b-packet-comparison.tex` and `06c-integral-reciprocity.tex` by §6b and §6c respectively. Numerical source identifiers refer to the supplied files in `sources/`.

The following distinction is essential.

| Admissible external input | Assertion still requiring an argument |
|---|---|
| Generic classification and local packet theorems | Genericity and simplicity of the particular parameters used |
| Local theta correspondence, multiplicity and doubling results | Existence of the prescribed simultaneous global period |
| Transfer and local-global compatibility | Matching orientations, twists, residue fields and eigencharacters |
| Concentration and DVR freeness at specified levels | Uniformity of the odd lattice and of the losses as the raising prime varies |
| The spectral subquotient theorem | Reconstruction of the actual multiplicity representations |
| Local models, filtered nearby cycles and geometric incidence identities | Descent of the tested functional and its value on the actual boundary |
| Polarized adjoint vanishing and the crystalline limit theorem | Construction of the fixed ring and its action on the moving quotient |
| Regulator comparison and local duality | Preservation of the finite condition under the particular integral and finite coefficient maps |

In particular, I have not assumed the desired singular boundary, the prescribed nonzero period, or the existence of an even Hecke specialization of length \(m\).

### 4.2. Curve and prime calculations

I independently checked the elementary numerical data used in the direct argument.

The twist equation in `06-analytic-order.tex:77–82` gives the model
\[
  y^2=x^3-x^2-77x+289
\]
for the curve in question. Its discriminant is \(-2^8 11^3\). Direct finite-field counts gave the following traces.

| Prime | 3 | 5 | 11 | 13 | 23 | 29 | 349 |
|---|---:|---:|---:|---:|---:|---:|---:|
| \(a_p\) | −1 | −3 | 1 | −4 | 3 | 0 | 14 |

These agree with the particular uses in §6b and §6c.

At \(5\) the Frobenius discriminant is \(-11\), a nonsquare modulo 29. Together with the multiplicative transvection at \(11\), this gives the residual image argument of §6c:26–34. The transvection and a conjugate with different fixed line generate the required \(\mathrm{SL}_2(\mathbf F_{29})\). Restriction through the abelian extensions in question retains this subgroup. The fifth symmetric power is absolutely irreducible.

At \(13\) the residual elliptic roots are \(5,20\). On \(T\) I obtain the stated unsquared and squared multisets
\[
\begin{split}
 &13,23,5,20,22,1,\\
 &24,7,25,23,20,1.
\end{split}
\]
In particular the single square-fixed eigenline has positive unsquared sign.

Using the normalization of §6c:201–213, the normalized even Satake roots at the prospective raising place reduce to
\[
 \{9,6,4,22,5,13\}.
\]
They form the inverse pairs \((9,13),(6,5),(4,22)\). Thus there is precisely one pair \(p,p^{-1}\), and there is no root \(-1\). These are the tests in `1912.11942`, Definition 3.1.5 and Setup 6.1.1, conditions P2, P4 and P5. The distinction between having a simple root modulo 29 and imposing the root itself modulo \(\varpi^m\) is respected in the assembly.

I also checked that 23 splits completely in \(F\) and that the ratio test in §6b:484–496 works. The two real quadratic places over 349 are inert in \(F/k\), as required. At 29 the completion of \(k\) is unramified quadratic and \(F/k\) is split.

The local construction at 349 in §6b:26–56 is convincing. The field \(\mathbf F_{349}\) contains the six sixth roots of unity. The resulting characters of the first wild unit quotient are distinct and remain so in characteristic 29. The lift of conjugation sending \(u\) to \(-u\) inverts the inducing character. Its value on the square of that lift has order dividing both two and an odd number. The conjugate-orthogonal pairing follows. Finally the quotient of residue-field multiplicative groups has order 350, allowing the required order-seven scalar twist independently of the original image.

I discuss the less straightforward avoiding-place construction in Major Comment 1.

### 4.3. The period argument

The equal-rank correction in `auxiliary.org:3–16,64–110` is important and largely sound.

The dimension condition printed in `2509.18615`, Theorem 4.4.4, does not cover the equal-rank unitary application as stated. The replacement by `2402.12159`, §§2.4–2.5, uses the split space of rank \(2n=6\), with \(m=2n\), \(s_0=0\) and trivial even splitting character. These are the required conventions.

For the comparison of orders of vanishing, `2006.06139`, Definition 3.3 and Remarks 3.4–3.5, provide the relevant local normalizations. In particular Remark 3.5 explicitly states invertibility of the normalized finite local expression. The archimedean arguments give the three positive gamma arguments \(1,2,3\), each twice. The first global denominator factor is \(L(1,\eta)\) for a nontrivial quadratic character. I find the order argument adequate under the stipulated unit and doubling inputs. It avoids imposing an additional identification of all ramified epsilon factors.

The conjugations in `assembly.org:43–44,79–82` agree with the theta integral and the seesaw identity in the PDF of `2509.18615`, pp. 36, 39 and 42–43. This matters. The local and global representations entering the split computation cannot be dualized a second time merely because the period is bilinear.

The extra split place \(t\) is a useful device. I checked the finite representation argument in `auxiliary.org:180–237`. The stabilizer of the indicated pair in the orbit of a flag and a nonzero row is \(\operatorname{diag}(B_5^-,1)\). The successive character-space argument using cuspidality gives a nondegenerate upper-unitriangular character vector. The last differing row of a nonidentity element of the stabilizer moves the corresponding column character. Orthogonality then makes the stabilizer average nonzero. Compact Frobenius reciprocity and exactness of compact invariants in characteristic zero exclude every proper parabolic subquotient.

The separated evaluations in §6b:167–205 and `split-test.org:76–95` also withstand scrutiny. Weak approximation using the Cayley chart separates the automorphic finite span. A shrinking outside coset, together with summable archimedean Schwartz bounds on a fixed fractional-ideal lattice, separates the Schwartz span. The outside choices vary independently. This is sufficient even when the selected type vector is a sum of tensors. The compact induction hypothesis at an inert place then kills proper constant terms by the Jacquet-module argument.

The principal remaining concern in this part is local. A precise use of big and small theta lifts is needed before this globalization can start. There is also a smaller issue concerning the scope of the degree-one comparison. See Major Comments 2 and 3.

### 4.4. Packets, spectral containment and reconstruction

I find the revised order of proof in `split-test.org:10–66` substantially better than the earlier argument relying immediately on Galois representations for possibly nongeneric transfers.

A nontrivial Arthur string produces two adjacent Satake positions whose ratio is the residue cardinality or its inverse. At a test prime congruent to one modulo 29 these coincide on reduction, since all the roots of the integral monic normalized polynomial are units. The even diagonal element of \(\mathrm{SL}_2\) and the odd wild element at 349 supply the required distinct-root examples. Chebotarev in the appropriate normal closures supplies infinitely many completely split primes. The exceptional set may depend on the automorphic contributor. This quantifier is sufficient.

I checked the use of `2103.07956`, Theorems 2.1 and 2.6 and formula (2.4). Weak transfer precedes the test, and the generic packet assertion follows it. The separate argument for the balanced skew-Hermitian group in `auxiliary.org:239–250` correctly follows the order of the proof of Chen–Zou Lemma 6.14, Case U. In particular, the split supercuspidal component at \(t\) is used before identifying the localization at 349.

The spectral input also requires care. `2603.24921`, Theorem 5.5.10, is an assertion about irreducible Weil subquotients. It does not supply equality of multiplicities. The authors' use in `containment.org:9–53` respects this limitation. I checked the coefficient condition, connected-center condition, the acceptable-level step, the half Tate twist in §5.5.9, and the inclusion at the start of the proof of Corollary 6.1.2. I also checked `2408.01348`, Proposition 9.1 and Theorem 9.7, and the relevant general-linear compatibility assertions of `2102.13459`, Theorem I.9.6.

At a completely split test prime there is one active cocharacter factor and one trivial factor. Under the given Shimura-datum conventions the candidate spectra differ by inversion. The determinant-character calibration of `containment.org:55–94` and `normalization.org:12–61` is a legitimate way of distinguishing them, provided rank-one reciprocity is used in the same tower action. A fixed exponent of the indicated norm-one uniformizer has only finitely many possible global principal witnesses, up to norm-one units. An auxiliary congruence excludes them. Thus one obtains characters whose squared values have arbitrarily large order. The wrong orientation would require more distinct multiples of a fixed nonzero eigenvalue than the comparison system possesses. The half-modulus and half-twist signs cancel with consistent square-root choices.

For the passage to arbitrary Galois elements, the direction of polynomial divisibility in `containment.org:90–93` is correct.

The reconstruction arguments in `packet-check.org` are among the strongest parts of the submission.

- **Even rank.** Six distinct Hodge weights on one multiplicity space are essential. Once the grading cocharacter is lifted to a torus of the joint connected reductive group, set containment on that torus forces all six characters, with multiplicity one. The permutation on connected irreducible summands has order dividing \(6!\). Its kernel retains the residual symmetric-fifth image of \(\mathrm{SL}_2(\mathbf F_{29})\), since the generating unipotents have order 29. This forces connected irreducibility. The remaining component character is killed by testing a based component representative times a varying torus element on the unique highest-weight line. I found no need for a separate large-image assertion in characteristic zero.
- **Odd rank.** The argument genuinely uses only the fixed auxiliary character. The seven translates by the central order-seven scalar force the fixed part of the semisimplification to be trivial. A character of the wild elementary abelian group differing from each prescribed character would yield a covering by six proper kernels, impossible in characteristic 349. The transitive tame orbit then consumes the entire available dimension. This excludes a mixed extension. The integral average on the resulting free lattice is consequently globally equivariant.

The Hodge counts in `normalization.org:63–111` are consistent with Atobe, `1610.07794`, Theorem A.4, and the generic multiplicity formula. I emphasize two details that the assembly correctly retains. The count is on a single tower multiplicity space, and the archimedean packet bijection in `1409.3731`, Theorem 1.6.1(5), must be interpreted over the indicated pure inner forms. Neither the general fixed-level multiplicity nor existence of a second auxiliary finite part is needed.

The external status of concentration is addressed below.

### 4.5. Fixed adjoint argument and the choice of prime

I checked the logic of `adjoint-check.org:5–132` independently of the obsolete \(R=\mathbb T\) argument.

For finite-length coefficient rings, the intersection-of-kernels construction is sound. A finite specialization of the resulting complete quotient factors through a quotient of the image in finitely many of the test rings. The lattice-subquotient property passes through these operations. It is important that this is a bounded-weight condition on underlying representations.

After clearing denominators, a rational derivation gives a crystalline self-extension by the assumed limit theorem. At other places the genericity of the target Weil–Deligne representation gives the required finite condition on the adjoint. The added good place \(t\) poses no problem here. Its tempered unramified Frobenius ratios have absolute value one, excluding the relevant Tate obstruction.

I checked `1912.11265`, §1.1, Example 2.35 and Theorem 5.2. The full Steinberg block at 11 supplies the enormous-image input in the situation under discussion. The conclusion is precisely about the polarized adjoint over the real field. The characteristic-zero restriction and corestriction arguments in the notes are appropriate.

For the residual tangent, the trace pairing gives conjugacy of the matrix representations when traces agree on a dense set. The remaining scalar ambiguity in the image of complex conjugation can be removed by a square root congruent to one. Consequently split traces topologically generate the fixed ring. The adjugate construction then really gives
\[
 u_0I=0,\qquad \theta(u_0)=\varpi^{h_0}
\]
with \(h_0\) independent of the moving prime. Finiteness of the ring itself over \(\mathcal O\) is unnecessary.

I also find the affine Chebotarev argument of §6c:154–199 valid under the semisimple system hypotheses. The elliptic Lie algebra has two unipotent directions with distinct fixed lines. The determinant of \(V\) is the cube of the cyclotomic character. The central Lie direction obtained from this determinant acts by a nonzero scalar, so exponentiation and the central cocycle identity give the required rational \(H^1\)-vanishing for the compact linear image. Inflation–restriction detects \(z\) on the kernel, where its values span \(V\).

The positive unsquared sign is crucial here. It gives
\[
 Pz((kg)^2)=2P\bigl(z(k)+z(g)\bigr).
\]
The choice of \(k\) therefore fixes a finite valuation \(c\) before \(m\) is chosen. Restriction to \(F\) is injective rationally by corestriction.

This argument requires the avoiding lift to be chosen correctly, and requires the fixed support genuinely to precede the moving prime.

### 4.6. The tested boundary

The numerical coefficient issue in Major Comment 4 concerns an essential input to this calculation. Subject to its correction, I found the following aspects of the calculation convincing.

First, the use of a left eigenfunctional in `adjunction.org:5–87` is correct. With counting pairing \(B\), the transpose of a double coset is the inverse coset. Taking the algebraic complex conjugate of the period vector before its coefficient embedding gives
\[
 \lambda T=\phi_i(T)\lambda
\]
for the original characters. This avoids an illicit change of character on the Galois side. The valuation \(a\) is correctly redefined.

Second, the odd strata argument in `strata.org:26–69` works under the stated geometric and concentration inputs. The odd primitive middle intersection is excluded by the negative Satake pair, using `1912.11942`, Propositions 5.6.2 and 5.6.4 and the argument of `2509.18615`, Lemma 3.5.1. One needs local compatibility for the congruent contributors at this step. Residual semisimplification suffices for the exclusion. Split restriction and Gysin maps then give freeness of the requisite odd groups, so the indicated integral product decompositions do not acquire Künneth Tor terms.

The triangular splitting of the triple maps uses integration along a projective line and the Gysin of a section. This remains split after tensoring with a possibly nonfree even module.

Third, the short exact-sequence replacement in `filtered-check.org:53–87` is algebraically sound. With the notation there, the positive-grade triangle gives
\[
 H^{11}(R'')=\operatorname{coker}
 \bigl(H^{10}(G_2)\longrightarrow H^{11}(G_1)\bigr),
\]
and the triple injection gives the required surjection in degree ten. The odd-row injection gives injectivity into \(H^{11}(G_0)\). The other triangles then identify the image of \(H^{11}(G_{-1})\) in \(H^{11}(R')\) with the claimed quotient \(U\).

The triple ambiguity is killed by \(d_1^2=0\) and compatibility of \(\mu\) with \(d_1\). The ambiguity from \(XH^{11}(R')\) is killed by the connecting morphism. Neither step requires passage to an invariant quotient.

Fourth, I checked the four incidence cases against `1912.11942`, Construction 5.11.7 and the proof of Theorem 7.2.8(1), pp. 124–125.

For the two product sources with second index bullet, projection to bidegree \((4,6)\) gives the desired even potential tensored with the odd incidence combination. The other possible contribution \((6,4)\) is killed by the odd Gysin identity of 5.9.2(3). The circle sources and the first exceptional source have the same cancellation. The last exceptional source is related to the previous one by the signed edge Gysin, as in Liu Lemma 2.4. This supports the computation in `coordinate.org:76–116` and `filtered-check.org:89–113`.

The refinement at `filtered-check.org:115–157` also appears legitimate. The determinant computation on pp. 111–112 of `1912.11942` splits off the image of \(j\) before the full rank bound is used. At the rational target character, the injection of Lemma 6.3.2 and its primitive description (6.4) give the smaller rank bound by temperedness and Lemma C.2.2(1). The period functional vanishes on the split complement once it vanishes rationally, since its values here are in a torsion-free module. This reasoning must occur before reduction modulo the raising relation. The notes observe this restriction.

Finally, the diagonal evaluation uses the actual intersection identity of Theorem 5.11.5(3), rather than an assumed reciprocity isomorphism. Its prefactors, in the authors' notation, are
\[
 (p+1)\phi_0(I^\circ)\phi_1(T^\circ).
\]
The even factor is a unit by the absence of \(-1\), and the odd factor is a unit by the exclusion of additional \(+1\) roots. See Propositions B.3.5(1) and B.4.3(2).

The derived comparison needed to conclude that this is the value on the actual boundary is discussed in Major Comment 5.

### 4.7. Integral descent, specialized exponent and reciprocity

This is an area where I initially expected a serious failure. I was unable to substantiate one in the revised argument.

Let \(S\) be the reduced split Hecke image on the full residual localization. The rational reconstruction and residual absolute irreducibility give the matrix action on the raised even lattice \(A\). The formulas in `integral.org:43–73`, read with `trace-action.org:70–89`, give
\[
 A\simeq V_S\otimes_S U
\]
with finite \(U\). No freeness of \(U\) over \(S\) is necessary. All the matrix-unit identities survive nonflat specialization.

At the raising place, the proof of `2108.06998`, Corollary 2.3.7, supplies the unramified complementary characters and the particular Steinberg pair. This local input matters. Simple residual distinguished roots by themselves would not show vanishing of inertia on the complement.

The orientation in `strata.org:120–139` is the correct one. With arithmetic Frobenius and column vectors,
\[
 \Phi X\Phi^{-1}=p^2X.
\]
The untwisted source and target roots are \(p^{-6}\) and \(p^{-4}\). After twist three they are \(1\) and \(p^2\), and the singular \((-1)\)-twist makes the latter the required fixed root. The matrix after (3.21) of `2108.06998` supports this orientation. The formula in `1912.11942`, p. 117, read literally in the column convention, reverses the arrow. The authors have corrected it.

The polarization argument in `adjoint-check.org:51–66` is adequate under the claimed local-global compatibility. Trace equality and the perfect matrix trace pairing produce the conjugating matrix. The residual sign determines its symmetry, since the ring is local and two is invertible. The quotient by the tame entry \(x\) is therefore an unramified polarized lift to which the fixed ring maps. The finite coefficient condition follows from the crystalline lattice before imposing \(x\).

Write \(L=v_\varpi(\phi_0(g))\), with the corrected \(g\). Evaluating the universal characteristic polynomial at \(p^{-6}\) gives an element vanishing in \(S/(x)\) and of valuation \(L\) at the target. This equality of valuations follows from the simple distinguished root and the Satake identity. Hence on the relevant primary summand
\[
 \varpi^L u_0=0,\qquad u_0(T'-\phi_0(T'))=0
\]
for every abstract split operator \(T'\).

I specifically checked the apparent problem caused by extending the boundary functional to \(K/\mathcal O\). The ordering in `assembly.org:181–214` resolves it. Write \(u_1=iv\) through \(B_*=u_1B\) and let \(P\) be the residual-one projector on \(D(A\otimes B_*)\). The functional
\[
 d\longmapsto f\bigl(D(1\otimes i)u_0Pd\bigr)
\]
has image killed by \(\varpi^L\). On \(d=D(1\otimes v)y\), Frobenius invariance removes \(P\), and the argument of \(f\) is \(u_0u_1y\), which belongs to \(Y\). Its valuation in \(A_L\) is exactly
\[
 a+h_0+h_1.
\]
This uses the character properties on \(Y\) alone. No equivariance of the extension, saturation of \(B_*\), or injectivity on inertia cohomology is needed.

Reduction to \(A_m\) at this stage retains exponent \(m-a-h_0-h_1\). Starting the extension at precision \(m\) could indeed have lost \(L-m\).

The subsequent argument also allows \(S/J=A_j\) with \(j<m\). Right exactness of tame coinvariants retains the detected scalar after specialization, forcing
\[
 j\ge m-a-h_0-h_1.
\]
Trace equality and absolute irreducibility identify the rank-six representation over \(A_j\). Each cyclic multiplicity summand \(A_i\) embeds in \(A_m\) by \(\varpi^{m-i}\). Tensoring with the free dual lattice preserves the injection, and the final modules are unramified. Thus taking the twisted Frobenius invariants preserves these injections. There is no additional charge of \(m-j\). The integral odd coordinate is global before the final finite even pushout, as required.

For the coefficient-prime condition, `review-passages.org:93–165` gives a credible resolution. The rational Betti idempotent killing degree twelve can be lifted to rational correspondences, and the regulator is then applied to homologically trivial rational combinations. I checked `1309.7620`, §5.2, Theorem 5.9 and Remark 5.10. The indexing discrepancy in the displayed theorem is real, but the preceding definition and the final proof diagram give \(H^{11}\) for \(i=11,r=6\). The structure-sheaf calculation has leading sixth Chern class factor \(-5!\).

The interval after twist three is \([-3,2]\). Purity excludes the crystalline eigenvalue producing \(H^1_g/H^1_f\). The integral and torsion crystalline definitions in `1912.11942`, Definitions 2.2.4–5 and Lemmas 2.2.6–7, accommodate the proposed finite pushout. Testing every additive character of \(A_m\) reduces the pairing to ordinary Pontryagin duality over \(\mathbf Z_{29}\), whose different is trivial. This yields exact vanishing at 29.

At the remaining good places, including the other place above \(p\), §6c:599–609 supplies the appropriate purity and torsion-free inertia argument. At fixed bad places the scaled localization of \(z\) is zero. At the chosen \(w\), the paired simple lines give exponent at least
\[
 m-a-h_0-h_1-c>0.
\]
The global contradiction follows.

**Thus I find the final algebraic and reciprocity deductions valid conditional on the preceding period, uniformity and boundary assertions.**

## 5. Exposition and organization

The assembly is a useful research memorandum. It is not yet a satisfactory journal proof.

The distinction is important because some passages that are mathematically correct are difficult to verify solely as a consequence of the organization.

The argument is distributed across notes written at different stages of development. Several of them contain assertions or hypotheses superseded elsewhere. Examples include the free multiplicity module in `integral.org:33–64`, the full odd spectral reconstruction in `odd-minimum.org:20–83`, the old fixed definite comparison in `truncated.org:103–155`, and the earlier specialization argument in §6c. A reader following individual links can readily reconstruct a different proof from the intended one.

The final manuscript should provide the following.

- A single theorem specifying the imported results and their quantifiers.
- A consistent notation for the definite and indefinite spaces, the two odd special levels, and the moving integral Hecke image.
- A convention table for theta conjugation, arithmetic versus geometric Frobenius, the Galois realization of the transfer, and all Tate twists.
- A diagram of the construction of the tested boundary, followed by a separate diagram of the global coordinate.
- A list of the fixed data established before the choice of \(m\) and \(p\).

The distinction between \(A_L\) and \(A_m\) and the successive uses of \(u_1\), the inertia average and \(u_0\) should remain explicit. These are essential features of the proof.

## 6. Major comments

### 1. The published avoiding-place construction contains a false Frobenius calculation

**References.** `assembly.org:35–37,135–155`, §6b:58–74, `2509.18615`, Definition A.1.2 and Lemma A.1.3, especially PDF pp. 52–53.

**Classification.** Invalid inference in an external proof. I can repair the particular construction needed here.

The source takes a ramified quadratic extension \(R/K\), an unramified quadratic extension \(K_1/K\), and their compositum \(E'\). Write \(\tau\) for the ramified involution and \(c\) for the involution fixing \(R\). The inducing characters satisfy
\[
 \xi_i^\tau=\xi_i^{-1},\qquad \xi_i^c=\xi_i .
\]
For the conjugate-orthogonal pairing the proof takes a lift of \(\tau c\).

On p. 53 it also takes \(F_0\) lifting \(\tau c\) and varies \(F=tF_0\), \(t\in I_{E'}\), to obtain the desired Frobenius eigenvalues.

This cannot work. Every such \(F\) still lifts \(\tau c\). Since \(F^2\in W_{E'}\) and \(F\) commutes with its square,
\[
 \xi_i(F^2)=\xi_i^F(F^2)=\xi_i(F^2)^{-1}.
\]
The characters have odd prime-power order. Consequently all these values equal one. In particular they cannot avoid \(\mathbf F_{29}\).

This directly refutes the indicated computation in the source.

**Attempted refutation of the objection.** Definition A.1.2 only asks for some arithmetic Frobenius lift. It does not require the lift used for the conjugate pairing to be the same element. Keep the original pairing lift and take an arithmetic \(F_0\) lifting \(c\) instead. Then
\[
 \xi_i((tF_0)^2)=\xi_i(F_0^2)\xi_i(t)^2 .
\]
In the present degree-one case \(K=\mathbf Q_{p_*}\), the logarithmic construction has arbitrarily large \(p_*\)-power order on inertia as the conductor increases. For example the logarithm of \(\exp(\varpi_R)\) gives the nonzero trace term \(4\varpi_R^2\) in the construction. The three characters are successive \(p_*\)-powers of the third, and squaring on their odd-order images is invertible. One can arrange that the third value has sufficiently large \(p_*\)-power order. Its first two successive \(p_*\)-powers and all their inverses are then nontrivial and distinct. Reduction at 29 preserves these orders. For \(p_*>29\) none can belong to \(\mathbf F_{29}^{\times}\), and the required ratio exclusion follows as well.

**Effect on the conclusion.** The cited proof as written fails. The required existence statement survives this objection. The authors should include the correction and use the corrected arithmetic lift in their joint linear image. Granting Lemma A.1.3 as an external result also removes this particular logical obstacle.

### 2. The local Fourier–Jacobi functional requires an additional theta argument

**References.** `assembly.org:35–55,63–72`, §6b:99–113,148–165, `split-test.org:76–80`, `2509.18615`, Proposition 4.3.1, Lemma 5.1.1 and proof of Theorem 5.1.8, pp. 34, 38 and 42.

**Classification.** Missing proof at a necessary intermediate step. This is my strongest objection to the period argument itself.

The local seesaw is formulated using the **big** theta lift \(\Theta\). The globalization argument needs a Fourier–Jacobi functional on the chosen irreducible local representation \(\sigma_{0,v}\), identified through the **small** lift \(\theta\).

In the present construction the even representation on the definite side at the prescribed inert places is a tempered spherical principal-series constituent. It is not supercuspidal. Proposition 4.3.1(1) asserts irreducibility of the maximal semisimple quotient. Part (2), which asserts irreducibility of the big lift, has the additional supercuspidal hypothesis. Part (3) concerns real compact partners.

In abstract terms a nonzero map
\[
 \Theta(\pi_{0,v}^{\vee})\otimes\omega_v
       \longrightarrow \sigma_{1,v}^{\vee}
\]
does not imply a nonzero map from
\(\theta(\pi_{0,v}^{\vee})\otimes\omega_v\).
The original map could be nonzero on the kernel of the quotient. Compact averaging does not repair that inference.

The proof on p. 42 of Peng also prints the larger Hermitian space in the even lift at this point. Its notation cannot be copied without resolving the rank and dual conventions.

**Attempted refutation of the objection.** The proof of `2006.06139`, Proposition 3.6(3), particularly text lines 1214–1223, invokes semisimplicity for the tempered equal-rank local theta lift, followed by Howe duality. This is a promising and apparently sufficient repair. Spell out the interchange of the two unitary spaces, the identification of Hermitian and skew-Hermitian conventions and the corresponding splitting characters, and apply that local semisimplicity assertion to the actual even input. Alternatively state the precise nonzero local Fourier–Jacobi Hom space as an explicit external input with a reference that supplies it.

The local supercuspidality and compact induction assertions used in Peng also involve references to MR18 and Fin21, whose original texts are unavailable in this packet.

**Effect on the conclusion.** Without the additional local assertion, the simultaneous period construction is incomplete, even granting the particular statements of Proposition 4.3.1 and Lemma 5.1.1. If the broad theta imports in `assembly.org:16–18` expressly include the applicable tempered big-lift assertion, the gap is repairable within the intended hypotheses. I have no counterexample to the local nonvanishing.

### 3. The degree-one comparison needs the correct automorphic category

**References.** `assembly.org:39–44,73–86`, `auxiliary.org:112–169,239–250`, `1806.08429`, Theorem A and §1, `2103.07956`, Theorem 2.1 and formula (2.4).

**Classification.** Missing intermediate justification.

Ramakrishnan's degree-one comparison is appropriate for \(F/k\). The extension is quadratic and the degree-one primes outside a finite set are the ones above split places. The other projection is handled by conjugate duality.

The category matters. Theorem A is used with isobaric sums of unitary cuspidal representations, as indicated by the notation in §1 of the supplied source. A weak Arthur transfer described as a sum of discrete automorphic representations can initially involve nontrivial Arthur strings. It does not immediately supply the required category.

The introduction of \(t\) resolves genericity of \(\sigma_1\). The resulting inference does not automatically establish genericity of both definite theta outputs. The latter issue is particularly visible for the rank-seven target with an additional singleton. `auxiliary.org:160–169` explicitly recognizes the condition while leaving it unproved.

**Minimal repair.** Establish the weak transfers of the definite outputs first. The simple regular algebraic auxiliary rank-six block is tempered, with the required change of normalization, by the appropriate temperedness input, for example `2108.06998`, Proposition 2.3.3(1) applied to the rank-six conjugate-self-dual representation before the splitting twist. At good split places the computed theta parameters consequently have all normalized roots of absolute value one. An Arthur string of length at least two would give adjacent roots with ratio the residue cardinality. This excludes such strings before applying the degree-one comparison.

The real calculation is consistent with this repair. The auxiliary rank-six Harish-Chandra coordinates on the indicated holomorphic side are
\[
 (7/2,5/2,3/2,-1/2,-3/2,-5/2).
\]
The inverse splitting twist and the singleton give the seven coordinates \(3,2,1,0,-1,-2,-3\).

I checked the split support computation against Ichino `2008.06174`, Lemma 8.4, and the matrix-model support formula of `2312.12031`, §1. The dependence on the conjugate input is correct. These computations provide the material needed for the repair.

**Effect on the conclusion.** Without this argument or a correspondingly strong transfer assumption, identification of the fixed target has an unjustified step. The repair appears short and does not require the desired vanishing implication.

### 4. The incidence coefficient printed in the primary source is incorrect

**References.** `assembly.org:154–155,173–177,197–200`, `filtered-check.org:123–157`, `1912.11942`, Proposition 5.8.8, pp. 82–83, Proposition B.3.5(2) and Lemma B.3.6, p. 157.

**Classification.** A false printed identity under literal interpretation. The correction can be derived from the same source.

I checked the actual PDFs. The middle factor in the product defining the relevant \(R^\circ\) and \(R^\bullet\) is printed as \(q+3\), or \(p+3\). This is not merely a text-extraction artifact.

Put
\[
 A_d(q)=\prod_{i=1}^{d}(q^{2i-1}+1).
\]
The coefficient required for \(T_{6;\delta}\), where \(d=3-\delta\), is
\[
 \frac{1-(-q)^d}{q+1}A_d(q).
\]
In particular the second factor of \(A_d\), when present, is \(q^3+1\).

There are two independent checks.

- On the geometric side Theorem 5.7.8 counts exactly \(A_d(p)\) points. The excess-intersection integral in the proof of Proposition 5.8.8 supplies the other factor.
- On the Satake side Lemmas B.2.4 and B.3.2 give respectively the coefficients \(A_d(q)\) and \((-q)^d A_d(q)\) in the relevant expansions. Subtraction forces the displayed corrected coefficient.

This discrepancy has an actual effect at the residual character of this problem. Already in the \(d=3\) term, changing \(q^3+1\) to \(q+3\) changes the eigenvalue of \((q+1)R^\circ-I^\circ\) by
\[
 (q+1)(1+q^3)\bigl((q+3)-(q^3+1)\bigr)(q^5+1)
 \equiv27\pmod{29}
\]
at \(q\equiv13\). Here \(T_{6;0}=1\). If the replacement is also made in the \(d=2\) coefficient, Lemmas B.1.2 and B.2.6 give \(\phi(T_{6;1})\equiv26\), yielding a total discrepancy of \(22\pmod{29}\).

Thus the displayed source definition cannot be left ambiguous in this proof.

**Effect on the conclusion.** With the literal coefficients the raising congruence fails. With the corrected products the geometric and Satake calculations agree, giving
\[
 \phi_0(g)=-p^9\prod_{i=1}^3
       (\alpha_i+\alpha_i^{-1}-p-p^{-1}).
\]
The symbol \(L\) then has the asserted properties \(m\le L<\infty\). The derivative calculation used in the degree-four splitting is likewise consistent with the corrected products. I regard this as a mandatory correction, with a demonstrated repair.

### 5. The filtered comparison should be presented as a lemma about actual complexes

**References.** `assembly.org:157–179`, `filtered-check.org:10–87`, `truncated.org:22–83`, `strata.org:13–24`, `1511.08268`, §2 and proof of Theorem 2.18, pp. 14–16, `1912.11942`, Lemma 5.11.2 and §7.2.

**Classification.** An incompletely specified derived-category and coefficient argument. I find no counterexample and believe the proposed comparison can be justified under the stated geometric imports.

Liu's theorem assumes a proper strictly semistable model and the relevant niceness conditions. The assembly deliberately avoids those hypotheses in their entirety. The ambient nearby-cycle comparison does not by itself identify the generic open complement with the corresponding special-side cone.

The authors' replacement in `filtered-check.org:10–43` is plausible. Generic semipurity gives the needed degree-eleven injections, and the two supported classes have the same image by the total-space restriction square. Their lifts therefore differ by an ambient class. Applying \(X=t-1\) removes this ambiguity modulo the ambient denominator.

My stronger objection was that an arbitrary lift of \(X\) from a cone need not coincide with the morphism induced by filtered monodromy from \(R''\) to \(R'\). A bare assertion about a commutative square in a triangulated category is insufficient.

There is a way to address this objection. Use the actual natural morphisms of complexes, first at finite coefficients. Write \(C\) for the restricted support complex and use the factorization
\[
 C\longrightarrow\Lambda\longrightarrow M_0R\longrightarrow R.
\]
Pass through \(E'=\operatorname{Cone}(\Lambda\to R)\) when constructing the map from the support cone to \(R''\). Compare the two maps from \(E'\) to \(R'\) induced by monodromy. They agree on \(R\). Their ambiguity factors through \(\Lambda[1]\), and
\[
 \operatorname{Hom}(\Lambda[1],R')=0
\]
in the geometric derived category with the indicated lower bound, as follows from the shifted strata description. The comparison can then be pulled back to the support cone using the natural cone diagrams. This gives a concrete way to verify the compatibility needed in Liu's (2.20).

The authors should also specify the finite-coefficient argument followed by inverse limits and scalar extension. Liu's initial coefficient categories in §2 do not automatically cover every integral assertion in the assembly. The relevant finite groups satisfy the requisite Mittag-Leffler condition. One should avoid asserting concentration for every torsion reduction of a stratum solely from an integral rank statement.

Finally, a fixed support complex does not automatically have the full away Hecke action. The safe route is the finite auxiliary Hecke multiplier of `adjunction.org:97–107`, taking the union of its finitely many translated supports, and then localizing the ambient and filtered sequences. The multiplier changes the tested value by a unit.

**Effect on the conclusion.** If the imported filtered comparison includes the actual compatible morphisms used in Liu's Steps 4, 6 and 7, the remaining short-sequence argument works. If the import means only the ambient cohomology isomorphism and the first page, a necessary comparison is still missing. This should be settled in the manuscript by constructing the diagram. Neither the full niceness theorem nor an isomorphism on the open complement appears necessary.

### 6. The fixed odd lattice has to be uniform across the moving Hermitian spaces

**References.** `assembly.org:92–99,127–133,159–165,182–191`, `odd-minimum.org:85–112`, `packet-check.org:127–139`, §6c:285–314, `1912.11942`, Definition 5.2.6, Notation 5.10.1 and Lemma 8.1.7, `2509.18615`, Lemma 3.4.7.

**Classification.** Missing global uniformity argument. The local integral intertwiner is satisfactory.

The primed even Hermitian space is modified at the chosen inert place and at a real place. Its odd enlargement is consequently a varying Hermitian space as well. The cited special-level intertwining lemmas compare levels on the same underlying odd unitary group. They do not, by themselves, prove that the resulting hyperspecial cohomology is one fixed global lattice as \(p\) varies.

The finite-support argument in §6c:304–314 is valid once this lattice has been fixed. It does not establish the premise that the lattice is fixed.

This is potentially serious. The argument needs \(h_1\) and the finite support of \(u_1\) before choosing \(m\) and the moving prime.

**Attempted refutation of the objection and proposed repair.** In odd rank the relevant spaces are globally similar. Fix a reference standard indefinite rank-seven space with the same signatures. The determinant ratio gives a totally positive scalar modulo norms. Scaling one form by that scalar changes its determinant by the required class since the rank is odd. Local classification and the Hasse principle therefore give an isometry after scaling. The induced isomorphism of unitary groups respects the chosen real Shimura data.

At a finite place where the old identifications exist, compare them with this similitude. Its multiplier \(b\) satisfies \(b^7\in N(F_v^\times)\), so \(b\) itself is a norm. Removing a scalar leaves an inner conjugation. Transport the levels by the resulting adelic translations, choosing hyperspecial conjugates at the unramified odd places. The reference lattice and away spherical actions can thereby be fixed, including at a reference place previously used for the modification.

On the fixed degree-six module, take the finite Hecke image jointly with the target character before the moving omission. Finite generation gives the required finite support. The local special-level isomorphism of `odd-minimum.org:85–112` can then be applied. Its proof correctly establishes rational equality of ranks using exactness of compact invariants and the two one-dimensional principal-series invariant spaces. The unit determinant supplies the integral isomorphism. Hyperspecial good reduction, as in `1912.11942`, Lemma 4.2.4, gives actual unramifiedness.

**Effect on the conclusion.** The uniformity assertion is necessary and is not supplied simply by the cited two-level isomorphism. The odd-rank similarity argument appears sufficient to remedy the omission. No comparable assertion about a fixed raised even lattice is needed.

### 7. Status of the external hypotheses

**References.** `assembly.org:13–31`, `normalization.org:63–78`, §6b:484–505, `adjoint-check.org:78–98`, `papers/sym5-fano-selmer/refs.bib:203–209,234–240`.

**Classification.** Unchecked citations and imprecise specification of conditional inputs.

Three qualifications deserve explicit mention.

1. **Concentration.** The Yang–Zhu preprint cited as arXiv:2505.04329v2 is absent from the supplied sources. I verified the residual test elements and the elementary deduction of freeness from the proposed complementary degree bounds and properness. I could not verify the exact scope of the cited theorem for every level, localization and changed omission set in this proof. This is an unchecked citation. Concentration and DVR freeness are explicitly stipulated in the assembly.
2. **Classification.** Chen–Zou expressly records the historical dependence on the twisted weighted fundamental lemma and local intertwining relations in `2103.07956`, introduction, text lines 74–85. The included `2410.13504` discusses this dependence, and `2611.26750`, §1.14, explains how its sufficiently-large-characteristic result is intended to furnish the global stabilization input. I have not independently verified that entire chain. The proposed theorem may safely remain conditional on the specified classification results. The assertion in `assembly.org:18–19` that the upstream dependency is recorded in `normalization.org` is more definite than the referenced discussion.
3. **Crystalline limits and adjoint vanishing.** The original Tong Liu paper is absent. Its limit assertion is explicitly assumed. The applicable Newton–Thorne Theorem 5.2 occurs in the supplied `1912.11265`, whereas the existing bibliography entry `NewtonThorne` describes the different symmetric-power functoriality paper. A distinct reference is needed.

These qualifications do not refute a conditional theorem. They do prevent the external hypotheses from being described as fully audited consequences of the supplied bibliography.

## 7. Minor comments

1. `adjoint-check.org:17–32` should say *finite-length local coefficient algebra* where the compactness proof uses finite discrete rings. If module-finite algebras are intended too, pass through their finite reductions explicitly.

2. The triple-stratum splitting in `strata.org:51–59` uses a section of the projective-line bundle. This is preferable to the literal wording of `1912.11942`, Lemma 5.11.3(5), PDF p. 98, which describes the class of a fiber as belonging to \(H^2\). Here the fiber of the bundle over the indicated positive-dimensional base does not have codimension one. Use the relative hyperplane class or the section.

3. In `assembly.org:159–165`, distinguish the inertia cohomology functor \(D(M)=H^1(I_w,M)\) from the singular quotient of Galois cohomology. The proof eventually uses Frobenius invariance, and it matters that no earlier construction takes invariant quotients.

4. In `assembly.org:193–202`, write the cohomological representation explicitly as \(r_S^c(3)\), fixing the selected embedding above a split place. The notation is recoverable from `trace-action.org`, but the twist is too important to leave implicit.

5. `auxiliary.org:37–46` should state explicitly that the spherical Rankin integral is used after establishing the actual local spherical representations at the coefficient place and compatibility of their compact subgroups. The nonzero invariant functional follows by local multiplicity one and the finite, nonzero normalized spherical integral.

6. The different exponent appearing in §6c is absent from the final inequality for a good reason. The replacement by all additive characters in `review-passages.org:155–165` should be retained in full. Testing a single trace character would give a weaker assertion.

7. The references in earlier notes to an odd quotient torsion loss \(b\), a dimension equality between raised and unraised forms, and the full treatment of Liu's N2 should be marked as superseded wherever these notes are used to construct the final proof.

8. In the final theorem state explicitly that for each sufficiently large precision the raising place may depend on that precision. The proof establishes a fixed set of losses and then makes a fresh Chebotarev choice.

## 8. Extent of independent verification

I read the complete assembly before following its dependencies. I examined the accompanying C1554 notes, the relevant sections and bibliography of the proposed paper, and the invoked portions of the supplied primary sources. I checked poorly extracted formulas against the PDFs, including the theta conjugations, the avoiding-place construction, the incidence coefficients, the Satake identities, and Liu's cone and filtration diagrams.

My independent checks include the finite-field counts, residual spectra and prime conditions, the finite flag argument, the separated evaluations, the algebraic reconstruction arguments, the adjugate and trace-pairing arguments, the affine cocycle calculation, the denominator calculations for the tested boundary, the local tame orientation, and the preservation of the exponent under the final coordinate maps.

I did not independently prove the general classification, theta correspondence, local-global compatibility, spectral-action, regulator, or nearby-cycle theorems. I checked the specific statements and uses identified above to the extent the supplied texts permit. I did not verify the missing Yang–Zhu, Tong Liu, Gan–Ichino, MR18 or Fin21 originals. I did not reconstruct the stipulated initial rational class or evaluate any of the excluded branches.

## 9. Editorial recommendation

**Major revision.**

The mathematical case for revision rests primarily on the local theta passage, the explicit compatibility of the filtered cycle calculation, and the uniformity of the fixed odd reference module. Each is used to establish a necessary assertion. The proof also depends on source formulas that are demonstrably incorrect when read literally. Two of those errors admit fairly direct corrections.

I would require a revised submission to provide the following before acceptance.

1. A complete local-to-global period lemma, including the tempered big-theta issue and the transfer-category check.
2. A corrected avoiding-place construction and corrected incidence products.
3. A uniform identification of the odd hyperspecial tower and its integral Hecke operators.
4. A self-contained filtered boundary lemma proving the value of the functional on the actual diagonal class.
5. An exact statement of the remaining external assumptions, with references separated from conclusions proved in the paper.

My assessment of mathematical validity is more favorable than my assessment of the present exposition. The reduced packet argument, fixed adjoint isolation, and finite-exponent descent contain meaningful and apparently successful solutions to difficult problems in the earlier approach. In particular, I found no justification for rejecting the proof merely because it does not establish stronger integral comparison theorems.

I would nevertheless withhold acceptance in its current form. The proposed direct implication is credible under the intended strengthened and clarified inputs. The supplied assembly still leaves enough of their application unresolved that I cannot certify it as a complete conditional journal proof.
