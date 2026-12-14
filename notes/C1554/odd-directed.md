## Verdict

**Conditional pass.** Under the supplied (D) inputs, the replacement in `odd-contraction.org` (836d48e19) establishes the bound with \(h_1=0\). I find no remaining odd denominator, including in the passage to a global Galois coordinate. The main argument genuinely dispenses with the old integral comparison of special maximal levels.

There is one input-scope qualification concerning the definite odd intersection, and a further simplification of the fallback argument.

## Directed checks

**1. Exact test and quantifiers — lines 35–49.**
The pure-tensor extraction works. Over the DVR, each simultaneous eigenlattice is saturated, even for infinitely many operator equations, and hence splits as an \(\mathcal O\)-module. Splitting both factors identifies the intersection of the two eigenconditions with their tensor product. Some pure term has period valuation \(a'\le a\).

Crucially, this uses the original exact adjoint characters before enlarging \(\Sigma\) to \(\Sigma(p)\). Thus the moving spherical operators remain available on the definite test. The convention in `06c-odd.tex:18–46` handles non-self-adjoint split operators correctly. The test and its cost are independent of \(m,p\).

**2. Odd incidence and lift — lines 70–116.**
LTXZZ Construction 5.8.3 and Lemma 5.9.2(2–3), pp. 79–85, give precisely the asserted cancellation. Both lower incidence restrictions use the bullet. On the intersection generator the composite is
\[
-u^2 I^\circ+u^2T^{\circ\bullet}T^{\bullet\circ}=0.
\]
The two cross-level operators are transposes under counting by pullback and trace through the common refinement. No Haar-volume ratio enters, despite Remark 5.8.2.

Integral duality on the five-dimensional intersection pairs degrees four and six perfectly by Lemma 5.6.2(2). Thus the bullet class restricts to zero.

For uniqueness, degree five vanishes at the original localization by the retained negative-pair exclusion. Proposition 5.6.4(2) supplies the definite completion with roots \(-p,-p^{-1}\). The rank-seven arithmetic normalization is \(p^{-6}\alpha\) before twist and \(\alpha\) after twist three. Both forbidden roots are in \(\mathbf F_{29}\) and different from \(1\). Freeness upgrades rational vanishing to integral vanishing. Middle duality with inverse cosets gives the adjoint vanishing, without requiring a self-adjoint maximal ideal.

Two minor clarifications would strengthen this passage.

- At line 98 cite vanishing of **intersection** degree seven directly for the primitive kernel of Definition 5.6.3. Lemma 5.6.2(1) supplies it.
- Explicitly include weak transfer and local compatibility for this *definite primitive contributor* among the retained inputs. The indefinite comparison theorem alone would leave this implication open. `06c-incidence.tex:127–132` already invokes the relevant exclusion.

Ordinary Mayer–Vietoris now gives the unique localized integral lift, hence its exact adjoint eigenrelations. Taking limits before invoking integral vanishing is correct.

**3. Frobenius and disappearance of \(h_1\) — lines 124–172.**
The field matters. Here \(F_w\) and the indicated reflex completion are unramified quadratic over \(\mathbf Q_p\). Arithmetic Frobenius uses \(p^2\). Constructions 5.3.6 and 5.4.6 give trivial action on the definite factors after retaining the invariant torsor family. The twisted incidence classes descend, and uniqueness fixes the lift. Arithmetic extension supplies inertia invariance. Total pairing twist six is correct.

The decisive algebraic step survives the denominator objection. Exact equivariance gives \(\ell_K=\ell_Ke_1\). Consequently
\[
e_1B\longrightarrow\mathcal O,\qquad e_1b\longmapsto\ell(b)
\]
is well-defined and integral, regardless of denominators in \(e_1\). The packet average applies to this stable image lattice. `06b-packets.tex:369–381,442–475` establishes complementary spectral containment for **every** Galois element. A Frobenius lift therefore has \(\Phi-1\) invertible on the complement because the prescribed six-block is unramified there. Local invariance forces \(\ell'=\ell'e\), and the image of \(e\) is globally trivial.

This proves global equivariance of the original integral functional. Neither an integral realization of \(e_1\) on \(B\) nor unramifiedness of all \(B\) is needed.

**4. Arithmetic contraction — lines 180–208.**
The order of operations is sound. Use the residual direct summands of the finite Hecke images, with adjoint idempotents for cup-trace. The odd localization can be removed against the *arithmetic* localized lift. The projection formula then gives the even localization of \(m_\eta^*\kappa_\eta\).

On the doubly localized graph, geometric concentration places total degree twelve in filtration one. Since \(\operatorname{cd}_{29}I_w=1\), the filtration-one part of the lift contributes zero. The degree and twist calculation is \((12,6)+(6,3)-(12,6)=(6,3)\). This proves the claimed edge identification.

Definition 3.5.8 requires summing over component-orbit representatives. Evaluation at one torsor index includes **all** components above it. Thus no torsor cardinality or averaging denominator occurs.

**5. Even vertical test — lines 216–260.**
The next closed-support obstruction is \(H^3(X_{0,\dagger})(1)\), zero by Lemma 5.6.2(1). Purity and the principal reduced divisor give exactly \(-\partial_{0!}\partial_0\). The supplied even computation applies to \(g\) separately. Its denominator \(uD\) remains a unit.

The bullet projection formula matches Theorem 5.11.5(3), p. 102, including the exterior \(u\) and interior \(u^2\). The scalar has valuation \(a'\) by the two distinct spherical unit tests. Hence for every abstract even split operator
\[
Td=0\implies v_\varpi(\phi_0(T))\ge L-a'\ge L-a.
\]
No commutation of independent Hecke actions with the graph is required.

**6. Global detection — lines 268–278.**
The tame twist cancels \(p^2\) on the target line, giving the \(S\)-direct summand \(C=U/xU=D(A)^{\Phi=1}\). The simultaneous representative of \(u_0\) gives exponent at least \(L-a-h_0\) for \(u_0d\).

The image construction in `vertical-support.org:310–345` works with the odd factor deleted. The global coefficient map through \(W=\psi(u_0)C\) exists because \(xW=0\), \(\ker\theta\,W=0\), and \(\varpi^LW=0\). Its further image in \(D(A)/xD(A)\) retains \(u_0d\), since reduction is injective on the direct summand \(C\). No flatness of \(U\) is needed. A cyclic coordinate at length \(L\) preserves detection, and reduction costs at most \(L-m\). The integral odd coordinate precedes the local-condition argument.

## Further simplification and limits

Even the fallback at lines 154–164 can drop the old unramifiedness comparison. For \(N=A\otimes(1-e)B'\), inertia cohomology is a Frobenius-stable subquotient of \(N(-1)\), by first taking invariants under the kernel of the pro-29 tame quotient. The spectral exclusion makes \(\Phi-1\) invertible with polynomial inverse on \(N(-1)\), hence on that subquotient, including torsion.

I rely on the supplied paired-model compatibility for (5.21)–(5.23), which the specified LTXZZ pages do not themselves display, and on the stipulated comparison and even-matrix inputs.

**Conclusion.** For every \(m>a+h_0+c\), the resulting singular exponent is at least \(m-a-h_0\), and the pairing exponent at least \(m-a-h_0-c\). The removal of \(h_1\) is substantive. The old odd projector may still have a denominator. The scalar contraction avoids paying it.
