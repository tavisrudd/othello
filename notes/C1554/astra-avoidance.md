# Anonymous referee report

**Manuscript:** *Supercuspidal avoidance and the two uses of one inert place*
**Material reviewed:** `combined-place.org`, lines 1–162, with the pairing convention in `source-repairs.org` and the supplied paper `sources/2509.18615.pdf`.

## 1. Inferred reader, question, result, mechanism and boundaries

**Reader.** The intended reader is a specialist in local Galois representations, the local Langlands correspondence, and the construction of auxiliary automorphic representations for arithmetic applications. Familiarity with induction from Weil subgroups, local reciprocity and polarized representations is essential.

**Question.** Can one construct a single supercuspidal local representation that simultaneously provides residual absolute irreducibility, conjugate-orthogonal sign, and sufficiently flexible residual Frobenius eigenvalues? The supplied paper separates these requirements between two places and explicitly reports difficulty constructing a supercuspidal representation with the avoidance property.

**Proposed result.** For an unramified quadratic extension \(K_1/K\), residue cardinality \(Q\) of \(K\), odd residue characteristic \(p\), even positive rank \(n\), and \(\ell\nmid np\), the manuscript imposes
\[
                         2n\mid Q^2-1.
\]
It constructs a finite-image irreducible conjugate-orthogonal Weil representation of dimension \(n\), absolutely irreducible after reduction, with an arithmetic Frobenius lift \(F\) of \(K\) for which the residual eigenvalues at \(F^2\) are distinct and both the eigenvalues and their ordered pairwise ratios avoid arbitrary prescribed finite sets.

**Mechanism.** The construction uses two different lifts of the nonidentity automorphism of \(K_1/K\). One supplies the polarization. The other permits variation of the Frobenius square through principal units. A fixed-point-free affine involution on the inducing cosets prevents forced trivial eigenvalues. Finite character duality then supplies simultaneous avoidance.

**Boundaries.** The main assertion is local. The two arithmetic supplements are applications requiring additional data. The manuscript does not establish the global replacement of two auxiliary places by one in a previously proved global theorem. I have assessed the local inputs and their stated uses only. I have undertaken no priority investigation.

## 2. Summary and contribution

**My principal mathematical finding is that the proposed Weil-representation theorem is correct.** I found no counterexample to it and no missing inference that defeats its stated hypotheses.

The most dangerous potential error is genuinely dangerous. An inducing character inverted by a lift \(s\) necessarily has value \(1\) on \(s^2\) when its order is odd. Consequently, a construction that uses this same lift indiscriminately for the polarization and for avoidance can fail even for the forbidden set \(\{1\}\). The supplied paper contains precisely this difficulty in its proof of Lemma A.1.3.

The manuscript avoids the difficulty. I checked that the two lifts can coexist, that the prescribed Frobenius square is attainable, that the relevant unit ratios have infinite order, and that the pairing has the required positive sign.

There is, however, a substantial distinction between a Weil-group pairing and the symmetry condition on a smooth representation of \(\mathrm{GL}_n(K_1)\) literally printed in Definition A.1.2. The manuscript passes over that distinction in one sentence. I give a repair below.

I also obtain several independent improvements.

* The restriction \(\ell\nmid n\) is unnecessary for the proposed Weil construction.
* The construction can prescribe the eigenvalues in inverse pairs, subject to a natural restriction on their orders.
* One can make the local representation independent of \(\ell\), of the coefficient embedding, and of the forbidden set of bounded cardinality, allowing the Frobenius lift to vary.
* There is a sharp form of the divisibility condition for the **strong** avoidance problem, including ranks divisible by \(p\).
* The weaker supercuspidal avoidance question raised immediately after Definition A.1.2 admits a more general affirmative answer. Arbitrary ratio avoidance presents a genuine additional obstruction.

These improvements are my deductions, not results I attribute to the submitted proof.

## 3. Significance and scope

The relevant passages of the supplied paper are the introduction on p. 7, Lemma A.1.1 on pp. 49–51, Definition A.1.2 and Lemma A.1.3 on pp. 51–53, and the proof of Theorem 5.1.8 on pp. 41–43.

The paper explicitly says, immediately before Lemma A.1.3, that it does not know how to construct supercuspidal \(B\)-avoiding good representations. Its solution there is an isobaric sum of rank-two supercuspidals. Lemma A.1.1 supplies a separate residually absolutely irreducible supercuspidal representation.

The manuscript makes a real contribution to that precise local problem.

| Requirement | Supplied paper | Manuscript under its size hypothesis |
|---|---|---|
| Positive conjugate-dual Weil sign | (A.1), (A.2) | Yes |
| Single supercuspidal constituent | Lemma A.1.1 | Yes |
| Residual absolute irreducibility | Lemma A.1.1 | Yes |
| Avoidance of arbitrary finite \(B\) | Lemma A.1.3 | Yes |
| Exclusion of \(Q^2\) from entries and ordered ratios | Lemma A.1.3 | Yes |
| Distinct residual eigenvalues | Not required in A.1.3 | Yes |
| Arbitrary additional finite ratio exclusions | Not required in A.1.3 | Yes |

The hypothesis \(2n\mid Q^2-1\) is stronger than the hypothesis \(n\mid Q^2-1\) of Lemma A.1.1 and absent from Lemma A.1.3. This matters in general rank. In rank six it is unusually harmless. Every \(Q\) prime to \(6\) satisfies \(24\mid Q^2-1\), hence \(12\mid Q^2-1\).

I would regard the result as potentially suitable for a short specialist note. Its significance depends on stating accurately which local problem has been solved and on resisting the temptation to identify it with an entire global argument.

## 4. Correctness of the proposed local theorem

### 4.1. The field extension and the affine involution

**References:** `combined-place.org`, lines 5–37.

Put \(n=2r\). The divisibility assumption implies \(p\nmid n\) and \(\mu_n\subset K_1\). If \(\varpi_K\) is a uniformizer, the polynomial \(X^n-\varpi_K\) is Eisenstein over \(K_1\). Consequently
\[
 M=K_1(u),\qquad u^n=\varpi_K
\]
is totally tamely ramified cyclic of degree \(n\) over \(K_1\).

The nonidentity automorphism of \(K_1/K\) extends to an involution \(c\) fixing \(u\). For \(\tau(u)=\zeta u\), the action on the Teichmüller root \(\zeta\) gives
\[
                         c\tau c=\tau^Q.
\]
Thus \(M/K\) is Galois with the asserted presentation.

Write
\[
 g_-=\gcd(n,Q-1),\qquad g_+=\gcd(n,Q+1).
\]
For \(s=\tau^a c\), the two required conditions are exactly
\[
 s^2=1\iff n\mid a(Q+1),
 \qquad
 j=a+Qj\pmod n\ \text{is insoluble}\iff g_-\nmid a.
\]

Take \(a=n/g_+\). For every odd prime dividing \(n\), its entire required valuation occurs in one of \(Q-1,Q+1\). For the prime \(2\), write \(b=v_2(n)\), \(b_\pm=v_2(Q\pm1)\). Both \(b_\pm\) are positive and \(b_-+b_+\ge b+1\). Therefore
\[
             \min(b,b_-)+\min(b,b_+)>b.
\]
It follows that \(g_-g_+>n\). In particular \(g_->a\), which proves the asserted nondivisibility.

The affine permutation
\[
                       J(j)=a+Qj\pmod n
\]
is indeed an involution, since \(a(1+Q)=0\) and \(Q^2=1\) modulo \(n\). It has no fixed points.

I find no defect here, including at the \(2\)-primary boundary.

### 4.2. The attainable Frobenius squares

**References:** `combined-place.org`, lines 39–53. The reciprocity convention is given in `sources/2509.18615.txt`, lines 564–570 and 4937–4939.

This is the first part I attempted to disprove.

Under the convention of the paper, a uniformizer corresponds to **geometric** Frobenius. An arithmetic Frobenius of \(M\) therefore has reciprocity preimage of valuation \(-1\). It is important that the manuscript prescribes only the principal-unit component of that preimage.

Write
\[
 M^\times=u^{\mathbf Z}\times \mu_{Q^2-1}\times U,
 \qquad U=1+\mathfrak m_M.
\]
The projection onto \(U\) is equivariant under the whole Galois group. Indeed \(c(u)=u\), while \(\tau(u)/u\) belongs to the killed Teichmüller factor.

An arithmetic Frobenius of \(K\) restricts to a member of the coset \(\langle\tau\rangle c\). Inertia surjects onto \(\langle\tau\rangle\), so one may choose \(F_0\) restricting exactly to \(c\). Its square belongs to \(W_M\).

Let \(v\) be the principal-unit component of the reciprocity preimage of \(F_0^2\). Since \(F_0\) commutes with its square, equivariance gives \(c(v)=v\).

For \(t\in I_M\) with principal-unit component \(w\), one has
\[
 (tF_0)^2=t(F_0tF_0^{-1})F_0^2,
\]
and hence the new principal-unit component is
\[
                              w c(w)v.
\]
This is the correct formula with the indicated order of multiplication. The chosen normalization of reciprocity does not introduce an additional inverse.

The compact abelian pro-\(p\) group \(U\) admits unique square roots because \(p\) is odd. Given \(x\in U^c\), take \(w^2=x/v\). Uniqueness implies \(c(w)=w\), and local reciprocity realizes that \(w\) by an inertia element. Thus every asserted \(x\) is attainable.

Finally, sufficiently deep principal units are torsion free. With \(v_M(u)=1\), it suffices to take
\[
                      d>\frac{e(M/\mathbf Q_p)}{p-1},
                      \qquad d\equiv1\pmod n.
\]
There are arbitrarily large such \(d\).

This proves the claim about the lift, including its independence of \(B\). A supposed obstruction from the valuation of an arithmetic Frobenius disappears upon taking the equivariant principal-unit projection.

### 4.3. The separating unit

**References:** `combined-place.org`, lines 55–68.

Fix a continuous finite-order character \(\psi\) of \(U\), and use the equivariant projection to extend
\[
                         \xi(y)=\psi(y/s(y)).
\]
The identity \(\xi^s=\xi^{-1}\) follows immediately from \(s^2=1\) on \(M\).

For \(x=1+u^d\), one has
\[
 \tau^j(x)=1+\zeta^{jd}u^d=1+\zeta^j u^d,
\]
and
\[
 s\tau^j(x)=1+\zeta^{ad+Qjd}u^d
           =1+\zeta^{a+Qj}u^d.
\]
These give exactly the displayed \(z_j\) of the manuscript.

The following checks matter.

**Nontriviality.** The equality \(z_j=1\) would give \(j=J(j)\), which has been excluded.

**Distinctness.** Consider
\[
 R_j(X)=\frac{1+\zeta^jX}{1+\zeta^{J(j)}X}.
\]
There is no cancellation. Distinct \(j\) give distinct zeros, so these rational functions are distinct. For \(i\ne j\), cross-multiplication gives a nonzero polynomial of the form
\[
                             X(A+BX)
\]
with \(A,B\in K_1\). Since \(d\equiv1\pmod n\), the element \(u^d\) generates \(M/K_1\). In particular it does not belong to \(K_1\), even in rank two. It cannot be a nonzero zero of this polynomial.

This last point is essential. A plain degree-two argument without first removing the factor \(X\) would leave rank two untreated. The manuscript correctly removes it.

**Infinite order.** Every \(z_j\) and every \(z_i/z_j\) belongs to the chosen torsion-free deep unit group. The preceding arguments show that none equals \(1\).

There are unavoidable dependencies among these units. For example,
\[
                             z_{J(j)}=z_j^{-1}.
\]
They are harmless for the proposed counting argument.

### 4.4. Simultaneous avoidance

**References:** `combined-place.org`, lines 70–83.

Let \(U^m=1+\mathfrak m_M^m\) and \(A_m=U/U^m\). For each of the finitely many test units \(z\), the orders \(o_m(z)\) are nondecreasing powers of \(p\).

If these orders were bounded, some \(p^k\) would annihilate the image of \(z\) in every \(A_m\). Separatedness would imply \(z^{p^k}=1\), a contradiction.

For a finite abelian group \(A\), restriction of characters to \(\langle z\rangle\) surjects onto its character group. Consequently evaluation at \(z\) is uniform on the \(o_m(z)\)-th roots of unity. Reduction at \(\ell\ne p\) is injective on these roots.

Given finite forbidden sets for entries and ratios, take their union with \(\{1,\overline{Q^2}\}\). Call the resulting set \(D\). The exceptional proportion is bounded by
\[
                       \sum_{z\in S}\frac{|D|}{o_m(z)}.
\]
The right side tends to zero. This proves simultaneous avoidance.

I specifically checked whether the argument had smuggled in independence of the character evaluations. It has not. A union bound suffices, including when the evaluations satisfy the inverse relations above.

The proof establishes the quantifier order
\[
                 \exists F\ \forall D\text{ finite}\ \exists \xi_D.
\]
This is stronger than the basic existence assertion about the lift. It does not give a single fixed representation avoiding every finite set.

### 4.5. Induction, finiteness and residual irreducibility

**References:** `combined-place.org`, lines 85–94.

Set \(H=W_{K_1}\), \(D_M=W_M\), and
\[
                         \rho=\operatorname{Ind}_{D_M}^{H}\xi.
\]
Since \(D_M\) is normal in \(H\), restriction to \(D_M\) is a direct sum of the \(n\) conjugate characters. With the right-translation convention, \(F^2\) acts diagonally with the values computed in §4.3, up to an immaterial reindexing.

The image is a finite group of monomial matrices. More explicitly, the kernel contains the intersection of the finitely many conjugates of \(\ker\xi\). The standard coset lattice is integral.

After reduction, \(F^2\) has \(n\) distinct eigenvalues. Any invariant subspace is a sum of its eigenlines, as follows by polynomial spectral projectors. The ambient Weil group acts transitively on these lines. Thus the only invariant subspaces over the algebraic closure of the residue field are zero and the entire representation.

This argument proves absolute irreducibility both before and after reduction.

It also proves more than the manuscript states. **No use of \(\ell\nmid n\) occurs here.** The spectral projectors exist because the eigenvalues are distinct. Semisimplicity of the group algebra of the permutation quotient is unnecessary. The residual assertion remains valid for every \(\ell\ne p\).

One should retain the paper's restrictions when invoking its particular lemmas, while distinguishing them from the hypotheses actually needed for this construction.

### 4.6. The sign calculation

**References:** `combined-place.org`, lines 89–94, `source-repairs.org`, lines 28–38, and (A.1), (A.2) on pp. 50–51 of the supplied PDF.

Let \(S\in W_K\) lift \(s\). Then \(S^2\in D_M\). Since \(S\) commutes with its square,
\[
                \xi(S^2)=\xi^S(S^2)=\xi(S^2)^{-1}.
\]
The image of \(\xi\) is a finite \(p\)-group with \(p\) odd. Hence \(\xi(S^2)=1\).

Use functions satisfying \(f(hx)=\xi(h)f(x)\) for \(h\in D_M\), with right translation. Define
\[
 B(f,g)=\sum_{D_M\backslash H} f(x)g(SxS^{-1}).
\]
Changing \(x\) to \(hx\) multiplies a summand by
\[
                        \xi(h)\xi(ShS^{-1})=1.
\]
Conjugation by \(S\) induces a permutation of the coset set. The pairing matrix is monomial with nonzero entries, so the pairing is perfect.

For \(y\in H\), right translation and a change of representatives give
\[
 B(\rho(y)f,\rho(SyS^{-1})g)=B(f,g).
\]
For the transpose identity, substitution gives
\[
\begin{aligned}
 B(g,f)
 &=\sum_x f(x)g(S^{-1}xS)\\
 &=\xi(S^2)^{-1}\sum_x f(x)g(SxS^{-1}S^2)\\
 &=B(f,\rho(S^2)g).
\end{aligned}
\]
The middle equality uses \(S^{-1}xS=S^{-2}(SxS^{-1})S^2\).

This is the positive sign in the supplied convention. In particular, there is no missing factor \((-1)^{n-1}\) in this calculation.

The two-dimensional calculation generalizes exactly as claimed.

### 4.7. The strongest attempted objection

The most plausible objection to the entire construction is the following.

> A conjugate-orthogonal induction from an odd-order character has trivial value at the square of the conjugating lift. Why does this not force \(1\) into the forbidden spectrum?

It does force \(1\) for the corresponding coordinate at \(S^2\). The objection fails against the manuscript because \(F\) and \(S\) have different restrictions to \(M\). Their restrictions are respectively \(c\) and \(\tau^a c\). The anti-invariance relation constrains the coordinates at \(F^2\) in pairs, without forcing an individual coordinate to be self-inverse.

The explicit identity \(z_{J(j)}=z_j^{-1}\), together with the fixed-point-free property of \(J\), is the complete answer.

There is also no sign inconsistency from choosing these lifts separately. If \(F=hS\) with \(h\in H\), the form
\[
                          B_F(v,w)=B(v,\rho(h^{-1})w)
\]
satisfies the two polarization identities with \(F\) in place of \(S\). The sign is unchanged.

I therefore reject this objection to the proposed theorem. It remains a valid objection to a calculation in the supplied paper, discussed next.

## 5. Dependencies and comparison with the primary source

### 5.1. The defective Frobenius calculation in Lemma A.1.3

**References:** supplied PDF, pp. 52–53, `sources/2509.18615.txt`, lines 5145–5162 and 5197–5261. Compare `source-repairs.org`, lines 5–9.

**Classification: invalid inference in the primary source.**

The paper takes \(\phi=\tau c\) with \(\xi_i^\phi=\xi_i^{-1}\), fixes \(F_0\) over \(\phi\), and varies \(F=tF_0\) with \(t\in I_E\).

Every such \(F\) still lies over \(\phi\). In particular,
\[
\begin{aligned}
 \xi_i(F^2)
 &=\xi_i(t)\xi_i(F_0tF_0^{-1})\xi_i(F_0^2)\\
 &=\xi_i(F_0^2)=1.
\end{aligned}
\]
The last equality follows from the very same odd-order inversion calculation used above.

Thus the proposed variation cannot produce the asserted range of roots of unity. The problem survives inspection of the PDF and does not arise from a mangled text extraction. The distinction between the automorphisms of \(E/K\) and of \(K_1/K\) is decisive.

This disproves the indicated calculation. It does not disprove Lemma A.1.3.

Indeed, there is a particularly short repair of that lemma for its original isobaric conclusion. Apply the manuscript's rank-two construction, which is available for every odd \(Q\). Choose its character so that the eigenvalue \(\lambda\) has arbitrarily large \(p\)-power order. Take the direct sum of the inductions of \(\xi^i\), \(1\le i\le r\). The spectrum is
\[
                         \{\lambda^{\pm i}:1\le i\le r\}.
\]
All nonzero exponent differences appearing in the ratio tests lie in a fixed finite interval. Their corresponding orders tend to infinity with \(\operatorname{ord}(\lambda)\). This gives all the finite exclusions for sufficiently large order, including when some \(i\) is divisible by \(p\). It also gives distinct inducing orbits.

The manuscript does not depend on the defective variation.

### 5.2. The field choice in Lemma A.1.1

**References:** supplied PDF, p. 50, `sources/2509.18615.txt`, lines 4928–4943.

**Classification: counterexample to an intermediate construction in the primary source.**

The paper chooses a normal-basis residue element \(\gamma\), forms
\[
                     E=K_1((\gamma\varpi_K)^{1/n}),
\]
and proceeds to choose an automorphism of \(E/K\) above the residue involution with a specified action on a uniformizer.

The normal-basis condition does not suffice to guarantee even the Galois stability of this radical extension.

For example, take \(K=\mathbf Q_5\), \(n=6\), and let \(\bar\gamma\) generate \(\mathbf F_{25}^{\times}\). Then \(\bar\gamma,\bar\gamma^5\) are linearly independent over \(\mathbf F_5\), since their quotient has order \(6\). All the stated tame divisibility requirements hold.

But
\[
                      \bar\gamma^{5-1}=\bar\gamma^4
\]
is not a sixth power in the cyclic group of order \(24\). If the residue involution extended to the proposed radical field, the quotient of the image of its radical by the original radical would give a sixth root of \(\gamma^4\) in \(E\). Reduction would give the impossible residue-field root.

The manuscript's choice \(u^n=\varpi_K\) avoids this issue.

There is a second, smaller problem on p. 51, text lines 5039–5041. An induction need not factor through the quotient by the inducing character's kernel, which need not be normal in the ambient Weil group. Taking the intersection of the conjugate kernels repairs that assertion.

Neither defect undermines the independently checked induction in `combined-place.org`.

### 5.3. The category of the sign in Definition A.1.2

**References:** `combined-place.org`, lines 17–19 and 89–94, `source-repairs.org`, lines 36–38, supplied PDF, pp. 49–51, particularly Definition A.1.2.

**Classification: missing justification, with a repair.**

This is the most important presentational and logical weakness in the principal claim.

The manuscript constructs a pairing on a representation of \(W_{K_1}\). Definition A.1.2 literally asks for an isomorphism on each smooth supercuspidal representation
\[
             f:(\Pi^s)^\vee\longrightarrow\Pi,
             \qquad (f^\vee)^s=f.
\]
These are different categories. In the smooth \(\mathrm{GL}_n\) category the automorphism acts through the field involution of order two. In the Weil category the square of a lift contributes the operator \(\rho(S^2)\).

A blanket assertion that local Langlands preserves these two symmetry signs would need justification and in that generality would be false. Already in dimension one the unramified quadratic character of \(K_1^\times\) admits a symmetric conjugate pairing as a smooth character, while its Weil character takes value \(-1\) on the square of an arithmetic Frobenius of \(K\).

There is a clean way to repair the manuscript's implication. Use ordinary local Langlands compatibility with contragredients and field automorphisms. It gives
\[
                           \Pi^c\simeq\Pi^\vee.
\]
The resulting nondegenerate conjugate-invariant bilinear form on the smooth representation is unique up to scalar. Its transpose is either itself or its negative.

For an irreducible generic representation of \(\mathrm{GL}_n(K_1)\), the local newvector theorem gives a one-dimensional fixed space for the standard subgroup \(K_1(\mathfrak p^a)\) at the conductor exponent. This subgroup is stable under \(c\). Averaging over it shows that the restriction of the bilinear form to the fixed line is nondegenerate. A nondegenerate alternating bilinear form on a line is impossible. Hence the form is symmetric, giving the isomorphism required in the literal smooth formulation.

Supercuspidal representations of \(\mathrm{GL}_n\) are generic, so this applies here.

The newvector theorem and these standard functorial properties of local Langlands are external inputs. Their primary proofs are absent from the packet. I have supplied the deduction from those inputs, without representing them as independently source-verified.

The manuscript's explicitly conditional Weil-sign conclusion survives. For publication, I would require the authors either to include this argument with the appropriate references or to state separately the parameter assertion and the precise smooth-representation corollary.

### 5.4. The actual use in Theorem 5.1.8

**References:** supplied PDF, pp. 41–43, text lines 4144–4217 and 4353–4373.

There are three distinct local uses.

1. At the avoiding place one needs the specified even spectrum and a compatible odd spectrum on the chosen arithmetic lift.
2. At the other place the residual irreducibility of the rank-\(2r\) block supplies the local input to (L3).
3. The avoiding spectrum is used for (L4-2) and the odd part of (L6).

The manuscript's parameter supplies all three relevant spectral and irreducibility properties at a place satisfying its hypotheses, provided the original even spectrum has the required shape.

Two normalization issues require explicit attention.

First, the PDF on p. 41 requires
\[
                         2r\ell\mid \|\mathfrak q\|^2-1.
\]
The exponent \(2\) is displaced in the extracted text. The printed requirement concerns the square. The manuscript's line 142, referring to divisibility of \(12\), fails to address the exact condition. For \(13\) and \(\ell=29\), the pertinent calculation is
\[
               6\cdot29=174,\qquad 13^2-1=168,
               \qquad 174\nmid168.
\]
The large-place variant with \(Q\equiv13\pmod{29}\) also fails the divisibility by \(29\). This is compatible with the manuscript's express restriction to a direct argument.

Second, Definition A.1.2 uses an arithmetic Frobenius of the base field followed by squaring. The wording on p. 41 places the lift in \(W_{F_{\mathfrak p}}\), despite the inert CM completion having residue size \(\|\mathfrak p\|^2\) under the paper's convention. The two statements should be reconciled explicitly. A Frobenius of the CM completion squared again tests a fourth power relative to the base field.

The correct local normalization for the proposed use is \(F\in W_K\) arithmetic and \(F^2\in W_{K_1}\) arithmetic. The proposition in lines 5–19 uses this normalization consistently.

The proof on p. 42 also invokes local Gan–Gross–Prasad, local theta correspondence, and external compact-induction results. The constructed parameter is bounded, and its direct sum with the trivial line is a multiplicity-free conjugate-orthogonal parameter of the required odd rank. This verifies relevant input data. The cited results themselves are outside the packet. In particular I cannot certify from the supplied material that every size restriction elsewhere in that application can be removed.

## 6. Stronger results and the genuine obstruction

This section records independent mathematical deductions. They help delimit the actual contribution.

### 6.1. Prescribing inverse pairs

Under the manuscript's hypotheses, the counting proof can be replaced by a construction offering more control.

Choose
\[
                         b=\sum_{i=0}^{n-1}u^i.
\]
Then \(c(b)=b\), and the \(n\) elements \(\tau^j b\) are linearly independent over \(K_1\). In the power basis their coefficient matrix is the Fourier matrix \((\zeta^{ij})\), which is invertible.

Take \(\lambda\in K^\times\) sufficiently small and set
\[
                         x=\exp(\lambda b).
\]
It is a deep \(c\)-fixed principal unit attainable by the Frobenius adjustment already proved. The corresponding test units satisfy
\[
                 \log z_j=\lambda(\tau^j b-\tau^{J(j)} b).
\]
Choose one \(j\) from each of the \(r\) two-element orbits of \(J\). The resulting \(r\) logarithms are linearly independent over \(K_1\), hence over \(\mathbf Q_p\).

The closed subgroup generated by those \(z_j\) is therefore free of rank \(r\) over \(\mathbf Z_p\). Assign arbitrary \(p\)-power roots of unity to its generators. This defines a continuous finite-order character of that subgroup. Its kernel contains the intersection with a sufficiently deep unit group. Finite abelian character extension then extends the assignment to a finite continuous character of \(U\).

Thus the spectrum at the fixed \(F^2\) can be prescribed as
\[
                      \lambda_1,\lambda_1^{-1},\ldots,
                      \lambda_r,\lambda_r^{-1}
\]
for arbitrary \(p\)-power roots \(\lambda_i\). Choosing them with distinct entries and suitable quotients gives the desired representation.

This is an alternative proof with a stronger conclusion. The manuscript's original elementary counting argument is shorter and entirely adequate for its stated result.

### 6.2. A fixed representation for bounded forbidden sets

**Relevant source:** Lemma 3.8.2, p. 27, text lines 2654–2681.

The quantifier here is easily missed. Lemma 3.8.2 asks for a fixed local representation which has the indicated avoidance property with respect to **any** coefficient isomorphism at any rational prime distinct from the underlying residue characteristic.

The proposition as stated permits the representation to depend on \(\ell\), its embedding and \(B\). Consequently that application does not follow just by quoting the proposition once.

Nevertheless the stronger conclusion follows from the proof.

Fix a bound \(L\) for the cardinality of all forbidden values after adjoining the necessary additional exclusions. Put \(N=|S|L+1\). Choose \(\psi\) once so that
\[
                         \operatorname{ord}\psi(z)>N
                         \quad\text{for every }z\in S.
\]
The same counting argument achieves this by excluding the finitely many \(p\)-power roots of bounded order.

Now vary the Frobenius square's principal-unit component through
\[
                               x,x^2,\ldots,x^N.
\]
Each is attainable. For a fixed \(z\), the corresponding test values \(\psi(z)^k\) are distinct for \(1\le k\le N\), and remain distinct after every reduction of characteristic different from \(p\), under every coefficient isomorphism.

At most \(L\) choices of \(k\) fail a given test. Fewer than \(N\) choices fail some test. At least one works.

This proves the stronger quantifier order
\[
 \exists\Pi\
 \forall\ell\ne p\
 \forall\iota_\ell\
 \forall D,\ |D|\le L\
 \exists F.
\]
The representation \(\Pi\) is fixed as a complex local representation throughout. The allowed lift varies.

This supplies the local uniformity needed by the avoidance clause of Lemma 3.8.2. It makes no assertion about the other hypotheses of that lemma.

### 6.3. A sharp divisibility criterion for the stronger problem

There is a more substantial improvement. Write
\[
                            n=p^a d,\qquad (d,p)=1.
\]
For even \(n\) and odd \(p\), the sharp criterion for the finite-image conjugate-self-dual problem with arbitrary finite entry and ratio exclusions and distinct residual eigenvalues is
\[
                             \boxed{2d\mid Q^2-1.}
\]

Here is my proof, including why simply dropping the extra factor \(2\) in the manuscript would be unsafe.

#### Necessity

Choose a forbidden set containing the reductions of all roots of unity of orders at most \(n\), together with \(1,-1\).

Let \(V\) be a finite-image irreducible parameter satisfying the strong conclusion. Write \(I\) and \(P\) for inertia and wild inertia of \(K_1\).

The action of \(F^2\) permutes the \(I\)-isotypic components. A cycle of length \(k>1\) forces the spectrum on its direct sum to be invariant under multiplication by the \(k\)-th roots of unity. This follows directly from the cyclic block matrix. If a root collapses to \(1\) on reduction, distinctness fails. Otherwise a forbidden ratio occurs.

Thus every inertia isotypic component is fixed. Irreducibility and the cyclic quotient by inertia imply that \(V|_I\) is irreducible. The multiplicity is one because irreducible projective representations of a cyclic quotient have dimension one.

Apply the same argument to the \(P\)-isotypic components. Their number is \(d\). Indeed tame inertia acts transitively, the stabilizer quotient by \(P\) is cyclic, and each irreducible representation of the finite wild \(p\)-group has \(p\)-power dimension. The multiplicities are again one.

Label these \(d\) blocks cyclically so that a tame generator acts by \(j\mapsto j+1\). The pairing for \(F\) pairs the blocks through a permutation \(J\). The tame Frobenius relation gives
\[
                         J(j+1)=J(j)+Q.
\]
The square of this permutation is the action of \(F^2\), which fixes every block. Hence \(J(j)=A+Qj\) is an involution.

A fixed block has odd dimension \(p^a\). On that block \(F^2\) preserves a nondegenerate pairing, so its eigenvalues occur in reciprocal pairs with at least one self-inverse eigenvalue. This gives \(1\) or \(-1\), both forbidden.

Therefore \(J\) must be fixed-point-free. The elementary congruence calculation in §4.1, now with modulus \(d\), implies \(2d\mid Q^2-1\).

#### Sufficiency

Choose the manuscript's radical extension of tame degree \(d\), and take its compositum with a totally ramified cyclic extension of \(K\) of degree \(p^a\). Such extensions exist by local class field theory, using a cyclic quotient of the free pro-\(p\) part of the principal units.

The resulting \(M/K_1\) has Galois group
\[
                       C_d\times C_{p^a}.
\]
The element \(c\) fixes the totally ramified extensions over \(K\), and acts by the \(Q\)-power automorphism on the tame factor. Choose \(s\) by the manuscript's congruence calculation on \(C_d\) and leave the wild factor unchanged. The permutation \(g\mapsto sgc\) on \(\operatorname{Gal}(M/K_1)\) is fixed-point-free.

One must now avoid assuming that the manuscript's uniformizer projection is equivariant for this wild extension. The following method does so.

Choose a normal-basis element \(b\) of \(M/K\), scaled sufficiently deeply. The elements \(g(b+cb)\), for \(g\in\operatorname{Gal}(M/K_1)\), are independent over \(K\) by the normal-basis property.

Start with a Frobenius lift over \(c\) having square class \(y_0\in M^\times\). Adjust this class to
\[
                         y_m=y_0\exp(m(b+cb))
\]
by inertia, exactly as in the norm argument. Each quotient
\[
                         z_g(m)=\frac{g(y_m)}{sg(y_m)}
\]
is a unit. Its logarithm is an affine function of the integer \(m\), with linear term
\[
                         (g-sgc)(b+cb).
\]
For one representative of each paired orbit these linear terms are independent. For all but finitely many \(m\) the logarithms are themselves independent, by taking a nonzero maximal minor as a polynomial in \(m\).

The character extension argument of §6.1 now applies to the unit quotients. Define the inducing character on \(M^\times\) by \(\xi(y)=\psi(y/s(y))\). This formula requires no equivariant uniformizer splitting. All the induction and pairing arguments go through.

This proves sufficiency.

In particular, **rank six is available even in residue characteristic three** by taking a tame degree-two factor and a wild degree-three factor. The manuscript's statement for residue characteristic greater than three is correct, but its scope can be enlarged.

#### A concrete obstruction to a naive extension

Take \(Q=3\), \(n=8\), and \(\ell=5\). Then \(8\mid Q^2-1\), as in Lemma A.1.1, but \(16\nmid Q^2-1\).

Here even the particular ratio exclusion of A.1.3 can obstruct the desired single irreducible parameter. Indeed \(Q^2=-1\) modulo \(5\). Every nontrivial even-length block cycle forces the ratio \(-1\). The inertia orbit lengths in dimension eight are powers of two. Once inertia irreducibility is forced, the eight wild-character blocks form a cyclic tame orbit, and \(F^2\) acts on their indices as a translation because \(Q^2=1\pmod8\). A nontrivial such translation again has even order.

Consequently all eight blocks must be fixed by \(F^2\). The preceding involution argument then forces an entry \(1\) or \(-1\).

Taking \(B=\{1,-1\}\) gives a counterexample to the unrestricted simultaneous **irreducible** version of A.1.3 with this weaker divisibility hypothesis. This is not a counterexample to A.1.3 itself, whose conclusion permits several constituents, or to the submitted theorem.

### 6.4. The weaker supercuspidal avoidance question

The paper's explicit question immediately preceding Lemma A.1.3 concerns \(B\)-avoidance itself. It does not include arbitrary ratio exclusion.

For this weaker problem I obtain a construction for **every even rank over every local field of odd residue characteristic**, without the congruence on \(Q\). The following proof explains why that result does not conflict with §6.3.

Take \(M=K_1(u)\) with \(u^n=\varpi_K\), allowing \(M/K_1\) to be non-Galois, and let \(N/K\) be its Galois closure. Write
\[
 G=\operatorname{Gal}(N/K),\quad
 H=\operatorname{Gal}(N/K_1),\quad
 D=\operatorname{Gal}(N/M).
\]
Choose \(s\) above \(c\) fixing \(u\). It normalizes \(D\) and \(s^2\in D\).

Choose an arithmetic Frobenius \(F\) taking \(u\) to \(\zeta u\) for a primitive \(n\)-th root \(\zeta\). This is possible because \(X^n-\varpi_K\) remains Eisenstein over the maximal unramified extension, so inertia is transitive on its roots.

On \(D\backslash H\), the pairing permutation relative to \(F\) is
\[
                             J(Dx)=DsxF^{-1}.
\]
Identify \(Dx\) with the root \(x^{-1}u\). Then \(J\) acts as \(F\) on the roots. On their exponents it is \(j\mapsto 1+bj\) for a unit \(b\) modulo \(n\). Since \(n\) is even, \(b\) is odd, so this permutation interchanges parity. All its cycles have even length.

Now choose a sufficiently deep normal-basis element \(v\) of \(N/K\) and an inertia element \(t\in I_N\) with reciprocity class \(\exp(v)\). Put \(F_m=t^mF\). For a cycle of \(J^2\) of length \(k\) represented by \(Dx\), the product of the monomial entries around that cycle is
\[
                         \xi(xF_m^{2k}x^{-1}).
\]
The argument of \(\xi\) belongs to \(W_M\). Under local reciprocity write its class as \(y_x(m)\), and set \(z_x(m)=y_x(m)/s(y_x(m))\).

Norm compatibility of local reciprocity and the formula for the power of \(t^mF\) give
\[
 \log z_x(m)=\log z_x(0)+
 m(1-s)\left(\sum_{\delta\in D}\delta\right)
 x\left(\sum_{i=0}^{2k-1}F^i\right)v.
\]
The coefficient of \(m\) is nonzero. Cancellation of the term indexed by \(x\) would require \(DsxF^i=Dx\) for some odd \(i\), which would give an odd power of \(F\) fixing the root \(x^{-1}u\). The parity calculation rules that out. Normal-basis independence proves the claimed nonvanishing.

Choose one \(m\) for which all these finitely many unit logarithms are nonzero.

For irreducibility, evaluate the conjugate inducing characters separately at \(t\). The underlying logarithms are
\[
                (1-s)\left(\sum_{\delta\in D}\delta\right)xv,
                  \qquad Dx\in D\backslash H.
\]
Their pairwise differences are nonzero by the same normal-basis argument, since their positive supports in \(H\) are the distinct \(D\)-cosets.

Finite character counting now simultaneously separates the lines at \(t\) and ensures that each cycle product avoids
\[
                             \{b^k:b\in B\}
\]
for its respective length \(k\). The eigenvalues on that cycle are roots of the polynomial \(T^k-\xi(xF_m^{2k}x^{-1})\), so they avoid \(B\). Separation at \(t\) gives residual absolute irreducibility. The coset pairing remains applicable because \(s\) normalizes \(W_M\).

The distinction is that \(F_m^2\) may now permute the lines in nontrivial cycles. The roots of each cycle polynomial then impose internal root-of-unity ratios. Those ratios explain both the greater scope of the entry-only result and its inability to settle the stronger problem indiscriminately.

This argument is longer than the submitted proof. I would present it as a separate result if the aim is to answer the full entry-avoidance question of the paper.

## 7. Optional arithmetic examples

I distinguish the following computations from the proof of the local theorem. They are not needed for its validity.

### 7.1. The specialization at \(13\)

**References:** `combined-place.org`, lines 96–147.

#### Splitting and elliptic input

For the indicated real quadratic field and imaginary quadratic extension,
\[
                    4^2=3\pmod{13},\qquad -11=2\pmod{13}.
\]
The nonzero squares modulo \(13\) are \(1,3,4,9,10,12\). Hence the real field splits and the imaginary quadratic factor is inert at either real place.

For the indicated biquadratic CM field the reflex fields lie in the field itself, so its reflexive closure is the same field. The real reflexive closure is the real quadratic subfield. Consequently these are indeed very good inert places in the sense of Definition 3.3.3, p. 16, assuming the intended fields are \(\mathbf Q(\sqrt3)\) and \(\mathbf Q(\sqrt3,\sqrt{-11})\).

The given residual roots satisfy
\[
                 5+20=25=-4\pmod{29},\qquad
                 5\cdot20=100=13\pmod{29}.
\]
Hasse's bound \(2\sqrt{13}<8\) leaves \(-4\) as the unique possible integral trace. It is nonzero modulo \(13\), giving ordinary good reduction on the stated elliptic input.

The elliptic curve equation and the cited §6b are absent from the packet. I have verified the implications of the supplied roots. I have not independently established that those are the roots of the named curve.

#### The normalized even spectrum

The manuscript should include this calculation. Ordinary reduction alone would not imply the full required residual spectrum.

With arithmetic Tate-module roots \(a,b\), \(ab=Q\), the normalized even representation
\[
                 \operatorname{Sym}^5 H^1_{\mathrm{ét}}(3)
\]
at the square of an arithmetic Frobenius has eigenvalues
\[
                         Q(a/b)^{\pm1,\pm3,\pm5}.
\]
Indeed the \(H^1\) roots are the inverses of the Tate-module roots and the twist contributes \(Q^6\) at the square.

For the present roots take \(b/a=4\pmod{29}\). Direct calculation gives
\[
\begin{array}{c|rrrrrr}
 e&1&-1&3&-3&5&-5\\ \hline
 4^e&4&22&6&5&9&13\\
 13\cdot4^e&23&25&20&7&1&24
\end{array}
\]
Thus \(13^{-1}=9\), \(13^2=24\), and the Satake ratios contain exactly the required pair \(13^{\pm1}\). The normalized even spectrum contains \(1\) exactly once and excludes \(-13=16\).

This checks the even spectral condition intended at p. 41 of Theorem 5.1.8.

The twist is important. Proposition 2.1.1 on p. 10 uses the factor \(|\det|^{(1-N)/2}\). At a quadratic inert completion, with the stated Artin convention, the subsequent Tate twist by \(r\) contributes a net factor \(Q\) for \(N=2r\) and a net factor \(1\) for \(N=2r+1\). The two spectra should not be compared with the same unadjusted scalar.

#### First-unit character and wild test

Here \(13\equiv1\pmod6\), so \(s=\tau^3c\) is an admissible involution. The character implicit in lines 108–114 should be written explicitly as
\[
 \xi(1+ux)=\omega^{\operatorname{Tr}_{\mathbf F_{169}/\mathbf F_{13}}(\bar x)},
\]
where \(\omega\) is a primitive thirteenth root, with \(\xi\) trivial on \(u\), Teichmüller units and \(U^2\).

It is a character by multiplication modulo \(u^2\). The map \(s\) sends the first-unit coefficient to \(-x^{13}\), so the trace changes sign. The extension also respects inversion under \(s\), since \(s(u)=-u\) and the character kills \(-1\).

At the adjusted Frobenius square the first-unit coefficient can be \(1\), by the preceding norm argument. Since \(\mu_6\subset\mathbf F_{13}\), the exponents are \(2\zeta^j\). Choosing \(\zeta=4\) gives
\[
                           2,8,6,11,5,7.
\]
These are six distinct nonzero elements of \(\mathbf F_{13}\).

Every eigenvalue and every quotient of two distinct eigenvalues therefore has order \(13\) after reduction modulo \(29\). Since \(13\nmid28\), none belongs to \(\mathbf F_{29}\). This simultaneously verifies the forbidden entries determined by the even spectrum and the exclusion of \(13^2=24\).

The rank-seven odd spectrum, with the additional trivial line, has \(1\) exactly once and excludes \(-13\). The tensor product of the even and odd normalized spectra has \(1\) exactly once. Indeed the only possible contribution from the odd spectrum is its trivial line. This verifies the relevant residual multiplicities.

Wild inertia maps onto the first-unit quotient through reciprocity. An element with coefficient \(1\) therefore gives the same six distinct nontrivial eigenvalues, together with the trivial line in odd rank, and cyclotomic residue \(1\). For conjugately transported local identifications this calculation applies to both indicated odd types.

One must distinguish that test from simultaneous regularity of the even and odd representations on wild inertia. An unramified even representation is trivial there. If the latter simultaneous regularity were intended, it would be false.

#### The order-seven twist

The appropriate residue quotient is
\[
                      \mathbf F_{169}^{\times}/\mathbf F_{13}^{\times},
\]
of order \(14\). The full residue multiplicative group has order \(168\).

Take an order-seven character \(\chi\) of the quotient, inflated to \(K_1^\times\) and killed on the uniformizer. Conjugation acts by the thirteenth power, which is inversion on its order-seven image.

Because \(F\) commutes with \(F^2\),
\[
                         \chi(F^2)^2=1.
\]
Odd order gives \(\chi(F^2)=1\). The same argument at the pairing lift preserves the positive sign. Tame twisting leaves wild inertia unchanged.

Before twisting, the monomial image has order dividing \(6\cdot13^6\). A pro-seven subgroup of inertia acts trivially on that image and can be chosen to map onto the order-seven character. A suitable element acts on the twisted block by a primitive seventh-root scalar.

The six wild characters form a full orbit. In particular, a \(13\)-group cannot act nontrivially by permutations of six objects, and a nontrivial translation by an order-thirteen character cannot preserve a set of six characters. These are valid local consequences of \(13>6\).

The additional referenced character-kernel argument in `packet-check.org` is unavailable. Its conclusion should not be inferred from the numerical inequality alone.

#### Joint image and conductor

The even elliptic representation, the indicated quadratic data and the \(\ell\)-adic cyclotomic character are unramified at \(13\). Adjusting the Frobenius by local inertia therefore preserves their specified values. The same adjusted lift provides the computed odd spectrum.

For a finite joint image, taking the prime-to-\(29\) part preserves all semisimple residual projections of order prime to \(29\). One chooses a power congruent to \(1\) modulo the prime-to-\(29\) part of the order and \(0\) modulo its \(29\)-part. This verifies the elementary group-theoretic step. The meaning and additional requirements of the referenced affine choice are outside the packet.

The inducing character has conductor exponent two. Tame induction of degree six gives the usual conductor exponent
\[
                              2+(6-1)=7
\]
for the six-dimensional parameter. The tame twist leaves this unchanged. This verifies the absence of an increase **in the local conductor exponent relative to the same first-unit construction**. The comparison with actual previously chosen global levels cannot be verified from the supplied files.

#### Large-place variant

An actual Frobenius at \(13\) in a compositum unramified there gives compatible restrictions on all its subfields, including \(\mathbf Q(\mu_{42})\). The stated congruences would be
\[
                       Q\equiv13\pmod{42},\qquad
                       Q\equiv13\pmod{29}.
\]
They give \(Q\equiv1\pmod6\), \(Q\equiv-1\pmod7\), and the same residual even spectrum. For large prime \(Q\), the order-\(Q\) roots also avoid \(\mathbf F_{29}\).

The local congruences work. Existence in a specified larger global compositum requires the original fields and their ramification data. I have not checked that global assertion.

### 7.2. The other residue class in rank six

**References:** `combined-place.org`, lines 148–161.

Assume the stated prime \(q\) and the stated elliptic residual Frobenius exist. The determinant of \(\operatorname{diag}(2,1)\) forces
\[
                             q\equiv2\pmod{89}.
\]
The trace is \(3\pmod{89}\). For large \(q\), the Hasse bound and the nonzero trace together imply ordinary reduction.

The two congruences \(q\equiv-1\pmod{168}\) and \(q\equiv2\pmod{89}\) are compatible by the Chinese remainder theorem. This alone does not establish compatibility with the elliptic division field. The cited disjointness argument is unavailable.

For completeness, the normalized even calculation gives
\[
\begin{array}{c|rrrrrr}
 e&1&-1&3&-3&5&-5\\ \hline
 2^e\bmod89&2&45&8&78&32&64\\
 2\cdot2^e\bmod89&4&1&16&67&64&39
\end{array}
\]
Here \(2\) has order \(11\) modulo \(89\). The required pair \(2^{\pm1}\) occurs once, the normalized spectrum has \(1\) exactly once, and it excludes \(-2=87\). The value \(q^2\) is \(4\), different from \(1\).

Since \(q\equiv-1\pmod6\), a primitive sixth root in \(\mathbf F_{q^2}\) satisfies \(\zeta^q=\zeta^{-1}\). Hence
\[
       \operatorname{Tr}_{\mathbf F_{q^2}/\mathbf F_q}(\zeta^j)
           =\zeta^j+\zeta^{-j}
           =2,1,-1,-2,-1,1
\]
in cyclic order.

All these exponents are nonzero. Their order-\(q\) roots avoid \(\mathbf F_{89}\) for sufficiently large \(q\). The unequal values give ratios of order \(q\), and repeated values give ratio \(1\). Neither equals \(4\).

The repetitions therefore satisfy precisely the ratio condition of Lemma A.1.3. They do **not** give the stronger distinctness conclusion of lines 14–16 on this particular lift. The manuscript appropriately calls for a separate test.

That test can be supplied directly, without using the missing `field.org`. Put
\[
                      \theta=\zeta-\zeta^{-1},
                      \qquad x=1+2\theta.
\]
Then \(\theta^q=-\theta\), \(\theta^2=-3\), and the six traces of \(\zeta^jx\) are
\[
                             2,-5,-7,-2,5,7.
\]
For \(q>14\) they are nonzero and pairwise distinct. A wild inertia element realizing this first-unit coefficient supplies the required regular rank-six block, also regular after adjoining the trivial line. Its cyclotomic residue is one.

Finally \(7\mid q+1\), so the same order-seven residue twist exists and fixes \(F^2\) by the odd-order inversion argument.

**Verdict on this supplement.** The conditional local computations pass. Neither the required elliptic Frobenius class nor the cited disjointness argument has been independently established.

## 8. Exposition and organization

The central proof is unusually economical and its division into the two-lift argument and the separating-unit argument is effective. The cross-product observation in lines 63–68 is particularly useful.

The manuscript is considerably less satisfactory as a standalone journal submission.

The main theorem is followed immediately by project-specific arithmetic instructions, several of which refer to unavailable working notes. Terms such as “the odd reduction”, “the affine choice”, “the moving primes”, “four valuation constants” and “that card's evidence” have no mathematical definition in the submitted document.

The paper also compresses three distinct transitions into references to familiar conventions.

* From a finite-order character of principal units to a continuous character of a Weil group.
* From an explicit induced Weil representation to a supercuspidal representation.
* From the positive Weil pairing to the symmetry condition on the smooth representation.

The first two are standard once their normalizations are specified. The third deserves the explicit treatment in §5.3.

I recommend organizing the work into a theorem on local parameters, a corollary on local Langlands and avoidance, a proposition giving the uniform bounded-set version, and optional examples with their imported hypotheses stated in full.

## 9. Major comments

### Major comment 1. State and justify the two sign assertions separately

**Location:** `combined-place.org`, lines 17–19, 89–94, and `source-repairs.org`, lines 36–38.

**Issue:** The smooth isomorphism of Definition A.1.2 does not follow by merely identifying two different notions of symmetry.

**Effect:** The Weil theorem is unaffected. The literal smooth corollary has a missing justification.

**Required repair:** Supply the appropriate local Langlands equivariance statement and the invariant-newvector argument of §5.3, or another precise theorem proving the required smooth statement.

### Major comment 2. Distinguish the quantifiers of the paper's applications

**Location:** `combined-place.org`, lines 11–19 and 70–83. Compare Lemma 3.8.2 and Theorem 5.1.8.

**Issue:** Constructing a representation after choosing \(\ell\) and \(B\) does not immediately produce one representation that works for all coefficient embeddings and residue characteristics.

**Effect:** The principal theorem and the fixed-\(\ell\) application survive. An unqualified application to Lemma 3.8.2 would contain a quantifier gap.

**Required repair:** Include the bounded-cardinality strengthening of §6.2.

### Major comment 3. Correct the exact comparison with the auxiliary-prime hypotheses

**Location:** `combined-place.org`, lines 139–146. Compare the actual PDF on p. 41.

**Issue:** The supplied paper uses \(2r\ell\mid\|\mathfrak q\|^2-1\). The manuscript discusses \(6\cdot29\nmid12\). Its general assertion about the role of the prime-size restrictions also extends beyond what the local calculation alone verifies.

**Effect:** No failure of the proposed local parameters. A direct invocation of the paper's original auxiliary-prime construction at \(13\) would be invalid.

**Required repair:** Give the calculation \(174\nmid168\), identify separately the \(p>\max(\ell,2r+1)\) restriction, and limit the asserted replacement to the explicitly checked local inputs. State any additional local packet or compact-induction results needed at the smaller prime.

### Major comment 4. Make the arithmetic supplements independently readable

**Location:** `combined-place.org`, lines 98–137 and 150–161.

**Issue:** Several inputs are delegated to absent files. The ordinary elliptic trace, normalized even spectrum, character-kernel implication and joint local test are not logically interchangeable.

**Effect:** The local theorem is unaffected. The examples are conditional illustrations in the supplied packet.

**Required repair:** State the elliptic and field hypotheses explicitly, give the normalized spectral computations, define the precise joint test and record its witness. The second example's regular wild witness can be given in one line using the element of §7.2.

## 10. Minor comments

1. **Lines 5–6.** Specify explicitly that \(n\) is positive and \(\ell\) is a rational prime. Fix the coefficient identification when passing from complex representations to residual representations.

2. **Lines 15–17.** Write the ratio condition as \(\bar\alpha_i\bar\alpha_j^{-1}\notin D\) for all \(i\ne j\). This will prevent confusion when the second example has repeated eigenvalues.

3. **Lines 24–27.** State the Eisenstein and Teichmüller arguments in one sentence.

4. **Lines 39–48.** Specify that the principal-unit component is taken after applying the inverse Artin map to the abelianization. State the arithmetic/geometric convention.

5. **Lines 50–53.** Give an explicit sufficient lower bound on \(d\).

6. **Line 57.** Write “continuous finite-order character”. The characters used in the proof factor through finite unit quotients.

7. **Lines 61–68.** Include \(z_{J(j)}=z_j^{-1}\). This identity makes both the constraint on the spectrum and the reason independence is unnecessary transparent.

8. **Lines 85–94.** Include the integral coset lattice and the monomial-image argument. They make the residual assertion and its independence from \(\ell\nmid n\) immediate.

9. **Lines 108–114.** Give the first-unit character explicitly in the manuscript rather than through the missing §6b.

10. **Lines 121–123.** Name the quotient \(\mathbf F_{169}^{\times}/\mathbf F_{13}^{\times}\). Its order is \(14\). The ambient group has order \(168\).

11. **Lines 155–159.** State explicitly which repeated ratios are allowed and why this example realizes the weaker condition on that lift.

12. **Throughout.** Reserve different symbols for automorphisms of \(M/K\), their Weil lifts, the underlying rational prime and the residue cardinality. Confusing precisely these objects causes the failure on p. 53 of the supplied paper.

## 11. Verification record

I independently verified the following.

* The Galois presentation, congruence calculation, and fixed-point-free involution.
* The existence and independent adjustment of the two lifts, including the reciprocity normalization.
* The separating rational functions, degree argument, unit orders, character counts and simultaneous residual avoidance.
* The integral induction, finiteness, absolute irreducibility and positive pairing.
* The defect in the Frobenius variation of the supplied Lemma A.1.3 and the counterexample to the indicated radical-field choice in its Lemma A.1.1.
* The local strengthening arguments in §6.
* The displayed congruences, conditional elliptic spectra, first-unit tests, twist calculations and wild regularity computations in both arithmetic supplements.

I checked the relevant formulas against the supplied PDF where the extracted text obscures bars, exponents, group subscripts or normalizations, particularly on pp. 10, 12–13, 16, 26–27, 41–43 and 49–53.

I did not independently prove or source-check the general local Langlands correspondence, the local newvector theorem, the external local packet and compact-induction results, or other foundational theorems used in their standard forms. The packet does not contain their primary texts.

The paper refers the exact notation \(h_\gamma\) in Lemmas 2.3.3–2.3.4 to an external source. I checked the normalized spectra, their multiplicities and their tensor products under the intended Frobenius-square interpretation. I cannot certify every detail of that external definition from the packet. In particular the printed domain of the polarized map in those lemmas also warrants clarification, since the nonidentity component requires the extension to the real base field's Galois group.

I did not check the missing §6b, `packet-check.org`, `field.org`, the actual elliptic curve point count, the global disjointness constructions, globalization, periods, valuation constants, Selmer arguments or priority. None of those has been silently assumed proved.

## 12. Editorial recommendation

**Revise and resubmit, with a favorable assessment of the central mathematics.**

I would not reject the local theorem on correctness grounds. The two-lift distinction withstands scrutiny, the character-counting argument is sound, and the sign has been checked explicitly. The result addresses a difficulty expressly identified in the supplied primary source.

I would withhold unconditional acceptance of the present document. The smooth-representation corollary requires a category-correct justification, the source comparison needs its exact norm and quantifier conditions, and the arithmetic supplements currently depend too heavily on unavailable material.

The necessary revisions to the principal proof are modest. The additional structural results in §6 are opportunities to strengthen the paper substantially. In particular, separating the unrestricted entry-avoidance problem from the genuinely more restrictive ratio problem would give the work a clearer mathematical purpose and a sharper statement of its contribution.
