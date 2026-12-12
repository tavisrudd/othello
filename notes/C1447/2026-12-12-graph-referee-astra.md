# Referee report on “Recovering symplectic deformations from two ordinary graphs”

C1447 · 12 December 2026 · Blind mathematical review

**Recommendation — minor revision.** Either graph determines the deformation up to exactly the equivalences in §2. I found no mathematical error. In particular, separation of the two ring models survives in rank two, where the stated classification theorem is unavailable. I read both supplied files in full. **External literature read at full text — 0.** I read the relevant parts of one external paper, [BG] v1. I take the specified algebraic classification and carry nonvanishing as inputs. This report assesses the mathematics and makes no priority judgment.

## Summary and contribution

The note constructs two divisible design graphs from arbitrary homogeneous alternating data on orthogonal pairs. Common-neighbour counts recover the reduction fibres. The decisive step is that the recovered incidence relation then supplies every parallel class of affine hyperplanes inside each fibre, with labels fixed by the residue geometry. This forces even an unmarked graph isomorphism to act by a semisimilitude, one global dilation and a change of heights.

A second use of incidence converts a linearity condition on defects into a cardinality test. Together these arguments let an algebraic classification count ordinary graphs. The applications give explicit representatives for the partition asked for in [BG] v1 and separate the equal- and mixed-characteristic graphs with the same parameters.

## Significance and scope

The isomorphism theorem is the strongest independent contribution. Equality of design parameters leaves open the possibility that arbitrary permutations inside the fibres could destroy the distinction between ring models. The theorem eliminates precisely this ambiguity, even for functions outside the embedded complex. The double-perpendicular test explains which part of the algebra can be recognized before choosing coordinates.

The scope is well judged. Reconstruction and the test hold for $n\ge2$. Exhaustion of the tested family uses $n\ge3$. The four binary types are asserted in that latter range, separately for each graph construction. Recognition presupposes a pair-function presentation. The orthogonal interpretation labels a class of functions and carries no claim about the full point set of a ring quadric. These distinctions matter for a design-theory readership.

## Correctness

### 1. Incidence and the parameter table (lines 10–27)

Changing heights by multiples of the base vectors adds multiples of $\omega(x,y)$, and independent scalings multiply the entire test by their product. Swapping arguments negates it. The diagonal convention gives reflexivity, so complementing the full relation produces a simple graph without a diagonal correction.

For fixed $x$ and $t\perp x$, the functional $\omega(x,-)$ on $V/kt$ is nonzero, including at $t=x$. Each row therefore has $u$ solutions there. For two distinct heights over $x$, consistency cuts the test residues down to $\langle x,a-a'\rangle^\perp$, of dimension $d-2$. For distinct $x,y$ the common residues form $\langle x,y\rangle^\perp$ and a dependence of the two induced functionals would give a dependence of $x,y$ in $V$. There are $q^{d-3}$ simultaneous solutions per common fibre.

Thus the two intersections of rows have sizes $I_1=uN_{d-2}$ and $I_2=q^{d-3}N_{d-2}$. Inclusion-exclusion gives degree $v-uN_{d-1}$ and intersections $v-2uN_{d-1}+I_i$ for $X$. For $Y$ the degree is $(s-u)N_{d-1}$ and the intersections are $(s-2u)N_{d-i}+I_i$ for $i=1,2$. These agree with both rows and, on expansion with $e=n$, with [BG] v1, Theorems 1–2. In the smallest case $(q,d)=(2,4)$ the triples (degree, same, different) are $(92,76,70)$ and $(28,12,6)$ on 120 vertices.

The gap $I_1-I_2>0$ survives in $Y$ since $s-2u\ge0$. The larger count on distinct vertices, together with equality, recovers the fibres. In an orthogonal block each row has $u$ forbidden entries and $s-u$ allowed ones, both positive. Elsewhere $X$ is full and $Y$ empty. This recovers the orthogonality labels and both relations, including the diagonal blocks. With $m$ recovered classes, $q=(m-1)/(m-s)$ and $s=q^{d-1}$ determine the parameters.

### 2. All isomorphisms (lines 31–49)

Every point of the ambient projective space is present. Taking the common perpendicular twice recovers even the projective lines outside the polar space. The projective geometry theorem applies in dimension $d-1\ge3$ over every field here. Untwisting the pulled-back form gives a bilinear form with the same kernels in the second variable. Relative to $\omega$ its operator preserves every one-space, hence is scalar by comparison on basis vectors and their sums. This gives the stated multiplier with the same field automorphism as $g$. Replacing $g$ by $cg$ multiplies the multiplier by $c^2$, exactly absorbed by homogeneity.

After removing $g$, varying the vertex in $F_y$ sweeps all constants for the functional $\omega(-,y)$ on $F_x$. The directions run bijectively over the projective dual, including $y=x$. The fibre bijection preserves each direction individually. The intersection of all hyperplanes containing two points is their affine line, so differences keep their direction even over the binary field. After translation to fix zero, comparing $c_a a-c_b b$ with $a-b$ gives equality of the scalars for independent vectors. A vector outside their common one-space handles proportional nonzero vectors.

For distinct orthogonal residues, write the two variable terms on the original zero set as $t,-f(x,y)-t$. The transported equation has coefficient $\lambda_x-\lambda_y$ on $t$. Connectedness follows since a nonorthogonal pair has a common perpendicular of vector dimension $d-2$ disjoint from its span except at zero. Thus the scalar is global. In target coordinates the constant condition is $f'+\Phi_h=\lambda g_*f$. Conversely this makes the new test $\lambda m\tau$ applied to the old one, with bijections on all fibres. This verifies the sign and both implications.

### 3. Double perpendiculars (lines 53–63)

Every nonzero $t\in L^\perp$ occurs by the rank-two equation count. A second perpendicular must first be orthogonal to all these residues, hence lies over $L$ by nondegeneracy. This also justifies evaluating differences modulo $kt$. Subtracting $\alpha$ and $\beta$ times the endpoint tests from the test at $z$ gives exactly the displayed right side, including its minus sign. A change of representatives of $a,b$ vanishes on $L^\perp$. The map from $V/kz$ onto $(L^\perp)^*$ has kernel $L/kz$ even when $L$ is totally isotropic. Hence each successful residue contributes $q$ vertices, including each endpoint.

The two endpoint residues always succeed. At the other $q-1$ points success means linearity of the error from interpolation at the axes. Homogeneity expresses a change of basis by linear combinations of these errors with coefficients independent of $t$. Thus failure costs at least $q$ vertices for every basis. Every totally isotropic basis admits related lifts by surjectivity of a single evaluation, and the count itself is independent of the lifts. This proves necessity, sufficiency, the one-pair shortcut and the bound $q^2$.

On a nondegenerate $L$ in characteristic two, the height and Witt terms have linear errors on all of $L^\perp$. The remaining error is $b\sqrt{\alpha\beta\omega(x,y)}\sqrt{Q(t)}$. Its additive defect in $t$ at $u,v$ is the same coefficient times $\sqrt{\omega(u,v)}$. Such a pairing can equal one even for $d=4$. Thus exactly the two axes survive when $b\ne0$, and all points survive otherwise. The recovered blocks identify which pairs to sample.

### 4. Transport, orbits and automorphisms (lines 67–79)

Transport preserves $B$ by sending $h$ to $g h g^{-1}$ on quotient fibres. It preserves the line test by semilinear change of variables. For the more delicate Witt calculation let $u=gx,v=gy$, write $D$ for the digit of $\widetilde M^tJ\widetilde M-[m]J$, and define $H$ by
$$
\widetilde M[\tau x]=[u]+p\widetilde{H(u)}.
$$
The difference defining $D$ reduces to zero and is alternating over the ring, so its digit is alternating also in characteristic two. Multiplicativity of the lifts gives $H(cu)=cH(u)$. Expanding the lifted pairing in two ways on orthogonal pairs gives
$$
 f_{\rm Sp}(u,v)+\Phi_H(u,v)
 =m\tau(f_{\rm Sp}(x,y))+(M^{-1}u)^tD(M^{-1}v).
$$
Here the field automorphism lifts to Witt vectors and sends $p[a]$ to $p[\tau a]$. In particular the chosen digit introduces no extra Frobenius. For any alternating matrix $U-U^t$, choose $T$ with $\omega(Tu,v)=u^tUv$. Then $\Phi_T$ realizes the matrix in every characteristic. The formula proves the asserted invariance modulo $B$.

In characteristic two the transported quadratic and bilinear forms have the required polarization and diagonal. The two roots together supply the factor $m$. Choice independence follows since changing the root by a linear form $\ell=\omega(-,w)$ changes the product by the cross terms $\Phi_{\sqrt Q\, w}$ and $\ell\otimes\ell$, the latter absorbed with the change of bilinear form into an alternating form. For the orthogonal label, the correction to the lifted polarization is twice the reverse cross term plus twice the last-coordinate product. The reverse and forward cross terms agree on orthogonal pairs modulo two. This verifies the specific use of the background §7.

The hypotheses of the supplied direct sum now match exactly for $n\ge3$. Nonzero classes are taken up to common scaling and field automorphism. In even characteristic the pure $R$ direction is separate and the affine slopes transform by Frobenius. Its $i$th power fixes $2^{\gcd(i,j)}$ slopes over $\mathbf F_{2^j}$. Averaging and adjoining zero and the pure direction gives the stated formula, including four types at $j=1$. In odd characteristic there is just one nonzero orbit.

For a separate check of the kernel, $\Phi_h=0$ forces every line defect of $h$ to vanish modulo that line by duality. Subtract a linear map matching the coordinate points. Then $h(x)$ is supported on the support of $x$ by successive addition of coordinate vectors. For nonzero $x_i,x_j$, the difference
$$
 h_i(x)/x_i-h_j(x)/x_j=F_{ij}(x_j/x_i)
$$
is independent of the lift and of all other coordinates, by splitting off the remaining support and using the line condition. On triples of distinct indices,
$F_{ik}(st)=F_{ij}(s)+F_{jk}(t)$.
Subtracting a diagonal map kills all $F_{ij}(1)$ by this same identity. Setting each argument in turn to one now makes the three functions equal and yields a homomorphism $k^\times\to(k,+)$, necessarily zero by coprime orders. Hence the original height comes from a linear map modulo scalars.

The alternating form of such a map must be a multiple of $\omega$ by the pointwise scalar argument of §2. Surjectivity onto alternating forms gives dimension $d^2-\binom d2+1-1=n(2n+1)$ after quotienting by scalar maps. Over the identity residue action normalize $g=1$. Distinct scalars and translations give distinct permutations. The scalar must fix the class, and each admissible scalar has a full coset of solutions. This proves both orders. Over a general residue action solvability is precisely stabilization of the projective class, with no restriction at zero.

### 5. Rings and [BG] v1 (lines 83–93)

The three-ideal assumption makes $J$ the unique maximal ideal. If $J^2=J$, then $r=ar^2$ would give $r(1-ar)=0$ with $1-ar$ a unit. Thus $J^2=0$ and $\operatorname{ann}(r)=J$. Multiplication by $r$ identifies $k$ with $J$ without a choice of coefficient field. A unit first normalizes the reduction to the chosen vector. Remaining units $1+rs$ translate by precisely $kru$, so each complement gives exactly one representative of each vertex in the fibre. This agrees with [BG] §3.2 and explicitly supplies the pairs asked for in §4, Problem 1.

For distinct hyperplanes, $\ell(1)=1$ is possible by extending $1$ to a basis, even if the characteristic divides $d$. Equal kernels imply $\ell((x^{-1}-c y^{-1})z)=0$ for all $z$ and some $c\ne0$. Multiplication by any nonzero field element is onto, so $y=cx$. The equal point and hyperplane counts finish the construction.

Both rings have a square-zero ideal of dimension one over the residue field and units precisely outside it, giving the required three ideals. In either model multiplication by a unit with leading coefficient $c$ and second digit $b$ sends $(x,a)$ to $(cx,ca+bx)$. For the Witt ring this uses multiplicative leading lifts and the $p[a]$ convention. A nonorthogonal reduction gives a unit pairing. On orthogonal reductions the radical digit is $\omega(a,y)+\omega(x,b')$ for second height $b'$, plus the lifted leading pairing digit in the Witt case. This gives exactly the two adjacency rules on p. 2 of [BG], also within a fibre. At $q=p$, $W_2(\mathbf F_p)$ has order and characteristic $p^2$, hence is the ring of Example 1. Example 2 gives the other model.

Finally, if $f_{\rm Sp}=\Phi_h$, evaluate defects at $x,cy$ with $x+cy=\lambda z$ on **every** projective line. The digit of $[\lambda][z]-[x]-[c][y]$ modulo the line equals $\lambda h(z)-h(x)-ch(y)$ there, since their pairings agree on the whole perpendicular. In the background convention this is $-\kappa=\delta h$. No value of $f(x,y)$ on a nonorthogonal pair is required. The assumed nonvanishing applies in vector dimension $d\ge4$, so §2 separates the two models in each family throughout the claimed range.

## Exposition and organization

The order from local counts to rigidity to recognition works well. The most useful change for readers would be an opening statement collecting the conclusions with their two rank bounds. The ring application would give that statement a concrete motivation. The transport paragraph currently requires the most reconstruction by the reader.

## Major comments

No blocking mathematical revision is needed under the stated inputs. Keep the separate all-lines argument in §5. Invoking the orbit list there would lose the rank-two conclusion. The distinction between the explicit partition problem and the separate graph nonisomorphism result is accurate.

## Minor comments

1. At line 6 give the imported direct sum and the single nonvanishing statement $\kappa\notin\operatorname{im}\delta$ with their dimension bounds. This would make the dependency of §5 particularly easy to check.
2. At line 53 use the existence of a solution over every $t$ to infer the second residue lies in $(L^\perp)^\perp=L$ immediately. This avoids having to explain the quotient in the differences argument.
3. At line 69 include the two-way digit identity above. It fixes the sign and explains the action on coefficients over extension fields.
4. At line 83 specify a normalized residue representative for each projective point and set the pivot coordinate of the **increment** to zero. This spells out the simplest algorithm for Problem 1.

## Editorial recommendation

I recommend acceptance after minor exposition changes. The full isomorphism calculation and the graph interpretation of the defect provide a coherent contribution beyond the parameter formulas. The ring application gives a concrete reason to care about reconstruction even without the classification input. I see no need for a new mathematical argument or a computational verification as a condition of acceptance.

## Sources and coverage

- `graph.md` — **full text**, supplied blind copy, lines 1–94, §§1–5. SHA-256 `1459b5a3ba1a9bd561aaa35879fd9de60c67053224ad098baf14ae9f59c4b361`.
- `symplectic.md` — **full text**, supplied background copy, lines 1–277. Used §§0–1, 5–6a, 7 and 9 for conventions, ranges, transport and dependencies. SHA-256 `8681d17fbc24a1850ea886c1226ccea9c0020513169f8f3fddd6509c50d572d4`. Both copies accessed directly under `/tmp/c1444-marked.GPSydN/cold/`.
- C1444 Theorem C — **secondary only**, as stated in the supplied `symplectic.md` §0, lines 45–48, with word and sign conventions in §5, lines 150–165. Only carry nonvanishing is used independently of the assumed classification. The original proof was outside the blind packet.
- [BG] Bhowmik and Goryainov, *Divisible design graphs from symplectic graphs over rings with precisely three ideals* — **partial**, arXiv:2412.04962v1, cached PDF key `arXiv:2412.04962`, SHA-256 `5812a6326390ee53e1d125d8a1ddebde522a63bb997e85110501afe0077985f4` verified against the manifest. Read PDF pages 1–2, 8–9 and 17 via Poppler layout extraction. Used §1 definitions, Theorems 1–2 and Examples 1–2, §3.2 Lemmas 6–7, definition of $C(H,u)$, Proposition 9 and Corollary 1, and §4 Problem 1. The partition solution and comparisons here are my deductions for v1.

The sole literature query was `python3 /tmp/persistent/tavis/lit-search/bin/litcache.py get arXiv:2412.04962`. One exact key requested, one successful record. Checked key, status, authors, title, page count and hash, and verified the version on the PDF title page. No new download, candidate screening, citation counts or priority search. All requested pages were accessible.
