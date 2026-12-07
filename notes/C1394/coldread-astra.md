# Referee report

**Recommendation: major revision; the manuscript is not ready for acceptance.**

The proposed theorem would be a substantial advance: infinite rational Griffiths rank for \(E^3_{\overline{\mathbf Q}}\), outside a finite exceptional set in every bounded degree on the \(j\)-line. The argument contains a promising combination of generic separation by deck transformations, bounded-degree specialization, and independent \(17\)-adic and \(2\)-adic Frobenius conditions.

Several central ingredients withstand scrutiny. In particular, the two deck characters really do distinguish the transported sibling classes, provided those classes are constructed as claimed. The pro-\(17\) translation argument and its disjointness from the \(2\)-division extension are also sound. However, the manuscript compresses several indispensable bridges into assertions: the construction and normalization of its global cycles, their identification with the nonvanishing seed, the finite-field eigenline permutation, and the passage from cycle conjugation to the stated Griffiths-group sign relation. There are also incorrect statements about arithmetic Lie algebras, Hodge–Tate weights, and field containment.

These problems appear potentially repairable. I have not found a counterexample to the main theorem. I nevertheless do not regard the submitted text as a complete proof.

## 1. Contribution, significance, and scope

The intended improvement over Shnidman–Sweeting is substantial and is correctly distinguished from a density-one result for rational Legendre parameters. Cofiniteness among rational \(j\)-invariants is much stronger than density one within a thin parametrized subset. The bounded-degree extension strengthens the assertion further.

The most interesting proposed innovation is the use of two cycles on isomorphic sibling targets whose quadratic twists have different ramification characters. After transport to one local system, those characters can force generic independence. Specializing that independence before choosing a prime then permits the two Frobenius conditions to be imposed over extensions of coprime prime-power degree. This avoids imposing a residual \(\mathrm{SL}_2\) condition on each specialized curve.

The scope should remain explicit:

- The theorem concerns rational Griffiths rank over \(\overline{\mathbf Q}\), not infinite rank over a fixed number field.
- It does not prove infinitude modulo \(17\).
- The exceptional sets are ineffective and include all bounded-degree CM values.
- A finite-field example illustrates part of the mechanism but establishes neither a particular characteristic-zero instance of the theorem nor the general return argument.

The introduction should acknowledge the modular-correspondence and isogeny-orbit antecedents more directly. Schoen’s paper itself describes the use of Nori’s argument to generate infinitely many classes. The manuscript’s novelty lies in the arithmetic specialization and amplification mechanism, rather than in the general idea of moving a cycle around an isogeny class.

## 2. The cover and generic independence

### 2.1. The degree-four cover is correct

The identities
\[
4-u=\frac{4(s^2+s+1)}{(s+1)^2},
\qquad
4-u'=\frac{4(s^2-s+1)}{(1-s)^2}
\]
are correct. The two quadratic polynomials have simple, disjoint roots in characteristic zero. Their associated square classes are independent in
\(\overline{\mathbf Q}(s)^\times/\overline{\mathbf Q}(s)^{\times2}\).

Consequently \(B\to U_s\) is geometrically connected, finite étale, and has the stated \((\mathbf Z/2)^2\) deck group. The symbolic checks support these claims. The exclusion of \(2\) and \(3\) also suffices for the indicated branch behavior in the natural integral model.

The quartic smoothness calculation is correct. For the applications, the necessary point is that the two quartic families remain smooth and proper on the chosen open model.

### 2.2. The deck-character argument survives the sibling isomorphism

There is no contradiction between the targets \(E'_u\) and \(E'_{u'}\) being geometrically isomorphic and the two transported classes being generically independent.

The coefficient system \(T=\operatorname{Sym}^3T_{17}E'_t(-1)\) descends to \(U_s\), so it has the natural deck-equivariant structure. The first twist trivialization changes by \([-1]\) under \(\tau_1\); the second does not. The source cycles, parameters, and Landen maps are fixed under this deck transformation. Functoriality therefore gives
\[
\tau_1^*b_1=-b_1,\qquad \tau_1^*b_2=b_2.
\]
Here \([-1]\) acts by \(-1\) on the indicated odd cohomological summand.

Thus, **if the two nonzero global classes have been constructed with the stated functoriality**, the eigenspace argument proves their \(\mathbf Q_{17}\)-linear independence. I found no hidden interchange of \(b_1\) and \(b_2\) in this argument.

### 2.3. The cycles need a precise construction

The expression “the sum map based at \(e_0\)” requires attention. The displayed
\[
e_0=\tfrac12(P_1+P_2)
\]
is a rational degree-one divisor class. It does not automatically define an actual morphism \(C\to\operatorname{Jac}(C)\), and hence does not automatically define the displayed morphism \(\Sigma:C^3\to\operatorname{Jac}(C)\).

There are standard ways to repair this: use an actual degree-one class after suitable extension and prove independence of choices, or use a multiplied Abel map defined over the original base. The manuscript should make one construction explicit and track the resulting factor. Powers of \(2\) are harmless for \(17\)-adic cohomology, but this does not make an undefined morphism adequate.

Likewise, specify the chosen isogeny \(\theta_u\) and its variation with \(u\). Shnidman–Sweeting’s Lemma 5.1 gives a quotient description from which such an isogeny can be obtained; it does not specify the exact map used here without further choices.

The paper needs a short construction lemma establishing:

1. that the cycles exist over the stated base;
2. that their projected integral Abel–Jacobi classes belong to \(H^1(B,T)\);
3. that they commute with the deck transformations, specialization, and the Landen maps;
4. that the normalization agrees, up to a specified nonzero factor, with the seed calculation.

### 2.4. The seed is supported by the literature, but its transport is too compressed

Schoen’s Proposition 3.1 does include \((a,\ell)=(47,17)\), and the corresponding row of Buhler–Schoen–Top’s Table 9.2 gives the prime pair \((73,17)\). These are genuine supporting references.

However, Schoen’s explicit conclusion about the Abel–Jacobi class is a nonzero reduction modulo \(17\). Nondivisibility alone does not imply nontorsion. The missing justification is available: the irreducible nontrivial residual summand has no invariants, hence no \(\mathbf Q_{17}/\mathbf Z_{17}\)-invariants, so the relevant \(H^1\) has no \(17\)-primary torsion. This should be stated.

More importantly, the identification of Schoen’s cycle with the manuscript’s projected modified-diagonal cycle should be written out. Zhang’s formula supplies the relevant Beauville-component relation, but citing the formula does not by itself identify all the maps and normalizations. An isogeny between the elliptic curves induces a cohomological isomorphism; this alone does not identify arbitrary cycles on their cubes.

The reference chain is plausible and substantial. The exact transported seed class remains insufficiently documented in the submission.

### 2.5. Correct the assertions about finite morphisms

The maps to the larger parameter opens are not automatically finite after deleting extra points from their source. In particular, the condition \(u'\ne4\) removes the value \(u=4/3\), which need not have been removed from \(U_u\).

Similarly, \(B\to U_t\) requires a suitably restricted target open if it is to be described as finite étale.

These are repairable errors. Specify the target opens, or argue at the function-field level and then use the appropriate restriction maps. The seed \(u=49\) survives the necessary restrictions.

## 3. Cadoret specialization and the bounded-degree exceptional set

The intended application of Cadoret is appropriate, but the manuscript’s formulation confuses geometric and arithmetic monodromy.

Cadoret’s Lie-perfectness hypothesis in Fact 2.5.2.1 concerns the **geometric** fundamental group. The manuscript instead concludes that \(V\) is \(\pi_1(B)\)-Lie-semisimple and Lie-perfect. With \(\pi_1(B)\) denoting the arithmetic fundamental group, that statement is false: the arithmetic image has a scalar direction. Indeed, the later scalar calculation in the manuscript exhibits exactly that direction.

The corrected verification should use
\[
\Pi=\pi_1(B),\qquad
\overline\Pi=\pi_1(B_{\overline{\mathbf Q}}).
\]
The geometric Lie algebra acts through \(\mathfrak{sl}_2\), and \(\operatorname{Sym}^3\) is a nontrivial irreducible representation of it. Consequently the relevant geometric Lie algebra is semisimple, and its representation has neither invariants nor coinvariants, including the stronger subobject formulation of the coinvariant condition.

The other hypotheses are satisfactory once the global classes have been constructed:

- The ground field is \(\mathbf Q\), hence finitely generated and of characteristic zero.
- \(B\) is a smooth, separated, geometrically connected curve.
- The local system is lisse on the specified open.
- The subspace spanned by \(b_1,b_2\) is finite-dimensional.
- The degree estimate
  \[
  [L_0:\mathbf Q]\le6\cdot2\cdot4\cdot d=48d
  \]
  is correct.
- Finitely many exceptional closed points yield finitely many algebraic \(j\)-values, including their conjugates.
- The asserted bounded-degree CM finiteness is standard; the ring-class-number lower bound used here is sufficient.

Cadoret’s Corollary 4.4.2 uses a quotient by Lie invariants. Here the relevant invariant subspace vanishes, so that quotient introduces no loss. Nevertheless, Theorem 2.6.1.2 is the cleaner result for the two explicitly selected cohomology classes, and there is no need to alternate ambiguously between the two formulations.

Subject to the construction and nonvanishing issues above, I regard the bounded-degree specialization step as repairable and mathematically well founded.

## 4. The pro-\(17\) translation and Chebotarev argument

This is one of the stronger portions of the manuscript.

After passing to \(L'_0=L_0(E'[17^r])\), the \(17\)-adic image is exactly the stated principal congruence subgroup. The scalar \((1+17^r)I\) acts on
\(\operatorname{Sym}^3T_{17}E'(-1)\) by \(1+17^r\). Sah’s lemma therefore gives the claimed vanishing over \(\mathbf Q_{17}\).

The restriction map to the full division field is injective. Absolute irreducibility, together with the independence of the two classes, forces the translation image to span \(V\oplus V\). Compactness and closedness then give a full lattice containing \(17^c(T\oplus T)\).

The finite cocycle extension is Galois over \(L'_0\) when defined as the kernel of the combined affine representation. This should be stated explicitly, but it is the natural construction. Its Galois group is a \(17\)-group.

On the other side, full rational \(2\)-torsion implies that the finite \(2\)-division extension has \(2\)-power degree. Therefore
\[
L_{17}\cap M'_2=L'_0
\]
is justified. There is no remaining determinant compatibility problem: the two congruence conditions occur at different primes, and the extensions over the chosen base have coprime degrees.

The pure translation \((17^cv,0)\) is available. Taking \(m=c+r+1\) gives exactly the needed nonvanishing after multiplication by \(17^r\). Chebotarev can provide degree-one primes: prime ideals of larger residue degree have density zero and do not exhaust a positive-density Chebotarev class.

Two details should be recorded:

- Choose cocycle representatives and explain the affine representation used to define the extension.
- Conjugating the chosen Frobenius can replace \(v\) by an invertible linear transform. This preserves nonvanishing and the zero second component. The argument requires these properties, not a globally fixed coordinate vector.

I found no substantive obstruction in this step.

## 5. The \(2\)-isogeny tower and exact periodic return

### 5.1. The \(4\)-torsion calculation is correct

The formulas for \(Q_1\), \(Q_1+P_0\), their doubles, and their Landen images check out. Replacing \(s\) by \(-s\) exchanges the two relevant cyclic order-four subgroups.

The manuscript should also give the \(y\)-coordinate of the Landen isogeny, or specify it through a fixed normalization. Checking only its \(x\)-coordinate does not establish the exact equality of morphisms later used under Galois conjugation.

### 5.2. The Hensel and conjugation argument is credible

The congruence
\[
g\equiv\operatorname{diag}(1,1+2^k)\pmod{2^{2k+1}}
\]
gives the required distinct integral eigenvalues and a \(P_1\)-eigenvector with the asserted closeness to the chosen basis vector. The small upper-triangular conjugation lies inside the available congruence subgroup.

Preserving the cyclic order-four subgroup suffices to fix the chosen square root: its generators differ by sign, but have the same \(x\)-coordinate \(1+s\). Thus the argument does not require Frobenius to fix \(Q_1\) pointwise.

### 5.3. The finite-field permutation is an essential missing lemma

The manuscript says that the set of admissible parameters carries a canonical eigenline-preserving bijection \(F\), referring generally to Shnidman–Sweeting. I did not find that statement in the cited semistable-reduction preprint. Its Section 13 uses a different local mechanism.

This is not an incidental citation problem. The claimed bijection is what turns a finite graph into a periodically returning sequence with the required labeled eigenline.

A complete proof should establish:

1. existence and uniqueness of the outgoing square-root choice;
2. preservation of admissibility after the normalized quotient;
3. uniqueness of the incoming admissible labeled edge;
4. hence bijectivity and periodicity.

The inverse construction should keep track of the labels \(P_0,P_1\), not merely the geometric isomorphism class of the elliptic curve. Distinct eigenvalues over \(\mathbf Q_2\) alone do not guarantee that integral eigenvectors form a basis with the prescribed reductions.

There is a plausible proof using the two eigenlines and the dual isogeny. It needs to be included. The finite-field graph search in the bundle does not supply it.

### 5.4. Once that lemma is proved, the exact return argument is convincing

At a return to the identical Legendre parameter, uniqueness of the \(P_1\)-eigenline identifies its cyclic order-four reduction. The \(Q_1\) calculation then identifies the sign of \(s_{N-1}\), not merely its square. This yields the ordered sibling pair \((u_0,u'_0)\).

The two twist factors are nonzero squares in the residue field. One can choose their square roots and a place so that their reductions are \(\alpha_0,\beta_0\). The wording should allow these root choices explicitly: for arbitrarily preassigned roots, simultaneous sign prescriptions need not be available at a single place if the two quadratic extensions coincide.

Once the same point of \(B(\mathbf F_{p_0})\) has been obtained, equality of the specialized local classes follows from integral functoriality and smooth proper specialization. Buhler–Schoen–Top Proposition 3.1 is relevant here; its torsion-free cohomology hypothesis is satisfied for the elliptic-cube cohomology under discussion.

Thus the decisive outstanding issue is the labeled permutation lemma and the precise global-cycle construction, rather than an apparent unavoidable twist-sign obstruction at the return.

## 6. Character-free amplification and uniform torsion

### 6.1. Eventual quadratic growth is reasonable

For a non-CM elliptic curve, distinct cyclic subgroups of the same order cannot yield isomorphic quotient curves: the relevant homomorphism group has rank one, and equal-degree maps differ only by sign.

Together with the orbit of a sufficiently deep congruence subgroup, this supports the exponential lower bound for the field degrees. Since each successive degree is at most two, the lower bound implies that only finitely many steps can have degree one. Explain this last deduction explicitly.

### 6.2. The signs must be justified in the Griffiths group

Galois conjugation certainly sends the new twist trivialization to either sign of the sibling trivialization. The resulting assertion
\[
\sigma(\kappa_N)=\pm\kappa'_N
\]
in the rational Griffiths group needs a cycle-level argument.

An odd action on the projected cohomology does not by itself prove the same action on an unprojected cycle modulo algebraic equivalence. Zhang’s formula contains multiple Beauville components. The manuscript should either insert the appropriate projector in the definition of \(\kappa_N\), or prove that the unwanted components vanish modulo algebraic equivalence and that the retained component has the required sign.

This is likely accessible using Beauville’s decomposition, but it is not supplied by Lemma 2.2 on \(4\)-torsion.

### 6.3. Earlier classes need not have zero localization

The mechanism should be described accurately. It does **not** establish that every earlier class localizes to zero at the new return place, and it does not need that assertion.

The earlier classes are fixed by \(\sigma\). Subtracting the conjugate relation eliminates them. The remaining comparison is between the new class and its sibling, whose multiplied localizations are respectively nonzero and zero. This is the correct character-free argument.

### 6.4. Correct the Hodge–Tate weights and cite the factorization result

The stated Hodge–Tate weights \(\{0,1,2,3\}\) are incorrect for
\(\operatorname{Sym}^3T_{17}E'(-1)\). The Tate twist shifts the weights; with the usual convention the weights are
\[
\{-2,-1,0,1\}.
\]
Changing conventions changes signs, but does not give the displayed untwisted list.

The intended vanishing on algebraically trivial cycles is supported by the standard correspondence argument, together with irreducibility and the nontrivial extreme Hodge types. Buhler–Schoen–Top Lemma 2.2 and Shnidman–Sweeting Proposition 3.2 provide suitable precise statements. Cite and apply one of these instead of relying on the incorrect parenthetical weight calculation.

### 6.5. The field-containment statement is false as written, but has a clean repair

In general \(L_N\) does not contain \(L_0\). The latter includes the initial two twist roots; the former includes only the roots at level \(N\). Therefore “the Galois closure of \(L_N/L_0\)” is not defined as written.

Use the compositum \(L_0L_N\). Both fields lie in the maximal pro-\(2\) extension of \(K_0\), so the Galois closure of \(L_0L_N/L_0\) is a \(2\)-extension. Passing to that normal extension cannot shrink the pro-\(17\) congruence subgroup. It follows that the image over the compositum contains \(\Gamma_{17}(17^r)\), and hence so does the larger image over \(L_N\).

This establishes the desired uniform scalar and therefore the uniform \(17^r\)-annihilation of the torsion in \(H^1(L_N,T)\). The long exact sequence for
\[
0\longrightarrow T\longrightarrow V\longrightarrow V/T\longrightarrow0
\]
then supplies the precise justification.

After this repair, rational equality of the two classes becomes an integral equality after multiplication by \(17^r\), and the local contradiction works.

## 7. Verification bundle

I inspected all four files and ran `replay.sh`. It completed successfully:

- all three SHA-256 checks passed;
- the regenerated JSON matched the recorded JSON byte for byte;
- the script reported success.

The symbolic checks meaningfully verify the twist identities, discriminants, resultant, boundary \(j\)-value, gradient matrices, \(4\)-torsion formulas, and scalar action.

The finite-field check is more limited than its documentation suggests. It:

- checks a square-discriminant condition for the Frobenius polynomial;
- checks certain quadratic-residue conditions;
- searches the full directed Landen graph for a cycle.

It does **not** compute the Frobenius eigenlines on the integral \(2\)-adic Tate module, verify their prescribed reductions, or verify that each selected edge follows the canonical eigenline. Splitting of the characteristic polynomial over \(\mathbf Q_2\) is not by itself the full admissibility condition.

The reported cycle at \(p=673\) is a valid graph witness. It should not be called a verification of the canonical admissible return mechanism without further checks. Nor does this example implement the simultaneous \(17\)-adic translation condition.

A revised bundle should either narrow its claims or add a check that addresses the integral eigenline condition. The general permutation and return statements still require proofs.

## 8. Exposition and organization

The abstract communicates the theorem clearly, but its account of the mechanism is dense and assumes terminology not yet introduced. The opening theorem is strong enough to carry the abstract; the technical mechanism can be shortened.

The “Status” sentence is inappropriate for a finished theorem paper unless a particular unproved assumption is intended. A theorem proved using established results is not ordinarily described as conditional on its references. If an imported computational claim is being treated as an assumption, identify that claim specifically.

The paper would benefit from separating the main proof into independently stated lemmas:

- global cycles and their deck characters;
- specialization;
- simultaneous Frobenius selection;
- the labeled finite-field permutation and exact return;
- uniform torsion and amplification.

This would expose the dependencies and prevent cycle identities from being silently replaced by cohomological identities.

Further corrections:

- Avoid using \(P_0,P_1,P_2\) for several unrelated points.
- Distinguish the congruence depth \(r\) from induction indices.
- Specify geometric versus arithmetic Frobenius conventions.
- Define every parameter open before invoking a finite étale map.
- The exclusion \(t_0\not\equiv4\) in the Chebotarev step is unnecessary for \(E'_{t_0}\), and impossible if the selected algebraic parameter is exactly \(4\). Remove it or justify a different choice of root.
- Replace private repository paths and task identifiers in the computational section with a conventional supplementary-material reference.
- Put full checksums in the supplement rather than a wide table in the main argument.
- State explicitly at the end that elliptic curves with the same \(j\)-invariant are isomorphic over \(\overline{\mathbf Q}\), completing the passage from the chosen Legendre model to the theorem’s arbitrary \(E\).

The disclosure of AI assistance is separate from the mathematical merits. It does not replace precise attribution or verification of imported statements.

## 9. Sources consulted and limits of checking

Beyond the submitted TeX file and its four-file bundle, I consulted the following cached public sources:

1. **Cadoret, _Representations of étale fundamental groups and specialization of algebraic cycles_**, cached text and PDF under `10.1090_conm_767_15406`. I checked the setup, Lie terminology, Fact 2.5.2.1, Theorem 2.6.1.2, and the formulation of Corollary 4.4.2. I inspected the PDF to resolve the geometric-group notation obscured by text extraction.

2. **Shnidman–Sweeting, _Griffiths non-vanishing in families of triple products of curves_**, cached text `arXiv_2612.00332.txt`. I checked Proposition 3.2, Lemma 5.1, the adjacent representation-theoretic discussion, and the canonical divisor used for \(e_0\).

3. **Shnidman–Sweeting, _Nonvanishing of modified diagonal classes via semistable reduction_**, cached text `arXiv_2612.00336.txt`. I checked Section 13, including Theorem 13.2 and its amplification argument. I did not find the manuscript’s admissible-Frobenius permutation statement there.

4. **Schoen, _The Chow group modulo \(\ell\) for the triple product of a general elliptic curve_**, cached text `10.4310_AJM.2000.v4.n4.a15.txt`. I checked the cycle construction, Proposition 3.1, and its explanation of the finite-field nonvanishing input.

5. **Buhler–Schoen–Top, _Cycles, \(L\)-functions and triple products of elliptic curves_**, cached PDF `10.1515_CRLL.1997.492.93.pdf`. I inspected Lemma 2.2, Lemma 2.6, Proposition 3.1 and the beginning of its proof, Table 9.2 including its \(a=47\) row, and the nearby discussion. The available text files were not adequate for these checks, so I inspected rendered pages.

6. **Zhang, _Gross–Schoen cycles and dualising sheaves_**, cached text `arXiv_0812.0371.txt`. I checked Theorem 1.5.5 and the displayed formula in its proof relating the pushed modified diagonal to the Beauville components.

I did not independently rederive the numerical calculation underlying the \(a=47\) entry, verify the manuscript’s exact seed-cycle transport, or check the original proofs of Serre’s open image theorem, Sah’s lemma, Chebotarev, Heilbronn’s theorem, or Beauville’s decomposition. The underlying specialization theorems cited by Cadoret were not independently reviewed. No web search or broader literature survey was performed, so the novelty assessment is limited to the sources above.

## 10. Editorial assessment

The manuscript has a potentially important theorem and a coherent strategy. The cover-character argument and the coprime-extension Chebotarev construction are persuasive. The uniform torsion argument also survives after a straightforward correction to the field bookkeeping.

Acceptance requires more than polishing. The author should supply the precise cycle construction and seed comparison, prove the labeled finite-field permutation, justify the Griffiths-group sign relation, and correct the specialization and weight statements. The computational supplement should distinguish graph evidence from eigenline verification.

If those points are resolved, the theorem merits serious consideration. In its present form, the manuscript leaves load-bearing arguments unstated and includes several false intermediate formulations, so I recommend major revision and a fresh correctness review of the revised proof.
