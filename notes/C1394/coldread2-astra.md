# Referee report

**Recommendation: major revision before a first DOI-stamped release.** The proposed theorem is significant, and most of the argument withstands detailed inspection. The principal unresolved issue is the manuscript’s identification of its explicitly constructed cycle with the cycle in Schoen’s non-vanishing theorem. The displayed morphism is algebraically valid, but the claimed literal identification does not match the cited formulas. This appears repairable, potentially by an explicit coordinate permutation and its action on the projector, but it is the sole non-vanishing input and must be established rather than asserted. Several other corrections are needed, principally concerning an unnecessary equality of Galois groups, the arithmetic base for the \(17\)-adic sheaf, and the precise interpretation of Abel–Jacobi maps over \(\overline{\mathbf Q}\).

I found no counterexample to the main theorem. My recommendation reflects a gap in the submitted proof and several inaccurate formulations, rather than evidence that the overall strategy fails.

## Summary, contribution, and significance

The manuscript claims that, for each degree bound \(d\), the rational Griffiths group of one-cycles on \(E^3_{\overline{\mathbf Q}}\) has infinite dimension for every elliptic curve whose \(j\)-invariant has degree at most \(d\), outside a finite exceptional set.

The argument has three substantial components:

1. Two transported Ceresa-type cycles live on a biquadratic cover of a Legendre parameter curve. Their distinct deck characters turn individual non-vanishing into generic linear independence.
2. Cadoret’s specialization theorem preserves this pair of independent classes outside finitely many bounded-degree points.
3. A combination of pro-\(17\) translations, independent \(2\)-adic Frobenius conditions, and periodic return in a labeled Landen tower separates infinitely many transported cycles.

The claimed conclusion is considerably stronger than a density-one statement for rational Legendre parameters. The distinction between parameters and \(j\)-invariants matters: rational Legendre parameters map into a thin subset of the rational \(j\)-line, whereas the present conclusion is cofinite on that line, and extends to every bounded degree.

The introduction correctly distinguishes rational Griffiths rank over \(\overline{\mathbf Q}\) from either rank over a fixed number field or infinitude modulo a prime. The explicit exclusion of a stronger integral Chow-group conclusion is appropriate.

The literature positioning is broadly accurate against the sources examined. Schoen’s theorem concerns transcendental \(j\)-invariants and Chow groups modulo certain primes. Shnidman–Sweeting’s Theorem 13.2 and Remark 13.6 establish the stated density-one result under their conditions. Their actual condition on Galois image is a full \(2\)-adic image condition; the present manuscript should distinguish that condition from any residual \(\mathrm{SL}_2\) hypotheses arising elsewhere in its discussion.

I did not undertake an unrestricted priority search. Consequently, this report supports the stated comparison with the cited papers, not a comprehensive claim of novelty against all literature.

## Mathematical correctness

### 1. Global morphisms, cycles, projector, and the non-vanishing seed

**The manuscript’s morphism \(\pi_t\) is valid.** The homogeneous identity
\[
Y^2Z-\bigl((a^2-4)X^3+(2a^2-4a)X^2Z+(a^2-4)XZ^2\bigr)
=4x^2z^3F_t
\]
holds for the displayed coordinates. The bundle verifies it exactly. The separate basepoint argument is also correct: on \(z=0\), simultaneous vanishing would force either an impossible projective point or \(a^2=4\), excluded on the chosen base.

The construction
\[
\Xi_t=(\varrho_t)_*[C_t]-[-1]^3_*(\varrho_t)_*[C_t]
\]
is therefore meaningful. Homological triviality follows from the action of simultaneous inversion on \(H^4\), and anti-invariance under simultaneous inversion holds in the cycle group itself. This is the strength needed later; it is not merely a cohomological statement.

**The formula for \(\eta_t\) checks out.** Its target equation is verified symbolically, and the change to the standard form
\[
Y_0^2=X_0(X_0^2+AX_0+B)
\]
identifies the map with the degree-two quotient by \((0,0)\), followed by the stated rescaling. The rational formulas extend across their apparent poles because they describe an isogeny of smooth proper elliptic curves. No odd-degree denominator is introduced.

**The deck-character calculation is sound.** Reversing \(\alpha\) changes the first transported cycle by simultaneous inversion, hence by a minus sign; it leaves the second cycle unchanged. The corresponding assertions for \(\beta\) follow similarly. The more general sibling exchange under \(s\mapsto-s\) is also valid at cycle level once the formulas and square-root choices are fixed.

**The projector is correct on the required cohomology.** The signed average over the order-\(48\) group kills Künneth components with an \(H^0\) or \(H^2\) factor. The additional permutation sign compensates for graded commutativity, leaving \(\operatorname{Sym}^3H^1\). The denominator is a unit in \(\mathbf Z_{17}\). The identification
\[
\operatorname{Sym}^3H^1(E,\mathbf Z_{17})(2)
\simeq \operatorname{Sym}^3T_{17}E(-1)
\]
and the later scalar-action calculation are consistent.

The cohomological comparison with Schoen’s projector can be made explicit. BST’s Example 2.3 uses a coordinate projector followed by a cyclic sum, normalized by \(1/3\). On \(H^3\), its image is the same symmetric-cube summand. The manuscript’s statement about the same cohomological projection is reasonable, but explaining this comparison would be clearer than appealing only to uniqueness.

**The seed identification needs correction.** The manuscript says that its morphism is Schoen’s morphism and that \(\Xi_{49}\) is “precisely” Schoen’s \(\Xi_{47}\). This is not a literal comparison of the displayed formulas.

I inspected the rendered page containing Schoen’s equation (1.4), not just extracted text. The printed coordinate formula differs substantially from the manuscript’s formula. BST’s equations (4.3)–(4.4) also contain a coordinate-label inconsistency: the stated quotient functions and the displayed quartic equation interchange the roles expected of the two quotient coordinates. These discrepancies cannot simply be bypassed by calling the new formula identical to the published one.

There is a plausible short repair. The quotient construction described geometrically in BST leads to the valid map
\[
p([x:y:z])
=
[y^2z:y(2x^2+ay^2+az^2):z^3].
\]
If \(\delta\) exchanges \(x\) and \(y\), the manuscript’s map is \(p\circ\delta\). Because \(\delta\) reverses the cyclic permutation, the corresponding triple map differs from the one formed from \(p\) by exchanging the second and third elliptic factors, together with reparametrization of the source curve. Accordingly, the projected cycle changes by a sign under the alternating projector. This would preserve non-vanishing.

The paper must write out this comparison, explain the correction of the source formulas, and establish the relevant pushforward-cycle multiplicity. An independent verification of non-vanishing for the exact new cycle would also suffice. The current symbolic bundle verifies that the new morphism lands on the correct curve; it does not identify its cycle with the one used for the published arithmetic computation.

**The subsequent removal of \(17\)-primary torsion is correct, conditional on that identification.** Schoen’s Proposition 3.1 supplies residual irreducibility and non-divisibility by \(17\) for its projected class. Nontrivial residual irreducibility implies
\[
H^0(G_{\mathbf Q},T/17)=0,
\]
hence \(H^0(G_{\mathbf Q},V/T)=0\). The resulting injection of integral cohomology into rational cohomology excludes the possibility that the seed is merely torsion. Restriction to a finite extension is injective with rational coefficients, and all intervening isogenies have degree a power of two.

Once this seed comparison is supplied, the non-vanishing of both \(b_i\), followed by independence through their different deck characters, is convincing.

### 2. The finite étale opens and survival of the seed

These parts are correct.

The eight deleted points on the \(s\)-line are exactly the inverse image of the five deleted points on the \(t\)-line under squaring. Removing zero and infinity removes the ramification of that map. The twist factors have simple, disjoint geometric zero sets, so their square classes are independent and the biquadratic cover is geometrically connected.

The discriminants and resultant are correct. The boundary value \(2048/3\) is correct. The polynomial
\[
49s^2+94s+49
\]
has no root in the deleted locus, and \(u'=49/48\) is allowed. Thus the non-vanishing seed does survive on the precise open used for specialization.

The smoothness calculations are sufficient to justify the families on the stated open. The exclusion of characteristics \(2\) and \(3\) makes the integral description convenient.

One arithmetic-base correction is necessary: the smooth families can exist over \(\mathbf Z[1/6]\), but the usual lisse \(17\)-adic sheaf and the stated étale specialization formalism should be used over \(\mathbf Z[1/102]\), or explicitly restricted to residue characteristics other than \(17\). The later selected prime already avoids \(17\), so this is repairable without changing the argument.

### 3. Cadoret specialization and geometric Lie-perfectness

I checked the relevant statements in the cached Cadoret preprint, including the rendered pages to distinguish \(\Pi\) from \(\overline\Pi\).

The manuscript uses the correct geometric hypotheses. Finite étale passage from the Legendre base, and deletion of further points, preserve the required geometric Lie algebra. Its action on the symmetric cube is irreducible and nontrivial. Thus geometric Lie-perfectness and the absence of geometric Lie-coinvariants hold.

Cadoret’s Theorem 2.6.1.2 does give finiteness of the bounded-degree exceptional set for the two-dimensional space spanned by \(b_1,b_2\), once generic independence has been established. There is no missing arithmetic Lie-perfectness condition here.

For completeness, the transition from Zariski-dense Legendre monodromy to the asserted \(17\)-adic Lie algebra should receive a citation or a short explanation. For this classical family it is justified, but Zariski density and a specified analytic Lie algebra should not be conflated without explanation.

The degree estimate \(48d=6\cdot2\cdot4\cdot d\) is correct. When defining \(\Phi_d\), the manuscript should explicitly take all geometric conjugates of the images of exceptional closed points. This is a minor precision concerning closed points versus algebraic numbers.

### 4. Pro-\(17\) translations and coprime Chebotarev

The main argument is sound.

The scalar \((1+17^r)I\) acts on \(\operatorname{Sym}^3T_{17}E(-1)\) as multiplication by \(1+17^r\). Sah’s lemma therefore kills the rational \(H^1\) of the congruence subgroup. Independence of the two classes survives restriction and forces the translation image to span \(V\oplus V\). Absolute irreducibility supplies the needed description of invariant subspaces.

The finite affine extension has a \(17\)-group as Galois group. The finite \(2\)-division extension has a \(2\)-group as Galois group because full rational two-torsion is already present. Their intersection is therefore trivial over \(L'_0\). The simultaneous Chebotarev prescription is legitimate, and the availability of degree-one primes follows because higher residue-degree primes have density zero in the prime ideals of the number field.

The conjugation calculation preserves a zero second translation coordinate and preserves the divisibility order of the first. Choosing \(m=c+r+1\) gives precisely the separation needed after multiplication by \(17^r\).

There is, however, an unjustified equality:
\[
\operatorname{Gal}(L_{17}/M'_m)
=\Psi_m(G_{M'_\infty}).
\]
The group on the left is the image of \(G_{M'_m}\), not automatically the image of the smaller \(G_{M'_\infty}\). The proof needs only
\[
\operatorname{Gal}(L_{17}/M'_m)
\supseteq \Psi_m(G_{M'_\infty})
=N\bmod17^m.
\]
Replace the equality by this inclusion. The pro-\(17\) and translation arguments then remain intact.

### 5. The Landen map, four-torsion labels, and exact return

The full \((x,y)\) map is correct. The calculations for \(Q_1\), \(Q_1+T_0\), doubling, and both sibling images pass the symbolic checks and agree with the group law. Including the \(y\)-coordinate is essential for the subsequent cycle-level Galois relation.

The finite-field permutation argument also appears correct, with one formulation to repair.

An admissible eigenline gives a stable cyclic subgroup of order four above \(T_1\). Its generators have a common \(x\)-coordinate, which forces the required square root into the finite field. The sign is uniquely selected by the subgroup. The lattice change
\[
\mathbf Z_2v_0\oplus\mathbf Z_2v_1
\longmapsto
\mathbf Z_2v_0\oplus\mathbf Z_2(v_1/2)
\]
preserves the split eigenbasis and the indicated two-torsion labels.

For injectivity, the dual kernel and the two labeled eigenlines recover the predecessor with its ordered two-torsion. This determines the parameter. However, the general sentence claiming that every elliptic curve over \(\mathbf F_p\) with ordered rational two-torsion has a Legendre model with leading coefficient one over \(\mathbf F_p\) is too strong: a quadratic twist can obstruct that normalization. What is unique and sufficient here is the normalized branch-point ratio, and hence the Legendre parameter. State the argument in those terms.

The Hensel estimate and conjugation by a matrix in the available congruence subgroup work. The resulting Frobenius stabilizes \(L'\) **setwise**; it does not act identically on every vector of \(L'\). Replace “stabilises \(L'\) identically” with “preserves \(L'\) exactly.”

The passage from stable cyclic subgroups to fixed \(s_n\), and hence to degree-one primes throughout the tower, is justified by the explicit order-four coordinates. Periodicity of the parameter, uniqueness of the selected square root, and splitting of the two twist extensions give an exact return to the same point of \(B(\mathbf F_{p_0})\). This is stronger than merely returning to an isomorphic elliptic curve and is what the localization argument needs.

The equality of localizations should explicitly say that both coefficient modules are identified through the common reduced fiber. With that understanding, and after excluding characteristic \(17\), the specialization argument is appropriate.

### 6. Amplification, Griffiths factorization, and uniform torsion

The final amplification mechanism is convincing conditional on the earlier non-vanishing input.

For a non-CM elliptic curve, the symmetric-cube rational Hodge structure is irreducible and has nonzero \((3,0)\)-part. BST Lemma 2.2 and Shnidman–Sweeting Proposition 3.2 support annihilation of algebraically trivial cycles by the projected rational Abel–Jacobi map.

The manuscript should formulate the field dependence more carefully. There is not a single map from all cycles over \(\overline{\mathbf Q}\) into \(H^1(L_N,V)\). A relation over \(\overline{\mathbf Q}\) is witnessed over some finite extension of \(L_N\); there the projected Abel–Jacobi relation vanishes. Restriction on rational cohomology is injective, so the relation descends to the stated equality over \(L_N\). The manuscript gestures at this mechanism, but it should state it directly. The same clarification supports the initial assertion that \(\kappa_1\) is nonzero geometrically.

The growth argument for the tower is valid. In the non-CM case, two equal-degree isogenies to isomorphic targets differ by sign after identifying the targets, so their kernels coincide. The congruence-subgroup orbit bound therefore yields the stated degree growth. Since each step has degree at most two, only finitely many steps can collapse after adjoining the fields of the earlier classes.

At a sufficiently large return level, the automorphism reversing \(s_{N-1}\) fixes all earlier cycles and the preceding transport isogeny. The relation
\[
\sigma(\kappa_N)=\epsilon\kappa'_N
\]
follows at cycle level. No independent selection of the sign \(\epsilon\) is required; the local separation excludes either sign. This is an effective replacement for proving independence of an ever-growing family of quadratic characters.

The compositum argument is also sound. Towers of quadratic extensions lie in a finite Galois extension of two-power degree after taking normal closures. Consequently the image of the Galois group of the normal closure of \(L_0L_N/L_0\) still contains the prescribed pro-\(17\) congruence subgroup. The resulting scalar bounds \(H^0(L_N,V/T)\), and hence the torsion kernel of
\[
H^1(L_N,T)\longrightarrow H^1(L_N,V),
\]
uniformly by \(17^r\).

The paper should explicitly transport this scalar statement from the original elliptic curve to the fiber at \(t_{N-1}\) using the integral \(17\)-adic isomorphism induced by the two-power isogeny. This is available and does not change the bound.

After these identifications, reduction modulo \(17^m\) and localization give the advertised contradiction.

## Verification bundle

I read `c1394_checks.py`, `c1394_checks.json`, `replay.sh`, and the checksum manifest. I executed the replay with network access disabled through `UV_OFFLINE=1`. It completed successfully:

- All three listed file checksums passed.
- The script regenerated the output successfully.
- The regenerated JSON agreed byte for byte with the supplied JSON.

The script uses exact arithmetic for the symbolic checks. Its checks cover the rational identities, discriminants, resultant, seed exclusions, quartic gradient matrices, target equations, torsion-point calculations, and central scalar action described in the paper.

The finite-field witness was reproduced with
\[
p_0=673,\quad r_0=468,\quad s_0=567,\quad
u_0=454,\quad u'_0=53,
\]
trace \(-14\), discriminant \(-2496\), and cycle
\[
468\to454\to166\to242\to468.
\]

The manuscript correctly limits the meaning of this witness. It does not compute the integral \(2\)-adic Frobenius eigenlines, verify the labeled permutation theorem, or realize the simultaneous \(17\)-adic translation condition.

Some output labels imply more than their corresponding tests establish. For example, `eta_t_2isogeny_ok` checks the target equation; degree and isogeny status come from the mathematical argument. The homogeneous identity likewise does not itself verify basepoint-freeness or compare the resulting cycle with Schoen’s. These are not defects in the calculations, but a short statement separating symbolic identities from geometric conclusions would improve the supplement.

Most importantly, the bundle does not verify the sole arithmetic non-vanishing input for the exact cycle used in this manuscript.

## Exposition and organization

The abstract is clear about the theorem, degree bound, exceptional set, and proof mechanism. The strategy paragraph is useful, although dense. The paper has a workable structure: geometric construction, arithmetic ingredients, and amplification.

The manuscript generally avoids development history and presents mathematical arguments directly. The computational scope statement and AI assistance disclosure are separated from the proof. Neither should be mistaken for verification of the imported arithmetic results.

Recommended presentational improvements are:

- Separate the seed comparison from the long global-cycles lemma into a short explicit lemma.
- Distinguish cycles, Chow classes, Griffiths classes, and Abel–Jacobi classes consistently.
- Make the varying coefficient lattices and their isogeny identifications explicit.
- Replace the inaccurate “unique Legendre model” and “stabilises identically” formulations.
- State the finite-extension interpretation of Abel–Jacobi relations over \(\overline{\mathbf Q}\).
- Give a precise reference for bounded-degree CM finiteness and its ring-class estimate.
- Specify the cited Cadoret preprint version or provide a stable reference containing the stated numbering.

These changes would make the proof easier to audit without materially lengthening it.

## Sources consulted and verification limits

I consulted only the permitted manuscript, verification bundle, and cached copies of the following public mathematical sources:

- **Schoen, “The Chow group modulo \(\ell\) for the triple product of a general elliptic curve.”** I examined the cycle construction, equation (1.4) in the rendered PDF, Proposition 3.1 and its proof, and the relevant discussion of modular correspondences.
- **Buhler–Schoen–Top, “Cycles, \(L\)-functions and triple products of elliptic curves.”** I inspected rendered pages containing Lemma 2.2, Example 2.3, Lemmas 2.4 and 2.6, Proposition 3.1, the maps and cycles in Section 4, and Table 9.2, including the \(a=47\), \(p=73\), \(\ell=17\) entry.
- **Cadoret, “Representations of étale fundamental groups and specialization of algebraic cycles,” cached 2017 preprint.** I checked the representation-theoretic definitions, Fact 2.5.2.1, Theorem 2.6.1.2, and the relative specialization discussion in Section 4.2. I inspected the rendered theorem pages to verify the geometric fundamental-group hypotheses.
- **Shnidman–Sweeting, arXiv:2612.00332.** I checked Proposition 3.2 and its immediate context.
- **Shnidman–Sweeting, arXiv:2612.00336.** I checked Theorem 13.2, the relevant tower construction and independence argument, and Remark 13.6.

I did not independently reproduce BST’s finite-field cycle-intersection computation underlying Table 9.2, prove the cited specialization theorem, or rederive Serre’s open image theorem, Chebotarev, or Heilbronn’s theorem. I also did not verify the entire dependency chains behind those results. The distinction is important: the supplement successfully replays the manuscript’s elementary calculations, while its arithmetic seed remains an imported result requiring an exact cycle comparison.

No manuscript or bundle files were edited, and no web searches or prohibited project notes were used.

## Required revisions and recommendation

The central required revision is an explicit, source-accurate bridge from the manuscript’s \(\Xi_{49}\) to the non-vanishing class in Schoen’s Proposition 3.1. The coordinate-permutation calculation described above suggests that the intended bridge exists, but the submitted assertion of literal identity is not an adequate replacement.

The remaining required corrections are comparatively local: replace the affine Galois-group equality by an inclusion, exclude characteristic \(17\) from the lisse-sheaf formulation, correct the finite-field model and eigenline wording, and make the field-of-definition and coefficient identifications precise.

The work appears promising and potentially publishable. Nevertheless, because the unestablished comparison supports every later non-vanishing and independence claim, I do **not** recommend a first DOI-stamped release as-is. I recommend **major revision**, followed by a focused check of the corrected seed comparison and the dependent cohomological statements.
