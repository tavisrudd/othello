## Summary

**Recommendation — stop before Stage 3.** The recorded computations are sound for the complexes actually implemented. The diagnosis identifies a genuine problem, but the proposed replacement has a second class already at \(q=2\).

1. I reproduced all four binary computations, including the projected-rank certificate. The ternary certificate is mathematically sound, conditional on the recorded execution.
2. The binary success of the original intrinsic complex has an explicit explanation. The form carry itself does not vanish.
3. The proposed pair complex needs a sign correction. With that correction, my independent binary calculation gives **dimension 2**, and there is an explicit extra class.
4. The uniform group-cohomology conjecture is false for the full adjoint module \(\mathfrak{sp}_6\) at \(q=2\). Two independent extension classes can be distinguished on a single transvection subgroup.
5. Stage 1 is a useful preliminary geometry check. Its small-characteristic cohomology component remains incomplete.

The two counterexamples concern different objects. Identifying a relationship between them would be interesting, but I have not established one.

## Correctness findings

### 1. Blocking — the proposed pair complex has an extra binary class

**Location** — `2026-12-12-c1447-stage2-report.md:31–40`.

Use the proposed conditions on orthogonal pairs, with the consistent signs specified below. Write
\[
V=X\oplus Y,\qquad
x=(a,b),\quad y=(c,d),\qquad
Q(x)=a\cdot b.
\]
Over \(\mathbf F_2\), define
\[
R(x,y)=Q(x)Q(y)+a\cdot d,\qquad x\perp y.
\]

Then \((0,R)\) satisfies all three proposed checks.

- \(R(x,x)=0\), and \(R(x,y)+R(y,x)=\omega(x,y)=0\) on its domain.
- On every totally isotropic subspace, \(Q\) is linear. Consequently \(R\) restricts to a bilinear form there.
- For fixed \(t\), the function \(R(-,t)\) is additive along every TI line in \(t^\perp\).
- The exterior checks hold because the word is zero.

**This class is not a coboundary.** The recorded binary embedding calculation gives \(\dim\ker\delta=41\). This kernel consists of the 35-dimensional projective linear heights together with the six heights
\[
u_v(x)=Q(x)v\bmod x.
\]
The latter lie in the kernel because \(Q\) is linear on TI lines. Their independence modulo projective linear heights follows, for example, by restricting to the two coordinate Lagrangians and then testing mixed vectors.

Thus a boundary with zero word has form component
\[
A(x,y)+Q(x)\ell(y)+\ell(x)Q(y)
\]
on orthogonal pairs, with \(A\) bilinear and \(\ell\) linear. Equality with \(R\) would imply that \(Q'(x)Q'(y)\) agrees there with a bilinear function, where \(Q'=Q+\ell\). Choose \(x\) with \(Q'(x)=1\). Then \(Q'\) would be linear on \(x^\perp\), impossible because its polarization is the nonzero restriction of \(\omega\).

The Witt class is independent of this class because its word survives in the embedding quotient.

I also checked this by independent in-memory binary elimination, without altering the repository.

| Quantity | Dimension |
|---|---:|
| Alternating functions on orthogonal pairs | 945 |
| Rank of compatibility equations after eliminating \(d\) | 649 |
| Compatible pairs | 296 |
| Coboundaries | 294 |
| Coboundaries with Witt class adjoined | 295 |
| Coboundaries with Witt and \(R\) adjoined | 296 |
| **Quotient** | **2** |

For reproducibility, the elimination uses one variable per unordered orthogonal pair of distinct nonzero binary vectors. For each TI line \(\{x,y,x+y\}\), form
\[
D_L(t)=B(x,t)+B(y,t)+B(x+y,t).
\]
Require \(D_L\) to be linear on \(L^\perp\), testing every pair of distinct nonzero vectors there. This recovers a unique \(d_L\in V/L\) by symplectic duality. Boundary generators are the 378 elementary point-height changes. Global alternating bilinear changes already occur among these generators.

This is an independent review calculation, **not a committed certificate**. The explicit class supplies the more important mathematical obstruction.

**Failure scenario:** the proposed validation finds the Witt class, passes the binary test for its existence and nontriviality, and proceeds to a rigidity proof despite a second surviving class.

### 2. Blocking — the uniform adjoint \(H^2\) conjecture has a small-field counterexample

**Location** — `index.org:28–30,43–49`.

For the natural meaning of adjoint coefficients arising from the symplectic Witt extension,
\[
\boxed{\dim_{\mathbf F_2}H^2(\mathrm{Sp}_6(2),\mathfrak{sp}_6)\ge 2.}
\]

Here is a direct argument.

Let \(G=\mathrm{Sp}_6(2)\). The identification \(W(E_7)/\{\pm I\}\cong G\) sends reflections to transvections. Since the reflection representation has odd dimension seven, the determinant-one subgroup gives an embedding \(G\hookrightarrow\mathrm{SO}(7)\). See [Dalla Piazza and van Geemen, pp. 36–37](https://intlpress.com/site/pub/files/_fulltext/journals/atmp/2009/0013/0006/ATMP-2009-0013-0006-a004.pdf#page=36) and [From qubits to \(E_7\), §§4.5–4.6](https://arxiv.org/pdf/1003.4255#page=10).

Pull back the spin double cover and push its central kernel into the scalar submodule \(\mathbf F_2 I_6\subset\mathfrak{sp}_6\). A transvection corresponds to a negative reflection, acting by \(-1\) on a six-dimensional space. Its spin lift squares to \(-1\), by the Clifford product of six orthonormal vectors.

Now restrict this extension and the Witt extension to the same involution
\[
t=\operatorname{diag}\left(
\begin{pmatrix}1&1\\0&1\end{pmatrix},I_4\right)
\]
in a symplectic decomposition. Their representatives in
\[
H^2(\langle t\rangle,M)=M^t/(1+t)M,\qquad M=\mathfrak{sp}_6,
\]
are respectively \(I_6\) and \(E_{12}\). The latter follows by squaring the standard integral lift modulo four.

For every \(Z\in M\), the norm \(tZt^{-1}+Z\) has zero lower \(4\times4\) block. Its upper \(2\times2\) block is
\[
\begin{pmatrix}c&c\\0&c\end{pmatrix},
\]
because the corresponding block of \(Z\) lies in \(\mathfrak{sp}_2\). Hence \(I_6\) and \(E_{12}\) are independent modulo norms.

This is a derived lower bound. I have not verified the exact dimension or the corresponding answer for \(\operatorname{Lie}(\mathrm{PSp}_6)\).

**Failure scenario:** even a successful geometric collapse cannot imply the stated uniform group-cohomology conclusion for these coefficients.

### 3. Blocking — the proposed signs do not respect the imported conventions

**Location** — report lines 26–27, 36–40; `C1444/code/collapse_allq.py:312–342`.

The imported convention is
\[
\delta h=\lambda h(z)-h(x)-ch(y),\qquad
\kappa=\frac{\hat x+[c]\hat y-[\lambda]\hat z}{p}\pmod L.
\]
Put \(B(x,t)=p^{-1}\hat\omega(\hat x,\hat t)\) on orthogonal pairs. Then
\[
\delta_0 B(-,t)=-\omega(\kappa,t).
\]

With \(\Phi_h(x,y)=\omega(h(x),y)+\omega(x,h(y))\), the compatible boundary is
\[
(\delta h,-\Phi_h+A),
\]
where \(A\) is alternating bilinear.

A concrete ternary failure uses
\[
x=e_1+e_2,\quad y=e_2+e_3,\quad t=f_1-f_2+f_3.
\]
All required pairings vanish modulo three. The coordinate carry is \(e_2\), so \(\omega(\kappa,t)=-1\), whereas \(\delta_0 B(-,t)=1\).

**Failure scenario:** the genuine arithmetic pair fails the proposed positive-sign integrability test at \(q=3\). Binary calculations cannot expose this error.

### 4. Important — the original intrinsic condition is stronger than total isotropy

**Location** — `polar_h1.py:151–153`; `sp6_intrinsic.py:1–9`; report lines 23–27.

The code faithfully imposes \(d_L\in L^\perp/L\). The asserted geometric equivalence in the comments is false. It suppresses the form carry and is not preserved under general changes of point lifts.

In particular, `results/polar_h1_q2.jsonl:2` already distinguishes `kappa_in_E_int=false` from `arith_class_in_E_int=true`.

**Failure scenario:** interpreting intrinsic representatives as a canonical model of actual symplectic thickenings gives the wrong answer even for the preferred binary Witt representative.

### 5. Important — the computations themselves pass review

**Location** — `polar_h1.py:51–201`; `sp6_intrinsic.py:41–255`; `results/*`.

I found no rank or indexing error in the implemented complexes.

- Point, line and plane selection agrees with the specified symplectic and quadratic forms.
- The scalar coboundary matrix includes the normalization factor \(\lambda\) with the correct signs.
- The annihilator and local nullspace construction agrees with C1444.
- The first script computes \(C\cap E_{\rm int}\) by the rank of the outside constraints on \(C\).
- The second computes the same intersection by nullspace, separating out a possible arithmetic representative correctly.
- The \(L^\perp/L\) basis extraction and conversion back to quotient coordinates are sound.

I reran the binary rows with Python FLINT 0.9.0 and NumPy 2.5.4 using an existing environment and disabled bytecode generation.

| Row | Reproduced result |
|---|---:|
| PG(4,2) embedding | 1 |
| W(5,2) embedding | 15 |
| Q⁺(5,2) embedding | 16 |
| W(5,2) intrinsic, direct | 1 |
| W(5,2) intrinsic, projected | \(615=615\) |

For the ternary row,
\[
14560=\operatorname{rank}(RH)\le\operatorname{rank}(H)\le14560
\]
is a valid exact certificate. Randomness affects whether the projection succeeds. Once the lower bound reaches the upper bound, there is no residual probability of rank error from the projection. The arithmetic ranges in the NumPy operations are safe for these parameters.

**Unverified:** I did not rerun the large ternary calculation. The JSON records the outcome, rather than a separately checkable matrix witness.

**Failure scenario:** a future change to the matrix generator could make an unchanged JSON result misleading unless source revisions and replay inputs are pinned.

### 6. Minor — certificate and report wording

**Location** — `sp6_intrinsic.py:7–9,225–255`; report lines 17, 21.

- Equality of the projected and upper ranks certifies dimension one only when the arithmetic column exists and contributes an independent dimension. The ternary row demonstrates the other case.
- `checks_annihilate_C_int_and_arith=true` is vacuous concerning the absent arithmetic class at \(q=3\).
- The Q⁺ comparison needs to specify the change of geometry. The Klein correspondence identifies its points with PG(3) lines. The embedding complex retains different coefficient spaces and constraints from the PG(3) point-line complex.
- The replay template should eventually be replaced by exact invocations, pinned inputs and hashes.

## Assessment of the diagnosis

The main diagnosis is correct.

For a lifted point represented by \(\hat z+p\widetilde{g(z)}\), expansion modulo \(p^2\) gives
\[
p^{-1}\hat\omega(\hat z,\hat z')
+\omega(z,g(z'))+\omega(g(z),z')=0
\]
for orthogonal residue vectors. Both mixed terms have the displayed positive signs. There is no surviving quadratic height term.

The natural line word therefore takes values in \(V/L\). For a fixed lifted TI line, the form condition couples the word to the form carry. It does not in general require the word to take values in \(L^\perp/L\).

The ternary result proves that the imposed constraints exclude the arithmetic class and kill the entire checked space. It does not by itself prove that the omitted carry is the only geometric issue.

### The binary degeneration can be explained explicitly

The raw carry is nonzero. For example,
\[
B(e_1+e_2,f_1+f_2)=1
\]
over \(\mathbf F_2\), using the standard \(0/1\) lifts.

Nevertheless, a special binary gauge puts the arithmetic word in \(E_{\rm int}\). Define
\[
h(a,b)=(a\odot b,a\odot b),
\]
where \(\odot\) is coordinatewise multiplication. For \(x=(a,b)\), \(y=(c,d)\),
\[
\kappa(x,y)=(a\odot c,b\odot d),\qquad
\delta h(x,y)=(D,D),\quad D=a\odot d+b\odot c.
\]

Then
\[
\omega(\kappa+\delta h,x)
=\sum_iD_i(a_ib_i+a_i+b_i)=\sum_iD_i=0.
\]
The middle equality uses the binary identity \(uv+u+v=1\) whenever \((u,v)\ne(0,0)\). The last equality is total isotropy. The same argument applies to \(y\).

This explains the binary success exactly, including why the original representative fails while its coset passes.

## Assessment of the proposed complex

I recommend the following as a **precise candidate complex for testing**. Its binary counterexample has to be addressed before interpreting it as a complete geometric classification.

### Definition

Let \(B\) be a separately degree-one homogeneous function defined on orthogonal vector pairs, satisfying
\[
B(x,x)=0,\qquad B(x,y)=-B(y,x).
\]

Take
\[
d\in\bigoplus_{L\ {\rm TI}}Q(L;V/L).
\]

Require the following.

1. **Compatibility.** For every TI line \(L\) and every \(t\in L^\perp\),
   \[
   \delta_0(B(-,t)|_L)=-\omega(d_L,t).
   \]

2. **Lifted isotropy.** For a homogeneous representative \(g_L\) of \(d_L\),
   \[
   B|_{L\times L}+\Phi_{g_L}
   \]
   is alternating bilinear. Equivalently, one can choose the linear part of \(g_L\) to make this expression zero.

3. **Exterior checks.** Retain the C1444 checks on TI planes, initially as an independent implementation check.

Quotient by
\[
(\delta h,-\Phi_h+A),\qquad A\in\Lambda^2V^*.
\]

Several simplifications follow.

- The compatibility domain is **TI lines \(L\subset t^\perp\)**. Outside that domain, \(\omega(d_L,t)\) depends on the representative modulo \(L\).
- Defining \(B\) on all pairs without additional equations introduces unconstrained off-incidence data.
- Alternation is essential in characteristic two. Antisymmetry alone does not force zero diagonal.
- The alternating bilinear gauge is already realized by global linear heights. For nondegenerate \(\omega\), every alternating bilinear form can be written as \(\Phi_A\) for a suitable endomorphism \(A\), including in characteristic two.
- Compatibility implies the lifted-isotropy condition by testing \(t\in L\) and using antisymmetry.
- For a TI plane \(P\), every \(a\in\operatorname{ann}(P)\) is \(\omega(-,t)\) for some \(t\in P^\perp\). Compatibility supplies its scalar exterior primitive. Thus the exterior checks are redundant once compatibility is imposed on the stated domain.

The latter two implications are useful implementation controls and reduce the size of the next computation substantially.

### Constructing the Witt test

Use C1444's existing `w2_add`, `w2_mul`, `w2_neg` and `kappa`.

1. Construct the standard alternating matrix over \(W_2(\mathbf F_q)\).
2. For every orthogonal pair, evaluate the lifted pairing with genuine Witt addition and subtraction.
3. Assert that its residue digit is zero and retain its second Teichmüller digit as \(B(x,y)\).
4. Use the existing restricted \(\kappa\) as \(d\).
5. Verify compatibility, isotropy, exterior checks and the boundary identities independently.
6. Test nontriviality by adjoining the arithmetic column to the boundary matrix.

There is also a theoretical nontriviality test. Restrict to a coordinate Lagrangian of dimension three and project onto it along a complementary Lagrangian. The Witt word becomes the PG(2) carry, which C1444's elementary Lemma P proves is not a coboundary.

If actual group lifts are desired, entrywise Teichmüller lifting of a symplectic matrix generally fails to preserve the symplectic form. Correct the lift by solving the linearized alternating-form equation before constructing its factor set.

### Orthogonal analogue

This requires separate development. For a quadratic form \(Q\), retain the quadratic carry
\[
Q_1(x)=p^{-1}\widehat Q(\hat x)
\]
on singular vectors, together with the condition
\[
Q_1(x)+b_Q(x,g(x))=0.
\]

The pairwise polar condition must agree with this quadratic condition under addition of lifted vectors. In characteristic two the polar form loses square terms, and quadratic deformations with the same polarization can differ. Odd-dimensional quadratic spaces also have a radical in their polar form.

I have **not verified** a complete orthogonal complex. The symplectic construction should not be transferred mechanically.

## Plan risks

### 1. The geometric and representation-theoretic conjectures need separate formulations

The C1444 bridge uses two exact sequences and specific cohomological vanishings. Section 6.7 initially gives injections. Section 6.11 obtains an isomorphism using additional vanishing arguments and excludes \(q=2,3,4,8\).

A polar analogue needs to identify its actual kernel module and prove the corresponding vanishings. Even the binary embedding calculation gives a 41-dimensional height kernel, against 21 dimensions for \(\mathfrak{sp}_6\).

The coefficient choice is particularly consequential in bad characteristic. The full Lie algebra, its scalar quotient, the adjoint-group Lie algebra and the simple highest-root module can differ.

### 2. The UGA result does not support uniformity at small primes

[UGA VIGRE, Theorem 1.2.5 and Tables 1–2](https://arxiv.org/pdf/1110.0228) concern simple highest-weight modules with explicit hypotheses. In type \(C_n\), the highest-root case requires \(p>3\) and \(q>5\).

The observation about dimensions at most one applies to the computations covered there. It does not establish a uniform bound for full adjoint modules. The scalar extension above illustrates precisely why the distinction matters.

### 3. Lemma P is useful, but its portability has an additional gate

The C1444 elementary proof uses an invariant plane word, a lifted translation group, control of its kernel and centres, and the scalar \(p\)-power invariant.

The polar argument first needs a replacement for the perspectivity step that establishes the required invariance. In a maximal TI plane of \(W(5,q)\), there is no external point orthogonal to the entire plane. The projective-space perspectivity construction therefore cannot simply be repeated inside TI subspaces.

Moreover, the extra binary class has zero word. A proof detecting only projected plane words cannot detect it.

### 4. Stage 1 is partially adequate

The geometry discussion is a reasonable preliminary screen. [Keppens's survey](https://arxiv.org/pdf/2003.02881#page=24) supports the limited-attention statement and the reference to James.

One correction is needed. The \(\widetilde A_2\) construction concerns Hjelmslev **planes**. The \(\widetilde C_2\) construction concerns Hjelmslev **quadrangles**. Report line 9 conflates them.

The card also explicitly asks for small-characteristic adjoint \(H^2\) literature. That component is absent from the C1447 report. C1444's bounded type-A check does not cover it.

I did not perform an exhaustive literature or priority audit, or verify James at full-text depth.

## Recommended next actions in order

1. **Record and independently reproduce the two counterexamples.** In particular, certify the binary pair-complex ranks \(945,649,294,296\), and write out the transvection restriction argument for full adjoint \(H^2\).

2. **Clarify the intended category of thickening.** Determine whether \((0,R)\) represents an admissible non-arithmetic geometry, an equivalence omitted from the gauge, or a failure of an additional genuine incidence or building axiom. Do not add an equation solely because it eliminates this class.

3. **Implement the sign-corrected symplectic complex.** Use the explicit binary gauge and the ternary sign witness as regression tests. Include both the Witt and extra binary classes as positive controls.

4. **Compute the corrected ternary quotient.** Eliminate \(d\) using symplectic duality where advantageous. Keep the exterior checks as independent validation.

5. **Reformulate the group-cohomology objective by isogeny type and coefficient module.** Establish the actual kernel and the necessary parabolic cohomology before claiming a bridge.

6. **Finish the targeted literature check**, especially defining-characteristic symplectic cohomology and higher-rank polar geometry over local rings.

7. **Reassess Stage 3 only after those results.** The remaining high-value question is whether the binary extra class survives the intended geometric axioms.

**Overall verdict:** the first computational experiment is credible and informative. The proposed replacement already exhibits a concrete obstruction to one-dimensional rigidity, and the unrestricted adjoint-cohomology headline needs revision. The card's mathematical stop condition is reached for the proposed pair complex and for the full-adjoint interpretation. Whether it is reached for the intended category of buildings remains unverified.