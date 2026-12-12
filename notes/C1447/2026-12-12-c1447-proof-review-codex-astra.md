# Referee report — C1447 symplectic rigidity

**Recommendation — accepted after minor repairs.**

The main theorem is correct, conditional on the cited C1444 Theorem C. I found no counterexample to either direct-sum decomposition. There is one important gap in the imported kernel argument, one incorrect ancillary dimension claim, and several local omissions. All admit short repairs, supplied below.

## 1. Summary and significance

The candidate proves that, for \(n\geq3\), the embedded form-carry complex of \(W(2n-1,q)\) satisfies
\[
Z_{\mathrm{emb}}/B\cong
\begin{cases}
k[f_{\mathrm{Sp}}],&p\ne2,\\
k[f_{\mathrm{Sp}}]\oplus k[R],&p=2.
\end{cases}
\]

The central contribution is the passage from polar incidence conditions to the ordinary projective deformation complex. Mixed differences recover linearity on nonsingular lines, with a single quadratic obstruction in characteristic two. The projective classification then supplies the arithmetic class.

This is a convincing uniform explanation of the computed dimensions. The characteristic-two obstruction and its nine-value detector are particularly attractive. The distinction between \(Z_{\mathrm{emb}}\) and \(Z_{\mathrm{TI}}\) is essential throughout.

## 2. Verdict by step

| Item | Verdict | Severity |
|---|---|---|
| Setting and generator membership | Correct after specifying coordinates | Minor |
| Lemma 1 | Correct | — |
| Double-difference identity | Correct | — |
| Lemma 2 and application of Lemma 1 | Correct | — |
| Characteristic-two global constant | Correct | — |
| Step 4, projective completion | Correct | — |
| Step 5, general-rank kernel import | Gap, repaired below | Important |
| Step 5, alternating-form argument | Correct | — |
| Diagonal dimension aside | Error | Minor, ancillary |
| Independence and detector | Correct | — |
| Orthogonal-model identity | Correct for standard choices, generality needs justification | Minor |
| Equivalence with `equations()` | Correct in the implemented domain | — |
| Coboundary dimension corollary | Correct after the kernel repair | — |

## 3. Detailed correctness assessment

### 3.1. Setting and membership — minor clarification

Lines 12–37 should explicitly choose a symplectic basis of \(V\) before introducing the standard lifted form \(\widehat\omega\).

Otherwise, read literally, the definition of \(f_{\mathrm{Sp}}\) can fail. For example, take
\[
\omega=\omega_{\rm std}+e_1^*\wedge e_2^*.
\]
Then \(e_1\) and \(e_2-e_{n+1}\) are \(\omega\)-orthogonal, while their standard pairing is \(-1\). Division by \(p\) is impossible.

This is resolved by fixing symplectic coordinates. Also specify the identification
\[
pW_2(k)\longrightarrow k,\qquad p[a]\longmapsto a.
\]
It is important over extension fields.

With these conventions, all three generator calculations in §1 are correct, including dependent pairs. Multiplicativity of Teichmüller lifting gives the required separate homogeneity.

### 3.2. Lemma 1 — correct

The cross-plane argument is sound. Given two hyperbolic planes \(H_i,H_j\), choose the second pairing to be the negative of the first. Orthogonal additivity gives
\[
D_i(u,v)=-D_j(u',v').
\]

Holding the second pair fixed proves that the first defect depends only on its symplectic pairing. Every pairing value is attainable.

- In odd characteristic, simultaneously negating \(u,v\) preserves their pairing and negates the defect. Hence the defect vanishes.
- In characteristic two, \(\delta_i(s^2a)=s\delta_i(a)\). Perfectness gives \(\delta_i(a)=\sqrt a\,\delta_i(1)\). The cross-plane identity equates these coefficients for every pair of planes.

Subtracting \(C\sqrt{Q_U}\) leaves a function linear on every summand and additive across the orthogonal decomposition.

The argument works at the boundary \(m=2\), including \(q=2\). There is no hidden requirement for a third hyperbolic plane.

### 3.3. Double differences — correct

Write \(\epsilon_{x+y}=1\) and \(\epsilon_x=\epsilon_y=-1\), with the analogous convention for \(u,v\). The left-hand side is
\[
\sum_{a,b}\epsilon_a\epsilon_b f(b,a)
=-\sum_{a,b}\epsilon_a\epsilon_b f(a,b).
\]
This gives precisely the displayed minus sign in (DD).

The condition \(M\subseteq L^\perp\) supplies every required orthogonality relation. If \(L\cap M\ne0\), dependent pairs can occur, but the diagonal convention makes the expansion valid there as well. For nonsingular \(L\), the intersection is automatically zero.

No domain or sign defect.

### 3.4. Lemma 2 — correct

For independent orthogonal \(u,v\in L^\perp\), the line \(M=\langle u,v\rangle\) is TI and
\[
L\subseteq M^\perp.
\]
Consequently the defining embedded condition annihilates the right-hand side of (DD). Dependent pairs follow from homogeneity.

Since \(L\) is nonsingular,
\[
V=L\perp L^\perp,\qquad \dim L^\perp=2n-2\ge4.
\]
Thus Lemma 1 applies exactly as asserted.

The global \(r=\sqrt Q\) restricts to an admissible quadratic refinement on every such complement. Its coefficient is unique because its defect is nonzero on a hyperbolic pair in that complement.

### 3.5. Characteristic-two propagation — correct

Equation (128) follows directly from (DD):
\[
c_{x,y}\sqrt{\omega(u,v)}
=c_{u,v}\sqrt{\omega(x,y)}.
\]
Both factors being divided out are nonzero. A fixed perpendicular nonsingular plane therefore establishes basis independence of the ratio.

The connectivity argument survives the smallest rank. At \(n=3\), the relevant intersection is either a nondegenerate four-space or a three-dimensional hyperplane with one-dimensional radical. In the latter case its alternating form has rank two, so it contains the required nonsingular plane.

There is also a short elementary alternative to invoking generation by transvections. Two nonsingular planes sharing a point have a common perpendicular nonsingular plane, since their sum has dimension at most three and radical dimension at most one. For arbitrary planes, choose nonzero \(x,y\) in them and choose
\[
z\notin x^\perp\cup y^\perp.
\]
The planes \(\langle x,z\rangle,\langle z,y\rangle\) connect them through consecutive point intersections. This works over \(\mathbb F_2\) as well.

The subtraction \(f'=f-\gamma R\) is therefore justified globally.

### 3.6. Step 4 — correct, including C1444 conventions

I checked the normalization against `collapse_allq.py`, particularly lines 194–199, 225–230, 312–356 and 569–628.

The correspondence is exact.

| Object | Required convention |
|---|---|
| Third point | \(x_0+cy_0=\lambda z\) |
| Height coboundary | \(\lambda h(z)-h(x_0)-ch(y_0)\bmod L\) |
| Carry | \(p^{-1}([x_0]+[c][y_0]-[\lambda][z])\bmod L\) |
| Scalar plane check | Coefficients \((\lambda,-1,-c)\) |
| Derived arithmetic word | \(-\kappa\) |

In particular, the implementation uses Teichmüller digits, including inverse Frobenius in the carry calculation. There is no extension-field Frobenius discrepancy.

**Word-space issue.** The candidate's \(q-1\) elements of \(V/L\) really do specify an element of \(Q(L;V/L)\). The homogeneous representative vanishing at \(x_0,y_0\) has value \(\lambda^{-1}d_{L,c}\) at the normalized point \(z\). This is exactly the convention in `phi()`.

**Exterior checks.** For every vector three-space \(P\) and every \(a\in\operatorname{ann}(P)\), nondegeneracy gives \(a=\omega(t,\cdot)\) for some \(t\in P^\perp\). Thus a single scalar primitive
\[
g(w)=f'(t,w)
\]
works simultaneously on every line of \(P\). This remains valid for degenerate \(P\) and \(t\in P\). The diagonal convention supplies any otherwise missing values.

Theorem C applies with \(r=2n\ge6\). Its stated conclusion includes \(\kappa\notin C_r\).

Finally,
\[
d(\Phi_h)=\delta h,\qquad d(f_{\mathrm{Sp}})=-\kappa,
\]
so \(f''=f'-\Phi_h+af_{\mathrm{Sp}}\) has zero word with exactly the displayed signs.

One sentence would improve the exposition. A zero canonical word makes \(w\mapsto f''(t,w)\) agree on each relevant line with the linear interpolant of its two basis values. Thus every choice of basis has zero defect.

**Import qualification.** The elementary C1444 file proves Lemma P. C1444 §6.10, line 451, combines it with Theorems B and H to obtain Theorem C. The candidate should cite that dependency chain accurately.

### 3.7. Step 5 — important gap in (K), with complete repair

The claimed general-rank import is inadequately supported.

C1444's Lemma B, lines 131–139, proves the kernel result in dimension three. Line 271 explicitly identifies \(\mathfrak{pgl}_3\), and the elementary Lemma P file likewise uses dimension three. These citations do not establish the required statement for \(r=2n\).

The following short argument closes the gap.

**Lemma.** For every finite field and \(r\ge3\), a homogeneous projective height \(h\) with \(\delta h=0\) is induced by an endomorphism, unique modulo scalars.

**Proof.** Subtract a linear height making \(h(e_i)=0\) for every coordinate vector. The zero-word condition gives
\[
h(x+y)-h(x)-h(y)\in\langle x,y\rangle
\]
for independent vectors, with arbitrary representatives.

Induction on support size now shows that \(h(x)\) has a representative supported on \(\operatorname{supp}(x)\). Indeed, split off a coordinate vector and apply the displayed relation.

Every coordinate three-space therefore carries an internal height with zero word. The rank-three result of Lemma B makes its restriction a diagonal endomorphism modulo scalars, since its coordinate points have zero height.

Subtract one global diagonal endomorphism matching the heights at \(e_1+e_i\), \(i>1\). This is possible by choosing its diagonal differences relative to the first entry. Every coordinate triple containing index \(1\) now has zero height throughout, because its diagonal endomorphism must be scalar. In particular, all vectors supported on at most two coordinates have zero height.

Induct again on support size. For \(x\) of support size at least three, splitting off \(x_i e_i\) shows
\[
h(x)\in\langle x,e_i\rangle\bmod\langle x\rangle
\]
for every \(i\) in its support. The intersection of these spaces is \(\langle x\rangle\), so \(h(x)=0\) in the point quotient.

Finally, an endomorphism preserving every one-space is scalar. \(\square\)

This proves (K) with exactly the needed conventions. It requires no numerical hypothesis.

**Remainder of Step 5.** Correct. The linear functional on \(t^\perp\) determines \(h_0(t)\) modulo \(t\), and separate homogeneity makes these quotient heights homogeneous. Antisymmetry gives the displayed relation with the correct sign. The diagonal convention forces \(\omega(Ax,x)=0\) for every \(x\).

For the last assertion, choose a bilinear form \(T\) with
\[
T-T^\top=\beta
\]
by taking the strictly upper triangular part of the alternating matrix. Nondegeneracy supplies \(A'\) with \(T(x,y)=\omega(A'x,y)\). Then
\[
\Phi_{A'}(x,y)=T(x,y)-T(y,x)=\beta(x,y).
\]
This works unchanged in characteristic two.

### 3.8. Diagonal aside — incorrect dimension

Lines 189–192 correctly explain why zeroing the diagonal of \(\ell(x)\ell(y)\) destroys membership. For a suitable TI line with \(\ell(x)\ne0\), its defect is nonzero at \(x\) and zero outside \(L\). The latter vectors span \(L^\perp\), making linearity impossible.

However, allowing homogeneous dependent-pair values while retaining the other conditions adds **\(2n+1\) dimensions**, including at \(q=2\).

A concrete missing class is
\[
A_0((a,b),(c,d))=a\cdot d.
\]
In characteristic two, \(A_0+A_0^\top=\omega\), so its restriction to orthogonal pairs is symmetric and has zero defects. Its diagonal is \(Q_0(a,b)=a\cdot b\), independent of the square-linear diagonals because its polarization is nonzero.

There is a short exact count. For a free-diagonal cocycle put \(D(x)=f(x,x)\). When \(x\perp y\), linearity of \(G_{x,y}\) on \(L^\perp\) gives
\[
0=\Delta_{x,y}G_{x,y}
=D(x+y)+D(x)+D(y).
\]
Consequently \(\sqrt D\) satisfies Lemma 1. Hence
\[
D=\ell^2+C Q_0,
\]
and all these diagonals occur by the preceding examples. The kernel of diagonal restriction is the original complex.

This error is confined to the explanatory aside.

### 3.9. Independence and orthogonal model

**Detector and independence — correct.** The two perpendicular hyperbolic pairs give
\[
\mathcal D(R)=1,\qquad
\mathcal D(f_{\mathrm{Sp}})=\mathcal D(\Phi_h)=0.
\]
The remaining independence follows from the nonzero projective cohomology class of \(\kappa\). There is no circularity.

**Orthogonal identity — correct for the displayed standard choices.** The polar-form difference is exactly
\[
2\bigl(b\cdot c+Z_xZ_y\bigr).
\]
The singular lifting equation is solvable because its correction functional is nonzero for \(x\ne0\). The resulting identity on orthogonal pairs is correct.

The statement initially allows arbitrary \(Q,A\), whereas §7 computes with \(Q_0(a,b)=a\cdot b\) and \(A_0(x,y)=a\cdot d\). Supply choice independence as follows.

Write \(r=r_0+\ell\), where \(\ell=\sqrt{Q+Q_0}\) is linear. Then
\[
R+R_0=
r_0\otimes\ell+\ell\otimes r_0+
\bigl(A+A_0+\ell\otimes\ell\bigr).
\]
Choose \(w\) with \(\omega(\cdot,w)=\ell\). The first two terms give \(\Phi_{r_0(\cdot)w}\). The parenthesized form is alternating, hence also belongs to \(B\).

This proves the stated congruence for every allowed choice.

## 4. Computed complex and well-posedness

The `emb` branch of `formcarry_h1.py`, lines 129–226, implements the claimed complex in its declared domain \(n=3\), \(q\) prime.

- Variables encode unordered distinct orthogonal pairs with antisymmetric signs.
- `var(x,x)` contributes zero.
- `line_frame()` obtains a basis of \(L^\perp\) and normalized coordinates.
- Every nonbasis point is checked against linear interpolation, including points on \(L\).
- The coefficient triple for each third point agrees exactly with the proof.

The change-of-basis claim in §0 follows by subtracting the linear interpolant on \(L\) from \(w\mapsto f(t,w)\). The residual function vanishes on the canonical basis, and its remaining values are precisely the normalized defects divided by \(\lambda\). Every other defect is a linear combination of these.

For well-posedness, I recommend defining heights intrinsically as
\[
\mathcal H=
\bigoplus_{X\in\mathrm{PG}(V)}
\operatorname{Hom}_k(X,V/X).
\]
Raw point heights give the same image \(B\), with additional radial kernel. The theorem is an equality of \(k\)-subspaces of the pair-function space. No quotient of that ambient space is required.

The dimension calculation in §9 uses \(\mathcal H\). With the repaired (K), it is correct. Indeed, \(\Phi_h=0\) immediately gives \(\delta h=0\) by the derived-word calculation. The induced alternating form is proportional to \(\omega\), and
\[
\dim\ker\Phi=n(2n+1).
\]
This yields the stated \(294\) and \(1799\).

## 5. Numerical checks

I performed independent read-only calculations in memory, using the specified geometry, word and equation routines with separate finite-field rank and arithmetic checks.

| Check | Result |
|---|---:|
| \(W(5,2)\) pair variables | 945 |
| TI lines | 315 |
| Embedded equation rows | 3,150 |
| \(\dim Z\) | 296 |
| \(\dim B\) | 294 |
| \(\dim(B+kf_{\mathrm{Sp}})\) | 295 |
| \(\dim(B+kf_{\mathrm{Sp}}+kR)\) | 296 |
| Free-diagonal \(\dim Z\) | **303** |
| \(\dim\ker\delta\), \(\mathrm{PG}(5,2)\) | 35 |
| \(\dim\ker\delta\), \(\mathrm{PG}(5,3)\) | 35 |

All binary coboundary generators and both exceptional generators satisfied every embedded equation.

The arithmetic derived-word identity passed the following independent checks.

| Field | Comparisons | Failures |
|---|---:|---:|
| \(\mathbb F_2\) | 9,765, exhaustive | 0 |
| \(\mathbb F_3\) | 880,880, exhaustive | 0 |
| \(\mathbb F_4\) | 1,440, sampled | 0 |
| \(\mathbb F_9\) | 3,840, sampled | 0 |

The extension-field tests used explicit unramified quadratic ring arithmetic. Independent supplementary checks also confirmed the binary connectivity graph on all 336 nonsingular planes, the detector on all 6,720 ordered adjacent plane pairs, and the orthogonal-model identity over \(\mathbb F_2\) and sampled \(\mathbb F_4\) pairs.

The `KCHECK` placeholder in §8 can be replaced once the corresponding evidence is recorded. The general proof should stand independently of that computation.

## 6. Exposition, limitations and recommendation

The organization is effective. The scalar lemma and the mixed-difference argument isolate the genuinely polar contribution before invoking projective rigidity. I would retain that structure.

**Required revisions**

1. Insert the general-rank kernel proof in §6 and correct the attribution of (K).
2. Correct or remove the free-diagonal dimension assertion.
3. Fix symplectic coordinates and specify the Witt-digit convention.
4. Establish independence of the choices \(Q,A\) in the orthogonal-model statement.
5. Make the canonical interpolation argument explicit and correct the elementary Theorem C citation.

**Verification limits.** I verified the exact imported statement of Theorem C and its application here. I did not independently reprove the entirety of C1444's Theorems B and H or its alternative classification argument. I did not recompute the full ternary embedded rank, inspect stored numerical result files, or consult earlier C1447 reviews. The numerical tests above are referee checks, not new repository certificates.

**Overall recommendation — accepted after minor repairs.** The general-rank citation gap is real but closed by the supplied argument. The incorrect diagonal count has no effect on the complex as defined. The main rigidity theorem, its directness, and the identification of the orthogonal class survive adversarial examination.

No files or card state were changed.