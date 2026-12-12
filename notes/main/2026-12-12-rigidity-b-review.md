# B · Projective and embedded symplectic rigidity · Review disposition

12 December 2026 · Private handoff for C1444 and C1447

**The proof hold is lifted at `68d479fda`.** The earlier zero-word objection is valid for the frozen first dispatch. The repairs below are now in the two proof sources and the elementary Lemma P file. A fresh local referee read the joined mathematical argument. The remaining release questions are prior work, author scope and review of the assembled manuscript. No published paper was implicated.

## Joined review and disposition

* Projective calculations `51899d3b9`, symplectic reduction `1292aac2d`, elementary translation proof `2a0f22424`. The latter handles dependent pairs by prime-field additivity, centres on the distinguished lifted line, averaging an additive section, arbitrary linear changes of summand lifts and the binary count.
* A fresh Astra cold referee read the full proof excerpts at `2a0f22424`. Accept after minor revision. The strongest step was the affine-stabilizer invariant from powers of lifted translations. No major comments. The referee found both reductions sound, including the binary rank-four base and the zero-diagonal symplectic result at rank three. This is a proof review, with no opinion on external priority.
* All three minor points applied at `68d479fda`. The projective kernel for rank three is now stated separately from the rank-four reduction. The symplectic height domain is the quotient at each point. The elementary dilation needs only a power. Any lift of the generator has its $(q-1)$st power in an additive kernel killed by $p$. Taking its $q$th power therefore produces the same dilation, with trivial point-height displacement and order dividing $q-1$. This is valid for the binary field too.
* Checked the proof dependencies in order. Rank-three height kernel → affine-stabilizer Lemma P → rank-four double perspectivities and hyperplane induction → embedded symplectic completion. The general height kernel uses the rank-three result independently. The $R$ detector and carry nonvanishing prove directness. Keep the projective rank $r\ge4$, symplectic rank $n\ge3$, all finite fields and zero diagonal. The comparison packet omits experiments and the unrestricted-diagonal variant. No new computational claims or changes to proof gates.

## Release comparison · finite geometers

Use the elementary proof in the proposed short notes. Keep the following questions distinct when the comparison returns.

1. **Projective.** Lück's coordinatization and the length-two ring classification already explain the two geometric models. Check whether an abstract isomorphism can always be adjusted to fix the residue data, preserve the specified fibre coordinates up to one scalar and induce exactly the allowed height changes. State explicitly which step still needs a proof. See `notes/C1444/lit/2026-12-11-luck-1970-extraction.md` and `notes/C1444/lit/2026-12-12-cronheim-access.md`. The latter records an access gap. The elementary proof does not rely on Cronheim.
2. **Affine.** Compare the elementary argument under the smaller affine stabilizer independently, including its detection of the carry by powers of lifted translations. Even a prior classification of the models would leave this proof comparison open.
3. **Embedded symplectic.** With zero diagonal and the stated domain of heights, check for a prior classification modulo their image $B$. The target quotient has basis $[f_{\rm Sp}]$ in odd characteristic and $[f_{\rm Sp}],[R]$ in characteristic two, with $[f_O]=[f_{\rm Sp}]+[R]$ there. Identification of the underlying polar spaces alone would leave the relation between these specified classes to explain.

Retain one proposed deposit if the comparison supports it. Exclude the scratch ranks in the elementary note and all claims of priority based on absence of a source.

## Mystery ledger · ej + tt

The missing primitive values are free linear data, now harmless after normalization. The new dilation shortcut removes Singer averaging in Lemma 4. The characteristic-two correction arises from the single quadratic-refinement direction after the mixed-difference check. The precise novelty beyond coordinatization, abstract lift classification and polar-space results is unresolved. Test the marked quotient and the elementary proof separately. A comparison showing prior coverage would change the framing. No claim for all buildings or group cohomology follows from this review.

## Frozen review · projective correction

In `notes/C1444/2026-12-11-c1444-deformation-ceiling.md`, after Theorem H(c), the word vanishes on all lines in $U$ and all lines through $e$. The primitive of its scalar restriction to a plane is still ambiguous by a linear functional.

For example let $d=0$, $U=\langle e_1,e_2,e_3\rangle$, $e=e_4$, $u=e_1$, $u'=e_1+e_2$. On $\langle e+e_1,e_2,e_3\rangle$ the functional $g=e_2^*$ has zero defect, yet $g(e+u')-g(e+u)=1$. Thus the displayed equality for $D$ as written fails even for the zero word. The missing term is $-g(u'-u)$.

**Proposed insertion.** On each vector three-space $K$ choose the homogeneous scalar primitive $g$ given by the exterior check. Its restriction to $K\cap U$ is linear, since all defects there vanish. Subtract a linear functional extending this restriction, prescribing also its value $g(e)$ at $e$ whenever $e\in K$. The prescriptions are compatible because $e\notin U$. This leaves all defects unchanged. Denote the normalized primitive again by $g$.

- If $e\in K$, the normalized function vanishes on every radial line in $K$, by linearity there and its two zero values. The common kernel of the annihilators of $K=\langle M,e\rangle$ in $V/M$ is $K/M$, producing $d_M=f_M\otimes(e\bmod M)$. Set $f$ zero on lines of $U$.
- For independent $u,u'$ choose $w\in U\setminus\langle u,u'\rangle$. The plane spanned by $e+u,e+u',w$ misses $e$. Contract with an annihilator taking value one at $e$. Now $g(u'-u)=0$, so the formula for $D$ follows. A common normalized primitive telescopes on every independent triangle. Split a dependent triangle through a vector outside its span. In the complete multipartite independence graph every chordless cycle of length at least four is a four-cycle alternating between two parts. A vertex in a third part fills it by triangles. Hence $D$ integrates. Put $A=0$ also on $\langle e\rangle$.
- In §6.4(3), only normalize at $e$. Radial linearity then gives $g(x+se)=g(x)$. The earlier vanishing on $U$ is not assumed in that perspectivity argument.

**Before H(a).** Write $\partial(p\widetilde b)=b$ for digit extraction and lift any row $a$ annihilating the plane to $\widetilde a$ over $W_2(k)$. On this plane $g(x)=-\partial(\widetilde a[x])$ is defined and homogeneous. Its defect $g(x+y)-g(x)-g(y)$ is $a\kappa(x,y)$. This proves that subtracting the carry preserves the exterior checks. Under a general inclusion $i$ with linear retraction $\pi$, the discrepancy between projected and internal carries is the coboundary of $x\mapsto \pi\partial(\widetilde i[x]-[ix])$. Projection preserves the class.

## Short checks to retain in the combined proof

1. **C1444 §6.2 and elementary Lemma P.** Scalar multiplication by zero is the zero endomorphism. Define the invariance spaces for the affine stabilizer when using that stronger result. In Lemma 8 extend the independent-pair commutator calculation to $b\in ka$, $a\ne0$, by subtracting the values at $(a,b+c)$ and $(a,c)$ with $c\notin ka$. Prime-field additivity suffices. Keep Lemma 9's restriction to centres on the distinguished lifted line. The review gives an explicit failure without it. Lemma 12 may average a splitting over the order $q-1$ dilation group. For Lemma 13 include all linear corrections to lifted basis vectors.
2. **C1447 §§4–7.** Keep the zero diagonal. With the two opposite difference conventions write $d(f_{\rm Sp})=-\kappa$, so $d(f'-\Phi_h+a f_{\rm Sp})=0$ when $d(f')=\delta h+a\kappa$. In the orthogonal lift first fix $Q_0(a,b)=a\cdot b$ and $r_0=\sqrt{Q_0}$. Establish change of choice after this calculation. The review gives an elementary alternative connectivity proof and a separate free-diagonal variant. Neither is needed to enlarge the scope.
3. **Decision.** Keep the targets at projective $r\ge4$ and embedded symplectic $n\ge3$ over finite fields. Exclude general buildings, free-diagonal variants and unverified implementation equivalences from the first deposit. The supplied review did not validate numerical experiments, the alternative coordinatization proof or priority.

## Evidence

Read `~/Downloads/Packet-B-rigidity-review-0a2fadbf.md` in full, SHA-256 `0c0b6a5af206add22314c1820dad72fbb20554638973dfea2741c94bf6b2d8ba`. The counterexample, normalization, carry and secondary corrections above come from that review. Verified the B manifest's three supplied hashes and all three source hashes against `0a2fadbfb4e7e454252f5537f88bbe5dc583de09`. Projective, elementary and symplectic supplied excerpts contain 75, 128 and 261 lines respectively. The original source files still matched their pinned bytes at this check. This describes the original snapshot. The joined review above supersedes its proof hold.
